"""Awakener's Orb recipes that buy two magic influenced bases (no Alteration spam).

Offline: the recipes load, ship unverified, every trade URL decodes locally and the searches
and steps they rely on are pinned.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from poe_craft_mcp.clients.trade import PRICE_SORT
from poe_craft_mcp.clients.trade_models import decode_search_id, parse_saved_url
from poe_craft_mcp.recipes.loader import parse_recipe_file
from poe_craft_mcp.recipes.models import Recipe, TradeMaterial

RECIPES = Path(__file__).resolve().parents[1] / "recipes"
LATHI = "lathi-awakened-bought-bases"
HELMET = "rf-helmet-awakened-burning-aoe"
IDS = (LATHI, HELMET)
INFLUENCE_FLAGS = ("shaper", "elder", "crusader", "redeemer", "hunter", "warlord")
# Trade stat ids (pathofexile.com/api/trade/data/stats).
SOCKETED_ATTACK_DAMAGE = "explicit.stat_1970781345"
SPELL_DAMAGE_PER_STR = "explicit.stat_1073314277"
ENDURANCE_ON_STUN = "explicit.effect_144941225"
BURNING_SUPPORT = "explicit.effect_1200122555"
AOE_SUPPORT = "explicit.effect_3737592146"


def load(recipe_id: str) -> Recipe:
    return parse_recipe_file(RECIPES / f"{recipe_id}.yaml")


def query(url: str) -> dict:
    """The decoded query of a self-contained (H4sI) saved search."""
    saved = parse_saved_url(url)
    assert saved.kind == "search"
    body = decode_search_id(saved.search_id)
    assert body is not None, f"{url} is not a self-contained (H4sI) search id"
    # A bare query (no "query"/"sort" wrapper) is run with the client's price-ascending sort.
    wrapped = body if "query" in body else {"query": body, "sort": PRICE_SORT}
    assert wrapped["sort"] == {"price": "asc"}
    return wrapped["query"]


def stat_ids(q: dict) -> dict[str, list[str]]:
    return {g["type"]: sorted(f["id"] for f in g["filters"]) for g in q["stats"]}


def check_filters(q: dict, influences: set[str], rarity: str) -> None:
    assert q["status"] == {"option": "securable"}, "instant buyout only"
    filters = q["filters"]
    assert filters["type_filters"]["filters"]["rarity"] == {"option": rarity}
    misc = filters["misc_filters"]["filters"]
    for flag in INFLUENCE_FLAGS:
        assert misc[f"{flag}_item"] == {"option": "true" if flag in influences else "false"}
    for flag in ("fractured_item", "synthesised_item", "corrupted", "mirrored"):
        assert misc[flag] == {"option": "false"}


def bought_materials(recipe: Recipe) -> list[TradeMaterial]:
    return [m for s in recipe.steps for m in s.materials if isinstance(m, TradeMaterial)]


@pytest.mark.parametrize("recipe_id", IDS)
def test_recipe_ships_unverified_and_documented(recipe_id: str) -> None:
    recipe = load(recipe_id)
    assert recipe.id == recipe_id and recipe.status == "unverified"
    assert recipe.verified_patch is None and not recipe.is_verified
    assert {"awakener", "influence", "starter", "build-demand"} <= set(recipe.tags)
    assert recipe.sources and all(s.startswith("https://") for s in recipe.sources)
    assert recipe.notes and recipe.budget_div is not None
    text = (RECIPES / f"{recipe_id}.yaml").read_text(encoding="utf-8")
    assert text.startswith("# Unverified: drafted 2026-11-30 from live Covens data")
    assert "\r" not in text, "LF line endings"


@pytest.mark.parametrize("recipe_id", IDS)
def test_recipe_buys_both_bases_and_awakens_with_no_odds(recipe_id: str) -> None:
    recipe = load(recipe_id)
    # No crafting step has a chance: the merge keeps one influenced mod from each base, so there
    # is no repeated step and no p_success (nothing to pin as a `user` number).
    assert [s.action for s in recipe.steps] == ["awaken"]
    assert recipe.steps[0].p_success is None and recipe.steps[0].repeat_until is None
    names = {getattr(m, "name", None) for m in recipe.steps[0].materials}
    assert "Awakener's Orb" in names
    orb = next(m for m in recipe.steps[0].materials if getattr(m, "name", "") == "Awakener's Orb")
    assert orb.qty == 1  # type: ignore[union-attr]
    assert not names & {"Orb of Alteration", "Orb of Augmentation"}, "no alt spam"
    assert recipe.base.trade_url is not None
    assert len(bought_materials(recipe)) == 1 and bought_materials(recipe)[0].qty == 1
    assert len(recipe.outcomes) == 1 and recipe.outcomes[0].probability == 1
    assert recipe.outcomes[0].trade_url, "a sale must be a trade_url outcome"


@pytest.mark.parametrize("recipe_id", IDS)
def test_every_trade_url_is_a_securable_price_ascending_search(recipe_id: str) -> None:
    recipe = load(recipe_id)
    assert len(recipe.trade_urls()) >= 3
    for url in recipe.trade_urls():
        assert query(url)["status"] == {"option": "securable"}


def test_lathi_bases_are_magic_single_influence_with_the_target_mod() -> None:
    recipe = load(LATHI)
    material = bought_materials(recipe)[0]
    assert recipe.base.trade_url is not None
    for url, influence, stat in (
        (recipe.base.trade_url, "shaper", SOCKETED_ATTACK_DAMAGE),
        (material.trade_url, "elder", SPELL_DAMAGE_PER_STR),
    ):
        q = query(url)
        check_filters(q, {influence}, "magic")
        assert q["type"] == "Lathi"
        assert stat_ids(q) == {"and": [stat]}


def test_lathi_sale_wants_both_prefixes_and_not_the_third() -> None:
    sale = query(load(LATHI).outcomes[0].trade_url)  # type: ignore[arg-type]
    assert sale["type"] == "Lathi"
    assert stat_ids(sale) == {
        "and": [SPELL_DAMAGE_PER_STR, SOCKETED_ATTACK_DAMAGE],
        "not": [ENDURANCE_ON_STUN],
    }


def test_helmet_bases_are_magic_single_influence_with_one_support() -> None:
    recipe = load(HELMET)
    material = bought_materials(recipe)[0]
    assert recipe.base.trade_url is not None
    # The receiver (the base) is the Shaper Area of Effect helmet; the Elder Burning Damage one
    # is the destroyed donor. Both searches take any helmet base.
    for url, influence, stat in (
        (recipe.base.trade_url, "shaper", AOE_SUPPORT),
        (material.trade_url, "elder", BURNING_SUPPORT),
    ):
        q = query(url)
        check_filters(q, {influence}, "magic")
        assert q["filters"]["type_filters"]["filters"]["category"] == {"option": "armour.helmet"}
        assert stat_ids(q) == {"and": [stat]}


def test_helmet_sale_wants_both_supports_on_a_rare_pair_helmet() -> None:
    sale = query(load(HELMET).outcomes[0].trade_url)  # type: ignore[arg-type]
    check_filters(sale, {"shaper", "elder"}, "rare")
    assert stat_ids(sale) == {"and": sorted([AOE_SUPPORT, BURNING_SUPPORT])}


def test_helmet_notes_leave_the_bench_finish_out_of_the_cost() -> None:
    recipe = load(HELMET)
    names = {getattr(m, "name", None) for m in recipe.steps[0].materials}
    assert not names & {"Regal Orb", "Chaos Orb", "Divine Orb"}, "finishing is not costed"
    assert "open prefix" in recipe.notes and "not costed" in recipe.notes
