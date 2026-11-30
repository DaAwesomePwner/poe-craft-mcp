# Build demand: which rares popular builds buy (3.30 Covens)

A crafter's map from **popular builds** to the **rare items they buy** and the mods that make
those items worth money. Use it to pick what to craft, then price it live with the
[playbook](../playbook.md). Recipes that already cover an item are listed in
[profit-crafts.md](profit-crafts.md).

**Researched 2026-11-30 (Covens, week 3).** Build shares and rare-slot shares were read from
poe.ninja's public builds page (https://poe.ninja/poe1/builds/covens), not its API. The mods
come from decoding the gear of 2–3 characters per build, ranked about #20–#90. They show what
buyers want, not budget rolls. Re-read the builds page before you invest in a build-specific
craft (a person reads the page; the tools never fetch it): shares move every week. No prices here; get them from the tools.

## Builds and the rares they buy

| Build (share of characters) | Slot (share wearing a rare) | Base | Mods that make it valuable | Influence or source |
| --- | --- | --- | --- | --- |
| Righteous Fire Chieftain (4.5%) | Helmet (97%) | Archdemon Crown, Ezomyte Burgonet, Giantslayer Helmet | Supported by Burning Damage; Supported by Concentrated Effect; Supported by Increased Area of Effect; +70 life or more; bench +1 AoE gems | Burning Damage and Concentrated Effect: Elder. Increased Area of Effect: Shaper |
| RF and Scorching Ray Chieftain (2.7%) | Gloves (99–100%) | Leviathan or Murder Mitts | Fire Exposure on hit or fire DoT multiplier; life, fire and chaos resistance | Eldritch implicits |
| Same | Shield (72–87%) | Tower or kite shield | +1 to maximum number of Summoned Totems; life, fire resistance | Shaper |
| Same | Ring (70–80%) | Helical or Cogwork Ring | DoT multiplier, life, fire resistance | Often fractured DoT multiplier |
| Cyclone of Tumult Slayer (3.4%) | Body armour (94%) | Royal or Astral Plate | You can apply an additional Curse; attack critical strike chance | Curse: Hunter. Attack crit: Elder or Hunter |
| Same, and Void Shockwave Slayer (2.9%) | Gloves (94–99%) | Gauntlets | Impale chance, attack speed; life, chaos resistance | Eldritch implicits |
| Same | Helmet (83–87%) | Burgonet, Conquest Helmet | Mana reservation and mana cost efficiency; life | Eldritch implicits |
| Same | Ring (97–98%) | Cogwork or Amethyst Ring | Curse Enemies with Vulnerability on Hit; life, accuracy | Warlord |
| Animate Weapon of Ranged Arms Necromancer (2.9%) | Wand (87%), shield, ring | Convoking Wand, Fossilised Spirit Shield, Bone Ring | +1 minion gems, minion damage, minion attack/cast speed | Often fractured minion damage |
| Raise Spectre Necromancer (2.7%) | Boots (94%) | Warlock Boots | +2 to level of Raise Spectre gems; ES, movement speed | Elder rolls +1; +2 needs the Maven (no magic +2 bases) |
| Same | Wand (88%) | Convoking Wand | +1 minion gems, +1 spell gems, minion damage; bench "Trigger a Socketed Spell" | Often fractured minion damage |
| Storm Burst Hierophant (2.7%) | Gloves (98%), shield (97%) | Titan or Martyr Gloves; shield | Lightning Exposure on hit; +1 totems, spell block | Eldritch; Shaper shield |
| Aurabots and pure-ES builds (share not measured) | Body armour | Twilight Regalia (3.25 base, highest base ES; top % ES tier needs item level 86) | Increased effect of Non-Curse Auras; +1 to Level of Socketed Skill Gems or Support Gems; explode on kill (clear chests) | Aura effect: Redeemer. Skill gems: Shaper or Warlord. Support gems: Elder or Redeemer. Explode: Crusader |

Not decoded: Ethereal Knives Elementalist (about 3%, mostly uniques and magic-find gear) and
Luminary (about 6% of characters).

## Crafting patterns that fit "buy the key mod, then finish"

- **Awakener's Orb merge of two magic bases.** Each base has exactly one influenced mod, the one
  you want, so both carry over (see [influence.md](../currency/influence.md)). The other mods are
  rerolled at random. Pre-rolled magic bases are often scarce on trade. Rolling your own with
  Alteration and Augmentation on a cheap influenced base is usually much cheaper than buying them,
  because influenced bases at item level 84–86 cost little.
- **Buy the finished pair, add the bench mod.** Buy a rare that already has the build's key
  mods and an open slot, then add the bench mod buyers filter for (life on RF helmets, movement
  speed on boots). This pays only when the market prices the bench mod in. Check the sale search
  with and without it.
- **Buy magic with the key mod, Regal Orb, then bench.** Works when the key mod alone sets the
  value, as with +1 minion gem wands and +1 totem shields. The Regal Orb's random mod is upside or
  filler. Check the finished sale first: on 2026-11-30 both of those sold for less than, or about
  the same as, the magic base (see docs/starter-recipes.md).
- **Eldritch implicits** (gloves, helmets) start from implicits, not one explicit mod, so they
  don't fit this pattern. See [eldritch.md](../currency/eldritch.md).

## Mechanics notes found in this research

- On RF helmets, "Nearby Enemies have -9% to Fire Resistance" is a Warlord suffix (item level
  85). The 3.30 RF guides don't target it; they build Elder and Shaper helmets.
- The Pohx 3.30 RF notes (pohx.net crafts, 2026-11-13) say the bench "Suffixes Cannot Be
  Changed" lock (4 Divine Orbs and 4 Blessed Orbs in the bench data) may or may not be cheaper than three Wild Bristle Matrons. They also
  say the recombinator route was weakened in 3.30.
- Twilight Regalia can't roll spell suppression (it is a pure Intelligence base).

## Sources

- https://poe.ninja/poe1/builds/covens (public page, read 2026-11-30)
- https://pohx.net/crafts/elder-rf-helmet/ and https://pohx.net/crafts/advanced-endgame-rf-helmet/ (3.30)
- https://www.poewiki.net/wiki/Twilight_Regalia
- https://www.exiledbench.com/blog/explode-chest-crafting-guide (3.30)
- https://mobalytics.gg/poe/builds/pohx-righteous-fire-chieftain (3.30, updated 2026-11-13)
