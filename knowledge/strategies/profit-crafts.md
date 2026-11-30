# Profit crafts catalogue

Crafts people make to sell, grouped by budget, with what to price for each. **None of these
are promises**: margins move daily. Price them live with the [playbook](../playbook.md) before
recommending one. "Recipe" means the repo has a YAML recipe that `rank_crafts` can price end to
end; everything else is a **candidate**: a recipe draft that Claude can price as an estimate,
but never ranks or recommends until it is a recipe.

Evidence: 3.26–3.30 community guide titles (bLut, Travic, Master T, DapperDD and others, via
poebuilds.cc), the 3.30 builds page, and this repo's starter recipes. Margins in guides were not
verified. Popularity notes are from poe.ninja builds, 2026-11-28 (week 2 of Covens).

## How to read an entry

- **Why it sells:** the demand behind it.
- **Method:** the steps, with a link to the mechanics page.
- **Price:** what to fetch. Material names go to `get_prices`; bases to `get_base_price`; the
  sale to `price_trade_query` with a search that matches the finished item (base, item level band,
  the mods, not corrupted, instant buyout).
- **Risk:** what kills the margin.

## Low budget (under 10 div per attempt)

### Cluster jewels: alt/aug until a notable, then Regal *(recipes)*
- **Why it sells:** clusters are in most builds (92% of builds used a rare jewel); the right
  notable pairs for popular skills sell in volume. Minion clusters were in demand early in 3.30
  (Chains of Command, Necromancer ~11% of builds).
- **Method:** buy the white enchanted base at the right item level and passive count, Transmute,
  Alteration/Augmentation until a wanted notable shows, Regal, sell hits and recycle misses.
  ilvl 75–83 for Large clusters avoids filler weight (notables top out at ilvl 75).
- **Price:** run `cluster_combo_survey` then `cluster_combos`: they price the bases (poe.ninja
  ClusterJewel rows are the white bases), orbs, hits and misses, and give profit per hour.
  Recipes: `large-cluster-spell-mage-hunter`, `medium-cluster-chaos-dot-wicked-pall`,
  `medium-cluster-crit-malice-pressure-points`, `medium-cluster-minion-life-rebirth`.
- **Risk:** prices fall fast in the first weeks (top ClusterJewel rows dropped 25–88% in 7 days at
  3.30 week 2). Only meta pairs are liquid. 3.30 merged the attack/cast speed small-passive mods
  into one group.

