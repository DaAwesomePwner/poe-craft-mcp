"""The Twilight Regalia build-demand recipes load offline, ship unverified, use instant-buyout
trade searches for the right items and price each alt/aug step on a usable roll."""

from __future__ import annotations

from pathlib import Path

import pytest
from test_starter_recipes import usable_cycle

from poe_craft_mcp.clients.trade import PRICE_SORT
from poe_craft_mcp.clients.trade_models import decode_search_id, parse_saved_url
from poe_craft_mcp.gamedata.draws import MAGIC, Candidate, Start, hit_probability
from poe_craft_mcp.gamedata.magic import alt_aug_model
from poe_craft_mcp.recipes.loader import RecipeStore, parse_recipe_file
from poe_craft_mcp.recipes.models import Recipe, TradeMaterial, UserChance

REPO_RECIPES = Path(__file__).resolve().parents[1] / "recipes"
AURABOT = "twilight-regalia-aurabot-awakened"
TWILIGHT = sorted(p.stem for p in REPO_RECIPES.glob("twilight-regalia-*.yaml"))
INFLUENCE_FLAGS = ("shaper", "elder", "crusader", "redeemer", "hunter", "warlord")
AURA_EFFECT = "explicit.stat_1880071428"  # increased effect of Non-Curse Auras from your Skills
GEM_LEVEL = "explicit.stat_524797741"  # +# to Level of Socketed Skill Gems
# Pinned from the RePoE 3.30.0.4.3 export (the fixtures carry no Twilight Regalia): usable_cycle
# on the Twilight Regalia ilvl 86 pool with the influence's tag added (body_armour_eyrie,
# body_armour_shaper), as in test_starter_recipes.lathi_cycle, and mod_odds' alt_aug "target
# present" chance. Per step: (usable chance per cycle, Augmentations per cycle, target present).
RECORDED = {
    # Targets AuraEffectBodyInfluence1 + AuraEffectBodyInfluence2 (one mod group, suffixes).
    "alt_aug_redeemer": (0.00785495, 0.24361, 0.00807103),
    # Target LocalIncreaseSocketedActiveGemLevelUber1 (prefix).
    "alt_aug_shaper": (0.00573208, 0.224884, 0.00625),
}


def _query(url: str) -> dict:
    saved = parse_saved_url(url)
    assert saved.kind == "search"
    body = decode_search_id(saved.search_id)
    assert body is not None, f"{url} is not a self-contained (H4sI) search id"
    # A bare query (no "query"/"sort" wrapper) is run with the client's price-ascending sort.
    if "query" not in body:
        body = {"query": body, "sort": PRICE_SORT}
    assert body["sort"] == {"price": "asc"}
    return body["query"]


def _recipe(recipe_id: str) -> Recipe:
    return parse_recipe_file(REPO_RECIPES / f"{recipe_id}.yaml")


def test_twilight_recipes_load() -> None:
    store = RecipeStore.load(REPO_RECIPES)
    assert store.errors == []
    assert AURABOT in TWILIGHT
    assert set(TWILIGHT) <= set(store.recipes)


@pytest.mark.parametrize("recipe_id", TWILIGHT)
def test_twilight_recipes_ship_unverified(recipe_id: str) -> None:
    recipe = _recipe(recipe_id)
    assert recipe.status == "unverified" and recipe.verified_patch is None
    assert not recipe.is_verified
    assert {"starter", "build-demand"} <= set(recipe.tags)
    if recipe_id == AURABOT:
        assert {"awakener", "influence"} <= set(recipe.tags)
    text = (REPO_RECIPES / f"{recipe_id}.yaml").read_bytes()
    assert b"\r\n" not in text, "LF line endings"
    assert text.startswith(b"# ") and b"unverified" in text.splitlines()[0].lower()


@pytest.mark.parametrize("recipe_id", TWILIGHT)
def test_twilight_trade_urls_are_instant_buyout_twilight_searches(recipe_id: str) -> None:
    recipe = _recipe(recipe_id)
    urls = recipe.trade_urls()
    assert urls
    for url in urls:
        query = _query(url)
        assert query["status"] == {"option": "securable"}
        assert query["type"] == "Twilight Regalia"
        misc = query["filters"]["misc_filters"]["filters"]
        assert misc["corrupted"] == {"option": "false"}
        assert misc["mirrored"] == {"option": "false"}


