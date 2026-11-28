# Crafting economics: profit at market prices

How to tell whether a craft really makes money. The server's engine uses the same formulas
(see [docs/design.md](../docs/design.md), "Profit engine"); this page explains them and adds
the risks the numbers don't show by themselves.

## The core formulas

For one repeated step with chance **p** per attempt and cost **c** per attempt:

| Quantity | Formula | Meaning |
| --- | --- | --- |
| Expected attempts | 1 / p | Average number of tries |
| Attempts for 50% | ln(0.5) / ln(1 − p) ≈ 0.69 / p | Half of runs finish by here |
| Attempts for 90% (n90) | ln(0.1) / ln(1 − p) ≈ 2.3 / p | The bad-luck run; 1 run in 10 is worse |
| Expected cost C | base + Σ c / p | What the craft costs on average |
| Bad-run cost C90 | base + Σ c · n90 | A planning figure for what you should be able to afford. Each step is taken at its own n90, so for multi-step crafts it is not an exact percentile; for the real chance of running out, see the [playbook](playbook.md) ("C90 against budget") |
| Value V | Σ pᵢ · P25ᵢ · (1 − u) + p_fail · S | P25 = 25th percentile of instant-buyout listings, u = undercut (5%), S = salvage |
| Profit | V − C | Per finished craft |
| Profit per hour | (V − C) / (minutes / 60) | The ranking number |
| ROI | (V − C) / C | How hard your capital works |

**Cost per attempt includes everything used on a try:** the orb, the reset (a Scour, an
imprint), any bench craft you re-add, and the gold fee where one applies. For a step that is
only sometimes needed, add P(needed) × its cost. An Augmentation used only after an Alteration
that gave one wrong mod is the usual case.

**Chains multiply.** For steps that happen in order, add each step's expected cost. If a later
step can **destroy** the progress (an annul that hits a good mod, a Veiled Exalt removing the
wrong mod), the expected cost of reaching the end is the cost of each attempt at the risky step
plus the expected cost of **rebuilding** the item each time it fails:

```text
E[total] = (cost_to_build + cost_risky_attempt) / p_risky
```

That is why a 50% final step doubles the whole craft's cost, not just the last step's.

## Prices to use

- **Materials at market buy price**, from poe.ninja, never at "I found it" value. A Fracturing
  Orb you dropped costs exactly what you could sell it for.
- **Sales at the p25 of instant-buyout listings, less the undercut.** Asking prices are not sale
  prices, and the cheapest few listings are often bait or mistakes. The engine also drops
  listings priced under 50% of the median of the cheapest 10.
- **Whisper listings are never used.** Anyone can list at any price and ignore whispers.
- **One rate snapshot for conversion.** Convert every price at the same chaos per divine rate,
  and round only for display.

## Capital and variance

Big crafts with small margins are where people lose money. The numbers show why:

- **Margin vs. variance.** A craft with C = 300 div and V = 310 div has a 10 div profit (3.3%
  ROI). Its hit step is geometric: with p = 0.1, a run in 10 takes 2.3× the expected tries. If
  the tries are half the cost, a bad run costs about 300 + 150 × 1.3 = 495 div for the same
  310 div sale. You need many crafts for the average to show up, and most people do a few.
- **Price risk while you hold it.** A 5% drop in the sale price (normal mid-league) is 15 div
  on a 300 div item, larger than the whole margin.
- **Thin markets.** At the top end there are few buyers. Ten listings may mean days to sell, and
  you may need to undercut far more than 5%.
- **Rule of thumb:** prefer crafts where profit is at least 20 to 30% of C, C90 fits the budget,
  and the outcome has 10+ instant-buyout listings. Present a low-ROI expensive craft as a
  **small, risky gain**, with the bad-run cost beside it.

**Probability of making money over N crafts** (useful when the user asks "how sure is it?"):
simulate in code (a few lines of Python with `random`), keeping the two random parts separate:

1. **Cost:** for each repeated step, draw its attempt count from a geometric distribution with
   that step's chance p, and multiply by its cost per attempt; add the base and one-off steps.
   A step's p decides how many attempts you pay for, not whether the finished item sells.
2. **Value:** draw the finished item's outcome from the recipe's own `outcomes` probabilities
   (sale prices for sale outcomes, salvage or a fixed value for failures).