### Utility flasks: alt/aug for a prefix + suffix pair *(recipes)*
- **Why it sells:** 97% of builds use magic flasks; specific pairs (Experimenter's + Cheetah on
  Quicksilver, Flagellant's + Armadillo on Granite) are staples all league.
- **Method the recipes price** (use this when explaining a ranked flask craft): Transmute, then
  Alteration until the **suffix** appears (of the Cheetah on an **ilvl 85** Quicksilver, about 72
  Alterations; of the Armadillo on an **ilvl 84** Granite, about 95), stop, Augment once if the
  flask has no prefix, and sell it with whatever prefix it got. The rare case where the prefix is
  the target one (Experimenter's / Flagellant's) sells as the pair; every other prefix sells as a
  suffix-only flask with its own search. Keep the base at exactly the recipe's item level: ilvl 85
  adds of the Cheetah to the Granite pool and changes its odds. See [odds.md](../odds.md).
- **Not modelled:** spamming until **both** mods are on the flask. That route costs far more
  (≈0.03% per Alteration for the Granite pair, about 3,100 Alterations); it is a separate
  candidate, not what `rank_crafts` priced.
- **Price:** recipes `quicksilver-experimenters-cheetah`, `granite-flagellants-armadillo`.
- **Risk:** thin margins and many sellers; most hits sell as suffix-only flasks, so check that
  search's listings, not only the pair's.

### Essence spam on a good base *(candidate)*
- **Why it sells:** an essence guarantees one high-tier mod; life/resistance gloves, boots and
  rings for popular builds (e.g. Righteous Fire, ~5% of main skills) are always wanted.
- **Method:** Screaming/Shrieking/Deafening essence on an ilvl 84+ base until the other mods are
  good; bench-finish. See [essences-fossils.md](../currency/essences-fossils.md).
- **Price:** the essence (`get_prices("Essence", ...)`), the base, the finished item's search.
  `mod_odds(method="essence:<name>")` for the chance of the other mods.
- **Risk:** misses are worth only the base plus a little; the template recipe
  `example-essence-spam-body-armour` shows how to model one.

### Base flipping *(candidate; template recipe)*
- **What:** buy underpriced bases (ilvl 84–86, influenced, fractured magic tier-5 drops in 3.30)
  and relist, or sell to crafters who need a specific base.
- **Price:** `get_base_price(base, ilvl_min, influence)` vs. the trade search for the same base.
  Template: `example-stygian-vise-base-flip`.
- **Risk:** fractured-base supply grows over 3.30 because tier-5 drops can be fractured.

### Fossil-crafted jewels and abyss jewels *(candidate)*
- Few eligible mods on jewels make fossil hit rates high. Fossils are Delve-only since 3.28, so
  check fossil prices first. Variance is high: profit comes from rare double/triple hits.

## Mid budget (10–100 div)

### +gem-level wands, sceptres and staves *(one recipe)*
- **Why it sells:** spell and minion builds pay well for +levels (+1/+2 minion wands, +5 chaos
  wands, +6 staves in 3.29–3.30).
- **Method:** fossil or essence routes, then metacrafts. Recipe:
  `convoking-wand-spell-minion-levels` (4-fossil spam). Staves: recombinator ladder methods
  ("+2/+4 staff recomb tech" in 3.30, unverified) — see [recombinator.md](../currency/recombinator.md).
- **Risk:** demand follows one skill's popularity; a nerf or a better build collapses it.

### Build-demand items: buy the key mod, then finish *(recipes)*
- **Why it sells:** the rares popular builds wear (RF helmets, aurabot chests, influenced
  staves); see [build-demand.md](build-demand.md) for the builds and mods.
- **Method:** buy a rare with the key mods and an open slot and add the bench mod, or merge two
  single-influence magic bases with an Awakener's Orb ([influence.md](../currency/influence.md)).
  Recipes: `rf-helmet-buy-pair-bench-life`, `lathi-awakened-bought-bases`,
  `rf-helmet-awakened-burning-aoe`, `twilight-regalia-aurabot-awakened`.
- **Price:** the bought bases or rare (trade searches), the Awakener's Orb or bench currency,
  and the finished item. `rank_crafts` does all of it.
- **Risk:** pre-rolled bases are scarce and priced near their value; rolling the bases yourself
  (`lathi-awakened-more-attack-spell-per-str`) usually earns more. Thin buy and sale sides.

### Righteous Fire gear (rings, gloves) *(candidate)*
- **Why it sells:** RF was a top-5 main skill in 3.30 week 2; a 3.30 guide claims "70 div/hr" on RF
  rings *(unverified)*.
- **Method:** base + essence or chaos spam for life/regen/fire resistance, lock and reroll,
  bench-finish. Build the trade search from what RF builds on poe.ninja actually wear.
- **Risk:** crowded once a video spreads; prices drop within days.

### Influenced slams and elevated armour *(candidate)*
- **Why it sells:** influenced mods (Onslaught, Tailwind, cooldown recovery, −% resistance helmets)
  are only available this way, and elevated versions are endgame staples.
- **Method:** [influence.md](../currency/influence.md): conqueror exalt on a prepared rare;
  Orb of Dominance at 50% with two influenced mods; Awakener to merge.
- **Price:** the conqueror exalt, Dominance, Awakener's Orb, the base, and the finished item.
  Expected cost per elevated mod ≈ 2 × (Dominance + base or imprint).
- **Risk:** conqueror exalt prices swing (several fell 40–55% in a week at 3.30 week 2); finished
  items are a thin market per base and mod combination.

### Eldritch-implicit armour *(candidate)*
- **Why it sells:** strong implicits on fractured or high-defence bases for popular builds.
- **Method:** [eldritch.md](../currency/eldritch.md).
- **Price:** Exceptional Embers/Ichors, Conflicts, the fractured base, the finished item.
- **Risk:** Conflict variance; the market splits by implicit pair.

### +gem amulets *(candidate)*
- Focused Amulet routes (+2 all gems via chaos spam, then Harvest/annul steps). The base is
  expensive (Focused Amulet ilvl 85 was ~40 div at 3.30 week 2), and the 3.29 guide is marked
  outdated. Check the annul steps against the 3.30 lock change.

## High budget (100+ div)

- **Mirror-tier and deterministic multi-step items:** see
  [high-end-crafting.md](high-end-crafting.md). Profit comes from scarcity and mirror-service fees,
  not from one sale. Main risks: capital lock-up and few buyers.
- **Recombinator three-T1 items** (phys weapons, defence chests): high feeder cost, 30–40% per
  combine at best in 3.30.
- **Double corruption** (Altar, Lapidary Lens, Djinn-Touched Vaal): price the destroy outcome as a
  total loss.

## Not crafts

Timeless jewels (e.g. Elegant Hubris, used by ~26% of builds) and uniques are farmed or flipped,
not crafted. They can still be good trades; this catalogue doesn't cover them.

## Turning a candidate into a recipe

When a candidate prices well twice on different days, draft a recipe with
[scripts/import_recipe.md](../../scripts/import_recipe.md) (always `status: unverified`), add real
trade searches, restart the server, and check it with `evaluate_recipe`. Then `rank_crafts` prices
it with everything else.
