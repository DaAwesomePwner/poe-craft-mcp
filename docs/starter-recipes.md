# Starter recipes

Crafts taken from public guides and written as recipe files, so `rank_crafts` has real crafts
to evaluate: three flask and wand crafts, four cluster jewel crafts in
[Cluster jewels](#cluster-jewels), one influenced staff craft in
[Influenced staff (Awakener's Orb)](#influenced-staff-awakeners-orb), and four crafts for items
popular builds buy in [Build-demand crafts](#build-demand-crafts-buy-the-key-mod-then-finish).
All of them are **unverified**: nobody has checked the steps in game, and
they stay hidden from rankings unless you pass `include_unverified=true`. The `notes` of each
recipe walk through the craft step by step; `get_recipe <id>` shows them.

| Recipe id | What you make | Guide (patch) |
| --- | --- | --- |
| `quicksilver-experimenters-cheetah` | Magic Quicksilver Flask, Experimenter's (36-40% duration) + of the Cheetah (12-14% movement speed) | [Exile's Foundry](https://exilesfoundry.com/blog/poe-league-start-profit-crafting/) (3.30, Nov 2026); method from the [PoE Vault flask guide](https://poe-vault.com/guides/ultimate-flask-crafting-guide) |
| `granite-flagellants-armadillo` | Magic Granite Flask, Flagellant's (3 charges when hit) + of the Armadillo (56-60% armour) | same |
| `convoking-wand-spell-minion-levels` | Rare Convoking Wand with +1 spell and +1 minion gem levels | [PoE Vault](https://poe-vault.com/guides/crafting-2-generic-minion-wand) (**pre-3.30**, July 2024) |

## Live ranking (instant buyout only)

`rank_crafts(budget_div=30, include_unverified=true, min_listings=1)`, finished 2026-11-24 04:38 UTC,
league Covens, 1 divine = 197.7 chaos, up to 30 instant-buyout listings per search (config
`trade_sample` 30), 5% undercut. Prices
come only from instant-buyout (asynchronous trade) listings; whisper listings are never used.
From a cold cache the 21 searches hit the trade site's search rate limit, so the ranking was rerun
in four rounds (waiting out the limit) until every recipe was priced; the oldest quote in the final
ranking was about 37 minutes old. Chaos values per attempt: C = expected cost, C90 = cost of a bad
(90th percentile) run, V = expected value.

| Rank | Recipe | C | C90 | V | Profit | Profit/hr | ROI | Pair / target sale (p25, listings) | Miss / off-target sale (p25, listings) |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `medium-cluster-minion-life-rebirth` | 13.7 | 17.9 | 32.6 | 18.9 | 283 | 1.37 | 589.5 c (30), p 0.0183 | 24 c (30), p 0.9817 |
| 2 | `large-cluster-spell-mage-hunter` | 17.1 | 30.5 | 37.2 | 20.1 | 241 | 1.18 | 393 c (30), p 0.0481 | 21.25 c (30), p 0.9519 |
| 3 | `medium-cluster-crit-malice-pressure-points` | 20.6 | 27.2 | 31.8 | 11.2 | 168 | 0.54 | 1179 c (23), p 0.0117 | 20 c (30), p 0.9883 |
| 4 | `medium-cluster-chaos-dot-wicked-pall` | 17.0 | 29.3 | 23.7 | 6.8 | 81 | 0.40 | 196.5 c (30), p 0.0283 | 20 c (30), p 0.9717 |
| 5 | `quicksilver-experimenters-cheetah` | 30.2 | 51.0 | 12.2 | -18.0 | -180 | -0.60 | 35 c (30), p 0.0263 | 12.25 c (30), p 0.9737 |
| 6 | `granite-flagellants-armadillo` | 60.8 | 88.1 | 42.5 | -18.3 | -157 | -0.30 | 589.5 c (24), p 0.0263 | 30 c (30), p 0.9737 |
| 7 | `convoking-wand-spell-minion-levels` | 4792 | 10944 | 1680 | -3112 | -15560 | -0.65 | 1768.5 c (30), p 1.0 | - |

Read this before acting on it:

- **Much of the cluster value comes from the misses.** About 95-99% of attempts end as a
  one-notable rare (95.2% for Large Spell). Their instant-buyout *asking* prices (p25) are about
  20-24 c, modelled at about 19-22.8 c after the 5% undercut; neither is an observed sale price, and the misses make up roughly
  52-78% of each cluster craft's expected value. Profit depends on actually selling many
  one-notable rares near that price, so list them steadily and re-check the price; a few dozen
  sales can move it.
- The Quicksilver base was flagged for low volume, and both flask crafts and the wand lose money at
  these prices.
- These are snapshot numbers: rerun `rank_crafts` before a big batch. The earlier snapshots below
  were taken with online (whisper) listings and are superseded.

## How the odds were derived

Nothing is guessed: every chance comes from the RePoE export for 3.30.0.4.3 through the
project's own `mod_odds`, or from arithmetic on its weight table that the recipe's `notes`
write out.

- **Flasks.** Step 2 (Alteration spam until the suffix appears) uses `p_source: weights`
  (`mod_odds`, method `alt`): 0.01391 per Alteration for of the Cheetah on an ilvl 85
  Quicksilver, 0.01058 for of the Armadillo on an ilvl 84 Granite. When the suffix arrives,
  the prefix slot is either empty (then one Augmentation fills it) or already filled by the
  same Alteration. In both cases the prefix is drawn in proportion to prefix weight, so it is
  the wanted prefix with chance 600 / 22800 = 1/38 = 0.0263158 (prefix weight / all prefix
  weight). That is the main sale's probability; the other 0.9736842 is a flask with the right
  suffix and one other prefix. The procedure always sells it, so it is a second sale outcome
  with its own trade search (right suffix, exactly one prefix, not the target prefix, not
  corrupted), priced and liquidity-checked like the main sale; suffix-only flasks never occur
  because the procedure always augments, so the search requires a prefix. Nothing goes to
  `salvage` (kept at 0 and unused). The Augmentation quantity
  (0.4226 and 0.4215) is the share of hits where the suffix came alone. The guide's own route
  (keep alt+aug spamming until both mods are on one flask) is about 1 in 2366 Alterations for
  the Quicksilver and 1 in 3103 for the Granite; it is described in the notes but not modelled.
- **Flask bases** are white, not corrupted (a corrupted flask cannot be changed with currency).
  The Quicksilver base is item level 85+; the Granite base is item level exactly 84, because at
  85 of the Cheetah joins a Granite's suffix pool and the Armadillo odds drop (95.85 instead of
  94.48 Alterations on average).
- **Wand.** `mod_odds` with Corroded + Jagged + Shuddering + Metallic Fossils on an ilvl 84
  Convoking Wand gives P(+1 spell) = 0.1102, P(+1 minion) = 0.3211 and P(either) = 0.3497
  (Monte Carlo, 20000 samples, one seed). Both together = 0.1102 + 0.3211 - 0.3497 = 0.0816
  per resonator, recorded as `p_source: user` because `mod_odds` reports "at least one target"
  only. The guide's "around 10-12 tries" agrees (1 / 0.0816 = 12.3). A Chaotic Resonator
  rerolls a rare item, so the recipe starts with one Orb of Alchemy on a white wand. Calling and
  Convening Wands can also roll the minion prefix; the recipe, odds and searches cover Convoking
  Wand only, as the guide does.

Minutes are estimates (clicks per attempt times a few seconds, plus buying and listing); each
recipe's notes give the basis.

## Live snapshot (superseded)

**Superseded** by [Live ranking (instant buyout only)](#live-ranking-instant-buyout-only): taken with online (whisper) listings.

`evaluate_recipe` for each recipe and `rank_crafts(budget_div=30, include_unverified=true)`,
run 2026-11-24 03:54 UTC, league Covens, 1 divine = 197.7 chaos, 10 trade listings per search,
5% undercut, `min_listings` 10. The base and off-target searches were fetched live in this run;
the three main sale searches were served from the trade cache, fetched about 9 minutes earlier
(03:46 UTC). Chaos values; C = expected cost of one attempt, C90 = cost of a bad (90th
percentile) run, V = expected value.

| Recipe | C | C90 | V | Profit | Profit/hr | Rankable | Key warnings |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `quicksilver-experimenters-cheetah` | 23.1 | 43.7 | 25.8 | 2.7 | 27 | yes, but excluded by `rank_crafts` | main sale search had **1** listing (1 div): illiquid (< 10); off-target sale 22.5 c (26 listed); white uncorrupted ilvl 85+ base 7 c (17 listed) |
| `granite-flagellants-armadillo` | 26.1 | 53.2 | 46.2 | (20.2) | (173) | **no** | main sale search found **0** listings (valued at 0); off-target sale 50 c from 7 listings (5 c to 3 div), so V and profit are not meaningful |
| `convoking-wand-spell-minion-levels` | 4623 | 10558 | 0 | -4623 | -23116 | **no** | sale search found **0** listings; each attempt costs about 377 c (Prime Chaotic Resonator 296 c), ~23.4 div per finished wand on average |

`rank_crafts` returned no items: every candidate was excluded (the reasons above, plus the
three `example-*` placeholders). That is the honest answer for this market on that date: the
exact flask pairs and the +1/+1 wand were barely or not at all listed in Covens, so there is no
sale price to rank on. Rerun `evaluate_recipe` later in the league; the searches are live.

## What to verify in game before promoting a recipe

1. The mods and tiers named in the notes exist with those names and item levels in 3.30
   (hover the item; check "Item Level", not "Requires Level").
2. The step order works as described (for the wand: the four fossils can be used together in a
   Prime Chaotic Resonator in 3.30; the guide is from 2024).
3. Open each trade URL in the recipe; the search should show items you would really buy (base)
   or sell against (the sale searches). Quality and enchants are not filtered.
4. Time one attempt and replace `minutes` with your own number.
5. Then set `status: verified` and `verified_patch: "3.30.0"` (quoted), per
   [recipes.md](recipes.md#verification).

## Cluster jewels

Four cluster jewel crafts, all with the same shape: buy a white jewel with the right enchant and
passive count, make it magic, alt-aug until an anchor notable appears, then use **one** Regal
Orb. A Regal that adds a partner notable gives the pair; a miss leaves a rare jewel with the
anchor but without a target partner (the Regal's mod can be anything else, even another
notable), which is sold too. Both end states are sale outcomes with their own trade search;
`salvage` is unused. Every search (base, pair, miss) asks for **instant-buyout** listings only
(trade status `securable`), never whisper listings.

| Recipe id | What you make | Guide (patch) |
| --- | --- | --- |
| `medium-cluster-chaos-dot-wicked-pall` | Medium, 12% Chaos DoT, 5 passives: Wicked Pall + Flow of Life, Brush with Death or Student of Decay | [Exile's Foundry](https://exilesfoundry.com/blog/poe-league-start-profit-crafting/) (3.30, M5 Chaos DoT template); pairs from [poeautocraft 3.28](https://poeautocraft.com/autocraft-strategy/3534f924-2610-4dda-8a4f-b29e2001b865/) and [3.29](https://poeautocraft.com/autocraft-strategy/4000-chaos-profit-the-old-school-cluster-crafting-strategy-in-poe-329/) (**pre-3.30**) |
| `medium-cluster-crit-malice-pressure-points` | Medium, 15% Crit Chance, 4 passives: Overwhelming Malice + Pressure Points | [poeautocraft](https://poeautocraft.com/autocraft-strategy/d15fda9a-bc1b-4ead-9124-cf2f364adf69/) (**pre-3.30**, 3.28) |
| `medium-cluster-minion-life-rebirth` | Medium, Minion Life, 4 passives: Life from Death + Blessed Rebirth | [poeautocraft](https://poeautocraft.com/autocraft-strategy/542bd7d9-da31-4f35-9009-f44e43bd4111/) (**pre-3.30**, 3.28) |
| `large-cluster-spell-mage-hunter` | Large, 10% Spell Damage, 8 passives: Mage Hunter + Conjured Wall or Arcane Heroism | [poeautocraft / JJ546](https://poeautocraft.com/blog/2026-11-19-poe-330-crafting-guide-large-spell-damage-clusters/) (3.30, Nov 2026) |

The Large recipe's targets come from the guide's downloadable template: it stops a magic jewel
on Arcane Heroism, Conjured Wall, Mage Hunter or a suffix notable, and its finished rares are
Mage Hunter + (Conjured Wall or Arcane Heroism) + a suffix notable (Essence Rush, Thaumophage or
Sap Psyche). The recipe anchors on Mage Hunter (in every finished target) and stops after the
Regal, at the two-notable jewel.

### Bases and item level

The enchant decides which notables can roll (RePoE `cluster_jewels.json`); every recipe step
passes `enchant` and `passives` to `mod_odds`. Item level matters in two ways: the notables need
68 (Mage Hunter, Overwhelming Malice, Blessed Rebirth, Flow of Life, Brush with Death), and at
**84+ the pool gains extra small-passive mods** (Medium Chaos DoT prefixes 11900 → 14000,
suffixes 10600 → 14150), which makes every notable rarer. The pool is identical from 68 to 83
for the Medium jewels and from 75 to 83 for the Large one, so the base searches take item level
68-83 (Medium) or 75-83 (Large, as the guide does) and the odds use ilvl 75.
`evaluate_recipe` warns that the base's real item level is unknown; within those ranges it does
not change the odds. Bases are white, not corrupted, with the exact enchant and passive count.
Both sale searches take **rare** jewels with the same enchant, passive count and item-level range
as the base, not corrupted, so magic crafting bases (for example ilvl 84 magic jewels with the
anchor) never price the miss. The pair searches require the anchor and a partner (an `and`
group, plus a `count` group of at least one partner where there are several); the miss searches
require the anchor and exclude every target partner (a `not` group, or for Crit and Minion a
`count` group of exactly one of the two notables).

### How the odds were derived

Everything comes from the RePoE 3.30.0.4.3 export through `mod_odds`; nothing is guessed.

- **Step 1 (alt_aug)** is a `p_source: weights` step, so the tool computes it on every
  evaluation. One cycle = an Alteration, plus an Augmentation when the Alteration gave a lone
  suffix (a lone non-anchor prefix gets the next Alteration instead; a lone anchor is not
  augmented). The Augmentation quantity per cycle is `augmentation / alteration` from
  `expected_materials`.
- **Branch rule.** When step 1 stops, the anchor is either alone (the Alteration gave just the
  anchor: chance `0.5 x w_anchor / w_all` per cycle) or with one suffix, drawn in proportion to
  suffix weight. The Regal's chance differs between the two because a suffix blocks its mod
  group, so both branches are modelled: `mod_odds regal` with `existing_mods: [anchor]`, and
  with `[anchor, suffix]` for every suffix in the pool, averaged by suffix weight. With two
  anchors (Crit, Minion) each anchor is weighted by its share of step-1 hits (proportional to
  its spawn weight).
- **Step 2 (one Regal)** is paid once (no `repeat_until`); its chance becomes the pair
  outcome's probability, and 1 minus it the one-notable outcome's.

| Recipe | Step 1 chance per cycle | Alts / Augs per anchor | Anchor alone | Regal chance (alone / with suffix) | Pair outcome |
| --- | ---: | ---: | ---: | --- | ---: |
| Chaos DoT, Wicked Pall | 0.02924 | 34.2 / 8.05 | 26.4% | 0.02745 / 0.02859 | 0.0282887 (1 in 35) |
| Crit, OM or PP | 0.05356 | 18.7 / 4.43 | 26.3% | PP held (72.8%): 0.00782 / 0.00815; OM held (27.2%): 0.0206 / 0.0215 | 0.0116569 (1 in 86) |
| Minion Life, LfD or BR | 0.08278 | 12.1 / 2.85 | 26.4% | LfD held (72.7%): 0.01235 / 0.01287; BR held (27.3%): 0.0322 / 0.0335 | 0.0183218 (1 in 55) |
| Large Spell, Mage Hunter | 0.02777 | 36.0 / 9.91 | 22.5% | 0.0464 / 0.0486 | 0.0481352 (1 in 21) |

The Regal hits rarely, so **most of each recipe's value is the miss sale**; the pair is
upside. The miss searches take the cheapest comparable rare jewel (for Crit and Minion, the
cheaper of the two notables; for Large, a Mage Hunter jewel without either partner, although a
Mage Hunter + suffix notable is worth more), so the miss values are conservative.

### Live snapshot (superseded)

**Pre-instant-buyout, superseded** by [Live ranking (instant buyout only)](#live-ranking-instant-buyout-only): taken with online (whisper) listings and the earlier
magic-or-rare, any-item-level miss searches.

`evaluate_recipe` for each recipe and `rank_crafts(budget_div=30, include_unverified=true,
tags=["cluster"])`, run 2026-11-24 04:09-04:11 UTC, league Covens, 1 divine = 197.7 chaos,
10 trade listings per search, 5% undercut, `min_listings` 10. All trade searches were fetched
live in this run (21 trade requests in total); `rank_crafts` reused them from the trade cache.
The `cluster` tag kept the ranking to these four recipes, so it did not re-query the flask and
wand searches. Materials from poe.ninja Currency: Alteration 0.2216 c, Augmentation 0.249 c,
Regal 0.3155 c, Transmutation 0.0406 c. Chaos values; C = expected cost of one attempt,
C90 = cost of a bad (90th percentile) run, V = expected value.

| Recipe | Base (p25, listings) | C | C90 | V | Profit | Profit/hr | One-notable sale (p25, listings) | Pair sale | Rankable |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `medium-cluster-chaos-dot-wicked-pall` | 1 c (10) | 10.9 | 23.2 | 5.3 | -5.6 | -68 | 5.75 c (4) | **0 online listings** | **no** |
| `medium-cluster-crit-malice-pressure-points` | 1 c (10) | 6.6 | 13.1 | 5.6 | -1.0 | -14 | 6 c (9) | **0 online listings** | **no** |
| `medium-cluster-minion-life-rebirth` | 1 c (10) | 4.7 | 8.9 | 9.1 | 4.4 | 65 | 9.75 c (8) | **0 online listings** | **no** |
| `large-cluster-spell-mage-hunter` | 3 c (6) | 13.8 | 27.1 | 78.6 | 64.8 | 778 | 86.9 c (**2**) | **0 online listings** | **no** |

`rank_crafts` returned no items: each recipe was excluded because its pair search had no usable
listings (the pair is valued at 0, so V and profit above count only the one-notable sale). The
searches themselves work: the Crit pair search, run once with offline sellers included, found
30 listings, so the market was simply thin at 04:10 UTC with online-only status. Every
one-notable search also had fewer than 10 online listings (the Large one on 2), so none of the
profits above is meaningful yet. poe.ninja's ClusterJewel overview at the same time priced these
white bases higher than the cheapest trade listings (for example 15 c for 5-passive Chaos DoT and 10 c for
4-passive Crit, ilvl 75-83, and 6.6 c for 8-passive Spell Damage), so the 1-3 c trade bases may be
too good to last. Rerun `evaluate_recipe` at a busier hour; the searches are live.

### Not modelled

- **Exalted Orb finishes.** The guides use an Exalted Orb when the Regal added a suffix and a
  prefix slot is still open (Medium), and to add the third notable (Large). A step that runs
  only on one branch cannot be expressed, so it is left out (upside the numbers ignore).
- **Scour and redo.** The guides scour a missed Regal and start again; these recipes sell the
  miss instead, which the tool can price.
- **Other anchors.** The guides stop on several notables (for Chaos DoT, any of the seven pairs:
  Eldritch Inspiration + Low Tolerance, Low Tolerance + Wasting Affliction, Brush with Death +
  Flow of Life, Brewed for Potency + Low Tolerance, and the Wicked Pall pairs). One recipe has
  one sale search per outcome, so each recipe models one anchor set.

### What to verify in game

1. The notable names, that they appear on the jewel with this enchant and passive count, and the
   item levels (68 for the notables named above; the jewel's "Item Level", not "Requires Level").
2. That a Medium jewel with 4 or 5 passives and a Large with 8 can hold the pairs (the guides say
   so; the trade searches find them).
3. Open each trade URL: the base search should show white jewels with the right enchant and
   passive count; the sale searches should show jewels you would sell against.
4. Time one attempt and replace `minutes`.
5. Then set `status: verified` and `verified_patch: "3.30.0"` (quoted).

## Influenced staff (Awakener's Orb)

| Recipe id | What you make | Source |
| --- | --- | --- |
| `lathi-awakened-more-attack-spell-per-str` | Rare Shaper/Elder Lathi with "Socketed Skills deal 20% more Attack Damage" + "1% increased Spell Damage per 10 Strength" | Live market analysis, 2026-11-29 (Covens, 3.30); no guide |

An Awakener's Orb destroys one influenced item and puts a random influenced mod from each of
the two items on the other, which becomes rare with both influences. So the craft alt-augs two
magic bases until each holds exactly one influenced mod, the target: the Shaper prefix on a
Shaper Lathi, the Elder prefix on an Elder Lathi. Then one Awakener's Orb, and the rare is sold.

- **Odds: usable rolls only.** A magic base with the target prefix *and* an influenced suffix
  is not usable (the Awakener's Orb could keep the suffix), so each alt-aug step is priced on
  the chance of the target prefix with no influenced suffix: 0.00247077 per cycle for the
  Shaper prefix (about 405 Alterations, 88 Augmentations) and 0.00395361 for the Elder prefix
  (about 253 and 55), RePoE 3.30.0.4.3, ilvl 84. An Augmentation is used only on a lone
  suffix that is not influenced. `mod_odds` reports only "target present" (0.00273164 and
  0.00448079), so the usable chance is summed over the same weight pool (the derivation is in
  the recipe's notes; `tests/test_starter_recipes.py` pins the calculation on fixture data) and
  recorded as `p_source: user`.
- **Bases.** The Shaper Lathi is the recipe's `trade_url` base. The Elder Lathi is a `trade`
  material: poe.ninja's BaseType data had no reliable Elder Lathi row (only a one-listing
  Crusader Lathi). Both searches take non-unique Lathis of item level 84+ with exactly that one
  influence (the other five set to "no"), not fractured, synthesised, corrupted or mirrored,
  any other rarity (hence a Scouring before the Transmutation), instant buyout only.
- **Sale.** One outcome, probability 1: a Lathi with both prefixes and without Supported by
  Endurance Charge on Melee Stun (a `not` filter, so three-prefix staves, worth about
  240-300 divines, do not set the price). `salvage` is unused (there is no failed attempt).
- **Bench finish: not costed.** The sale search does not require it, and it does not always
  fit: "Prefixes Cannot Be Changed" needs an open suffix slot, so an awakened rare with three
  suffixes cannot take it. The notes list the finish and its 3.30 bench costs (about 6 Divine
  Orbs, a Sacred Orb, a Scouring and 8 Exalted Orbs) as an optional extra.

Live check, `evaluate_recipe` with this branch's code, 2026-11-30 03:58 UTC, league Covens,
1 divine = 145.8 chaos, 30 listings per search, 5% undercut: Shaper base 28.5 c (30 listings),
Elder base 35 c (29 listings), Awakener's Orb 314.4 c; sale p25 4264.65 c (about 29 div) from
**18** listings. C = 527.6 c, C90 = 720.5 c, V = 4051.4 c, profit 3523.8 c per attempt,
4698 c per hour at 45 minutes, ROI 6.68. These are instant-buyout *asking* prices, not sales,
and 18 listings is a thin market: make one or two, sell, and re-check before the next.

What to verify in game: both mods are influenced prefixes that a Lathi can roll at item level
84 (the 20% more Attack mod needs 83+); the Awakener's Orb keeps exactly the influenced mods you
expect; and that the sale search shows staves like yours. Then time an attempt and replace
`minutes`.

## Build-demand crafts (buy the key mod, then finish)

Drafted 2026-11-30 from the build research in
[knowledge/strategies/build-demand.md](../knowledge/strategies/build-demand.md): which rares
the popular 3.30 builds buy, then crafts that start from a base already carrying the key mod.
Each recipe's `notes` give the steps, the risks and what to check in game.

| Recipe id | What you make | Who buys it |
| --- | --- | --- |
| `rf-helmet-buy-pair-bench-life` | Buy a Shaper/Elder helmet (ilvl 75+) with Supported by Burning Damage + Increased Area of Effect, no life and an open prefix; bench +(56-70) life | Righteous Fire Chieftain (97% wear a rare helmet) |
| `lathi-awakened-bought-bases` | Buy a magic Shaper Lathi (20% more Attack Damage) and a magic Elder Lathi (Spell Damage per 10 Strength); Awakener's Orb | Strength-stacking staff builds |
| `rf-helmet-awakened-burning-aoe` | Buy a magic Elder helmet (Burning Damage) and a magic Shaper helmet (Increased Area of Effect); Awakener's Orb | Righteous Fire Chieftain |
| `twilight-regalia-aurabot-awakened` | Alt-aug a Redeemer (aura effect) and a Shaper (+1 socketed skill gems) ilvl 86 Twilight Regalia; Awakener's Orb | Aurabots |

Live ranking, 2026-11-30, league Covens, budget 50 div, risk medium, `min_listings` 10, 5%
undercut, divines at about 170 chaos. Some trade results were served from a cache up to about an
hour old because the trade site was rate limiting. Figures in divines per attempt:

| Recipe | C | V | Profit | Profit/hr | Sale listings |
| --- | ---: | ---: | ---: | ---: | ---: |
| `rf-helmet-buy-pair-bench-life` | 10.0 | 19.0 | 9.0 | 54 | 29 |
| `lathi-awakened-bought-bases` | 15.0 | 20.9 | 5.9 | 35 | 20 |
| `lathi-awakened-more-attack-spell-per-str` (for comparison: rolls its own bases) | 3.2 | 20.9 | 17.7 | 24 | 20 |
| `rf-helmet-awakened-burning-aoe` | 8.7 | 7.6 | -1.1 | -7 | 30 |
| `twilight-regalia-aurabot-awakened` | excluded: 3 sale listings (< 10) | | | | 3 |

Read this before acting on it:

- **Buying pre-rolled bases costs most of the margin.** The same Lathi staff earns about 17.7
  div when you roll the bases yourself (about 660 Alterations) and about 5.9 div when you buy
  them. Pre-rolled magic bases are also scarce: often 1 to 10 listings.
- **Buying the finished pair and adding the bench mod** is the best fit for "buy the base with
  the right mods". It is a flip: thin on the buy side (9 listings) and about 9 div profit.
- **Merging two bought helmets doesn't pay**: the pair sells for about what the two bases cost.
- **The aurabot chest** shows about 111 div on paper, but its sale price is 3 asks of 100-150
  div that may be 6-linked or finished. Treat it as an upper bound.
- **Bought magic bases can hide a second influenced mod.** About 6-12% of them do, and then the
  Awakener's Orb keeps your mod only half the time. Read each listing before buying.
- **Bench costs.** The RePoE bench data names currencies by metadata id:
  `CurrencyUpgradeToRare` is the Orb of Alchemy, `CurrencyUpgradeMagicToRare` the Regal Orb,
  `CurrencyRerollRare` the Chaos Orb.

Checked and not drafted (2026-11-30, live prices):

- **Slayer Hunter/Warlord body armour**: the attack-crit body mod is Elder or Hunter, not
  Warlord, and magic Hunter "additional curse" Astral Plates had 0 listings.
- **Raise Spectre boots**: +2 to Raise Spectre is a Maven-only mod. Finished +1 Elder boots
  with movement speed sold for less than the magic base.
- **Shaper +1 totem shields**: the finished shield sells for less than the magic base (thousands
  of listings).
- **+1 minion Convoking Wand, bought magic, then Regal and bench**: about 0.2 div profit.
- **Crusader explode Twilight Regalia**: plain explode chests sell for about 1 div; variants
  weren't priced because the trade site locked the IP out.

## Researched but not added

- **Righteous Fire rings and gloves** ([pohx.net rings](https://pohx.net/crafts/rings/),
  [gloves](https://pohx.net/crafts/gloves/), updated 2026-11-11). Both start from a
  *fractured* base and spam essences. `mod_odds` has no input for a fractured mod, which takes
  an affix slot and blocks its mod group, so `essence:<name>` odds would overstate the chance
  of the other mods. The guides also aim at a combination of several mods ("life, chaos/fire
  res, dexterity"), while `mod_odds` gives the chance of at least one target, and the sale value
  depends on that whole combination. Modelling them honestly needs fractured-mod support in
  `mod_odds`.
- **Cluster jewel Exalted Orb finishes and other anchors**: see [Not modelled](#not-modelled)
  under Cluster jewels.
- **Harvest reforges, beastcrafting, Rog, Gwennen**: no published per-attempt odds, and
  `mod_odds` supports only chaos, alteration (alone or with Augmentation), Regal, essence and
  fossil methods.
- **Elder Stygian Vise**: researched when `mod_odds` had no influences; not drafted since.
