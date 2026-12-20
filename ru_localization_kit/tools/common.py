"""CK3 localization shared by the DOL tools. Run from repository root."""
from collections import Counter, defaultdict
from pathlib import Path
import re

ROOT = Path('localization')
EXTRA = ROOT / 'russian/dol_legacy_l_russian.yml'
LINE = re.compile(r'^(\s*([^#\s:]+):\s*\d*\s*")(.*)("\s*(?:#.*)?)$')
TOK = re.compile(r"\[[^\]]*\]|\$[^$\s]*\$|@\w+!|#color:\{[\d., ]+\}(?:;\w+)*|#\w+|#!|\\n")
CYR = re.compile('[А-Яа-яЁё]')


def toks(s):
    return Counter(TOK.findall(s))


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


def keep_original(key, text, protected):
    return key in protected or (key == 'COA_DESIGNER_CATEGORY_carnd'
                                and text == 'Cheri - Carnalitas Dei')


def expected_tokens(key, english):
    """The generic fox patron takes an English article but no Russian article."""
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
    return toks(english)
