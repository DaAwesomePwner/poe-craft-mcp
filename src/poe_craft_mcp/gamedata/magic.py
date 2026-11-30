"""Exact maths for one-more-affix steps: Alteration+Augmentation cycles, Regal and Exalted Orbs.

All reuse the sequential-draw model in `draws`: an alt_aug cycle hits exactly when a 2-affix
Alteration would (the Augmentation draws like the Alteration's second affix), and a Regal or
Exalted Orb is one more draw on top of the existing mods.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import replace

from poe_craft_mcp.gamedata.draws import MAGIC, Candidate, CountModel, Start
from poe_craft_mcp.gamedata.influence import needed_influences
from poe_craft_mcp.gamedata.method import ADD_ONE_KINDS, CraftSetup
from poe_craft_mcp.gamedata.models import AFFIX_TYPES, BaseItem, GameData, GameDataError, ModDef

ONE_AFFIX_SHARE = dict(MAGIC.counts)[1]
"""Share of Alterations that give a single affix (assumed 1/2, see MAGIC_COUNT)."""


def alt_aug_model(model: CountModel) -> CountModel:
    """Per cycle the item always ends with two affix draws (alt's second, or the aug)."""
    return replace(model, counts=((2, 1.0),))


def regal_model(model: CountModel, start: Start) -> CountModel:
    return replace(model, counts=((start.occupied + 1, 1.0),))


def augs_per_cycle(candidates: Sequence[Candidate]) -> float:
    """Augmentations used per cycle: the Alteration gave one affix, it is not a target, and a
    target can still roll on the open side (other side, no shared mod group)."""
    live = [c for c in candidates if c.weight > 0]
    total = sum(c.weight for c in live)
    targets = [c for c in live if c.is_target]
    useful = sum(
        c.weight
        for c in live
        if not c.is_target
        and any(t.is_prefix != c.is_prefix and not t.groups & c.groups for t in targets)
    )
    return ONE_AFFIX_SHARE * useful / total if total > 0 else 0.0


def check_existing(
    data: GameData, item: BaseItem, existing: Sequence[ModDef] | None, setup: CraftSetup
) -> list[str]:
    """Validate the mods on the item a Regal or Exalted Orb upgrades; returns warnings.

    `existing` None means existing_mods was not given. An empty list is a rare with no explicit
    affix (valid for 'exalt'); a magic item always has at least one, so 'regal' needs one."""
    regal = setup.kind == "regal"
    if existing is None or (regal and not existing):
        detail = "the mod ids already on the magic item"
        if not regal:
            detail = "the mod ids already on the rare item, or [] for a rare with no explicit affixes"
        raise GameDataError(f"method {setup.label!r} needs existing_mods: {detail}")
    warnings: list[str] = []
    for mod in existing:
        if mod.generation_type not in AFFIX_TYPES:
            raise GameDataError(
                f"existing mod {mod.id} is a {mod.generation_type} mod, not an affix"
            )
        if mod.domain != item.domain:
            warnings.append(
                f"existing mod {mod.id} has domain {mod.domain!r}; {item.name} rolls "
                f"{item.domain!r} mods"
            )
        needed = needed_influences(data, mod, item)
        if needed:
            warnings.append(
                f"existing mod {mod.id} has spawn weight 0 on this {item.name}; it needs "
                f"influence {' or '.join(needed)}, which `influences` does not list"
            )
    groups = [g for m in existing for g in m.groups]
    if len(groups) != len(set(groups)):
        raise GameDataError("existing_mods share a mod group, which one item cannot hold")
    counts = {side: sum(m.generation_type == side for m in existing) for side in AFFIX_TYPES}
    rare = setup.model
    if regal:
        for side, limit in (("prefix", MAGIC.max_prefix), ("suffix", MAGIC.max_suffix)):
            if counts[side] > limit:
                raise GameDataError(
                    f"a magic item holds at most {limit} {side}(es); existing_mods has "
                    f"{counts[side]}"
                )
    for side, limit in (("prefix", rare.max_prefix), ("suffix", rare.max_suffix)):
        if counts[side] > limit:
            raise GameDataError(f"existing_mods exceed {item.name}'s {side} limit of {limit}")
    if counts["prefix"] >= rare.max_prefix and counts["suffix"] >= rare.max_suffix:
        raise GameDataError(
            f"existing_mods fill every affix slot of {item.name} ({rare.max_prefix} prefixes, "
            f"{rare.max_suffix} suffixes); {setup.label!r} cannot add a mod"
        )
    return warnings


def apply_existing(
    data: GameData,
    item: BaseItem,
    targets: Sequence[ModDef],
    existing: Sequence[ModDef] | None,
    setup: CraftSetup,
) -> tuple[BaseItem, list[ModDef], list[ModDef], list[str]]:
    """For 'regal'/'exalt': check existing_mods, add the tags they add to the item and drop
    targets already on it. Returns (item, targets, existing, warnings)."""
    if setup.kind not in ADD_ONE_KINDS:
        ignored = ["existing_mods ignored: only the 'regal' and 'exalt' methods use them"]
        return item, list(targets), [], ignored if existing else []
    warnings = check_existing(data, item, existing, setup)
    existing = existing or []  # check_existing rejects None
    item = replace(item, tags=item.tags | {t for m in existing for t in m.adds_tags})
    present = {m.id for m in existing}
    remaining = [m for m in targets if m.id not in present]
    if not remaining:
        raise GameDataError(
            "every target is already among existing_mods; list the mods the "
            f"{setup.label!r} must add"
        )
    if len(remaining) < len(targets):
        skipped = ", ".join(m.id for m in targets if m.id in present)
        warnings.append(f"target(s) already among existing_mods, not counted: {skipped}")
    return item, remaining, list(existing), warnings
