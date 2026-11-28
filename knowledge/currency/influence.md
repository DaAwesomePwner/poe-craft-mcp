# Influence crafting: conqueror exalts, Awakener's Orb, Orb of Dominance

Influence adds a second mod pool (Shaper, Elder, Crusader, Redeemer, Hunter, Warlord) to an item.
None of these orbs changed mechanically from 3.27 to 3.30. Source: poewiki item pages as of
3.30.0c, plus Maxroll's influence guides (3.23–3.24 era, for the step-by-step examples).

## Which orb does what

| Orb | In one line |
| --- | --- |
| Warlord's / Hunter's / Crusader's / Redeemer's Exalted Orb | Adds that conqueror's influence **and** one new mod to a non-influenced rare |
| Shaper's / Elder's Exalted Orb | Same, for Shaper or Elder |
| **Awakener's Orb** | **Transfers influence**: destroys one influenced item and gives its influence plus one of its influenced mods to another item of the same class |
| **Orb of Dominance** | **Upgrades** an influenced mod and **deletes** another. A top-tier mod becomes **Elevated**. Helmets, gloves, boots and body armour only |
| Maven's Orb | The old name (3.13–3.16) of the Orb of Dominance; not a separate item |

## Conqueror (and Shaper/Elder) Exalted Orbs

**Use on:** a rare with **no influence**, not synthesised, **not fractured**, no eldritch
implicits, with an open affix slot. Works on armour, weapons, quivers, shields and jewellery; not
flasks or jewels. Influenced mods have their own item level requirements (lowest 68, top tiers
80–85+), so use ilvl 84–86 bases.

**What happens:** the item gains the influence and one new mod in an open slot, like an Exalted
Orb. The new mod can be an influenced mod **or a normal one** *(the split depends on weights; not
verified)*. Fill one side with bench crafts to force the slot. The orb respects "Cannot roll
Attack/Caster Modifiers". Whether "Prefixes/Suffixes cannot be changed" stops it is not stated;
those locks stop removal, not additions, so it should still work *(unverified)*.

**Where they drop:** each conqueror drops their own orb (Drox: Warlord's, Al-Hezmin: Hunter's,
Baran: Crusader's, Veritania: Redeemer's). Also "The Long Con" and "The Void" divination cards.
3.30 "Atlas Drops" map mods raise the chance. Shaper's and Elder's come from the Shaper and
Elder/Uber Elder.

**Typical uses:**
- Put a high-value influenced mod onto a rare with one open slot (e.g. Hunter's on a Stygian
  Vise, Redeemer's on enchanted ilvl 86 boots for Onslaught/Tailwind, helmet "nearby enemies −X%
  resistance" mods).
- Make a single-influence donor or receiver for an Awakener's Orb.

**Not possible:** a conqueror exalt on a fractured base; Hunter's exalt for +1 gems on amulets
(moved to the normal amulet pool in 3.17).

## Awakener's Orb (drops from Sirus)

> Destroys an item, applying its influence to another of the same item class. The second item
> is reforged as a rare item with both influence types and new modifiers.

**Requirements:** same item class; each item has exactly one influence, and they differ;
neither is corrupted. 15 possible pairs.

**What survives:**
- The receiver keeps base type, item level, sockets, links, quality and enchantments.
- **One influenced mod from each item** carries over (keeps its tier; the value may reroll).
  With n influenced mods on an item, the one kept is random: about 1/n each. The receiver's pick
  is deterministic (Hinekora's Lock can preview it).
- Everything else is rerolled at random. Metamods are ignored.
- **Clash rule:** if the two kept mods share a mod group, one is thrown away at random.
- Elevated mods carry over like any other influenced mod.

**Best practice:** give both items **exactly one** influenced mod each, from different mod
groups. Then both target mods are certain to merge. Imprint the receiver first if you want to
retry the random part.

**Odds:**
- Both items with 1 influenced mod each, different groups: 100% to keep both targets.
- Donor with 2 influenced mods (one wanted): 50%. Two such items: 25%.

## Orb of Dominance (drops from Sirus; Shaper/Elder unconfirmed)

> Removes one Influenced Modifier from an item with at least two Influenced Modifiers and
> upgrades another Influenced Modifier. Upgrading a modifier of the highest tier transforms the
> modifier into an Elevated Modifier.

**Use on:** magic or rare **helmets, gloves, boots, body armour** with two or more influenced
mods (any influence types). Rings, amulets and weapons can't be elevated.

**Mechanics:**
- One unlocked influenced mod is upgraded by one tier, and a **different** one is deleted (always,
  not by chance).
- A T1 mod becomes **Elevated**. Using it on an Elevated mod rerolls its values.
- Mods protected by a lock metacraft are neither upgraded nor deleted. Legacy mods can't be picked.
- After a success the item usually has one influenced mod left, so you can't use it again.

**Elevated mods** are the strongest influenced tier, often with a second line (e.g. a level 25
socketed support, or 16–20% cooldown recovery on boots). There are 245, all for those four slots.

**Step by step (the standard elevate):**
1. Get a single-influence armour piece with your **T1 target influenced mod plus exactly one other
   influenced mod** (a cheap filler). The cheapest way is a **magic** item whose prefix and
   suffix are both influenced, because magic items can be imprinted.
2. Imprint it (Craicic Croaker beast; see [harvest-beasts.md](harvest-beasts.md)). On a rare,
   lock any side whose other mods you want to keep instead.
3. Use the Orb of Dominance: **50%** the target elevates and the filler is deleted; **50%** the
   filler is upgraded and your target is deleted.
4. On a fail, restore the imprint (or start over with a new base). Expected orbs per elevated
   mod: 2. Expected cost ≈ 2 × (Dominance + imprint), or 2 × (Dominance + base) without one.

**Odds:** with n unlocked influenced mods, P(target upgraded) = 1/n. Keep n = 2.

## Double-influence crafts (Awakener + Dominance)

The classic pattern for top-end armour:

1. Elevate the target mod on item A (Shaper boots, e.g. cooldown recovery), with the filler
   deleted, so A has **one** influenced mod (elevated).
2. Make item B of a different influence (Redeemer boots via Redeemer's exalt + chaos until
   Onslaught and one other Redeemer mod), then Dominance to elevate Onslaught. B now has one
   influenced mod.
3. Awakener's Orb A (donor) onto B (receiver): both elevated mods are guaranteed.
4. Finish the random mods with lock metacrafts, Harvest tag reforges, a Veiled Exalt and the bench.

Other documented double-influence targets: Hunter/Redeemer Vaal Regalia (spell crit + non-curse
aura effect), Hunter/Redeemer Tailwind/Elusive boots, Warlord Astral Plate with elevated
resistances and max resistance.

## Influenced bases

- Shaper/Elder bases drop in Shaper/Elder-influenced maps and from those bosses; Kirac sells
  influenced maps; a Decayed Voidstone gives maps 25% to be Shaper/Elder-influenced. **The
  influencing scarabs are gone (3.30).**
- Conqueror-influenced bases come from conqueror-influenced maps and the conquerors themselves.
- Divination cards (The Aspirant: elevated item; Duality, Costly Curio: double-influenced; The
  Awakened: ilvl 86 double-influenced jewellery).
- Sirus drops ilvl 86 influenced items. Harvest can randomise influence types (1,000 Primal).
- Price bases with `get_base_price(base, ilvl_min=84, influence="Hunter")` (or "Shaper/Hunter").

**Rules:** influence survives scouring. Influenced items **can't be fractured, split or
synthesised**, and **eldritch currency doesn't work on them** (see [eldritch.md](eldritch.md)).
An item is either influenced or eldritch, never both.
