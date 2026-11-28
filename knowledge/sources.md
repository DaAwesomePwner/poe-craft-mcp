# Sources and confidence

Researched 2026-11-28 (3.30 Covens of Umbra, week 2). poewiki and Reddit block automated fetches,
so some pages were read through a browser; long patch-note pages were partly truncated.

## Primary (high confidence)

| Source | Used for |
| --- | --- |
| [3.30.0 patch notes](https://www.pathofexile.com/forum/view-thread/4013680) and the [patchbot mirror](https://patchbot.io/games/path-of-exile/articles/2188-content-update-3300-path-of-exile-covens-of-umbra) | [patch-3.30.md](patch-3.30.md), bench costs, recombinator changes |
| 3.30 hotfixes: [0b](https://www.pathofexile.com/forum/view-thread/4015564), [0b hotfix 4](https://www.pathofexile.com/forum/view-thread/4016174), [0c](https://www.pathofexile.com/forum/view-thread/4017172), [0d](https://www.pathofexile.com/forum/view-thread/4017726) | Gwennen, Veiled Chaos, Threads, Foulborn/Originator/Primordial orbs |
| poedb version pages: [3.27.0](https://poedb.tw/us/Version_3.27.0), [3.28.0](https://poedb.tw/us/Version_3.28.0), [3.29.0](https://poedb.tw/pt/Version_3.29.0), [3.30.0](https://poedb.tw/Version_3.30.0) | 3.27–3.29 changes |
| poewiki item and mechanic pages (Warlord's/Hunter's/Crusader's Exalted Orb, Awakener's Orb, Orb of Dominance, Elevated modifier, Eldritch implicit modifier, Orb of Conflict, Recombinator and its talk page, Crafting Bench, Harvest crafting, Beastcrafting, Essence, Fossil, Vaal Orb, Chaos Orb, Orb of Annulment, Fracturing Orb, Veiled Exalted Orb, Hinekora's Lock, Cluster jewel, Flask, Quality) at https://www.poewiki.net/wiki/ | Mechanics, requirements, version histories |
| [poe.ninja API docs](https://poe.ninja/docs/api) | What may and may not be automated (economy yes, builds no) |
| This repo's game data export (RePoE fork) and recipes | Weights and worked odds in [odds.md](odds.md) |
| Live tools (`get_league_status`, `get_prices`) on 2026-11-28 | The dated snapshot in [economics.md](economics.md) |

## Community (medium confidence)

| Source | Used for |
| --- | --- |
| u/Butsicles, [3.30 Recombinator updated odds/strategies](https://www.reddit.com/r/pathofexile/comments/1xxt2jr/330_recombinator_updated_oddsstrategies/) (Sage72's testing); [3.25 guide](https://www.reddit.com/r/pathofexile/comments/1exyavx/325_updated_guide_to_recombinators/); [3.26 PSAs](https://www.reddit.com/r/pathofexile/comments/1ldc3lz/326_recomb_psas_a_few_useful_tipsconfirmations/) | [recombinator.md](currency/recombinator.md) tables and strategies |
| [Maxroll recombination guide](https://maxroll.gg/poe/resources/recombination-guide), [double influence](https://maxroll.gg/poe/crafting/double-influence-crafting), [elevated boots](https://maxroll.gg/poe/crafting/cooldown-reduction-onslaught-elusive-influenced-boots), [eldritch](https://maxroll.gg/poe/crafting/eldritch-crafting), [metacrafting](https://maxroll.gg/poe/crafting/metacrafting) (2024; stale on annul and lock costs) | Step-by-step influence and eldritch crafts |
| [Exiled Bench on partial locks](https://www.exiledbench.com/blog/metacrafting-locking-prefixes-suffixes) | Partial-lock behaviour (random pick) |
| Reddit craft write-ups: [RF sceptre](https://www.reddit.com/r/pathofexile/comments/1v4v0rv/), [+8 Focused Amulet](https://www.reddit.com/r/pathofexile/comments/1p8qv7p/), [ES Frenzy gloves](https://www.reddit.com/r/pathofexile/comments/1wv6m2c/) | Examples in [high-end-crafting.md](strategies/high-end-crafting.md) |
| [poebuilds.cc crafting index](https://www.poebuilds.cc/poe1/crafting/new) (video titles only) | Which crafts people make for profit in 3.26–3.30 |
| [Craft of Exile](https://www.craftofexile.com) (PoE1 data at 3.29.0.3) | Odds method, fossil additivity |
| poe.ninja builds page (viewed, not automated) | Popularity figures in [economics.md](economics.md) and [strategies/profit-crafts.md](strategies/profit-crafts.md) |

## Low confidence or unverified (flagged where used)

- Conqueror exalt: chance of an influenced vs. normal mod; interaction with full locks.
- Partial locks: which mods they protect, and whether they cover mods added later.
- Orb of Conflict's ~11% step per tier difference (community testing).
- Harvest cost tables (the wiki lagged 3.30) and the more/less-likely multiplier.
- Alteration's 1 vs. 2 mod split (the tools assume 50/50) and jewels' 3 vs. 4.
- Recombinator on jewels or mirrored items; pools of 4–6 assumed unchanged in 3.30.
- Profit figures from video titles ("70 div/hr" and similar).
- Essence of Trickery, the Primordial Exalted Orb's outcomes.
