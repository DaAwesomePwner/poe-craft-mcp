# Eldritch crafting: Embers, Ichors and the eldritch orbs

Eldritch implicits are the alternative to influence for helmets, gloves, boots and body armour.
They work on **fractured** bases, which influence can't. Source: poewiki (3.30), Maxroll's
eldritch guide.

## Implicits

- **Searing Exarch** implicits come from **Eldritch Embers**; **Eater of Worlds** implicits from
  **Eldritch Ichors**. An item can hold one of each.
- Applying one replaces the item's base implicits (except the other horror's eldritch implicit).
  Best on bases with no useful implicit, or fractured bases.
- Tiers: Lesser < Greater < Grand < Exceptional (T4) < Exquisite (T5) < Perfect (T6).
  Embers/Ichors give T1–T4; **Exceptional** ones drop only from the Searing Exarch / Eater of
  Worlds. T5 and T6 come only from the **Orb of Conflict**.
- Lesser ones drop widely; Greater and above from Exarch/Eater-influenced maps and the bosses.
- Amulets get eldritch implicits only through special sources; treat them as armour-only.

## Dominance

The horror with the **higher-tier** implicit is dominant. With only one eldritch implicit, that
horror is dominant. **Equal tiers: neither is dominant, and the eldritch orbs can't be used.**

| Orb | Exarch dominant | Eater dominant |
| --- | --- | --- |
| Eldritch Exalted Orb | adds a **prefix** | adds a **suffix** |
| Eldritch Chaos Orb | rerolls only the **prefixes** | rerolls only the **suffixes** |
| Eldritch Orb of Annulment | removes a **prefix** | removes a **suffix** |

Exalt and Chaos need a rare; Annulment also works on magic items. Fractured mods can't be
removed. The affix count on the rerolled side isn't preserved (3.17.2). They drop at area level
78+ from Exarch/Eater monsters and the horror bosses. In 3.30 "Cannot roll Attack/Caster" no
longer stops the Eldritch Annulment either.

These are **side-targeted** versions of Exalt, Chaos and Annul: the core reason eldritch crafting
is strong. Prices are low (an Eldritch Exalt about 1.7 c on 2026-11-28).

## Orb of Conflict

- Needs both an Exarch and an Eater implicit. Raises one by a tier and lowers the other; a Lesser
  implicit that is lowered is removed.
- **Odds:** 50% at equal tiers, about 11 percentage points less per tier of difference for the
  higher side *(community testing)*. Example: a 5/3 item has about 28% to become 6/2.
- Drops from the Maven and her invitations.
- **Strategy:** roll your wanted implicit with an Exceptional and the other at a lower tier, take
  an imprint if possible, then Conflict. From 4/4: one win (50%) gives 5/3, a second (~28%) 6/2,
  so about 14% per two-orb sequence; budget roughly 10 Conflicts per Perfect implicit with resets
  *(estimate)*.

## Interaction with influence

- No influence exalt works on eldritch items, and no eldritch currency works on influenced items.
- Eldritch items **can** be fractured. The Fracturing Orb works on items with eldritch implicits.

## The standard eldritch armour craft

1. Start from a fractured base (e.g. a body armour with fractured T1 life or ES), or fracture a
   good 4-mod rare yourself (1/4 per Fracturing Orb).
2. Apply a **cheap** implicit to make the side you're working on dominant (Lesser/Greater Ember
   for prefixes).
3. Block with the bench (e.g. craft the life prefix you don't want rolled), Eldritch Exalt for the
   prefix you want; on a miss, remove the craft and Eldritch Annul. Repeat.
4. Swap dominance (an Ichor stronger than the Ember) and do the same on suffixes.
5. Finish with Exceptional Ember/Ichor implicits, then Orb of Conflict toward T5/T6. Blessed Orbs
   perfect the implicit values.

Because Embers and Ichors replace only their own horror's implicit, the implicit work at the end
never touches the explicit mods.

## Example: eldritch-implicit ES body armour (outline)

1. Vaal Regalia with fractured energy shield.
2. Grand Eldritch Ember (Exarch dominant).
3. Bench "+X to maximum Life" to block it, Eldritch Exalt for an ES prefix; on a miss, remove the
   craft, Eldritch Annul, repeat.
4. Ichor stronger than the Ember → Eater dominant → work suffixes the same way.
5. Exceptional implicits, then Conflict.

Price the Exalts, Annuls, Embers, Ichors and Conflicts with `get_prices("Currency", [...])`,
and the base with `get_base_price` or a trade search.