Profit per craft = value − cost. Sum N crafts, repeat many times, and report P(total profit < 0)
and the 10th-percentile total, rather than only the mean. Example: the Convoking wand recipe's
fossil step has p ≈ 0.08 per attempt, but its sale outcome has probability 1, so its risk is all
in the attempt count, not in the sale.

## Liquidity: will it sell?

Listing counts measure supply, not sales: unsold items can sit at the same price for days.
Exchange volume (currency, essences, fossils) is a real sales measure; for items, compare the
same search a few hours apart (see the [playbook](playbook.md), step 5).

| Signal | Where | Reading |
| --- | --- | --- |
| Instant-buyout listing count | `price_trade_query` → `total` (every instant-buyout match) and `listing_count` (the priced sample) | Under `min_listings` (10 by default): no reliable price |
| Spread p10 → median | `price_trade_query` | A tight spread means a settled price; a wide spread means a thin or messy market |
| Volume | poe.ninja `volume_or_listings` | Exchange items: traded chaos volume. Stash items: listing count |
| 7-day trend | poe.ninja `sparkline_7d` (last value, %) | Strongly negative means the price at sale time will be lower |
| Listing age | trade site `indexed` filter | Many old listings at a price means it isn't clearing at that price |

**Async trade (since 3.27):** items in Merchant's Tabs can be bought instantly while you're
offline. The **buyer** pays a gold fee; the seller pays nothing. There is a cooldown on
repricing. This is why the tools price only "Instant Buyout" (`securable`) listings: they are
the ones that actually transact.

## Demand: which crafted items people want

- **Build popularity** drives demand for rares. On https://poe.ninja/poe1/builds/ you can see
  class share, main skills, and item usage per slot (e.g. at 3.30 week 2 about 97% of builds
  used a magic flask and 92% a rare jewel; Necromancer was about 11% of builds and Righteous
  Fire about 5% of main skills). Map a craft to the builds that want it, weight by their share,
  and prefer rising skills.
- **poe.ninja's builds API is internal and not for third parties** (its own docs say misbehaving
  clients get blocked), so the tools don't call it. Ask the user to read the page, or use what
  they report.
- **Patch notes move demand.** A buffed skill's gear rises within days; a nerfed one's collapses.
- **League phase:** prices are highest in week 1 and usually fall all league as supply grows.
  Crafts for the current meta pay best early; staple items (life/res gear, flasks, jewels) sell
  all league.

## Rate drift

The divine's value in chaos moves a lot early in a league: on 2026-11-28 it had fallen about 41%
in 7 days. Effects:

- A craft whose materials are priced in chaos and sale in divines (or the reverse) changes profit
  as the rate moves. Compare everything at one snapshot.
- When the divine is falling against chaos, chaos-priced materials get dearer in divine terms.
- Tell the user when the trend is steep, and re-check prices before a long craft.

## Snapshot for orientation (2026-11-28, Covens, 124.3 c/div)

Never quote these as prices; fetch live ones. They show the *scale* of what things cost.

| Item | Divine | Item | Divine |
| --- | --- | --- | --- |
| Mirror of Kalandra | ~949 | Hinekora's Lock | ~152 |
| Fracturing Orb | ~7.7 | Orb of Dominance | ~3.9 |
| Veiled Exalted Orb | ~2.85 | Awakener's Orb | ~1.37 |
| Orb of Conflict | ~0.95 | Exceptional Eldritch Ember / Ichor | ~0.46 / 0.41 |
| Warlord's / Hunter's Exalt | ~0.28 / 0.20 | Foulborn Exalted Orb | ~0.16 |
| Veiled Chaos Orb | ~0.10 | Sacred Orb | ~0.084 |
| Orb of Annulment | ~0.028 | Exalted Orb | ~0.007 (0.86 c) |
| Chaos / Alteration / Regal | 1 c / 0.15 c / 0.22 c | Lifeforce (each) | ~0.02 to 0.03 c |

What the scale tells you in 3.30: Exalted and Regal Orbs are almost free since 3.28, so slams
are cheap. The real costs are lock metacrafts (1 to 4+ div per loop), Fracturing Orbs, Veiled
Exalts and, above all, Hinekora's Locks.
