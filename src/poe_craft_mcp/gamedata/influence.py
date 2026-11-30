"""Influences (Shaper, Elder and the conquerors): the item-class tags that let their mods roll.

item_classes.json lists each class's influence tags, e.g. Staff: staff_crusader, staff_elder,
staff_basilisk, staff_eyrie, staff_shaper, staff_adjudicator. Influenced mods carry those tags
in their spawn_weights, so an influenced item is the base plus one such tag per influence.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from typing import Any

from poe_craft_mcp.gamedata.models import FETCH_HINT, BaseItem, GameData, GameDataError, ModDef
from poe_craft_mcp.gamedata.pool import first_match

TAG_SUFFIXES = {
    "crusader": "Crusader",
    "elder": "Elder",
    "basilisk": "Hunter",
    "eyrie": "Redeemer",
    "shaper": "Shaper",
    "adjudicator": "Warlord",
}
"""Influence tag suffix in item_classes.json -> in-game influence name."""
NAMES = ("Shaper", "Elder", "Crusader", "Hunter", "Redeemer", "Warlord")
MAX_INFLUENCES = 2

Influence = tuple[str, str]
"""(influence name, tag), e.g. ('Shaper', 'staff_shaper')."""


def parse_influence_tags(raw: Mapping[str, Any]) -> dict[str, tuple[str, ...]]:
    """Item class -> influence tags (empty for classes that cannot be influenced)."""
    return {cls: tuple(entry.get("influence_tags") or ()) for cls, entry in raw.items()}


def class_influences(data: GameData, item_class: str) -> dict[str, str]:
    """Influence name -> tag for `item_class`; empty when it cannot be influenced or
    item_classes.json is not in the export."""
    found: dict[str, str] = {}
    for tag in (data.influence_tags or {}).get(item_class, ()):
        name = TAG_SUFFIXES.get(tag.rsplit("_", 1)[-1])
        if name is not None:
            found[name] = tag
    return found


def _canonical(names: Iterable[str]) -> list[str]:
    by_key = {name.lower(): name for name in NAMES}
    chosen: list[str] = []
    for raw in names:
        name = by_key.get(str(raw).strip().lower())
        if name is None:
            raise GameDataError(f"unknown influence {raw!r}; use {', '.join(NAMES)}")
        if name in chosen:
            raise GameDataError(f"influence {name} is listed twice")
        chosen.append(name)
    if len(chosen) > MAX_INFLUENCES:
        raise GameDataError(
            f"an item holds at most {MAX_INFLUENCES} influences (got {len(chosen)}: "
            f"{', '.join(chosen)})"
        )
    return chosen


def resolve_influences(
    data: GameData, base: BaseItem, names: Sequence[str] | None
) -> tuple[Influence, ...]:
    """The (name, tag) pairs `names` give `base`; () for no influences."""
    if not names:
        return ()
    chosen = _canonical(names)
    if data.influence_tags is None:
        raise GameDataError(
            "influences need item_classes.json, which is not in the loaded game data export "
            f"(it was fetched before the file was added); {FETCH_HINT}, then restart the MCP "
            "server (the export is loaded once per server process)"
        )
    available = class_influences(data, base.item_class)
    if not available:
        raise GameDataError(
            f"{base.name} (item class {base.item_class!r}) cannot be influenced: "
            "item_classes.json lists no influence tags for it"
        )
    missing = [n for n in chosen if n not in available]
    if missing:
        raise GameDataError(
            f"item class {base.item_class!r} has no {', '.join(missing)} influence tag "
            f"(has: {', '.join(available)})"
        )
    return tuple((name, available[name]) for name in chosen)


def needed_influences(data: GameData, mod: ModDef, item: BaseItem) -> list[str]:
    """Influences not on `item`, any one of which would give `mod` a positive spawn weight."""
    if (first_match(mod.spawn_weights, item.tags) or 0) > 0:
        return []
    return [
        name
        for name, tag in class_influences(data, item.item_class).items()
        if tag not in item.tags and (first_match(mod.spawn_weights, item.tags | {tag}) or 0) > 0
    ]


def influence_hint(data: GameData, mod: ModDef, item: BaseItem) -> str:
    """'; needs influence Shaper' when only a missing influence keeps `mod` off `item`."""
    needed = needed_influences(data, mod, item)
    return f"; needs influence {' or '.join(needed)}" if needed else ""


def report(influences: Sequence[Influence]) -> dict[str, list[str]]:
    return {"names": [n for n, _ in influences], "tags": [t for _, t in influences]}


def assumptions(influences: Sequence[Influence]) -> list[str]:
    if not influences:
        return []
    pairs = ", ".join(f"{name}: {tag}" for name, tag in influences)
    return [
        f"Influence tags ({pairs}, from item_classes.json) join the base's tags for spawn and "
        "generation weight matching; nothing else about the weights changes"
    ]
