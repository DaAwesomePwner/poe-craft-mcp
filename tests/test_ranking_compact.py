# ruff: noqa: F811, F401  (fixtures are re-used from test_evaluate)
"""The compact `rank_crafts` item view and URL-deduplicated sources (no network)."""

from __future__ import annotations

import json
from typing import Any

import pytest
from test_evaluate import gamedata, store
from test_ninja import NinjaApi, api, ctx

from poe_craft_mcp.engine.profit import evaluate
from poe_craft_mcp.engine.types import Craft, Material, Outcome, Step
from poe_craft_mcp.envelope import envelope, source
from poe_craft_mcp.recipes.loader import RecipeStore
from poe_craft_mcp.services.craft_report import (
    collect_sources,
    compact_report,
    full_report,
)
from poe_craft_mcp.services.evaluate import Evaluation
from poe_craft_mcp.services.priced import Priced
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


def evaluation(store: RecipeStore, n: int) -> Evaluation:
    recipe = store.get("life-plate")
    assert recipe is not None
    recipe = recipe.model_copy(update={"id": f"craft-{n}", "name": f"Craft number {n}"})
    steps = tuple(Step(f"{i}. step", (Material("Mat", 1, 5.0),), p_success=0.5) for i in range(4))
    craft = Craft(
        recipe.id, recipe.name, 5, steps, (Outcome("hit", 1.0, p25=900, listing_count=30),)
    )
    inputs = [priced("base", "Imperial Bow", n)] + [
        priced("material", f"Mat {i}", i) for i in range(8)
    ]
    chances = [odds(f"{i}. step") for i in range(3)]
    return Evaluation(recipe, inputs, chances, [], [], ["warning"], evaluate(craft))


def test_ranked_payload_stays_well_under_the_client_limit(store: RecipeStore) -> None:
    evs = [evaluation(store, n) for n in range(5)]
    items = [{**compact_report(ev, 195.0), "flags": []} for ev in evs]
    payload = envelope({"items": items}, collect_sources(evs, by_url=True))
    full = envelope({"items": [full_report(ev, 195.0) for ev in evs]}, collect_sources(evs))
    assert len(json.dumps(payload)) < SIZE_LIMIT
    assert len(json.dumps(payload)) * 3 < len(json.dumps(full))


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
