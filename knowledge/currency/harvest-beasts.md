# Harvest and beastcrafting

## Harvest (3.30)

Lifeforce comes in Wild (purple), Vivid (yellow), Primal (blue) and Sacred. In 3.30 the Sacred
Grove was replaced by **Sacred Flora inside maps**; each flora gives one lifeforce type.
Lifeforce is cheap per unit (fractions of a chaos); fetch it with
`get_prices("Currency", ["Wild Crystallised Lifeforce", "Vivid Crystallised Lifeforce", "Primal Crystallised Lifeforce"])`.
Crystallised Rancour (3.28) is needed for some crafts.

**Reforges** (reroll the rare, guaranteeing at least one mod with the tag; respect metamods
since 3.27, so the locked side stays):

| Tag | Cost | Tag | Cost |
| --- | --- | --- | --- |
| Fire | 50 Wild | Cold | 50 Vivid |
| Lightning | 50 Primal | Physical | 50 Vivid |
| Life | 75 Wild | Attack | 75 Wild |
| Defence | 75 Primal | Caster | 75 Primal |
| Chaos | 100 Vivid | Speed | 150 Vivid |
| Critical | 150 Primal | Elemental | 200 Wild + 1 Sacred |
| Attribute | 200 Vivid + 2 Rancour | Mana | 200 Primal + 2 Rancour |
| Minion | 200 Primal + 3 Rancour | Drop | 200 Vivid + 1 Rancour |

*(Costs from the wiki's tables, which lagged some 3.30 changes; check in game.)*

| Other craft | Cost | Use |
| --- | --- | --- |
| Reforge, more likely to keep the same mod types | 200 Wild | Rerolling near a good roll. The multiplier isn't published |
| Reforge, less likely to keep the same mod types | 200 Wild | Escaping a bad mod type |
| **Add a [tag] mod and remove a random mod** (non-influenced) | 15,000–20,000 lifeforce + 1 Sacred | The high-end "add/remove". Tags: Fire, Cold, Lightning, Physical, Life, Defence, Chaos, Attack, Caster, Speed, Critical |
| Reforge an influenced rare, including an influence mod | 5,000 Primal + 1 Sacred | Influenced item rerolls |
| Randomise influence types and reforge | 1,000 Primal | |
| Swap a resistance mod to another of the same tier | 300 each of two colours (3.30) | Cheap fix for a near-perfect item |
| Swap a damage-type mod | 300 + 300 + 1 Rancour (3.30) | Not on crit multi (3.28) |
| Body armour / weapon quality enchants | 3,250 / 5,000 | |
| Stack swaps (fossils, oils, catalysts, essences, delirium orbs, fragments...) | varies | Turn cheap stock into dear stock |
| Divination card gamble | 1,000 each of Primal, Wild, Vivid (3.30) | |

**Removed:** "reforge keeping prefixes/suffixes" (3.19 rework), fracture (3.20), flask enchants
(3.28), Synthesise and white sockets (3.29), Sacrifice fragment swap (3.30).

**Harvest odds.** A tag reforge guarantees at least one tagged mod; the rest rolls like a chaos
reroll. So P(specific tagged mod) ≈ its weight among **tagged** mods (the guaranteed one) plus
its chance in the other draws. Harvest shines where the target's tag is rare on that base (e.g.
Speed on boots, Critical on a caster weapon), so the guarantee concentrates the draw.

**Add/remove odds.** Adds one mod with the tag (P = w / Σ w of eligible tagged mods), and removes
one random unlocked mod. Lock the side you want to keep and craft blockers on the other so the
removal can only hit junk.

## Beastcrafting (3.30)

Beasts are captured with Einhar's mechanic; Bestiary Orbs aren't needed (3.27). **Yellow beasts
can no longer be captured** (3.30). Craft at the Menagerie.

| Craft | Beast | Use |
| --- | --- | --- |
| **Imprint a magic item** | Craicic Croaker (was Craicic Chimeral) | Save a magic item, then restore it after a bad Regal or Alteration. Key for alt-regal crafts |
| Imprint a rare Talisman | Fenumal Plagued Arachnid | |
| Add a prefix, remove a random suffix | Farric Wolf Alpha | Rare items. The **beast's** level sets which tiers can roll |
| Add a suffix, remove a random prefix | Farric Lynx Alpha | Mirror image |
| Random metamod | Wild Bristle Matron | Needs an empty slot. Since 3.30 can roll the partial locks too |
| Add an influence mod | with Craicic Maw | One per influence type |
| Hinekora's Lock on a magic item | Craicic Croaker + Black Mórrígan | Not on corrupted items (3.28) |
| Fracture 1 mod on a rare Talisman (4+ mods), or 2 mods (6+ mods, with Black Mórrígan) | | Replaced splitting (3.29) |
| Aspects (Avian, Cat, Crab, Spider) | First-of beasts | |
| Flask suffixes (Warding, Sealing, Earthing...; Lizard, Skunk, Conger, Deer, Urchin) | any Red beast (3.30) | The flask must have no suffix |
| Max links, max sockets, fully-linked 6-socket rare, 4-link rare helmet | Black Mórrígan etc. | |

**Imprints in practice.** An imprint restores the magic item exactly. In an
Alteration → Regal craft, imprint the good magic item, Regal, and if the Regal misses, restore.
Each retry costs a Regal plus an imprint beast instead of rebuilding the magic item. Price the
beast on the trade site (beasts are a poe.ninja stash type) before you count it in.
**Imprints can't restore fractured items.**
