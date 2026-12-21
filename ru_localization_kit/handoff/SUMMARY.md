# Russian localization for Daughters of Lust 0.21.1

The comparison covers the original import 152fd9e through the packaged revision. The mod descriptor targets CK3 1.21.*. See BUILD.txt in the notes archive for the packaged revision.

## Russian changes

- Rebuilt the Russian files around the English keys. Restored missing text across events, decisions, bookmarks, tooltips, names and the encyclopedia. Preserved Russian-only entries separately for review.
- Repaired dynamic names, conditional text, links, formatting, spacing and Russian grammatical endings. Standardized recurring terms and distinguished faith names, followers and titles.
- Checked selected descriptions against game logic. For example, the advanced holy-site requirement now says 30, while the ordinary one remains 15.

The snapshot has 18,465 distinct English keys and 18,551 Russian keys. All English keys are represented. Of those, 2,147 were absent from the imported Russian key set and 4,266 existing keys now have values different from every imported Russian variant. These are key comparisons, not counts of newly translated sentences. The 86 extra keys in dol_legacy_l_russian.yml include three Russian fallback names for Maromil holy orders referenced only in scripts.

## Integration

DOL-Russian.zip contains 121 regular Russian YAML files and two Russian overrides. Back up your work and compare against a clean copy of the same version. Review obsolete-paths.txt against your current tree and retire only superseded files from the old import. Preserve independent edits. Extract at the mod root, beside descriptor.mod. Keep the replace directory separate. Never install the notes archive as a mod.

No English localization, gameplay files, other languages or assets were changed. The repository also contains translation tools, tests, terminology notes and documentation. These stay outside the game archive. A Windows desktop.ini from the old import is omitted.

## Validation and remaining work

23 automated tests passed. Strict structural, token, markup balance and spacing checks passed. The review queue contains 0 faith-name pairs, 163 Latin-script notices and 2 script notices. Some foreign spellings are intentional. Key coverage does not guarantee every branch renders correctly.

In-game checks pending: try both genders after changing clergy rules, compare the two holy-site requirements, open conditional event text and check faith headings and adjective endings. Confirm the intended English variants listed in ENGLISH_AND_SCRIPT_NOTES.md before updating any source files.

A Russian in-game screenshot showed “are” in the patron nickname tooltip. Eight nickname descriptions and ten event strings were rewritten to avoid English auxiliary verbs. The English source and game scripts are unchanged. Retest the nickname for the player and another character.

Sixteen Russian mastery tooltips use inflected Concept captions. All link targets and scripted level thresholds were retained. Check the conversion tooltip and its links in game.
