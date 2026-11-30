"""The "buy the key mods, finish on the bench" recipes load offline and search what they price."""

from __future__ import annotations

from pathlib import Path

import pytest

from poe_craft_mcp.clients.trade import PRICE_SORT
from poe_craft_mcp.clients.trade_models import decode_search_id, parse_saved_url
from poe_craft_mcp.recipes.loader import RecipeStore, parse_recipe_file
from poe_craft_mcp.recipes.models import NinjaMaterial, Recipe

REPO_RECIPES = Path(__file__).resolve().parents[1] / "recipes"
FINISH = ("rf-helmet-buy-pair-bench-life",)
RF_HELMET = FINISH[0]

# Trade stat ids (pathofexile.com/api/trade/data/stats, checked 2026-11-30).
BURNING = "explicit.effect_1200122555"  # Socketed Gems are Supported by Increased Burning Damage
INCREASED_AOE = "explicit.effect_3737592146"  # ... Increased Area of Effect
MAX_LIFE = "explicit.stat_3299347043"  # +# to maximum Life
CRAFTED_LIFE = "crafted.stat_3299347043"  # the same stat as a crafted (bench) mod
EMPTY_PREFIX = "pseudo.pseudo_number_of_empty_prefix_mods"

# Bench data pinned from the RePoE 3.30.0.4.3 crafting_bench_options.json (the test fixtures carry
# no bench file): the Niko life prefix "+(56-70) to maximum Life", bench tier 4, for helmets.
BENCH_LIFE_MOD = "EinharMasterIncreasedLife4"
BENCH_LIFE_RANGE = (56, 70)
# required_level of EinharMasterIncreasedLife4 in mods.json: the buy search needs item level 75+
# (the Burning and AoE support mods roll from item level 68, so ilvl 68-74 helmets cannot take it).
BENCH_LIFE_REQUIRED_LEVEL = 75
BENCH_LIFE_COST = {"Orb of Alchemy": 4}  # Metadata/Items/Currency/CurrencyUpgradeToRare
# "Remove Crafted Mods" bench option, cost 1 Metadata/Items/Currency/CurrencyConvertToNormal
# (Orb of Scouring); costed once per attempt because the buy search cannot exclude other crafted
# mods.
BENCH_REMOVE_CRAFTED_COST = {"Orb of Scouring": 1}


def _recipe(recipe_id: str) -> Recipe:
    return parse_recipe_file(REPO_RECIPES / f"{recipe_id}.yaml")


def _search(url: str) -> dict:
    """A saved search as the client runs it: wrapped query plus the price-ascending sort."""
    saved = parse_saved_url(url)
    assert saved.kind == "search"
    body = decode_search_id(saved.search_id)
    assert body is not None, f"{url} is not a self-contained (H4sI) search id"
    return body if "query" in body else {"query": body, "sort": PRICE_SORT}


def _stat_groups(query: dict) -> dict[str, dict[str, dict]]:
    """Stat filters by group type then stat id."""
    out: dict[str, dict[str, dict]] = {}
    for group in query["stats"]:
        out.setdefault(group["type"], {}).update({f["id"]: f for f in group["filters"]})
    return out


@pytest.mark.parametrize("recipe_id", FINISH)
def test_finish_recipes_load_and_ship_unverified(recipe_id: str) -> None:
    store = RecipeStore.load(REPO_RECIPES)
    assert store.errors == [] and store.problem is None
    recipe = _recipe(recipe_id)
    assert recipe.id == recipe_id
    assert recipe.status == "unverified" and recipe.verified_patch is None
    assert not recipe.is_verified
    assert {"starter", "build-demand", "bench"} <= set(recipe.tags)
    assert recipe.sources and all(s.startswith("https://") for s in recipe.sources)
    assert recipe.notes and recipe.budget_div is not None
    assert not any(o.use_salvage or o.fixed_chaos for o in recipe.outcomes), "a sale is a search"
    assert all(o.trade_url for o in recipe.outcomes)


