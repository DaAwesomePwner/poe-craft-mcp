# How the odds work

The mod system, and how to turn it into a chance per attempt. The `mod_odds` tool does these
calculations from the game data; this page explains what it is doing and how to reason about
crafts it doesn't model.

## The mod system

- **Affix slots.** A rare item has up to 3 prefixes and 3 suffixes. A magic item has 1 and 1.
  Jewels have 2 and 2. Cluster jewels have up to 4 affixes, and their notables are prefixes
  (Large clusters can also roll a notable suffix).
- **Mod groups.** An item can hold only one mod from each group. Different tiers of the same
  stat share a group, and some different stats share one too. This is what "blocking" exploits:
  bench-craft a cheap mod in a group, and random rolls can't land in it.
- **Tiers and item level.** Each tier has a mod level. A tier can roll only when the item level
  is at least that mod level. The item's level requirement becomes 80% of its highest mod level.
- **Spawn weights and tags.** Each mod has a list of (tag, weight) pairs, matched left to right
  against the base's tags. The first match decides; weight 0 means it can't roll on that base.
  Holding Alt in game shows mod tags (Life, Attack, Caster, Fire, Speed, Critical, ...), which
  drive Harvest reforges, fossils and the attack/caster metamods.
- **Crafted mods** are real affixes: they take a slot and block their group. One per item,
  unless the item has the "Can have up to 3 Crafted Modifiers" multimod.

## From weights to a chance

Every random mod is a weighted draw from the eligible pool:

```text
P(mod) = weight(mod) / Σ weight(every eligible mod)
```

A mod is eligible only when: the base can roll it (weight > 0), the item level allows its tier,
no mod from its group is already on the item, its side (prefix or suffix) has room, and no
metamod excludes it.

**Item level cuts both ways.** Higher item level adds top tiers, but it also adds weight to the
denominator. Examples from this repo's 3.30 game data:

- A Granite Flask at ilvl 85 can also roll "of the Cheetah", which lowers the share of the
  Armadillo suffix.
- Large cluster jewels at ilvl 84+ add small-passive filler mods but no new notables (notables
  need ilvl 1, 50, 68 or 75). That is why the Mage Hunter recipe targets ilvl 75 to 83.

## How many mods a rare gets

| Currency | Mod count |
| --- | --- |
| Chaos Orb, Orb of Alchemy, Screaming+ essences, resonators | 4 / 5 / 6 mods at a ratio of 8 : 3 : 1 (66.7% / 25% / 8.3%, average 4.42) |
| Regal Orb | The magic item's mods plus 1 (so 2 or 3) |
| Transmutation, Alteration | 1 or 2 mods on a magic item. `mod_odds` assumes 50/50 *(an assumption, not a published figure)* |
| Jewels (Chaos/Alchemy) | 3 or 4 mods *(split not published)* |

**Chaos odds for one mod are not a single draw.** A chaos reroll draws 4 to 6 mods in sequence,
each one removing its group and filling sides. A rough estimate is
`1 − Π(1 − w / W_remaining)` over about 4.4 draws, but use `mod_odds` (method `chaos`) or
Craft of Exile instead. `mod_odds` computes small pools exactly and large pools with a seeded
Monte Carlo estimate; if its `warnings` say the chance is unresolved (no hit in the samples),
only the stated upper bound is meaningful, so don't build a cost on it. The shortcut
"4.4 × w / W" overstates the chance.

## Attempts and confidence

With chance p per attempt, the number of attempts is geometric:

| Chance per attempt | Average tries (1/p) | 50% of runs by | 90% of runs by (n90) | 99% by |
| --- | --- | --- | --- | --- |
| 50% | 2 | 1 | 4 | 7 |
| 25% | 4 | 3 | 9 | 17 |
| 10% | 10 | 7 | 22 | 44 |
| 5% | 20 | 14 | 45 | 90 |
| 2% | 50 | 35 | 114 | 228 |
| 1% | 100 | 69 | 230 | 459 |
| 0.1% | 1,000 | 693 | 2,302 | 4,603 |

Formula: tries for confidence c = ln(1 − c) / ln(1 − p). **The 90% column is the money you need
on hand**, not the average.

## Combining targets

- **"Any one of" is better than "this one".** If several mods would all be fine, their weights
  add: P = Σ w_targets / W. This is why the cluster tools chase any notable from any sellable
  pair, and why "either partner" Regals are about 3.7× better than chasing one notable.
- **"Both of" is much worse.** Two mods on the same item share the denominator, the group
  exclusions and the side limits, so multiplying their single chances usually *overstates* the
  odds. Requiring Flagellant's **and** Armadillo on a Granite Flask (alt + aug spam) cuts the
  chance per Alteration about 33-fold (0.0106 to 0.00032). Simulate or chain the conditional
  draws.
- **Split the craft into steps.** Getting mod A, then locking or blocking, then rolling for B is
  usually far cheaper than rolling for A and B together. Most of advanced crafting is this.

## Worked examples (3.30 game data, from this repo's recipes)

| Craft step | p | Average | 90% |
| --- | --- | --- | --- |
| Armadillo on an ilvl 84 Granite Flask, per Alteration | 0.0106 | 95 | 217 |
| Flagellant's and Armadillo together, per Alteration in an alt + aug loop (Augmentation only when the Alteration gave a single affix that is one of the two targets; about 0.008 Augmentations per Alteration). Alteration alone, no Augmentation: ≈ 0.00016 | 0.00032 | 3,106 | 7,150 |
| Mage Hunter on a Large spell cluster (ilvl 75), per Alteration/Augmentation cycle | 0.0278 | 36 (+9.9 Augmentations) | 82 |
| Regal hitting either partner of Mage Hunter | 0.048 | 21 | 47 |

How the flask number is built (from the recipe notes): 0.5 × 750/84050 for a 1-mod Alteration
that hits Armadillo, plus 0.5 × (750/84050 + 22800/84050 × 750/61250) for a 2-mod Alteration.
Expected cost per hit is then 95 × (price of an Alteration).

## Odds for each tool

| Tool | Chance logic | Page |
| --- | --- | --- |
| Exalted Orb | One draw from the open sides' eligible pool, after blocks and metamods | [basic-orbs](currency/basic-orbs.md) |
| Orb of Annulment | 1 / (number of removable mods) for each mod | [basic-orbs](currency/basic-orbs.md) |
| Fracturing Orb | 1 / (number of explicit mods) | [advanced-tools](currency/advanced-tools.md) |
| Orb of Dominance | 1 / (unlocked influenced mods) for the one you want upgraded | [influence](currency/influence.md) |
| Essence | The essence mod is certain; the rest is a chaos reroll | [essences-fossils](currency/essences-fossils.md) |
| Fossil | Weights multiplied by the fossil's tag multipliers, blocked tags set to 0 | [essences-fossils](currency/essences-fossils.md) |
| Harvest tag reforge | At least one mod with the tag; the rest is a chaos-style reroll | [harvest-beasts](currency/harvest-beasts.md) |
| Recombinator | Pool-size table, then picks weighted by about √weight | [recombinator](currency/recombinator.md) |
| Divine Orb | Π (1 / roll range) for perfect rolls on every mod | [basic-orbs](currency/basic-orbs.md) |

**Tools for odds:** `mod_odds` here; [Craft of Exile](https://www.craftofexile.com) for
simulations. Craft of Exile's PoE1 data was at 3.29.0.3 when this was written, so it may lag
3.30 changes.
