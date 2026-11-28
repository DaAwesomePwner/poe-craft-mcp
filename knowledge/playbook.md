# Profit playbook: how Claude answers "what should I craft?"

This is the procedure for questions like "best crafts for 20 div", "which materials are cheap",
"is this slam worth it". The goal is an answer **cemented in live prices**. A big craft with
expensive materials must show up as the small gain it really is, not as a big sale price.

## Ground rules

1. **No remembered prices.** Every chaos or divine figure comes from a tool call in this
   conversation: `get_prices`, `get_base_price`, `price_trade_query`, `evaluate_recipe`,
   `rank_crafts`, `cluster_combos`, `cluster_combo_survey`. Quote the source and the
   `data_age_seconds` when it is over 30 minutes. The snapshot in
   [economics.md](economics.md) is for orientation only and is never quoted as a price.
2. **Odds come from code or a cited source.** Use `mod_odds` (game data weights) or a number
   from a recipe or a cited guide. Never estimate a weight from memory.
3. **Do arithmetic in code.** Any sum beyond what a tool returns (a candidate craft's expected
   cost, a multi-step chain) is computed with a short `uv run python -c "..."`, and the formula
   is shown. See [economics.md](economics.md) for the formulas.
4. **Two kinds of crafts, always labelled:**
   - **Ranked**: a recipe in `recipes/`, priced end to end by `rank_crafts` or
     `evaluate_recipe`. This is the strongest answer.
   - **Candidate**: a craft described in [strategies/profit-crafts.md](strategies/profit-crafts.md)
     or another page here, priced live with the tools but not yet a recipe. Say so, say what
     was not priced, and offer to draft a recipe with
     [scripts/import_recipe.md](../scripts/import_recipe.md) so it can be ranked.
   - Never present a craft that is in neither place. If the knowledge base has nothing that fits,
     say that.
5. **Unverified means unverified.** Relay every warning the tools return. All shipped recipes
   are unverified until the user checks them in game.
6. **Patch check.** Before recommending a method, check [patch-3.30.md](patch-3.30.md)
   for whether 3.30 changed or removed it.

## Procedure

### 1. Set the scene (1 call)

`get_league_status`: league id, chaos per divine, dataset ages, whether trade is rate
limited. Note the divine's 7-day trend from `get_prices("Currency", ["Divine Orb"])` if prices
are moving fast; see "Rate drift" in [economics.md](economics.md).

### 2. Ranked crafts first

- `rank_crafts(budget_div=<budget>, include_unverified=true, limit=10)`. Use `risk="low"` when
  the user can't absorb a bad run, `risk="high"` only when asked.
- For each result, quote: profit per craft, **profit per hour**, ROI, C (expected cost),
  C90 (bad-run cost), V (value), the outcome listing counts and every warning.
- Read the `excluded` list. "Illiquid" or "no trade price" exclusions are information:
  report them briefly.

### 3. Candidate crafts from the knowledge base

Pick 2 to 5 candidates from [strategies/profit-crafts.md](strategies/profit-crafts.md) that fit
the budget, then price each one:

| What | Tool |
| --- | --- |
| Currency, essences, fossils, resonators, lifeforce | `get_prices(category, names=[...])`. **Always pass `names`**: unfiltered categories such as ClusterJewel or BaseType return hundreds of rows |
| White or influenced base | `get_base_price(base, ilvl_min, influence)`. If it returns null, build a trade search for the base |
| Finished item (the sale) | `price_trade_query(query_json=...)` or a saved `trade_url`. The p25 less the 5% undercut is the value. The listing count is the liquidity |
| Chance per attempt | `mod_odds(base, ilvl, target_mods, method)`. It covers chaos, alt, alt_aug, regal, essence and fossil |
| Cluster jewels | `cluster_combo_survey` to rank enchants, then `cluster_combos` to confirm pairs and get profit per hour |

Then compute in code: expected cost C, the bad-run cost C90, value V and profit V − C, plus
profit per hour from an honest minutes estimate (include listing and selling time).

### 4. Cheap-materials questions

"What's cheap right now?" means: find materials whose price fell while the crafts that use
them did not.

1. `get_prices` for the material category with the names that matter (essences for essence
   crafts, Currency for orbs, Fossil, Resonator).
2. Read `sparkline_7d`: the last value is the % change over 7 days. A big drop with high
   `volume_or_listings` is a real cheap window; a big drop on thin volume is noise.
3. Tie it to a craft: "Deafening Essence of X fell 40% this week, so craft Y's cost fell by Z".
   Price craft Y as in step 3. A cheap material with no craft that uses it is not a tip.

### 5. "Top selling" and demand questions

- **Liquidity is the selling signal we can measure:** the instant-buyout listing count from
  `price_trade_query`, and `volume_or_listings` on poe.ninja rows. Many listings at a stable
  p25 means it sells. Few listings, or a p25 far below the median, means a thin market.
- **Build popularity** (poe.ninja builds page) is a strong hint for demand, but poe.ninja says
  its builds API is internal and not for third-party use, so the tools don't fetch it. Ask the
  user to look at https://poe.ninja/poe1/builds/ (skills, items per slot), or reason from what
  they tell you. Never scrape it. See "Demand" in [economics.md](economics.md).

### 6. Rank and present

Sort by **risk-adjusted profit per hour**, not by sale price. Use this table:

| Craft | Kind | Budget (C / C90) | Value V | Profit / craft | Profit / hr | ROI | Hit chance | Listings | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

Then, for the top 1 to 3, give the how-to: steps, the materials list with quantities, the
odds per step and where they come from, the stop rule, and the tips from the method's page.
End with the warnings: unverified, thin market, falling prices, and what was not priced.

## Judgement rules

- **Profit per hour beats profit per craft.** A 2-div profit in 5 minutes beats a 20-div
  profit that takes 3 hours to craft and 2 days to sell.
- **ROI shows the capital risk.** A 300-div craft that nets 10 div is a 3% ROI. One bad run, a
  5% price drop or a slow sale wipes it out. Say so plainly, and prefer it only when C90 fits
  the budget and the market is deep. See "Capital and variance" in [economics.md](economics.md).
- **C90 against budget.** If C90 is over the user's budget, there is at least a 10% chance they
  run out of money before the craft finishes. Say that in those words.
- **Value only what sells.** An outcome with fewer than `min_listings` instant-buyout listings
  has no reliable price. Treat it as zero (or salvage), not as its asking price.
- **Falling markets.** If the sale item's 7-day trend is strongly negative, the price at sale
  time is lower than now. Mention it, and prefer crafts that finish and sell fast.
- **Miss value is real money.** A failed attempt's item usually sells for something (the base,
  a one-notable jewel, the vendor recipe). Price it; don't assume zero unless it really is.
