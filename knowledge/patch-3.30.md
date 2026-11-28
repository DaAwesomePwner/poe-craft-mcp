# Patch state: 3.27 to 3.30, and what old guides get wrong

Crafting changed a lot between 3.27 and 3.30. Check here before trusting any guide written
before November 2026. Sources: the official 3.30.0 notes
(https://www.pathofexile.com/forum/view-thread/4013680), the 3.30.0b–d hotfix threads, and the
poedb/poewiki version pages (see [sources.md](sources.md)).

| Patch | League | Released |
| --- | --- | --- |
| 3.27 | Keepers of the Flame | 2025-10-31 |
| 3.28 | Mirage | 2026-03-06 |
| 3.29 | Curse of the Allflame | 2026-07-24 |
| 3.30 | Covens of Umbra | 2026-11-13 |

## 3.30 Covens of Umbra: what matters for crafting

**How items drop**
- Rarity is rolled first. Magic currency (Transmutation, Alteration, Jeweller's) and rare
  currency (Alchemy, Chaos, Divine, Mirror) come from separate rarity pools.
- From Act 6, magic and rare items can drop with an **Item Tier from 2 to 5**, which raises mod
  tiers, base level, quality, sockets and links. Tier 5 items can drop with +1 item level or as
  **fractured magic items**. Some bases need a minimum tier (Stygian Vise tier 5, Steel Ring
  tier 3).
- Modifier Tier Rating no longer changes which mod types appear, and has no breakpoints.
- Item Quantity became "Atlas Drops" on map mods and altars. Most league sources of fractured
  items (Legion, Ritual and others) were removed.

**Crafting bench**
- New partial locks: "1 Prefix (or Suffix) cannot be changed" for 1 Divine, "2 ... cannot be
  changed" for 2 Divine.
- Full "Prefixes/Suffixes cannot be changed" now costs 4 Divine plus 1 Sacred (weapons),
  4 Blessed (armour, quivers) or 8 Exalted (jewellery).
- **"Cannot roll Attack/Caster Modifiers" no longer stops Orbs of Annulment** (and other removal
  currency) from removing those mods. The old "attack lock + annul" trick is dead.
- The 3.29 "reroll 3 / 1 random mods" bench crafts now respect metamods.
- A craft sets all sockets white for 1 Scouring. Metamod recipes now come from Nightmare Maps.
- Details: [currency/bench-and-metacrafting.md](currency/bench-and-metacrafting.md).

**Currency**
- Orbs of Binding can no longer be obtained. Orbs of Chance are much rarer, better at making
  uniques, and no longer sold.
- Vendor: 2 same-name rares give a Chaos Orb, 3 give an Exalted Orb. Scouring costs 4 Fusing
  from vendors. Sacred Orbs are more common.
- **3.30.0d:** Foulborn Exalted, Regal and Augmentation Orbs joined the core drop pool. New:
  Originator's Exalted Orb (rare maps) and Primordial Exalted Orb (reveals a random "Exotic
  Exalted Orb", which ones is not stated).
- Essence of Trickery was added *(its effect was not verified)*. Weeping essences no longer
  spawn in yellow and red maps.

**Recombinator**: the output takes the chosen base's item level; pools of 1–3 mods keep fewer
mods; mods illegal on the chosen base no longer count toward the pool; corrupted items are
banned. See [currency/recombinator.md](currency/recombinator.md).

**Other**
- **Scarabs were removed**, replaced by Threads.
- **Veiled items now come only from Betrayal.** Veiled Chaos works on an item that already has a
  veiled mod unless that mod is protected (3.30.0b).
- Gwennen no longer gambles. She offers "Take a Chance" coin-flip crafts on rare items
  (3.30.0b: items with empty sockets only). See [currency/advanced-tools.md](currency/advanced-tools.md).
- Tujen no longer sells oils. Rog's reroll deals give 1/3/5 rerolls instead of 3/6/10.
- Mirroring or imprinting no longer counts as modifying an item: it no longer clears Hinekora's
  Lock, and items with "Can be modified while Corrupted" can no longer be mirrored.
- Harvest: the Sacred Grove became Sacred Flora inside maps. Resistance swaps cost 300 each of
  two lifeforce colours. Yellow beasts can't be captured any more.
- Vials no longer drop. The Altar of Corruption and Lapidary Lens twice-corrupt items (the Lens
  can destroy them).
- The league mechanic (Fates, Viscera, the Wickerman) is **not a crafting mechanic**. Viscera are
  tradable loot.

## 3.27 to 3.29 changes still in force

- **3.27:** Remnants of Corruption removed (use a Vaal Orb on an essence monolith instead).
  Harvest reforges respect "Cannot roll" metamods. Hold Alt on an Alteration to use an
  Augmentation. Async trade (Merchant's Tabs) arrived.
- **3.28:** Fracturing and Ancient Orbs joined the core drop pool. **Harbinger's, Engineer's and
  Orbs of Horizons can no longer be obtained.** **Fossils come only from Delve.** Exalted and
  Regal Orbs became much more common; most currency shards were removed; bench crafts that cost
  1–3 Exalted now cost 4. Harvest flask enchants removed. Essences stack to 10.
- **3.29:** Sockets roll white by default; Chromatic Orbs force one non-white socket and
  the bench colour crafts became "at least N non-white" crafts. New bench crafts reroll 3 random
  mods (3 Chaos) or 1 (8 Chaos). **Beastcraft splitting was replaced** by Talisman fracture crafts.
  **Harvest Synthesise was removed.** Abyss is the only source of Abyss jewels and Stygian Vises;
  Ultimatum the only source of Catalysts. Fractured Fossils fracture a random mod and can't be
  used on fractured or influenced items.

## Outdated advice checklist

If a guide tells you to do one of these, it is out of date:

| Old advice | Now |
| --- | --- |
| "Attack lock, then annul" to protect mods | Dead in 3.30: the lock no longer protects from annulment |
| Harvest "reforge keeping prefixes/suffixes" | Gone; use a lock metacraft plus a Harvest tag reforge |
| Prefixes/Suffixes cannot be changed for 2 Divine | 4 Divine plus Sacred/Blessed/Exalted; partial locks 1–2 Divine |
| Recombinator "1 + 1 → 2" at about 33% | About 4% in 3.30; use the doubled-craft method |
| Buying Recombinators as currency | It's a Kingsmarch bench paid with gold and dust (since 3.25/3.26) |
| Beastcraft "split item" | Removed in 3.29 |
| Harvest Synthesise, Harvest flask enchants, Harvest socket colours | Removed (3.29, 3.28, 3.29) |
| Fossils from anywhere but Delve | Delve only since 3.28 |
| Harbinger's / Engineer's / Horizons, currency shards | Unobtainable since 3.28 |
| Remnant of Corruption | Removed in 3.27; Vaal Orb the monolith |
| Orb of Binding, vendor Chance / Chromatic orbs | Unobtainable / no longer sold (3.30, 3.29) |
| Gwennen gambling for bases | Replaced by Take a Chance (3.30) |
| Scarabs, Shaper/Elder influencing scarabs | Removed (3.30) |
| Hunter's Exalt for +1 gem amulets | +1 gem moved to the normal amulet pool in 3.17; not on influenced amulets |
| Conqueror exalt on a fractured base | Never allowed: conqueror exalts reject fractured items |
| Elevated rings or amulets | Not possible: Orb of Dominance works only on helmets, gloves, boots and body armour |
| Bench costs of 1–3 Exalted | 4 Exalted (3.28) |
| Djinn coins, Grafts/Implants, Allflame Ducats and the Sovereign craft | League-only; removed or reworked |

## Not verified for 3.30

- Whether a partial lock protects a mod added to that side after the lock, and how it picks
  which mods it protects when the side holds more mods than the lock covers *(reported random)*.
- The effect of Essence of Trickery, and which orbs the Primordial Exalted Orb can reveal.
- The end of the long 3.30.0 notes was cut off in research; small changes to fossils, Awakener's,
  Dominance or eldritch currency may be missing here.
