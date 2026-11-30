# ruff: noqa: F811, F401  (fixtures are re-used from test_evaluate)
"""The compact `rank_crafts` item view and URL-deduplicated sources (no network)."""

from __future__ import annotations

import json
from typing import Any

import pytest
from test_evaluate import gamedata, store
from test_ninja import NinjaApi, api, ctx

from poe_craft_mcp.context import AppContext
from poe_craft_mcp.engine.profit import evaluate
from poe_craft_mcp.engine.types import Craft, Material, Outcome, Step
from poe_craft_mcp.envelope import envelope, source
from poe_craft_mcp.recipes.loader import RecipeStore
from poe_craft_mcp.recipes.models import Recipe
from poe_craft_mcp.services import ranking
from poe_craft_mcp.services.craft_report import (
    collect_sources,
    compact_report,
    full_report,
)
from poe_craft_mcp.services.evaluate import Evaluation
from poe_craft_mcp.services.priced import Priced
from poe_craft_mcp.services.ranking import RankRequest, rank_recipes
from poe_craft_mcp.services.recipe_odds import StepChance

SIZE_LIMIT = 20_000
TRADE_URL = "https://www.pathofexile.com/trade/search/Mirage/" + "AbCdEfGhIj" * 6
SEARCH_URL = "https://www.pathofexile.com/api/trade/fetch/" + ",".join(["f" * 64] * 10)


def trade_source(age: float, url: str = TRADE_URL) -> dict[str, Any]:
    return source("pathofexile.com trade", url=url, age_seconds=age, search_id="x" * 12)


def priced(kind: str, name: str, n: int) -> Priced:
    src = trade_source(30 + n, f"{TRADE_URL}{n}")
    return Priced(kind, name, 10.0 + n, src, age_seconds=30 + n, listing_count=40, sources=[src])


def odds(step: str) -> StepChance:
    table = [{"mod": f"mod {i}", "weight": 1000 + i, "group": "g" * 30} for i in range(40)]
    details = {
        "base": "Imperial Bow",
        "method": "chaos spam",
        "target_mods": ["a", "b"],
        "weight_table": table,
        "assumptions": ["assumption " * 10] * 8,
        "odds_warnings": [],
    }
    return StepChance(step, 0.05, source("mod_odds export", url="https://x/y" * 20), None, details)


def make_recipe(store: RecipeStore, n: int) -> Recipe:
    recipe = store.get("life-plate")
    assert recipe is not None
    return recipe.model_copy(update={"id": f"craft-{n:02d}", "name": f"Craft number {n}"})


def evaluation(
    store: RecipeStore, n: int, recipe: Recipe | None = None, minutes: float = 5
) -> Evaluation:
    recipe = recipe or make_recipe(store, n)
    steps = tuple(Step(f"{i}. step", (Material("Mat", 1, 5.0),), p_success=0.5) for i in range(4))
    craft = Craft(
        recipe.id, recipe.name, minutes, steps, (Outcome("hit", 1.0, p25=900, listing_count=30),)
    )
    inputs = [priced("base", "Imperial Bow", n)] + [
        priced("material", f"Mat {i}", i) for i in range(8)
    ]
    chances = [odds(f"{i}. step") for i in range(3)]
    return Evaluation(recipe, inputs, chances, [], [], ["warning"], evaluate(craft))


def request(**over: Any) -> RankRequest:
    args = {
        "budget_div": 10.0, "min_listings": 0, "max_minutes": None, "risk": "high",
        "limit": 5, "include_unverified": True, "tags": None,
    }  # fmt: skip
    return RankRequest(**{**args, **over})


def fake_store(store: RecipeStore, count: int) -> RecipeStore:
    recipes = {r.id: r for r in (make_recipe(store, n) for n in range(count))}
    return RecipeStore(store.directory, recipes)


def patch_evaluate(
    monkeypatch: pytest.MonkeyPatch,
    store: RecipeStore,
    broken: set[str] = frozenset(),
    extra_input: Priced | None = None,
    old_for: dict[str, Priced] | None = None,
    slow: set[str] = frozenset(),
) -> None:
    async def fake(ctx: AppContext, recipe: Recipe, pricer: Any, undercut: float) -> Evaluation:
        n = int(recipe.id.rsplit("-", 1)[1])
        ev = evaluation(store, n, recipe, 60 if recipe.id in slow else 5)
        if old_for and recipe.id in old_for:
            ev.inputs.append(old_for[recipe.id])
        if recipe.id in broken:
            ev.problems.append("mod odds unavailable: no export")
        if extra_input:
            ev.inputs.append(extra_input)
        return ev

    monkeypatch.setattr(ranking, "evaluate_recipe", fake)


