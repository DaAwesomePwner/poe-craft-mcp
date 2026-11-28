# Essences, fossils and resonators

Deterministic-ish crafting: an essence guarantees one mod, a fossil reshapes the weights.
Both only work on items **without metamods**. `mod_odds` supports both
(`method="essence:<name>"`, `method="fossil:<a>,<b>"`).

## Essences

Every essence turns a normal item into a rare with one **guaranteed** mod (which mod depends on
the item class). Screaming and higher also work on rares like a Chaos Orb that keeps the
guaranteed mod.

| Tier | Name | Random mods capped at mod level | Min item level | Works on rares |
| --- | --- | --- | --- | --- |
| 1 | Whispering | 35 | 1 | no |
| 2 | Muttering | 45 | 8 | no |
| 3 | Weeping | 60 | 20 | no |
| 4 | Wailing | 75 | 33 | no |
| 5 | Screaming | — | 46 | yes |
| 6 | Shrieking | — | 59 | yes |
| 7 | Deafening | — | 65 | yes |

- Deafening essences come from the 3-to-1 upgrade or from corrupting Shrieking monoliths.
- The rest of the item rolls like a Chaos Orb (4–6 mods) *(assumed; no source states it)*.
- Essences stack to 10 (3.28). In 3.30 essences can spawn in maps by base chance; Weeping no
  longer spawns in yellow/red maps and Wailing not in red maps. New in 3.30: Essence of Trickery
  *(effect unverified)*.

**Corrupted essences** (Hysteria, Insanity, Horror, Delirium) give mods normal crafting can't.
Get them by using a **Vaal Orb on the monolith before opening it** (Remnant of Corruption was
removed in 3.27). Only monoliths holding a Misery, Envy, Dread or Scorn essence can produce
them. Outcomes: nothing / every essence +1 tier / an extra essence / essences transform.

**Essence odds:** the essence mod is certain, so the chance is the chance the *other* mods you
need appear in the chaos reroll. That depends on the essence's mod taking its slot: an essence
prefix leaves 2 prefix slots for the random draw.

**When essences profit:** the guaranteed mod is a high tier that is rare by weight (e.g. top
life or a strong damage mod), and the base is in demand. Price the failed items: they are rares
with one good mod and usually sell or recycle.

## Fossils and resonators

Fossils go into a resonator; the resonator rerolls a rare like a Chaos Orb with the fossils'
weight changes. Since 3.28 **fossils and resonators come only from Delve** (much more common
there now). Resonators: Primitive, Potent, Powerful, Prime hold 1–4 fossils; no duplicates.

| Fossil | More likely (×) | Blocks |
| --- | --- | --- |
| Pristine | Life ×10 | Defence |
| Dense | Defence ×10 | Life |
| Serrated / Aetheric | Attack ×10 / Caster ×10 | Caster / Attack (×0.15) |
| Scorched / Frigid / Metallic | Fire / Cold / Lightning ×10 | Cold / Fire / Physical |
| Jagged / Aberrant | Physical / Chaos ×10 | Chaos / Lightning |
| Prismatic | Elemental ×6 | Physical/chaos ailment mods |
| Corroded | Physical/chaos ailment ×10 | Elemental |
| Deft / Fundamental | Critical ×10 / Attribute ×10 | Attribute / Critical |
| Lucent / Shuddering | Mana ×10 / Speed ×10 | Speed / Mana |
| Bound | Minion, Aura, Curse ×10 | — |
| Faceted | Gem ×10 (incl. fossil-only gem mods) | — |
| Opulent | Drop ×10 | tagless mods |
| Tangled | One random tag ×30 | another random tag |
| Sanctified | Higher-level mods: × (1 + 0.01 × (level − 40)); values roll lucky | — |
| Fractured | Fractures a random mod; not on fractured/influenced items (3.29) | — |
| Glyphic | Guarantees a corrupted-essence mod | — |
| Hollow | Guarantees an abyssal socket | — |
| Gilded | Adds "overvalued by vendors" implicit | — |
| Bloodstained | Corrupts and adds a corrupted implicit | — |

(Multipliers are the community's reading of the game files.)

**Fossil odds:**

```text
P(target) = (m_target × w_target) / Σ (m_i × w_i)    over unblocked mods
```

then run through the 4–6 mod draw. When two fossils boost the same mod, whether boosts add or
multiply is disputed; Craft of Exile assumes **additive** (Jagged + Serrated on a physical attack
mod = ×20, not ×100). Blocking wins over boosting. Use Craft of Exile's fossil optimiser to pick
combinations by cost per hit, then check its weights with `mod_odds`.

**When fossils profit:**
- Blocking is the real power: Aetheric on a wand boosts caster mods ×10 and cuts attack mods
  to 15% of their weight, so most of the junk leaves the pool at once. (Fossils that block each
  other's boost, like Dense with Pristine, cancel out.)
- Fossil-only mods (Faceted gem mods, Bound minion mods, Sanctified's tier boost) can't be had
  otherwise.
- Bases with few eligible mods (jewels, abyss jewels) give fossils high hit rates.
- The repo's starter wand recipe uses fossil crafting; see
  [docs/starter-recipes.md](../../docs/starter-recipes.md).
