"""CK3 localization shared by the DOL tools. Run from repository root."""
from collections import Counter, defaultdict
from pathlib import Path
import re
import json

ROOT = Path('localization')
EXTRA = ROOT / 'russian/dol_legacy_l_russian.yml'
LINE = re.compile(r'^(\s*([^#\s:]+):\s*\d*\s*")(.*)("\s*(?:#.*)?)$')
TOK = re.compile(r"\[[^\]]*\]|\$[^$\s]*\$|@\w+!|#color:\{[\d., ]+\}(?:;\w+)*|#\w+(?::\d+)?(?:;\w+(?::\d+)?)*|#!|\\n")
CYR = re.compile('[А-Яа-яЁё]')


def toks(s):
    return Counter(TOK.findall(s))


# Only standalone strings reviewed against their consumers. Never rebalance arbitrary fragments.
_STYLE_RULES = {
    key: rule for rule, keys in json.loads(
        Path(__file__).with_name('style_repairs.json').read_text(encoding='utf-8')
    ).items() for key in keys
}


def style_errors(text):
    """Return unclosed tags and offsets of closers without an opener, in display order."""
    stack, extra = [], []
    for match in TOK.finditer(text):
        token = match[0]
        if token == '#!':
            if stack:
                stack.pop()
            else:
                extra.append(match.start())
        elif token.startswith('#'):
            stack.append(token)
    return stack, extra


def repair_styles(key, text):
    rule = _STYLE_RULES.get(key)
    if not rule:
        return text
    stack, extra = style_errors(text)
    if rule == 'remove' and not stack and len(extra) == 1:
        pos = extra[0]
        return text[:pos] + text[pos + 2:]
    if extra or len(stack) != 1:
        return text
    if rule == 'brand':
        return text.replace(':# ', ':#! ', 1)
    if rule == 'preview' and stack == ['#emp'] and text.endswith('])'):
        return text + '#!'
    if rule == 'end':
        return text + '#!'
    if rule in ('before_condition', 'before_debug'):
        boundary = '[SelectLocalization('
        if rule == 'before_debug':
            boundary = r'\n\n' + boundary
        pos = text.find(boundary)
        if pos > 0 and style_errors(text[:pos]) == (stack, []):
            return text[:pos] + '#!' + text[pos:]
    return text


def files(lang):
    return sorted(p for sub in (ROOT / lang, ROOT / 'replace' / lang)
                  for p in sub.rglob('*.yml'))


def target(p):
    return Path(str(p).replace('english', 'russian'))


def parse(lang, migrate=False):
    data = defaultdict(list)
    errors = []
    paths = files(lang)
    if not paths:
        raise SystemExit('Missing localization: ' + lang)
    for p in paths:
        raw = p.read_bytes()
        if not raw.startswith(b'\xef\xbb\xbf') and not migrate:
            errors.append(f'BOM {p}')
        header = False
        for n, line in enumerate(raw.decode('utf-8-sig').splitlines(), 1):
            if not line.strip() or line.lstrip().startswith('#'):
                continue
            if re.fullmatch(rf'\s*l_{lang}:\s*(#.*)?', line) and not header:
                header = True
                continue
            m = LINE.match(line)
            if not m or not header:
                if migrate and p.name == 'dol_0.19_update_l_russian.yml' and line.strip() == 'Koreanic':
                    continue
                errors.append(f'SYNTAX {p}:{n}')
                continue
            data[m[2]].append((p, n, m[3]))
        if not header:
            errors.append(f'HEADER {p}')
    if not data:
        errors.append('No keys: ' + lang)
    if errors:
        raise SystemExit('\n'.join(errors))
    return data


def source():
    # Keep explicit overrides. Otherwise the first definition in sorted path order wins.
    return {k: max(rows, key=lambda x: 'replace' in x[0].parts)
            for k, rows in parse('english').items()}


def choose(k, rows, en):
    def score(row):
        p, n, v = row
        return (bool(CYR.search(v)), toks(v) == toks(en),
                'сушан' in v.lower(), 'untranslated' not in p.name)
    return max(rows, key=score)