async def test_whole_response_stays_well_under_the_client_limit(
    ctx: AppContext, api: NinjaApi, store: RecipeStore, monkeypatch: pytest.MonkeyPatch
) -> None:
    """5 ranked crafts plus 25 excluded ones, each with its own long-URL sources."""
    recipes = fake_store(store, 30)
    broken = {rid for rid in recipes.recipes if int(rid[-2:]) >= 5}
    patch_evaluate(monkeypatch, store, broken)
    payload, sources, age = await rank_recipes(ctx, recipes, request())
    response = envelope(payload, sources, age)
    assert [i["id"] for i in response["items"]] == [f"craft-{n:02d}" for n in range(5)]
    assert len(response["excluded"]) == 25
    assert len(json.dumps(response)) < SIZE_LIMIT
    urls = [s["url"] for s in response["sources"] if s.get("url")]
    assert len(urls) == len(set(urls))
    full = [full_report(evaluation(store, n), 195.0) for n in range(5)]
    assert len(json.dumps(response)) * 3 < len(json.dumps(full))


async def test_data_age_is_the_oldest_source_even_when_a_url_is_refreshed(
    ctx: AppContext, api: NinjaApi, store: RecipeStore, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The divine rate came from a 31 minute old Currency snapshot; a later lookup of the same
    URL is fresh. Sources keep the fresh entry but the data age is the old one."""
    real = await ranking.get_ninja(ctx).dataset("Currency")
    url = "https://poe.ninja/api/data/currencyoverview?league=x&type=Currency"
    old = source("poe.ninja Currency", url=url, age_seconds=1860.0, stale=False)

    class OldCurrency:
        rows = real.rows

        def sources(self) -> list[dict[str, Any]]:
            return [old]

    class Ninja:
        async def dataset(self, name: str) -> OldCurrency:
            return OldCurrency()

    monkeypatch.setattr(ranking, "get_ninja", lambda ctx: Ninja())
    fresh = source("poe.ninja Currency", url=url, age_seconds=5.0)
    fresh_input = Priced("material", "Chaos Orb", 1.0, fresh, age_seconds=5, sources=[fresh])
    patch_evaluate(monkeypatch, store, extra_input=fresh_input)
    payload, sources, age = await rank_recipes(ctx, fake_store(store, 2), request())
    response = envelope(payload, sources, age)
    currency = [s for s in response["sources"] if s["url"] == url]
    assert len(currency) == 1 and currency[0]["age_seconds"] == 5.0
    assert response["data_age_seconds"] == 1860.0


def test_items_have_no_breakdown_urls_or_weight_tables(store: RecipeStore) -> None:
    item = compact_report(evaluation(store, 0), 195.0)
    text = json.dumps(item)
    assert "breakdown" not in item and "weight_table" not in text and "http" not in text
    assert "evaluate_recipe" in item["detail"]
    assert item["inputs"][0] == {
        "name": "Imperial Bow",
        "kind": "base",
        "chaos": 10.0,
        "status": "ok",
        "source": {"name": "pathofexile.com trade", "age_seconds": 30, "stale": False},
    }
    assert item["odds"][0] == {
        "step": "0. step",
        "p_success": 0.05,
        "p_source": "mod_odds export",
        "method": "chaos spam",
        "expected_attempts": pytest.approx(20),
    }
    for key in ("c", "c90", "v", "profit", "profit_per_hour", "roi", "p_fail", "divine", "minutes"):
        assert key in item


def test_sources_are_deduplicated_by_url_keeping_the_freshest(store: RecipeStore) -> None:
    ev = evaluation(store, 0)
    old, fresh = trade_source(500), trade_source(20)
    other = source("poe.ninja Currency", url=TRADE_URL, age_seconds=900)  # same URL, other name
    ev.inputs += [
        Priced("material", "A", 1.0, old, age_seconds=500, sources=[old]),
        Priced("material", "B", 1.0, fresh, age_seconds=20, sources=[fresh, other]),
    ]
    urls = [s["url"] for s in collect_sources([ev], by_url=True) if s.get("url")]
    assert len(urls) == len(set(urls))
    kept = next(s for s in collect_sources([ev], by_url=True) if s["url"] == TRADE_URL)
    assert kept["age_seconds"] == 20
    # evaluate_recipe's default dedupe (name, url) is unchanged
    assert len([s for s in collect_sources([ev]) if s.get("url") == TRADE_URL]) == 2


@pytest.mark.parametrize("how", ["rank-excluded", "blocker-excluded"])
async def test_data_age_counts_excluded_recipes_prices(
    ctx: AppContext,
    api: NinjaApi,
    store: RecipeStore,
    monkeypatch: pytest.MonkeyPatch,
    how: str,
) -> None:
    """A recipe dropped on a 31 minute old price from its own URL still ages the response."""
    old = source("pathofexile.com trade", url=f"{TRADE_URL}old", age_seconds=1860.0)
    old_input = Priced("outcome", "old sale", 9.0, old, age_seconds=1860.0, sources=[old])
    recipes = fake_store(store, 3)
    victim = "craft-02"
    patch_evaluate(
        monkeypatch,
        store,
        broken={victim} if how == "blocker-excluded" else set(),
        old_for={victim: old_input},
        slow={victim} if how == "rank-excluded" else set(),
    )
    payload, sources, age = await rank_recipes(ctx, recipes, request(max_minutes=10, limit=2))
    response = envelope(payload, sources, age)
    assert [i["id"] for i in response["items"]] == ["craft-00", "craft-01"]
    assert [e["id"] for e in response["excluded"]] == [victim]
    assert all(s["url"] != old["url"] for s in response["sources"] if s.get("url"))
    assert response["data_age_seconds"] == 1860.0
