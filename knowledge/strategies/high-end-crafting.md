# High-end ("mirror-tier") crafting

How the best items are built in 3.30. A mirror-tier item is usually 6 top-tier (often T1) mods
that fit one build, with perfect or near-perfect rolls and a strong implicit. Nobody rolls that
in one go; it's built in steps, each one made cheap by controlling the odds.

## Principles

1. **Split the item into steps.** Getting mod A, protecting it, then rolling for B costs
   1/p_A + 1/p_B attempts. Rolling for both at once costs about 1/(p_A · p_B). That difference is
   the whole game.
2. **Irreversible and metamod-ignoring steps first:** fracture, essences/fossils (they can't be
   used once a metamod is on), Awakener's Orb (rerolls everything else), eldritch implicits
   setup. Then lockable steps. Divines, quality and implicit polishing last.
3. **Protect progress before you gamble.** Lock the good side (full lock 4+ div, partial 1–2 div)
   before any annul, scour, Veiled Exalt or reroll. A 1/3 annul with a good mod exposed is a
   1/3 chance to lose that mod.
4. **Block before you slam.** Fill the side or mod groups you don't want so the slam can only
   land on what you do want (see [bench-and-metacrafting.md](../currency/bench-and-metacrafting.md)).
5. **Price every step before you start.** Expected cost of a step = (cost per try + reset cost)
   / p. If a step can destroy progress, add the rebuild cost too (see
   [economics.md](../economics.md)). Stop at the last step whose expected cost is below the
   price premium it adds.
6. **Ignore sunk cost.** What you already spent doesn't change whether the next step is worth it.

## The patterns

### A. Fractured base + essence/fossil + block + slam
1. Start from a fractured base with one key mod, or a Fracturing Orb on a 4-mod rare (1/4 per orb,
   ~7.7 div on 2026-11-28).
2. Essence or fossil spam (allowed: no metamods yet) until 1–2 more good mods appear next to the
   fractured one. Odds: the weight share of the targets under the essence/fossil.
3. Bench-block the groups you don't want, or annul junk (1/N; locks help).
4. Exalt or Foulborn Exalt the open slot: P = w_target / (W − blocked weight).

### B. Lock one side, reroll the other
1. 2–3 good prefixes, bad suffixes.
2. Lock prefixes (a partial lock only if the prefix side holds just those 1–2 good mods and
   nothing else).
3. Reroll suffixes: Scour then rebuild, Chaos, Harvest tag reforge, or the bench "reroll 3".
4. Repeat. Cost per loop = lock + reroll; P = chance the suffix you need appears.

### C. Lock + Harvest tag reforge (what replaced "reforge keep prefixes")
Lock the good side, then Harvest "Reforge including a [tag] mod" for the other side: guarantees at
least one mod with that tag (e.g. Critical on a caster weapon's suffixes). Cheap per try (lifeforce
plus the lock).

### D. Tag lock + Exalt to force a mod
Craft "Cannot roll Attack Modifiers" (or Caster), then Exalt: those mods leave the pool. Classic:
"+1 to level of socketed gems" on a bow, "+1 Arrow" on a quiver. **The annul half of the old trick
is dead in 3.30**: the tag lock no longer protects from annulment.

### E. Veiled slam
Lock the side you keep, Veiled Exalt (removes a random unlocked mod, adds a veiled mod), unveil
one of three options. P(clean) = 1 / (removable mods on the open side).

### F. Multimod finish
With 3–4 good mods, multimod (2 div) plus two bench crafts finishes the item safely. This makes a
"90% item", not a mirror item.

### G. Divining for perfect rolls
P(all perfect) = Π (1 / roll range per mod). Only worth it on items whose top-roll premium beats
the expected Divines. Fractured mods keep their values; Harvest resistance swaps and Gwennen's
single-mod rerolls are narrower options; Hinekora's Lock can preview a Divine on true mirror items.

### H. Eldritch implicit finish (armour)
Finish explicits, then Exceptional Ember + Ichor, then Orb of Conflict toward T5/T6, Blessed Orbs
for values. See [eldritch.md](../currency/eldritch.md).

### I. Influence: elevate and merge
Elevate one influenced mod per item with the Orb of Dominance (50% per orb with two influenced
mods), then merge two items with an Awakener's Orb so both elevated mods carry over. See
[influence.md](../currency/influence.md).

### J. Recombinator for three top prefixes
Doubled-craft (≈40%) and ladder (≈31%) combines. See [recombinator.md](../currency/recombinator.md).

### K. Annul lottery, made less lottery
Base odds 1/N over removable mods. Improve them by locking the good side (remember the lock is
itself a removable mod on the other side), or by annulling while fewer good mods are exposed.

## Documented crafts (self-reported; costs at the time)

**Righteous Fire sceptre, "310 Locks"** (u/Disfat, July 2026, 3.28–3.29): synthesis implicits →
alt-spam T1 % fire + a weight-12 prefix (~16,000 Alterations) → prefix lock, imprint, regal →
Harvest Reforge Caster for +1 all spell gems (~1/300) → multimod, locks, Harvest add/remove Fire
for +1 fire gems (1/27) → T1 fire DoT multi (1/100) → attack lock + Hinekora's Lock previews of
Exalts (1/267). About 312 Hinekora's Locks. A Standard-league project, not a profit craft.

**+8 Focused Amulet** (Nov 2025, ~3.27): chaos spam ilvl 75+ for +2 all gems, annul the rest →
attack lock + Harvest add/remove Physical (~50%) for +2 physical → prefix lock + Harvest Reforge
Critical for T1 crit multi → Reflecting Mist with a Hinekora's Lock preview each try (40+ locks).
Note the 3.30 change: the attack lock no longer protects from annuls.

**ES Frenzy gloves** (Oct 2026, 3.29): vestigial gloves ("can be modified while corrupted") →
recombine to remove the vestigial influence → Gilded Fossil + Hinekora + Vaal for 5 implicits →
Hunter exalt, alt spam, Dominance, Awakener → locks, scour, exalt/annul → Veiled Exalt, bench.
**In 3.30 such items can't be mirrored any more** (and corrupted items can't be recombined).

## Selling: the mirror service

- A Mirror of Kalandra (~949 div on 2026-11-28) makes a copy that can't be modified. The owner
  keeps the original and sells copies: the buyer supplies a Mirror plus a fee.
- Fees range from 0 (prestige crafters) to several divines or mirror shards. Trades go through
  collateral or a trusted middleman; listings are note-priced on the trade site or in Discord
  hubs.
- Mirrors can't copy uniques, corrupted items, already-mirrored items or (3.30) items with
  "Can be modified while Corrupted".
- **Profit view:** a mirror craft rarely profits on its own sale; it profits from repeated
  service fees, and only if the build it serves stays popular. Treat it as a long-term asset,
  not a craft-and-flip.

## When to stop

Sell the 5-mod item if the expected cost of the 6th mod (including the chance of bricking)
exceeds the price gap between "5/6" and "6/6" items on the trade site. Price both with
`price_trade_query` before deciding.