def protected_names(en):
    """Get exact DOL native-name pairs from English selectors, never by suffix alone."""
    keys = set()
    for key, (path, _, text) in en.items():
        if path.name != 'cdol_pantheon_l_english.yml' or not text.startswith('SelectLocalization('):
            continue
        args = re.findall("'([^']+)'", text)
        if len(args) != 3:
            continue
        toggle, native, latin = args
        for switch, suffix in [('futhark', 'runic'), ('hanyu', 'hanyu'),
                               ('kanji', 'kanji'), ('hangul', 'hangul')]:
            if (toggle == f'cdol_pantheon_{switch}_toggle' and native == key + '_' + suffix
                    and latin == key + '_latin' and native in en and latin in en):
                keys.update((key, native))
    return keys


REVIEWED = json.loads(Path(__file__).with_name('reviewed_originals.json').read_text(encoding='utf8'))


def keep_original(key, text, protected):
    return key in protected or REVIEWED.get(key) == text or (key == 'COA_DESIGNER_CATEGORY_carnd'
                                and text == 'Cheri - Carnalitas Dei')


# Only the English noun ending is redundant after a fixed Russian counter label.
_VALUE_TEST = "GreaterThanOrEqualTo_CFixedPoint('(CFixedPoint)$VALUE|q$', '(CFixedPoint)2')"
_BOX_END = f"[SelectLocalization({_VALUE_TEST},'ies','y')]"
_MOVE_END = f"[SelectLocalization({_VALUE_TEST},'s','')]"
_ORDER_END = ("[SelectLocalization(GreaterThanOrEqualTo_CFixedPoint("
              "GetPlayer.MakeScope.Var('current_reliquary_order').GetValue, '(CFixedPoint)2'),'ies','y')]")
_COUNTER_ENDINGS = {
    **{f'{action}_{kind}{past}': ending
       for kind, ending in [('MOVE', _MOVE_END), ('RELIQUARY_BOX', _BOX_END)]
       for action in ['GAIN', 'LOSE'] for past in ['', '_PAST']},
    'dol_reliquary_open_reliquary_effect_mult': _ORDER_END,
}


PHASE_CAPTIONS = {
    'Epicurean': 'Эпикурейство', 'Stable': 'Стабильность',
    'Discord': 'Раздор', 'Strife': 'Междоусобица',
    'Eclipse': 'Затмение', 'Dusk': 'Сумерки',
    'Dawn': 'Рассвет', 'Bliss': 'Блаженство',
}


# Keys and calls are matched exactly, including scopes and conditions.
EVENT_LABELS = json.loads(Path(__file__).with_name('event_labels.json').read_text(encoding='utf-8'))


def display_labels(key, text):
    """Translate literal display text only in recognized calls."""
    if key == 'CURRENT_SORT':
        selector = "[Select_CString( GetGlobalVariable('cdol_finder_sort_by_ascending').IsSet, "
        text = text.replace(selector + "'Ascending', 'Descending' )]",
                            selector + "'по возрастанию', 'по убыванию' )]")
    if key == 'game_concept_cdol_outerworld_desc':
        for name, label in PHASE_CAPTIONS.items():
            tooltip = f'OUTERWORLD_PHASE_{name.upper()}_TOOLTIP'
            text = text.replace(f"[Glossary('{name}','{tooltip}')]",
                                f"[Glossary('{label}','{tooltip}')]")
    # The English Sorceress tooltip points to Temptress despite cdol_sorceress XP.
    if key == 'trait_track_cdol_sorceress_desc':
        text = text.replace('$trait_track_cdol_temptress$ [trait_level_track_xp|E]',
                            '$trait_track_cdol_sorceress$ [trait_level_track_xp|E]', 1)
    for original, translated in EVENT_LABELS.get(key, {}).items():
        text = text.replace(original, translated)
    return localize_labels(text)


# Original narrative/GUI text has one unmatched closer at these exact positions.
_EXTRA_CLOSERS = {
    'demon_generic_outcome.1001.desc': r'spoke.#!\n\n#N;bold',
    'djinn_outcome.1001.desc': r'before continuing.#!\n\n#N;bold',
    'yakshi_outcome.1001.desc': r'before continuing.#!\n\n#N;bold',
    'cdol_gui_sexual_power_tooltip': r"ScriptValue('cdol_gui_sexual_mastery')|V0]#!\n\n#P;italic",
}


