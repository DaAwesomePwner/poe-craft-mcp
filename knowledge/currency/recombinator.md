# Recombinator (3.30)

The Recombinator merges two items into one, keeping some of each item's mods. In 3.30 it is a
**Kingsmarch crafting bench** you can place in your hideout, paid per use with **gold and
Thaumaturgic Dust** (dust comes from Rog's disenchanting). It is no longer a dropped currency.
Main sources: poewiki (Recombinator page and talk page), u/Butsicles' "3.30 Recombinator updated
odds/strategies" post (Sage72's testing). See [sources.md](../sources.md).

**History:** Sentinel league currency (3.18) → disabled (3.19) → Kingsmarch bench in Settlers
(3.25) → core with Kingsmarch (3.26) → nerfed for small pools (3.30).

## What you can combine

- Two **magic or rare** items of the **same item class**. Not uniques, not normal items.
- **No corrupted items**, even with "Can be modified while Corrupted" (3.30).
- Influenced, fractured and synthesised items are allowed (special rules below).
- Jewels, cluster jewels and mirrored items: **not verified**.

## Two modes

- **Unpredictable** (the classic): always produces an item, with a random number of mods kept.
- **Predictable** (3.26+): you pick at least one mod from each item and see the success chance;
  **on failure both items are destroyed.** Exclusive and NNN mods count as 0 and vanish. The UI
  defaults to Predictable: check the toggle every time.

## Unpredictable rules

1. One input is chosen as the base, 50/50. The output keeps its base type, influence (or
   fractured/synthesised/eldritch status), implicits, enchants, anoint, quality, sockets and
   links. **3.30: item level = the chosen base's item level.**
2. All prefixes from both items form one pool; all suffixes form another. Each side is handled
   on its own: the number kept is rolled from the pool size (tables below), then that many mods
   are picked, weighted by roughly **√(spawn weight)** *(community testing)*. Mod groups are
   respected, and duplicate mods both count toward the pool size.
3. **3.30:** mods that can't legally appear on the chosen base (other influences, base-specific
   mods, fractured mods when the other base is chosen) **don't count toward the pool size**.
4. **Exclusive mods:** at most one survives on the output, and only one per side enters the pool.
   Exclusive: Breach (Grasping Mail), Incursion, untiered essence mods, beast aspects, **elevated**
   mods, Delve, veiled mods, named Betrayal crafts, and **most bench crafts** including the full
   "Prefixes/Suffixes cannot be changed".
5. **Non-exclusive bench crafts (3.30):** armour and jewellery: attribute, resistance, "Warcries
   cannot be exerted", the lowest life tier (+15–25), and the new **1/2-mod lock metacrafts**.
   Weapons: only the 1/2-mod locks.
6. Fractured mods: the output never has more fractured mods than its inputs; they survive only
   when their own item is chosen as the base.
7. Both inputs are always destroyed. Imprints, Hinekora's Lock and Crucible trees are lost.

## Probability tables: mods kept per side

**3.30, pools of 1–3** (Sage72, ~300 combines each):

| Pool size | 0 kept | 1 kept | 2 kept | 3 kept |
| --- | --- | --- | --- | --- |
| 1 | 53% | 47% | — | — |
| 2 | 15% | 81% | 4% | — |
| 3 | 0% | 51% | 43% | 6% |

**Pools of 4–6** (pre-3.30 estimates, assumed unchanged in 3.30):

| Pool size | 1 kept | 2 kept | 3 kept |
| --- | --- | --- | --- |
| 4 | 10% | 60% | 30% |
| 5 | — | 43% | 57% |
| 6 | — | 30% | 70% |

Special case, 1 prefix only + 1 suffix only: 37% blank, 63% one mod (3.30).

## Strategies that still work in 3.30

**1 + 1 → 2 is dead.** Two single-prefix items now keep both prefixes only 4% of the time
(about 25 combines, ~30 bases). Don't do it.

**Doubled non-exclusive craft (armour and jewellery), about 40%.** Give each item its wanted
prefix (d1, d2) plus the **same** non-exclusive bench prefix (c, e.g. lowest-tier life); both
items rare. Prefix pool = d1, d2, c, c (size 4).
- 3 kept (30%): the two c's share a group, so only one can be taken, and both d's are forced in.
- 2 kept (60%): with equal weights, P(both d's) = 2/4 × 1/3 ≈ 1/6, so ≈ 10%.
- Total ≈ **40%** (Sage72 measured ~40% over 73 combines).
- Weapons can only do this with the 1/2-mod lock metacrafts (≈ 1–2 div per item per try).

**Ladder 2 + 2 → 3 with a shared mod:** items (A, B) and (A, C). Pool = A, A, B, C (4). When 3 are
kept (~30%), only one A can be taken, so B and C are forced: about **31%** per combine for A+B+C.

**Weapon alternative (1dp1p + 1dp1cp):** each item has a wanted prefix plus a filler, the second
filler being the crafted version of the first. Pool 4; ~15% baseline for both wanted prefixes,
~18.5% with the right fillers. Expensive in feeders.

**Predictable isolation:** strip a 5–6 mod item down to one target mod by pairing it with a
low-tier mod on the other item (~50% success), then feed the result into an Unpredictable combine.
Don't use Predictable for low-tier or exclusive mods.

## Expected cost of a recombinator step

```text
E[cost per success] = (gold_and_dust + value_of_both_inputs) / p_success
```

The inputs are destroyed every time, so the **feeder items are the main cost**. Making each
feeder is itself a craft (alt/regal or essence until one good mod), so price those first.
Dust can be very high for high-tier mods (players report 100,000+ dust for two T1s); crafting
cheap, low-tier non-exclusive fillers on the side you don't care about can halve it. In 3.30
gold is often the bottleneck.

## What it's used for

- Triple T1 physical prefixes on weapons (the top phys tiers have very low weights, so
  recombining beats rolling).
- Triple-T1 defence chests and other "three top prefixes" items.
- Moving Grasping Mail or other exclusive mods onto other bases (one exclusive survives).
- 3.30 community examples: +2/+4/+6 staves ("new recomb tech", unverified), staff/ES armour crafts.

**Pitfalls:** check the mode toggle; any non-safe-list bench craft is exclusive and lowers your
odds; untiered essence mods can't merge with each other; fractured mods only survive on their own
base; expect the crafted-mod workarounds to be patched (Butsicles).