def _assert_single_influence_base(url: str, influence: str) -> None:
    query = _query(url)
    assert query["filters"]["type_filters"]["filters"]["rarity"] == {"option": "nonunique"}
    assert "stats" not in query, "any roll: the base is scoured"
    misc = query["filters"]["misc_filters"]["filters"]
    for flag in INFLUENCE_FLAGS:
        want = "true" if flag == influence else "false"
        assert misc[f"{flag}_item"] == {"option": want}, f"{influence} base: {flag}"
    for flag in ("fractured_item", "synthesised_item"):
        assert misc[flag] == {"option": "false"}
    assert misc["ilvl"] == {"min": 86}


def test_aurabot_recipe_steps_and_searches() -> None:
    recipe = _recipe(AURABOT)
    assert [s.action for s in recipe.steps] == [
        "make_redeemer_magic",
        "alt_aug_redeemer",
        "make_shaper_magic",
        "alt_aug_shaper",
        "awaken",
    ], "no bench finish: the sale search does not require one"
    materials = [m for s in recipe.steps for m in s.materials]
    traded = [m for m in materials if isinstance(m, TradeMaterial)]
    assert [(m.label, m.qty) for m in traded] == [("Shaper Twilight Regalia (ilvl 86)", 1)]
    names = {getattr(m, "name", None) for m in materials}
    assert "Awakener's Orb" in names
    assert not {"Divine Orb", "Sacred Orb", "Exalted Orb"} & names, "finishing is not costed"

    assert recipe.base.trade_url is not None
    _assert_single_influence_base(recipe.base.trade_url, "redeemer")
    _assert_single_influence_base(traded[0].trade_url, "shaper")

    assert len(recipe.outcomes) == 1
    sale = recipe.outcomes[0]
    assert sale.probability == 1 and sale.trade_url
    query = _query(sale.trade_url)
    groups = [(g["type"], sorted(f["id"] for f in g["filters"])) for g in query["stats"]]
    assert groups == [("and", sorted([AURA_EFFECT, GEM_LEVEL]))], "both crafted mods, nothing else"
    assert all("value" not in f for g in query["stats"] for f in g["filters"]), "any roll"


def test_aurabot_steps_price_usable_rolls() -> None:
    recipe = _recipe(AURABOT)
    for step in recipe.steps:
        if step.action not in RECORDED:
            assert step.p_success is None, f"{step.action} is paid once"
            continue
        usable, augs, target_present = RECORDED[step.action]
        assert isinstance(step.p_success, UserChance) and step.p_success.value == usable
        assert usable < target_present
        aug = next(m for m in step.materials if getattr(m, "name", "") == "Orb of Augmentation")
        alt = next(m for m in step.materials if getattr(m, "name", "") == "Orb of Alteration")
        assert alt.qty == 1 and aug.qty == augs  # type: ignore[union-attr]
        assert str(usable) in recipe.notes and str(target_present) in recipe.notes


def test_usable_cycle_counts_both_tiers_of_a_suffix_target() -> None:
    """The Redeemer step's shape: two target tiers in one mod group (suffixes), a plain and an
    influenced prefix, a plain suffix. A usable cycle ends with a target tier and no
    influenced prefix."""
    tier1 = Candidate("T1", False, frozenset({"aura"}), 250, True)
    tier2 = Candidate("T2", False, frozenset({"aura"}), 250, True)
    plain_suffix = Candidate("S", False, frozenset({"s"}), 500, False)
    plain_prefix = Candidate("P", True, frozenset({"p"}), 1000, False)
    influenced = Candidate("I", True, frozenset({"i"}), 1000, False)
    cands = [tier1, tier2, plain_suffix, plain_prefix, influenced]
    usable, augs = usable_cycle(cands, {"I"})
    total = 3000
    # One affix: a target tier (500), or the plain prefix then the Augmentation's target
    # (1000 x 500/1000). Two affixes: a target then the plain prefix (500 x 1000/2000), or the
    # plain prefix then a target (1000 x 500/1000).
    one = (500 + 1000 * 500 / 1000) / total
    two = (500 * 1000 / 2000 + 1000 * 500 / 1000) / total
    assert usable == pytest.approx(0.5 * one + 0.5 * two)
    # Augmentations only on a lone plain prefix (a lone suffix fills the target's side).
    assert augs == pytest.approx(0.5 * 1000 / total)
    # "Target present" also counts a target with the influenced prefix.
    any_hit = hit_probability(cands, alt_aug_model(MAGIC), Start()).probability
    assert any_hit == pytest.approx((500 + 2000 * 500 / 1000) / total)
    assert usable < any_hit