# Only these labels use the standalone faith name in Russian.
_CLASSICAL_FAITH_LABELS = {
    'cdol_aspiration_reclaim_egypt_desc',
    'cdol_aspiration_reclaim_macedonia_desc',
    'cdol_aspiration_conquer_latium_desc',
    'cdol_aspiration_conquer_persia_desc',
    'cdol_eosphoros_or_hellenism_reason',
}

_FAITH_LABELS = {
    'cdol_religion_events.0001.desc': 'dol_maromil',
    'cdol_religion_events.0002.desc': 'carnd_madeleinist',
    'cdol_religion_events.0003.desc': 'cdol_khadimiyya',
    'cdol_serpentine_faith_reason': 'cdol_serpentine',
    'cdol_UMAYIST_COUNTIES_COUNTER_reason': 'cdol_tengri_umayism',
    'cdol_tengri_umayism_proclaimed_lilith': 'cdol_tengri_umayism',
    'doctrine_parameter_hostility_override_special_doctrine_cdol_steppe_tolerance': 'cdol_tengri_umayism',
    'dol_adopt_lilitya_shaktism_tooltip': 'cdol_lilitya_shaktism',
    'proximity_to_cdol_lilitya_shaktism_holy_site_req': 'cdol_lilitya_shaktism',
    'dol_is_liliyadharma_faith_or_offshoot': 'cdol_lilithachakra',
    'doctrine_parameter_hostility_override_special_doctrine_cdol_norse_tolerance': 'dol_valfreya',
    'dol_valfreya_religious_req_tt': 'dol_valfreya',
    'dol_valfreya_unite_freyja_and_lilith_decision_desc': 'dol_valfreya',
    'dol_valfreya_unite_freyja_and_lilith_decision_tooltip': 'dol_valfreya',
    'dol_valfreya_unite_freyja_and_lilith_decision_result_tt': 'dol_valfreya',
}


_FUTANARI_LABELS = {
    'cdol_aspiration_restore_hermaphroditus_desc': 3,
    'cdol_reignite_hermaphroditus_worship_holysite_decision_desc': 1,
    'cdol_reignite_hermaphroditus_worship_holysite_decision_tooltip': 1,
    'cdol_restore_hermaphroditus_oracle_decision_prov_count': 1,
    'cdol_restore_hermaphroditus_oracle_decision_ruler_count': 1,
    'cdol_children_of_hermaphrodite_wandering_oracle_scenario_config': 1,
    'cdol_start_scenario.1153.desc': 1,
    'cdol_start_scenario.1161.desc': 1,
    'cdol_start_scenario.1162.desc.salmakis': 1,
    'cdol_start_scenario.1169.desc': 2,
    'cdol_start_scenario.1169.a.tt': 1,
    'cdol_start_scenario.1172.desc': 2,
    'hermaphroditus_new_state_faith': 1,
    'cdol_start_scenario.1173.desc': 1,
    'cdol_start_scenario.1181.desc': 1,
    'cdol_start_scenario.1182.desc': 1,
    'cdol_start_scenario.1184.desc': 1,
    'cdol_start_scenario.1185.desc': 1,
    'cdol_start_scenario.1189.desc': 1,
    'cdol_attempt_conversion_of_local_ruler_interaction_desc': 2,
    'LilithHSPoi.2638.desc': 1,
}


