"""Small end-to-end tests, with no writes to the mod."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent


class KitTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.en = self.root / 'localization/english/events/test_l_english.yml'
        self.ru = self.root / 'localization/russian/events/test_l_russian.yml'
        self.old = self.root / 'localization/russian/old_l_russian.yml'
        self.en.parent.mkdir(parents=True)
        self.old.parent.mkdir(parents=True)
        self.en.write_text('l_english:\n  name: "One"\n  new: "$X$ test"\n', encoding='utf-8-sig')
        self.old.write_text('l_russian:\n  name: "Один"\n  extra: "Два"\n', encoding='utf-8-sig')

    def tool(self, name, *args, fail=False):
        result = subprocess.run([sys.executable, '-I', TOOLS / (name + '.py'), *args],
                                cwd=self.root, capture_output=True)
        self.assertEqual(result.returncode != 0, fail, result.stderr + result.stdout)

    def test_faith_forms(self):
        sys.path.insert(0, str(TOOLS))
        self.addCleanup(sys.path.pop, 0)
        from check import faith_warnings
        en = {k: (None, 1, k) for k in ('a', 'a_adj', 'a_adherent', 'd_x', 'd_x_adj')}
        ru = {k: [row] for k, row in en.items()}
        ru['a'][0] = (None, 1, 'Фрейянск')
        ru['a_adj'][0] = (None, 1, 'Избранники Фрейи')
        self.assertEqual(list(faith_warnings(en, ru)), [])
        ru['a'], ru['a_adj'] = ru['a_adj'], ru['a']
        self.assertEqual(list(faith_warnings(en, ru)), [('a', 'Избранники Фрейи', 'Фрейянск')])

    def test_futanari_labels(self):
        sys.path.insert(0, str(TOOLS))
        self.addCleanup(sys.path.pop, 0)
        from common import expected_tokens, toks
        label = "[GetFaithByKey('cdol_hermaphrodite').GetNameNoTooltip]"
        original = label + label
        self.assertEqual(expected_tokens('cdol_start_scenario.1169.desc', original),
                         toks(original.replace('GetName', 'GetAdjective')))
        self.assertEqual(expected_tokens('other', original), toks(original))

    def test_patron_nickname_grammar(self):
        sys.path.insert(0, str(TOOLS))
        self.addCleanup(sys.path.pop, 0)
        from common import expected_tokens, toks
        key = 'nick_cdol_the_daughter_of_patron_desc'
        name = '[CHARACTER.GetShortUINameNoTooltipNoFormat|U]'
        patron = "[CHARACTER.Custom('CdolSuccubusPatron')|U]"
        child = "[CHARACTER.Custom('GetDaughterSon')|U]"
        verb = '[CharAreIs(CHARACTER)]'
        source = '[CHARACTER.GetShortUINamePossessiveNoTooltipNoFormat]' + name + verb + patron
        required = expected_tokens(key, source)
        self.assertEqual(required, toks(name + child + patron))
        self.assertNotEqual(required, toks(name + child + patron + verb))
        self.assertNotEqual(required, toks(name + child))
        self.assertEqual(expected_tokens('other', source), toks(source))

    def test_mastery_tooltip_links(self):
        sys.path.insert(0, str(TOOLS))
        self.addCleanup(sys.path.pop, 0)
        from common import expected_tokens, toks
        key = 'game_concept_cdol_succubus_conversion_interaction_desc'
        level = "[EmptyScope.ScriptValue('cdol_succubus_conversion_succubus_mastery_level')|0]"
        original = '[cdol_succubus|E] [character|E] ' + level
        translated = "[Concept('cdol_succubus','суккубу')|E] [Concept('character','женщину')|E] " + level
        self.assertEqual(expected_tokens(key, original), toks(translated))
        self.assertNotEqual(expected_tokens(key, original), toks(translated.replace(level, '100')))
        self.assertEqual(expected_tokens('other', original), toks(original))

    def test_pagan_forms(self):
        sys.path.insert(0, str(TOOLS))
        self.addCleanup(sys.path.pop, 0)
        from common import expected_tokens, toks
        for suffix in ('', '_adj', '_adherent', '_adherent_plural', '_desc'):
            key = 'carnd_lilith_pagan_religion' + suffix
            original = 'Pagan $carnd_lilith_religion' + suffix + '$'
            self.assertEqual(expected_tokens(key, original), toks(''))
            self.assertEqual(expected_tokens('other', original), toks(original))
            changed = original + ' [faith|E]'
            self.assertEqual(expected_tokens(key, changed), toks(changed))

    def test_religion_opinion_label(self):
        sys.path.insert(0, str(TOOLS))
        self.addCleanup(sys.path.pop, 0)
        from common import expected_tokens, toks
        for religion in ('dol_lilith_dharmic_religion', 'carnd_lilith_sinitic_religion'):
            original = f'${religion}$ [opinion|E]'
            label = f'[opinion|E] последователей религии «${religion}_adj$»'
            self.assertEqual(expected_tokens(religion + '_opinion', original), toks(label))
            self.assertEqual(expected_tokens('other', original), toks(original))

    def test_faith_label_scope(self):
        sys.path.insert(0, str(TOOLS))
        self.addCleanup(sys.path.pop, 0)
        from common import expected_tokens, toks
        key = 'dol_valfreya_unite_freyja_and_lilith_decision_desc'
        label = "[GetFaithByKey('dol_valfreya').GetNameNoTooltip]"
        other = "[GetFaithByKey('other').GetName]"
        self.assertEqual(expected_tokens(key, label + other),
                         toks(label.replace('GetName', 'GetAdjective') + other))
        self.assertEqual(expected_tokens('other', label), toks(label))

    def test_dusk_forecast(self):
        sys.path.insert(0, str(TOOLS))
        self.addCleanup(sys.path.pop, 0)
        from common import expected_tokens, toks
        key = 'OUTERWORLD_PHASE_DUSK_STABLE'
        original = '$OUTERWORLD_PHASE_DUSK$ complete return to a #bold $OUTERWORLD_PHASE_DAWN$#! state.'
        fixed = original.replace('_DAWN$', '_STABLE$')
        self.assertEqual(expected_tokens(key, original), toks(fixed))
        self.assertEqual(expected_tokens(key, fixed), toks(fixed))
        self.assertEqual(expected_tokens('OUTERWORLD_PHASE_DUSK_DAWN', original), toks(original))
        self.assertEqual(expected_tokens(key, '$OUTERWORLD_PHASE_DAWN$'), toks('$OUTERWORLD_PHASE_DAWN$'))

    def test_counter_endings(self):
        sys.path.insert(0, str(TOOLS))
        self.addCleanup(sys.path.pop, 0)
        from common import expected_tokens, toks
        suffix = "[SelectLocalization(GreaterThanOrEqualTo_CFixedPoint('(CFixedPoint)$VALUE|q$', '(CFixedPoint)2'),'s','')]"
        en = 'Gain $VALUE|+0$ [dol_expedition_turn_i] #E Turn' + suffix + '#!'
        ru = '#E Получено ходов#! [dol_expedition_turn_i] $VALUE|+0$'
        self.assertEqual(expected_tokens('GAIN_MOVE', en), toks(ru))
        self.assertEqual(expected_tokens('OTHER', en), toks(en))
        changed = en.replace("'s'", "'new_key'")
        self.assertEqual(expected_tokens('GAIN_MOVE', changed), toks(changed))
        self.assertNotEqual(expected_tokens('GAIN_MOVE', en), toks(ru.replace('$VALUE|+0$', '')))

    def test_display_labels(self):
        sys.path.insert(0, str(TOOLS))
        self.addCleanup(sys.path.pop, 0)
        from common import expected_tokens, toks
        phase = "[Glossary('Stable','OUTERWORLD_PHASE_STABLE_TOOLTIP')]"
        sort = "[Select_CString( GetGlobalVariable('cdol_finder_sort_by_ascending').IsSet, 'Ascending', 'Descending' )]"
        for key, original, localized, selector in [
            ('game_concept_cdol_outerworld_desc', phase, phase.replace('Stable', 'Стабильность'), 'STABLE_TOOLTIP'),
            ('CURRENT_SORT', sort, sort.replace('Ascending', 'по возрастанию').replace('Descending', 'по убыванию'), 'IsSet'),
        ]:
            self.assertEqual(expected_tokens(key, original), toks(localized))
            self.assertEqual(expected_tokens('other', original), toks(original))
            changed = original.replace(selector, 'other')
            self.assertEqual(expected_tokens(key, changed), toks(changed))
            self.assertNotEqual(expected_tokens(key, original), toks(localized.replace(selector, 'other')))

    def test_event_labels(self):
        import re
        sys.path.insert(0, str(TOOLS))
        self.addCleanup(sys.path.pop, 0)
        from common import EVENT_LABELS, expected_tokens, toks
        for key, calls in EVENT_LABELS.items():
            for source, translated in calls.items():
                with self.subTest(key=key, source=source):
                    self.assertEqual(expected_tokens(key, source), toks(translated))
                    self.assertEqual(expected_tokens('other', source), toks(source))
                    # Only quoted display strings may change, never script names.
                    static = lambda s: re.sub(r"(?<!Custom\()'[^']*'", "''", s)
                    self.assertEqual(static(source), static(translated))
                    if source.startswith('[Glossary('):
                        self.assertEqual(source.split(',', 1)[1], translated.split(',', 1)[1])
                    changed = source.replace('IsFemale', 'IsMale')
                    if source.startswith('[Glossary('):
                        changed = source.split(',', 1)[0] + ", 'OTHER_KEY' )]"
                    if source.startswith('[AddTextIf('):
                        changed = source.replace('IsFakeDlc', 'OtherFlag')
                    self.assertNotEqual(changed, source)
                    self.assertEqual(expected_tokens(key, changed), toks(changed))

    def test_counter_warning_and_horns(self):
        sys.path.insert(0, str(TOOLS))
        self.addCleanup(sys.path.pop, 0)
        from common import expected_tokens, toks
        counter = "[EmptyScope.ScriptValue('cdol_total_achievements')|0]/13"
        for key in ('cdol_achievements_total_desc', 'cdol_achievements_view_decision_type_gui'):
            fixed = '#bold Title#! ' + counter
            self.assertEqual(expected_tokens(key, fixed + '#!'), toks(fixed))
            self.assertEqual(expected_tokens(key, fixed), toks(fixed))
        for key, old, fixed in [
            ('action_CDOL_pending_spatioquake_click', '#P Click', '#P Click#!'),
            ('cdol_mirror_horns_option_desc', r'Grow\N\N#italic Tip#!', r'Grow\n\n#italic Tip#!'),
        ]:
            self.assertEqual(expected_tokens(key, old), toks(fixed))
            self.assertEqual(expected_tokens(key, fixed), toks(fixed))
            self.assertEqual(expected_tokens('other', old), toks(old))

    def test_reviewed_styles(self):
        sys.path.insert(0, str(TOOLS))
        self.addCleanup(sys.path.pop, 0)
        from common import repair_styles, style_errors
        self.assertEqual(style_errors('#! #emp text'), (['#emp'], [0]))
        self.assertEqual(style_errors("#P [Custom('#!')]#!"), ([], []))
        for key, raw, fixed in [
            ('cdol_pantheon_blessing_ausrine', '#baltic X', '#baltic X#!'),
            ('bookmark_cdol_cleopatra_desc', '#bold A#! B#!', '#bold A#! B'),
            ('rule_dol_succubus_artifact_availability', '#D A:# B', '#D A:#! B'),
            ('outerworld_request_marriage_action_tooltip', '#P A[SelectLocalization(x)]',
             '#P A#![SelectLocalization(x)]'),
            ('OUTERWORLD_PHASE_EPICUREAN_STABLE', r'#size:16 A\n\n[SelectLocalization(x)]',
             r'#size:16 A#!\n\n[SelectLocalization(x)]'),
            ('theravada_tanhankara_tooltip', '#emp (Preview [X])', '#emp (Preview [X])#!'),
        ]:
            with self.subTest(key=key):
                self.assertEqual(repair_styles(key, raw), fixed)
                self.assertEqual(repair_styles(key, fixed), fixed)
                self.assertEqual(repair_styles('unreviewed', raw), raw)
                self.assertEqual(style_errors(fixed), ([], []))

    def test_spacing(self):
        sys.path.insert(0, str(TOOLS))
        self.addCleanup(sys.path.pop, 0)
        from collections import Counter
        from spacing import gaps, candidates, mask
        self.assertEqual(list(gaps('Дом,сад')), [('PUNCT', 4)])
        self.assertEqual(list(gaps('Дом,[GetName]')), [('PUNCT', 4)])
        self.assertEqual(list(gaps('#emp Дом#!стоит')), [('AFTER', 10)])
        self.assertEqual(list(gaps(r"н.э. 1,5 #P 3#!\n[Select_CString( X, 'а,б', 'в' )]")), [])
        self.assertEqual(len(mask('$KEY$')), 5)
        words = Counter({'дом': 10, 'стоит': 5, 'домстоит': 1})
        self.assertEqual(list(candidates(words, {'дом', 'стоит'}.__contains__)),
                         [('домстоит', 3, 10, 5)])

    def test_compound_styles(self):
        sys.path.insert(0, str(TOOLS))
        self.addCleanup(sys.path.pop, 0)
        from common import toks
        self.assertNotEqual(toks('#emp;I;medium_glow you#!'), toks('#emp;I;medium_glowyou#!'))
        self.assertNotEqual(toks('#hindu;bold Hindu#!'), toks('#hindu;индуистский#!'))
        self.assertEqual(toks('#size:20;bold Title#!'), toks('#size:20;bold Заголовок#!'))
        self.assertNotEqual(toks('#size:20 Heading#!'), toks('#size:21 Heading#!'))

    def test_sorceress_track(self):
        sys.path.insert(0, str(TOOLS))
        self.addCleanup(sys.path.pop, 0)
        from common import expected_tokens, toks
        key = 'trait_track_cdol_sorceress_desc'
        old = '$trait_track_cdol_temptress$ [trait_level_track_xp|E]'
        fixed = old.replace('temptress', 'sorceress')
        self.assertEqual(expected_tokens(key, old), toks(fixed))
        self.assertEqual(expected_tokens(key, fixed), toks(fixed))
        self.assertEqual(expected_tokens('trait_track_cdol_temptress_desc', old), toks(old))

    def test_unmatched_event_closers(self):
        sys.path.insert(0, str(TOOLS))
        self.addCleanup(sys.path.pop, 0)
        from common import expected_tokens, toks, _EXTRA_CLOSERS
        for key, fragment in _EXTRA_CLOSERS.items():
            source = fragment + ' text#!'
            corrected = source.replace('#!', '', 1)
            self.assertEqual(expected_tokens(key, source), toks(corrected))
            self.assertEqual(expected_tokens(key, corrected), toks(corrected))
            self.assertEqual(expected_tokens('other', source), toks(source))
            balanced = '#bold ' + source
            self.assertEqual(expected_tokens(key, balanced), toks(balanced))

    def test_roundtrip(self):
        self.tool('rebuild')
        self.assertTrue(self.old.exists())
        self.tool('rebuild', '--write')
        self.assertFalse(self.old.exists())
        original = self.ru.read_bytes()
        self.assertIn('Один', original.decode('utf-8-sig'))
        self.assertIn('Два', (self.ru.parents[1] / 'dol_legacy_l_russian.yml').read_text(encoding='utf8'))
        self.tool('rebuild', '--write')
        self.assertEqual(original, self.ru.read_bytes())
        self.tool('make_chunks')
        tr = self.root / 'work/tr00.txt'
        tr.write_text('0 Проверка\n', encoding='utf8')
        self.tool('apply', '--write', fail=True)
        self.assertEqual(original, self.ru.read_bytes())
        tr.write_text('0 $X$ проверка\n', encoding='utf8')
        self.tool('apply', '--write')
        self.assertIn('$X$ проверка', self.ru.read_text(encoding='utf8'))
        self.tool('check', '--strict')

    def test_name_switch(self):
        path = self.en.parent / 'cdol_pantheon_l_english.yml'
        selector = "SelectLocalization( GetVariableSystem.Exists('cdol_pantheon_futhark_toggle'), 'odin_runic', 'odin_latin')"
        path.write_text(f'l_english:\n  odin: "{selector}"\n  odin_runic: "ᚮᚦᛂᚾ"\n  odin_latin: "Odin"\n',
                        encoding='utf-8-sig')
        self.tool('rebuild', '--write')
        self.tool('rebuild')
        todo = (self.root / 'todo.json').read_text(encoding='utf8')
        self.assertIn('"odin_latin"', todo)
        self.assertNotIn('"odin_runic"', todo)
        self.assertNotIn('"odin"', todo)
        self.tool('check')
        ru = self.ru.parent / 'cdol_pantheon_l_russian.yml'
        ru.write_text(ru.read_text(encoding='utf-8-sig').replace(selector, 'Один'),
                      encoding='utf-8-sig')
        self.tool('check', fail=True)
        self.tool('rebuild')
        self.assertIn('restore_original', (self.root / 'todo.json').read_text(encoding='utf8'))

    def test_house_color(self):
        tag = '#color:{0.27,0.58,0.35};bold'
        self.en.write_text(f'l_english:\n  house: "{tag} Zoryushka#!"\n', encoding='utf-8-sig')
        self.tool('rebuild', '--write')
        text = self.ru.read_text(encoding='utf-8-sig').replace('Zoryushka', 'Зорюшка')
        self.ru.write_text(text, encoding='utf-8-sig')
        self.tool('check', '--strict')
        for bad in (text.replace('0.27', '0.72'), text.replace(';bold', '')):
            self.ru.write_text(bad, encoding='utf-8-sig')
            self.tool('check', '--strict', fail=True)

    def test_fox_article(self):
        key = 'dol_ntls_fox_spirit_patron_article'
        token = ("[AddLocalizationIf(EqualTo_string( GetPlayer.Custom('CdolFoxSpiritPatron'), "
                 "'$dol_ntls_fox_spirit_patron|q$' ),'the ')]")
        self.en.write_text(f'l_english:\n  {key}: "{token}"\n', encoding='utf-8-sig')
        self.tool('rebuild', '--write')
        self.tool('make_chunks')
        tr = self.root / 'work/tr00.txt'
        ru = token.replace("'the '", "''")
        for bad in (token, ru.replace('GetPlayer', 'Other'), 'Богиня-лиса'):
            tr.write_text('0 ' + bad, encoding='utf8')
            self.tool('apply', '--write', fail=True)
        tr.write_text('0 ' + ru, encoding='utf8')
        self.tool('apply', '--write')
        self.tool('check', '--strict')

    def test_reviewed_original_and_concept(self):
        title = 'setting_cdol_expedition_site_locs_setting_ate'
        token = "[Concept('dol_expedition','Expedition Sites')|E]"
        self.en.write_text(f'l_english:\n  {title}: "After The End"\n  sites: "{token}"\n',
                           encoding='utf-8-sig')
        self.tool('rebuild', '--write')
        self.tool('rebuild')
        todo = self.root / 'todo.json'
        self.assertNotIn(title, todo.read_text(encoding='utf8'))
        self.tool('check', '--strict', fail=True)
        text = self.ru.read_text(encoding='utf-8-sig').replace('Expedition Sites', 'Места экспедиций')
        self.ru.write_text(text, encoding='utf-8-sig')
        self.tool('check', '--strict')
        for bad in (text.replace('dol_expedition', 'other'), text.replace('|E', '|N')):
            self.ru.write_text(bad, encoding='utf-8-sig')
            self.tool('check', '--strict', fail=True)
        for file in (self.en, self.ru):
            file.write_text(file.read_text(encoding='utf-8-sig').replace('After The End', 'New title'),
                            encoding='utf-8-sig')
        self.tool('rebuild')
        self.assertIn(title, todo.read_text(encoding='utf8'))

    def test_format(self):
        self.tool('rebuild', '--write')
        original = self.ru.read_bytes()
        for bad in [original[3:], original + b'  name: "repeat"\n', original + b'  broken\n']:
            self.ru.write_bytes(bad)
            self.tool('check', fail=True)


if __name__ == '__main__':
    unittest.main()
