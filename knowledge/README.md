# Crafting knowledge base (PoE1 3.30 Covens of Umbra)

This folder is the crafting knowledge Claude uses in this repo. It covers how crafting works,
how the odds work, and how to judge a craft's profit **at live prices**. The MCP server
(see the [README](../README.md)) supplies the prices. This folder supplies the know-how.

**State of the knowledge:** researched 2026-11-28 for patch 3.30 (league id `Covens`), from
the official patch notes, poewiki, poedb, Craft of Exile and community guides. See
[sources.md](sources.md). Claims marked *(unverified)* or *(medium)* were not confirmed
against a 3.30 source. Check them in game before you spend on them.

## Ask Claude

These questions work in this project. Claude follows the
[profit playbook](playbook.md) and quotes only live numbers from the tools.

- "What are the best crafts for a 20 div budget right now, and how do I do them?"
- "Which crafting materials are unusually cheap this week?"
- "Is a Hunter's Exalt slam on my wand worth it at today's prices?"
- "Walk me through a recombinator craft for two T1 prefixes. What are the odds?"
- "How do I use an Orb of Dominance? What does it cost per elevated mod?"
- "Which cluster jewel enchant has the best profit per hour?"

## Map

| File | What it covers |
| --- | --- |
| [playbook.md](playbook.md) | **How Claude answers profit questions**: tool order, maths, risk and liquidity rules, answer format |
| [economics.md](economics.md) | Profit maths at market prices: expected cost, bad-luck cost, salvage, capital, drift, liquidity, demand, selling |
| [odds.md](odds.md) | The mod system and probability: weights, tiers, item level, mod groups, chaos 8:3:1, geometric attempts, worked examples |
| [patch-3.30.md](patch-3.30.md) | What changed from 3.27 to 3.30, and the **outdated advice** old guides still give |
| [currency/basic-orbs.md](currency/basic-orbs.md) | Transmutation to Mirror: what each orb does now |
| [currency/bench-and-metacrafting.md](currency/bench-and-metacrafting.md) | Bench crafts, blocking, multimod, the 3.30 lock metacrafts and their costs |
| [currency/essences-fossils.md](currency/essences-fossils.md) | Essences (incl. corrupted), fossils, resonators and their odds |
| [currency/harvest-beasts.md](currency/harvest-beasts.md) | Harvest reforges and costs, beastcrafting, imprints |
| [currency/influence.md](currency/influence.md) | Conqueror/Shaper/Elder exalts, **Awakener's Orb**, **Orb of Dominance**, elevated mods |
| [currency/eldritch.md](currency/eldritch.md) | Embers, Ichors, Eldritch Exalt/Chaos/Annul, Orb of Conflict |
| [currency/recombinator.md](currency/recombinator.md) | Recombinator rules, the 3.30 odds tables and the strategies that still work |
| [currency/advanced-tools.md](currency/advanced-tools.md) | Fracturing, veiled mods, Hinekora's Lock, Foulborn orbs, Gwennen's Take a Chance, omens |
| [strategies/high-end-crafting.md](strategies/high-end-crafting.md) | Mirror-tier patterns step by step, order of operations, real examples |
| [strategies/profit-crafts.md](strategies/profit-crafts.md) | A catalogue of crafts people make for profit, by budget, with what to price for each |
| [strategies/build-demand.md](strategies/build-demand.md) | Which rares the popular 3.30 builds buy, the mods that make them valuable, and "buy the key mod, then finish" patterns |
| [sources.md](sources.md) | Where each part came from, and how sure we are |

## Quick answers to common mix-ups

- **Orb of Dominance does not transfer influence.** It deletes one influenced mod and upgrades
  another, and turns a top-tier mod into an *Elevated* mod. It only works on helmets, gloves,
  boots and body armour. The **Awakener's Orb** is the one that transfers influence: it destroys
  one item and moves its influence and one of its influenced mods onto another item of the same
  class. See [currency/influence.md](currency/influence.md).
- **Conqueror exalts cannot be used on fractured, synthesised, influenced or eldritch items.**
- **Recombinators are a hideout bench now (gold + Thaumaturgic Dust), not a dropped item**, and
  3.30 nerfed the classic "1 mod + 1 mod" combine from about 33% to about 4%. See
  [currency/recombinator.md](currency/recombinator.md).
- **"Cannot roll Attack/Caster" no longer protects mods from an Orb of Annulment (3.30).**
- **Harvest "reforge keeping prefixes/suffixes" no longer exists.** Use a lock metacraft plus a
  Harvest tag reforge instead.

## Keeping it current

- When a patch lands, update [patch-3.30.md](patch-3.30.md) (or add a new patch file) first,
  then fix every page it touches. Put the date and patch next to anything you change.
- Rerun `uv run python scripts/fetch_gamedata.py` after a patch so `mod_odds` uses current weights.
- This folder never holds prices except the one dated snapshot in
  [economics.md](economics.md). Live prices always come from the tools.
- Crafts that prove themselves in game belong in `recipes/` as YAML (see
  [docs/recipes.md](../docs/recipes.md)), so `rank_crafts` can price them. This folder explains
  them. The recipe makes them rankable.