# Reviewed Russian sentences omit English auxiliaries. Keep scope and count checks.
_RU_GRAMMAR = {
    'dol_ntls.0004.desc.standard': (['[CharYourHerHis(cdol_fox_public)]'], []),
    'dol_ntls.0004.t.exposed': (['[cdol_fox_public.GetShortUINamePossessive|U]'], ['[cdol_fox_public.GetShortUIName|U]']),
    'cdol_revelation.0001.desc.standard': (['[CharYourHerHis(cdol_succubus_public)]'], []),
    'cdol_revelation.0001.t.exposed': (['[cdol_succubus_public.GetShortUINamePossessive|U]'], ['[cdol_succubus_public.GetShortUIName|U]']),
    'cdol_revelation.0001.desc.start': (['[CharHaveHas(cdol_succubus_public)]', '[CharYouSheHe(cdol_succubus_public)]', '[CharAreIs(cdol_succubus_public)]'], []),
    'cdol_revelation.0001.desc.start.exposed': (['[CharHaveHas(secret_exposer)]'], []),
    'cdol_revelation.0001.desc.succubus': (['[CharHaveHas(cdol_succubus_public)]', '[CharYouSheHe(cdol_succubus_public)]', '[CharWereWas(cdol_succubus_public)]'], []),
    'cdol_revelation.0002.desc.start.neg': (['[CharHaveHas(cdol_succubus_public)]'], []),
    'cdol_revelation.0002.desc.start.pos': (['[CharHaveHas(cdol_succubus_public)]'], []),
    'cdol_revelation.0002.desc.succubus': (['[CharHaveHas(cdol_succubus_public)]'], []),
    'cdol_suspicion.0702.desc': (['[CharAreIs(ROOT)]'], []),
    'dol_ntls.0004.desc.start': (['[CharHaveHas(cdol_fox_public)]', '[CharYouSheHe(cdol_fox_public)]', '[CharAreIs(cdol_fox_public)]'], []),
    'dol_ntls.0004.desc.start.exposed': (['[CharHaveHas(secret_exposer)]'], []),
    'dol_ntls.0004.desc.succubus': (['[CharHaveHas(cdol_fox_public)]', '[CharYouSheHe(cdol_fox_public)]', '[CharWereWas(cdol_fox_public)]'], []),
    'nick_cdol_the_changeling_desc': (['[CharAreIs(CHARACTER)]', '[CHARACTER.GetHerHis]'], []),
    'nick_cdol_the_daughter_of_patron_desc': (['[CHARACTER.GetShortUINamePossessiveNoTooltipNoFormat]', '[CharAreIs(CHARACTER)]'], ["[CHARACTER.Custom('GetDaughterSon')|U]"]),
    'nick_cdol_the_queen_of_succubi_desc': (['[CharAreIs(CHARACTER)]'], []),
    'nick_cdol_the_reincarnation_of_patron_desc': (['[CHARACTER.GetShortUINamePossessiveNoTooltipNoFormat]', '[CHARACTER.GetSheHe]', '[CharAreIs(CHARACTER)]'], ['[CHARACTER.GetShortUINameNoTooltipNoFormat|U]']),
    'nick_cdol_the_succubus_desc': (['[CharAreIs(CHARACTER)]'], []),
    'nick_cdol_the_succubus_of_location_desc': (['[CharAreIs(CHARACTER)]'], []),
    'nick_cdol_the_yakshirani_desc': (['[CharAreIs(CHARACTER)]'], []),
    'nick_mother_of_demons_desc': (['[CHARACTER.GetShortUINameNoTooltipNoFormat]', '[CharAreIs(CHARACTER)]'], ['[CHARACTER.GetShortUINameNoTooltipNoFormat|U]']),
}


# CK3 Concept captions inflect the displayed Russian label while retaining the link.
_MASTERY_CAPTIONS = {
    'cdol_succubus': 'суккубу',
    'cdol_succubus_mastery_level': 'уровень мастерства',
    'character_interaction': 'взаимодействие',
}
_MASTERY_ACTIONS = {
    'game_concept_cdol_alter_sexuality_interaction_desc': {'sexuality': 'сексуальную ориентацию', 'character_possessive': 'персонажа'},
    'game_concept_cdol_drain_life_interaction_desc': {'health': 'здоровье', 'character': 'персонажа'},
    'game_concept_cdol_fascinate_interaction_desc': {'opinion': 'мнение', 'character_possessive': 'персонажа'},
    'game_concept_cdol_mesmerize_interaction_desc': {'weak_hook': 'слабое влияние', 'character': 'персонажа'},
    'game_concept_cdol_regenerate_decision_desc': {'decision': 'решение', 'illness': 'болезни'},
    'game_concept_cdol_drain_prisoner_interaction_desc': {'cdol_sexual_power': 'сексуальную силу'},
    'game_concept_cdol_turn_into_lover_interaction_desc': {'character': 'персонажа'},
    'game_concept_cdol_succubus_conversion_interaction_desc': {'character': 'женщину'},
    'game_concept_cdol_torment_interaction_desc': {'character': 'персонажа', 'stress': 'стресс'},
    'game_concept_cdol_incite_rivalry_interaction_desc': {'characters': 'персонажей', 'rivals': 'соперниками', 'nemeses': 'заклятыми врагами'},
    'game_concept_cdol_incite_lust_interaction_desc': {'characters': 'персонажей', 'lovers': 'любовниками'},
    'game_concept_cdol_inspire_interaction_desc': {'character': 'персонажа'},
    'game_concept_cdol_alter_personality_interaction_desc': {'character': 'персонажа'},
    'game_concept_cdol_mindbreak_interaction_desc': {'character': 'персонажа'},
    'game_concept_cdol_sense_secrets_interaction_desc': {'character': 'персонажа'},
    'game_concept_cdol_forcefem_interaction_desc': {'character': 'мужчину'},
}