@pytest.mark.parametrize("recipe_id", FINISH)
def test_finish_recipe_searches_are_self_contained_instant_buyout(recipe_id: str) -> None:
    recipe = _recipe(recipe_id)
    assert recipe.base.trade_url is not None
    urls = recipe.trade_urls()
    assert recipe.base.trade_url in urls and len(urls) >= 2
    for url in urls:
        body = _search(url)
        query = body["query"]
        assert query["status"] == {"option": "securable"}
        assert body["sort"] == {"price": "asc"}
        assert query.get("type") or query["filters"]["type_filters"]["filters"]["category"]
        misc = query["filters"]["misc_filters"]["filters"]
        assert misc["corrupted"] == {"option": "false"}
        assert misc["mirrored"] == {"option": "false"}
    # Raw files use LF line endings.
    assert b"\r" not in (REPO_RECIPES / f"{recipe_id}.yaml").read_bytes()


def test_rf_helmet_buy_search_requires_the_open_prefix_the_bench_needs() -> None:
    recipe = _recipe(RF_HELMET)
    assert recipe.base.trade_url is not None
    query = _search(recipe.base.trade_url)["query"]
    groups = _stat_groups(query)
    # The two key mods, an open prefix for the bench life craft, and no maximum Life (explicit or
    # crafted) already.
    assert set(groups["and"]) == {BURNING, INCREASED_AOE, EMPTY_PREFIX}
    assert groups["and"][EMPTY_PREFIX]["value"] == {"min": 1}
    assert set(groups["not"]) == {MAX_LIFE, CRAFTED_LIFE}
    filters = query["filters"]
    # No single base type: a helmet category search, because the mods sell the item, not the base.
    assert "type" not in query
    assert filters["type_filters"]["filters"]["category"] == {"option": "armour.helmet"}
    assert filters["type_filters"]["filters"]["rarity"] == {"option": "nonunique"}
    misc = filters["misc_filters"]["filters"]
    assert misc["shaper_item"] == {"option": "true"} and misc["elder_item"] == {"option": "true"}
    # The bench life craft needs item level 75; the support mods alone roll from 68.
    assert misc["ilvl"] == {"min": BENCH_LIFE_REQUIRED_LEVEL}
    assert str(BENCH_LIFE_REQUIRED_LEVEL) in recipe.notes and "cross-base" in recipe.notes


def test_rf_helmet_sale_search_requires_the_bench_life_minimum() -> None:
    recipe = _recipe(RF_HELMET)
    (outcome,) = recipe.outcomes
    assert outcome.probability == 1 and outcome.trade_url
    query = _search(outcome.trade_url)["query"]
    groups = _stat_groups(query)
    assert set(groups) == {"and"} and set(groups["and"]) == {BURNING, INCREASED_AOE, MAX_LIFE}
    # The bench rolls 56-70 uniformly, so the sale search starts at the bench minimum.
    assert groups["and"][MAX_LIFE]["value"] == {"min": BENCH_LIFE_RANGE[0]}
    misc = query["filters"]["misc_filters"]["filters"]
    assert misc["shaper_item"] == {"option": "true"} and misc["elder_item"] == {"option": "true"}


def test_rf_helmet_costs_the_bench_life_craft() -> None:
    recipe = _recipe(RF_HELMET)
    assert [s.action for s in recipe.steps] == ["bench_life_prefix"]
    (step,) = recipe.steps
    assert step.repeat_until is None and step.p_success is None, "a bench craft cannot fail"
    wanted = {m.name: m.qty for m in step.materials if isinstance(m, NinjaMaterial)}
    assert wanted == {**BENCH_LIFE_COST, **BENCH_REMOVE_CRAFTED_COST}
    assert len(step.materials) == len(wanted)
    assert BENCH_LIFE_MOD in recipe.notes
    assert f"+({BENCH_LIFE_RANGE[0]}-{BENCH_LIFE_RANGE[1]})" in recipe.notes
