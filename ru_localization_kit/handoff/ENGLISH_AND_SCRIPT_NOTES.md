# Source review for Daughters of Lust 0.21.1

These are suggestions for the author. The delivered patch changes zero English files and zero game scripts. Locations below refer to the reviewed source snapshot. Search by key if lines have moved.

## English text and references

| File under localization/english | Key | Observation and proposed action |
|---|---|---|
| major_formations/cdol_eden_struggle_l_english.yml, line 398 | cdol_major_decisions.0063.opening | The value is a bare key. Use `$cdol_major_decisions.0083.opening$` to reuse the greeting at line 387. The event references the 0063 key in events/cdol_major_decisions_events.txt, line 1751. |
| cdol_outerworld_offmap_l_english.yml, line 232 | OUTERWORLD_PHASE_DUSK_STABLE | Change the forecast destination from `$OUTERWORLD_PHASE_DAWN$` to `$OUTERWORLD_PHASE_STABLE$`. Keep the initial DUSK label and the progress widgets. The selector in common/customizable_localization/cdol_outerworld_custom_loc.txt, line 295, checks that STABLE leads or ties both other forecasts. |
| cdol_game_concepts_l_english.yml, line 124 | game_concept_dol_expedition_desc | The fixed five-year interval disagrees with dol_expedition_cooldown_months in common/script_values/dol_reliquary_values.txt. Suggested wording: “By default, you can revisit the same site after 30 months. The cooldown depends on your game rules.” Also change “explore and Expedition Site” to “explore an Expedition Site”. |
| religion/cdol_religion_l_english.yml, lines 281 and 416 | cdol_khadimiyya_desc and cdol_siddiqa_desc | The Khadimiyya comparison names the Siddiqiyy on both sides. Suggested text: “The Khadimists share some beliefs with their Sunni counterparts, the Siddiqs, but the two traditions are distinct.” In the Siddiqa entry, use “Khadimists” for the counterpart. Its alignment is configurable, so avoid implying it is always Shi'a. Check the three options in common/game_rules/cdol_game_rules.txt and common/on_action/dol_timed_on_action.txt, lines 102–113. |

The Russian texts already account for the greeting, forecast and cooldown. The two religious descriptions distinguish the groups. Russian terminology is now consistent across the faiths, the travel event and the three alignment options.

## Duplicate definitions to confirm

There are 12 repeated English keys across the regular and replace directories. Three have differing values. The Russian build prioritizes replace, then the first definition in file and line order. This is a build policy, not a claim about engine precedence.

- `cdol_restore_hermaphroditus_oracle_decision_tooltip` in cdol_bookmarks_l_english.yml, lines 420 and 513. One describes restoration, the other an event chain. Check the intended caller and split the key if both meanings are needed.
- `artifact_cdol_horn_powder` in event_localization/cdol_artifact_events_l_english.yml, lines 56 and 252. Check whether the shorter “Dust” belongs to a different artifact.
- `max_seduce_schemes_add` in carnm_modifiers_l_english.yml, line 3, and dol_ntls_l_english.yml, line 427. Only the second definition uses `GetTypeName|E`. Check the link formatting in the modifier tooltip and keep one definition.

Both copies of `carnd_xuansu_desc` currently match exactly. If you edit the description, keep religion/carnd_dol_taoism_xuansu_l_english.yml (line 7) and localization/replace/english/carnd_madeleinist_l_english.yml (line 19) in sync.

## Script proposal

See LILITHISM_HEAD_TITLES.md for a small change that would let translators distinguish male and female holders. The Russian package currently uses the feminine form for the shared title. A male head after reform may receive the wrong form. No behavior changes are included.

## Maromil holy orders

The three names in `common/religion/faith_types/carnd_lilith_faiths.txt` (lines 720–722) have no matching definitions in the supplied mod localization. The Russian maintainer also searched the installed CK3 localization without finding them. External mods might supply these keys. Please check the intended load order by founding a Maromil holy order and inspecting its name.

If no dependency provides them, add these suggested entries under the existing English header in `localization/english/religion/cdol_religion_l_english.yml`.

```yaml
  holy_order_sisterhood_of_the_holy_sepulchre: "Sisterhood of the Holy Sepulchre"
  holy_order_knights_of_the_first_matrirchate: "Knights of the First Matriarchate"
  holy_order_order_of_the_magdelene: "Order of Mary Magdalene"
```

The identifiers deliberately retain the script spellings `matrirchate` and `magdelene`. Correcting only the localization identifiers would break the lookup. If you rename them, update all references and language files together. The Russian package supplies fallback entries in dol_legacy_l_russian.yml. The order names are inferred from the identifiers and need author confirmation.

## Doctrine review for Children of Hermaphroditus

In `common/religion/faith_types/carnd_lilith_pagan_faiths.txt`, the same `cdol_hermaphrodite` block lists both `doctrine_gender_equal` (line 518) and `doctrine_gender_female_dominated` (line 531). The rite in `common/religion/rite_types/carnd_lilith_pagan_rites.txt` uses female dominance. Please confirm the intended doctrine and check the faith screen in a new game before removing either entry. The effective value has not been verified in game. No scripts were edited.

The Russian description of Futanari interprets the union of both principles as female independence even in procreation. This is a narrative adaptation. The shared key cdol_wandering_oracle_title (“Pythia of Unity” in Russian) serves both ReligiousHeadName and the female holder rule in common/flavorization/cdol_flavorization.txt. Check the wandering character before restoration and the head after restoration. If distinct titles are intended, give the holder rule a separate localization key. The faith also uses dualism_religious_head_title_name independently of d_hermaphroditus. Check both title displays.
