# Basic currency

What each common orb does in 3.30, and the odds that follow. Prices: fetch with
`get_prices("Currency", names=[...])`.

## Rarity and mods

| Orb | Does | Notes |
| --- | --- | --- |
| Transmutation | Normal → magic, 1–2 mods | |
| Alteration | Rerolls a magic item's mods | Hold Alt to swap to an Augmentation (3.27). The main "spam" orb for magic items |
| Augmentation | Adds 1 mod to a magic item with an open slot | Use only when the Alteration gave one mod and the open side can still roll the target |
| Regal | Magic → rare, keeps the mods, adds 1 | Cheap since 3.28. `mod_odds` method `regal` gives the chance for the added mod |
| Alchemy | Normal → rare with 4–6 mods | Hold Alt to swap to Scouring |
| Chaos | Rerolls a rare: 4/5/6 mods at 8:3:1 | Hold Alt to swap to Exalted (3.28). Respects metamods: rerolls only unlocked mods |
| Scouring | Removes every explicit mod not protected by a metamod | Keeps implicits, quality, sockets and influence. With 1 mod left the item turns magic; with 2+ it stays rare |
| Exalted | Adds 1 random mod to a rare with an open slot | Almost free since 3.28. Blocked by "Cannot roll Attack/Caster" and by mod groups already on the item |
| Annulment | Removes 1 random explicit mod (1/N each) | Respects prefix/suffix locks. **3.30: attack/caster locks no longer protect mods.** Never lowers rarity |
| Divine | Rerolls values within each mod's current tier | Never changes tiers. Fractured mods aren't rerolled. Hover shows what will reroll (3.28) |
| Blessed | Rerolls implicit values | Use on eldritch and synthesis implicits. Part of the armour full-lock cost |
| Vaal | Corrupts (table below) | Final step only: corrupted items can't be recombined, and most crafting stops |
| Mirror of Kalandra | Makes a mirrored copy | Not on uniques, corrupted, already-mirrored items, or (3.30) "Can be modified while Corrupted" items |

**Unobtainable now:** Orb of Binding (3.30), Harbinger's Orb, Engineer's Orb, Orb of Horizons
(3.28). Existing stacks still work. Orbs of Chance are rarer and no longer sold (3.30).

## Exalt and annul odds

- **Exalt:** one draw from the open sides. P(target) = w_target / Σ w_eligible, where eligible
  excludes groups already on the item, full sides, and mods removed by "Cannot roll
  Attack/Caster Modifiers". Filling the side you don't want (bench craft) forces the slam onto
  the other side.
- **Annul:** each removable mod has 1/N. Fractured mods and locked sides are not removable; the
  lock mod itself **is** removable. So with suffixes [junk, lock] and prefixes locked, an annul
  removes the junk with 1/2.
- **Exalt then annul** ("slam and clean"): if the slam misses, annul it away. Each loop costs an
  exalt, sometimes an annul, and risks removing a good mod unless the good mods are locked.

## Divine odds

P(every mod at max) = Π (1 / number of possible values for each mod). Three mods with 10 values
each: 1/1000. Divine only when the premium for better rolls beats the expected Divines spent.
Harvest's resistance swap and Gwennen's "reroll a single modifier" offer narrower rerolls.

## Sockets and links

| Orb / craft | Does | Odds and costs |
| --- | --- | --- |
| Jeweller's | Rerolls socket count (always different); new sockets are white (3.29) | +1% per quality point |
| Fusing | Rerolls links | 6-link ≈ 1/1000 at 20% quality *(community test)* |
| Chromatic | Forces one non-white socket (3.29 rework) | Rarer, not sold by vendors |
| Bench "at least 2/3/4 non-white sockets" | | 5 / 20 / 75 Chromatic |
| Bench 6 links / 6 sockets | | 1500 Fusing / 350 Jeweller's |
| Bench "all white sockets" (3.30) | | 1 Scouring |

## Vaal Orb outcomes

| Target | Outcomes (about 25% each) |
| --- | --- |
| Gear | A corruption implicit replaces the implicit / one white socket becomes coloured / "brick": rerolled as a 6-mod rare with new sockets and links (respects metamods) / no change |
| Jewels | Vaal implicit / turns rare / becomes a corruption-only unique (some bases) / no change |
| Gems | ±1 level (so +1 is 1/8) / ±1–10 quality / Vaal version / no change |
| Maps (3.30) | Reroll (chance of a tier up) / +2 explicit mods, max 9 / adds an implicit / no change |

Twice-corrupting (two implicits) now comes from the Altar of Corruption, the Lapidary Lens
(which can destroy the item) and Djinn-Touched Vaal Orbs (3.30). Price the destroy outcome as a
total loss.

## Quality

Quality per orb depends on item level since 3.25: about 1–2% per orb at ilvl 84 (so ~13 orbs for
20%), 20% at ilvl 1–11. Catalysts (Abrasive, Accelerating, Fertile, Imbued, Intrinsic, Noxious,
Prismatic, Tempering, Turbulent, Unstable, Tainted) give jewellery quality that boosts one mod
type's values. They don't change mod weights (since 3.15). Ultimatum is their only source (3.29).

## Vendor recipes worth knowing

- 2 same-name rares → Chaos Orb; 3 same-name rares → Exalted Orb (3.30).
- A full same-influence set → 1 Exalted Orb (2 if unidentified) (3.28).
- These set a floor for failed rares: a bricked rare is worth at least its share of a recipe.