def expected_tokens(key, english):
    """Derive required Russian tokens from the English baseline."""
    # Russian pagan forms need independent agreement and wording.
    pagan = 'carnd_lilith_pagan_religion'
    if key in {pagan + suffix for suffix in ('', '_adj', '_adherent', '_adherent_plural', '_desc')}:
        ref = key.replace('_pagan_', '_')
        if english == 'Pagan $' + ref + '$':
            return toks('')
    if key in {'dol_lilith_dharmic_religion_opinion', 'carnd_lilith_sinitic_religion_opinion'}:
        religion = key.removesuffix('_opinion')
        english = english.replace(f'${religion}$', f'${religion}_adj$', 1)
    if key == 'cdol_aspiration_proseltyse_lilit_steppe_desc':
        for faith, count in (('cdol_tengri_umayism', 3), ('tengri_pagan', 1)):
            scope = f"[GetFaithByKey('{faith}')."
            english = english.replace(scope + 'GetName]', scope + 'GetAdjective]', count)
    if key in {'cdol_holy_site_tracker_not_enough_poi', 'cdol_holy_site_tracker_not_enough_poi_advanced'}:
        scope = "[GetReligionByKey('carnd_lilith_religion')."
        english = english.replace(scope + 'GetName]', scope + 'GetName|l]', 1)
    if key == 'cdol_must_be_succubus_or_lilithist_for_tree':
        scope = "[GetReligionByKey('carnd_lilith_religion')."
        english = english.replace(scope + 'GetName]', scope + 'GetAdjective]', 1)
    if key in _CLASSICAL_FAITH_LABELS:
        for faith in ('cdol_eosphoros', 'hellenic_pagan', 'cdol_serpentine'):
            if faith == 'cdol_serpentine' and key == 'cdol_eosphoros_or_hellenism_reason':
                continue
            scope = f"[GetFaithByKey('{faith}')."
            english = english.replace(scope + 'GetName]', scope + 'GetAdjective]', 1)
    if key == 'doctrine_parameter_hostility_override_special_doctrine_cdol_khadimist_tolerance':
        for faith in ('cdol_khadimiyya', 'cdol_siddiqa'):
            scope = f"[GetFaithByKey('{faith}')."
            english = english.replace(scope + 'GetName]', scope + 'GetAdjective]', 1)
    if key in _FUTANARI_LABELS:
        scope = "[GetFaithByKey('cdol_hermaphrodite')."
        english = english.replace(scope + 'GetName', scope + 'GetAdjective', _FUTANARI_LABELS[key])
    if key in _FAITH_LABELS:
        scope = f"[GetFaithByKey('{_FAITH_LABELS[key]}')."
        for suffix in ('', 'NoTooltip'):
            english = english.replace(scope + 'GetName' + suffix + ']',
                                      scope + 'GetAdjective' + suffix + ']', 1)
    if key == 'cdol_major_decisions.0063.opening' and english == 'cdol_major_decisions.0083.opening':
        return toks('$cdol_major_decisions.0083.opening$')
    # cdol_outerworld_custom_loc.txt selects this forecast for stable progress.
    if key == 'OUTERWORLD_PHASE_DUSK_STABLE':
        english = english.replace('complete return to a #bold $OUTERWORLD_PHASE_DAWN$#! state.',
                                  'complete return to a #bold $OUTERWORLD_PHASE_STABLE$#! state.')
    if key in _COUNTER_ENDINGS:
        english = english.replace(_COUNTER_ENDINGS[key], '', 1)
    if key == 'cdol_reliquary.0001.desc.havsarsan_zud':
        english = english.replace("[Glossary('Havsarsan Zud','situation_steppe_havsarsan_zud_season_desc')]",
                                  "[Glossary('Хавсарсан Зуд','situation_steppe_havsarsan_zud_season_desc')]")
    if key in {'cdol_achievements_total_desc', 'cdol_achievements_view_decision_type_gui'}:
        counter = "[EmptyScope.ScriptValue('cdol_total_achievements')|0]/13"
        if english.count('#!') == 2 and english.count('#') == 3:
            english = english.replace(counter + '#!', counter, 1)
    if key == 'action_CDOL_pending_spatioquake_click' and english.startswith('#P ') and english.count('#') == 1:
        english += '#!'
    if key in {'cdol_mirror_horns_option_desc', 'cdol_mirror_horns_option_tooltip'}:
        english = english.replace(r'\N\N#italic ', r'\n\n#italic ')
    english = repair_styles(key, english)
    fragment = _EXTRA_CLOSERS.get(key)
    if fragment and fragment in english:
        tags = re.findall(r'#(?:!|\w+)', english)
        if tags.count('#!') * 2 == len(tags) + 1:
            english = english.replace(fragment, fragment.replace('#!', '', 1), 1)
    english = display_labels(key, english)
    if key in {
        'dol_ntls_fox_spirit_patron_article', 'dol_ntls_awaken_fox_ancestry_decision_desc',
        'dol_ntls.0004.desc.start', 'dol_ntls.0004.desc.start.exposed',
        'dol_ntls.0004.desc.standard', 'dol_ntls.0004.desc.succubus',
    }:
        def localize_article(match):
            token = match[0]
            if "Custom('CdolFoxSpiritPatron')" in token and 'dol_ntls_fox_spirit_patron' in token:
                return token.replace(",'the ')]", ",'')]")
            return token
        english = re.sub(r"\[AddLocalizationIf\([^\]]+,'the '\)\]", localize_article, english)
    if key in _MASTERY_ACTIONS:
        for concept, caption in {**_MASTERY_CAPTIONS, **_MASTERY_ACTIONS[key]}.items():
            english = english.replace(f"[{concept}|E]", f"[Concept('{concept}','{caption}')|E]", 1)
    if key in _RU_GRAMMAR:
        removed, added = _RU_GRAMMAR[key]
        required = toks(english)
        if not (Counter(removed) - required):
            return required - Counter(removed) + Counter(added)
    return toks(english)


