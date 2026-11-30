# Decisions

Current project decisions that later work must respect. One line each; when a decision is
reversed, rewrite its line and note what it replaces.

## Project and workflow

- The repo is public at DaAwesomePwner/poe-craft-mcp under the MIT license. Why: public CI. (2026-11-23, v1 build, PR #1)
- Each milestone lands on main as a PR, merged once CI is green and its code review approves. Why: the owner wants reviewable milestones. (2026-11-23, v1 build, PR #1)
- Agent work routes to Claude by default for every role (implement, explore, review) unless the owner names another provider for a task; Codex runs only as GitHub's automatic review when a PR is opened, and its comments are fixed like any review finding. Why: owner's choice. (2026-11-30, routing update) Replaces: Claude implements and a second vendor's models review every task (2026-11-23).
- Python ≥ 3.12; CI runs ubuntu and windows × Python 3.12 and 3.13. Why: design doc stack, Windows is the main user platform. (2026-11-23, v1 build, PR #1)

## Privacy and secrets

- The User-Agent contact defaults to the repo URL; a personal email goes only in the gitignored config.toml. Why: the repo is public. (2026-11-23, v1 build, PR #1)
- POESESSID is optional, read from the OS keychain then the POESESSID env var, never from config; the tool works without it on IP-based limits. Why: it grants full account access. (2026-11-23, v1 build, PR #2)

## Recipes

- The repo ships 3 unverified structural example recipes plus unverified starter crafts drafted by agents from public guides (real trade searches, odds from the game data, listed in docs/starter-recipes.md); only the user promotes a recipe to verified, after checking it in game. Why: the owner wants real crafts to evaluate out of the box, and 3.30 crafts can't be verified by agents. (2026-11-24, starter recipes, R1) Replaces: the repo ships only 3 unverified structural example recipes; real crafts are added by the user after checking them in game.
- `fixed_chaos` and `use_salvage` outcomes are failure values only; a successful sale must be priced by `trade_url`, and a recipe without one (or with its sale price overridden) is evaluated but never ranked. Why: never rank a craft on an asserted sale price with no live listings behind it. (2026-11-24, v1 build, phase 3)
- A recipe step repeats only when it has `repeat_until`; `p_success` without it is ignored with a warning and the step is paid once. Why: a one-shot step must not be costed as a repeated one. (2026-11-24, v1 build, phase 3)
- Weights-based step odds take `influences` (same validation as mod_odds), and a material may be priced from a saved trade search (`source: trade`, p25 of instant-buyout listings, overridable by label). Why: influenced crafts need influenced odds, and poe.ninja has no usable row for many influenced bases. (2026-11-30, influence-odds, T3 d3b9814)
- An Awakener's Orb recipe prices each alt/aug step on a usable roll (the target with no other influenced mod) and costs no bench finish the sale search doesn't require. Why: the orb keeps one random influenced mod per item, and a full-suffix rare can't take the finishing metacraft. (2026-11-30, influence-odds, T3 d3b9814)
- Bench-craft costs are read from RePoE `crafting_bench_options.json` by metadata id and named through `base_items.json` (e.g. `CurrencyUpgradeToRare` is the Orb of Alchemy, `CurrencyUpgradeMagicToRare` the Regal Orb), never guessed from the id. Why: a guessed id costed the RF helmet bench life as Regal Orbs. (2026-11-30, build-demand-recipes, d1b676f)
- Draft recipes are priced live with `scripts/eval_recipe.py --live <file>` before the server reloads them; it prices exactly like `evaluate_recipe`. Why: the MCP server loads recipes once at start, from its own checkout. (2026-11-30, build-demand-recipes, R0 54b0996)

## Mod odds

- `mod_odds` takes `influences` (Shaper, Elder, Crusader, Hunter, Redeemer, Warlord; case-insensitive, unique, at most 2; `[]` means none), mapped by tag suffix to the item class's influence tags from RePoE item_classes.json; without them influenced mods keep weight 0, and when the class tags are loaded the zero-weight warning names the influence that would enable the mod. Calls without influences (omitted or `[]`) work on an export lacking item_classes.json; using influences with such an export needs a re-fetch and a server restart. Why: influenced mods spawn only on items carrying those tags. (2026-11-30, influence-odds, T1 97df187)
- `mod_odds` method `exalt` uses the regal draw model on a rare; `existing_mods=[]` is a valid empty rare, omitting it is an error. Why: slam odds on finished items, including annulled-to-empty rares. (2026-11-30, influence-odds, T1 97df187)

## Trade pricing

- Trade prices and liquidity use only instant-buyout (asynchronous trade) listings; whisper listings are never used. Why: whisper prices are unreliable (anyone can list and ignore whispers) and whisper trades are never worth the time. (2026-11-24, starter recipes goal, P1)

## Cluster combos

- A cluster enchant's trade option (filter `enchant.stat_3948993189`) is its 1-based position across RePoE cluster_jewels.json passive_skills in file order (Large, Medium, Small); the attribute enchants have none. Why: matched /api/trade/data/stats options 1–55 exactly on 2026-11-24, and RePoE carries no trade option ids. (2026-11-24, cluster-combos, T1 e3d3e54)
- The combo craft is modelled as Alteration (and Augmentation) until the magic jewel shows an anchor (a notable in any sellable pair), then one Regal; the rare is a hit when it holds a sellable pair, otherwise a miss, valued as a rare with one anchor. Why: chasing every sellable pair at once is how the owner wants to land more combos per hour; the odds are exact and match mod_odds for a single pair. (2026-11-24, cluster-combos, T1 e3d3e54)
- A pair is sellable when the p25 of its cheapest instant-buyout listings, less the config undercut, is at least `min_value_div` divines with at least `min_listings` (default 3) listings; sale searches match base, rare, not corrupted, enchant and passive count, with no item-level filter, and exclude every other notable the enchant can roll at any item level. Why: whisper and thin prices are unreliable, and three-notable jewels must not prop up a pair's price. (2026-11-24, cluster-combos, T3 e578a5c)
- Pair prices come from two discovery searches per enchant (at least two of its notables; one band up to the threshold, one at or above it), whose fetched listings are grouped by the notable pair their explicit stat ids show, a listing counting as below only when its converted price is strictly under the threshold and a listing with three or more notables never counting for a pair; then capped exact confirmation searches. The survey ranks enchants from discovery only and counts a pair as provisionally sellable only with at least `min_listings` listings at or above the threshold whose `min_listings`-th cheapest, less the undercut, still meets it. Why: pricing ~2,000 pairs one search each would take hours under the trade rate limit. (2026-11-24, cluster-combos, T3 e578a5c, T4-carry f9c14d7)

## Knowledge base

- Crafting know-how lives in `knowledge/` (patch-dated markdown, no prices except one dated snapshot), and CLAUDE.md routes crafting questions to `knowledge/playbook.md`. Only crafts `rank_crafts` returns are recommended; crafts documented there without a recipe are candidates: recipe drafts that may be priced live as estimates, listed separately, never ranked alongside. Why: the owner wants guide-level answers grounded in live prices without breaking "never invent crafts not in the recipe list". (2026-11-28, crafting-profit-knowledgebase, K1)
- Build demand comes from poe.ninja's public builds page read like a person would (never its internal API), kept as a dated snapshot in `knowledge/strategies/build-demand.md` and re-read before investing in a build-specific craft. Why: the owner wants crafts aimed at what popular builds buy; the API is internal. (2026-11-30, build-demand-recipes, 78575fa)

## Profit engine

- `rank_crafts` returns compact items (no engine breakdown, weight tables or per-input URLs; `evaluate_recipe` keeps the full report); its sources cover only the recipe knowledge base, the divine rate and returned items, deduped by URL, while `data_age_seconds` is the oldest age among the divine rate and every recipe evaluated during ranking (the divine rate alone when none is evaluated). Why: the full payload overflowed MCP clients, and a stale price must still surface. (2026-11-30, influence-odds, T2 e61d0ac)

- Success probabilities below 1e-12 are outside the supported range and raise a clear error. Why: the n90 calculation stays exact with a wide float margin down to 1e-12, while far smaller values eventually make adjacent attempt counts indistinguishable; no real craft is that rare. (2026-11-24, v1 build, phase 3)
