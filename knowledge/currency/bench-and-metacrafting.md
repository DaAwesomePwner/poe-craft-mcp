# Crafting bench and metacrafting

The bench is how you control randomness: block mod groups, fill a side, lock mods. There is a
bench in every town from Act 2 (3.29).

## Rules

- A bench mod is a real affix: it uses a prefix or suffix slot and blocks its mod group.
- One crafted mod per item, unless the item has "Can have up to 3 Crafted Modifiers".
- Removing crafted mods costs 1 Scouring at the bench. Replacing one costs an extra Scouring.
- Bench costs priced in Exalts generally became 4 Exalted in 3.28.
- **Essences and resonators (fossils) can't be used on an item with any metamod.** Do fossil and
  essence steps before locking.

## Metacrafts (3.30 costs)

| Metacraft | Slot | Cost | Effect |
| --- | --- | --- | --- |
| Prefixes cannot be changed | suffix | 4 Div + 1 Sacred (weapons) / 4 Blessed (armour, quivers) / 8 Exalted (jewellery) | Prefixes survive Scour, Chaos, Annul, Harvest reforges, bench rerolls |
| Suffixes cannot be changed | prefix | same | Mirror image |
| **1 Prefix / 1 Suffix cannot be changed** (new 3.30) | | 1 Divine | Protects one mod on that side |
| **2 Prefixes / 2 Suffixes cannot be changed** (new 3.30) | | 2 Divine | Protects two mods |
| Cannot roll Attack Modifiers | suffix | 1 Divine | Removes attack-tagged mods from Exalt, Harvest and beastcraft additions. **No longer protects from Annulment (3.30)** |
| Cannot roll Caster Modifiers | suffix | 1 Divine | Same for caster-tagged mods |
| Can have up to 3 Crafted Modifiers (multimod) | suffix | 2 Divine | Itself uses one crafted slot, so you gain two more crafts |

**Partial locks:** when the side holds more mods than the lock covers, the protected mods are
reportedly chosen at random *(medium: one tested source)*. So a 1-lock is safe only when that
side holds **exactly one mod in total** (the one you want), and a 2-lock only when it holds
exactly two mods, both wanted. With a wanted mod and an unwanted one on the side, a 1-lock may
protect the unwanted one: remove the extra mod first, or use the full lock. Whether a partial lock
also protects a mod added to that side later is **not verified**: test it before relying on it.
The partial locks are also **non-exclusive** for the Recombinator, which matters there (see
[recombinator.md](recombinator.md)).

## How each tool treats the locks

| Tool | Prefix/suffix lock | Attack/caster lock |
| --- | --- | --- |
| Scouring | Locked side survives; the lock itself is removed | n/a |
| Chaos, Harvest reforge, bench rerolls | Reroll only the unlocked side | Respected (Harvest since 3.27, bench since 3.30) |
| Exalted Orb | Doesn't stop adding to an open slot | Blocks those mods from being added |
| Orb of Annulment | Only removes unlocked mods; the lock is removable | **No protection (3.30)** |
| Veiled Exalted Orb, Harvest add/remove | Respect the lock when removing | Ignored when removing |
| Essences, resonators | Can't be used at all | Can't be used at all |
| Awakener's Orb, Fracturing Orb | Ignore metamods | Ignore |
| Orb of Dominance | Skips locked mods (neither upgraded nor removed) | n/a |

## Blocking: the cheapest control you have

1. **Side filling.** If you want the next random mod to be a suffix, fill the prefixes with a
   cheap bench prefix. An Exalt, Harvest add or Veiled Exalt then has only the suffix side.
2. **Group blocking.** Bench-craft a mod from the group you don't want (e.g. a cheap life craft
   to stop life rolling) so the random draw skips that whole group. This raises the target's
   share: P = w_target / (W − w_blocked).
3. **Tag removal.** "Cannot roll Attack Modifiers" removes every attack-tagged mod from the
   draw at once. Classic uses: Exalting "+1 to level of socketed gems" onto a bow or "+1 Arrow"
   onto a quiver when the attack mods would otherwise dominate.

## The 3.29 bench rerolls

"Reroll 3 random modifiers on a rare" (3 Chaos) and "Reroll 1 random modifier" (8 Chaos). Since
3.30 they respect metamods. They are a cheap way to reroll the unlocked side of a partly locked
item. *(Costs from the patch notes; the wiki tables didn't list them yet.)*

## Useful bench crafts to know

- Resistances, attributes, life, "+X to maximum Life" low tier: blockers and fillers.
- Socket, link and colour crafts: see [basic-orbs.md](basic-orbs.md).
- "Remove Enchantments": 3 Scouring.
- Flask: choose an Instilling enchant for 5 Instilling + 5 Glassblower's (unlocked in the
  Epilogue).
- Recipes for many crafts drop in maps; metamod recipes come from Nightmare Maps (3.30).

## Typical metacraft loops

**Lock and reroll a side** (replaces Harvest "keep prefixes"):
1. Item has 2–3 good prefixes and bad suffixes.
2. Craft "Prefixes cannot be changed" (or a 1/2-lock if the prefix side holds only 1/2 mods,
   all of them wanted).
3. Scour (wipes suffixes and the lock), or Chaos / Harvest tag reforge (rerolls suffixes only).
4. Repeat until the suffix you want appears. Cost per loop = the lock + the reroll.

**Force a mod with a tag lock:** craft "Cannot roll Attack Modifiers", then Exalt.
P = w_target / (W − w_attack mods).

**Multimod finish:** with 3–4 good mods and 2–3 open slots, multimod (2 div) plus two bench
crafts gives a safe, complete item. This is how most "90% items" are finished; true mirror items
fill those slots with random top-tier mods instead.