# Literal display text only. Keep the concept ID, scope and formatting intact.
CONCEPT_LABELS = {
    ('dol_expedition', 'Expedition'): 'Экспедиция',
    ('dol_expedition', 'Expeditions'): 'экспедиции',
    ('cdol_depose_succubus_war', 'Deposition'): 'Свержение',
    ('cdol_succubus_mastery_level', 'Succubus Mastery'): 'Уровень мастерства суккуба',
    ('dol_colonization', 'Colony'): 'Колония',
    ('dol_colonization_success', 'Success'): 'Успех',
    ('dol_colonization_failure', 'Failure'): 'Провал',
    ('dol_expedition', 'Expedition Site'): 'Место экспедиции',
    ('dol_expedition', 'Expedition Sites'): 'Места экспедиций',
    ('dol_expedition', 'List of Expedition Sites'): 'Список мест экспедиций',
    ('dol_expedition_risk', 'Terrain Risk'): 'Риск местности',
    ('dol_expedition_risk', 'Base Risk'): 'Базовый риск',
    ('dol_expedition_risk', 'Risk'): 'Риск',
    ('dol_expedition_turns', 'Turns'): 'Ходы',
    ('dol_augment', 'Augmented'): 'усилить',
    ('dol_augment_refactoring', 'Refactoring'): 'Переработка',
    ('dol_kokbori_upgrades', 'Feats'): 'Подвиги',
    ('cdol_cambion', 'Cambions'): 'Дети скверны',
}


def localize_labels(text):
    def translate(m):
        label = CONCEPT_LABELS.get((m[1], m[3]), m[3])
        return f"[Concept('{m[1]}',{m[2]}'{label}')"
    return re.sub(r"\[Concept\('(\w+)',( *)'([^']+)'\)", translate, text)
