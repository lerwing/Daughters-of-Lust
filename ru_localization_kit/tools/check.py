"""Structural checks fail by default. Use --strict to fail on tags too."""
import argparse
import sys
import re
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import expected_tokens, keep_original, protected_names, CYR, EXTRA, TOK, files, parse, source, target, toks


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--strict', action='store_true')
    ap.add_argument('--summary', action='store_true')
    ap.add_argument('--balance', action='store_true', help='Report net open styles per string, including shared source issues')
    args = ap.parse_args()
    en, ru = source(), parse('russian')
    protected = protected_names(en)
    hits = Counter()

    def report(code, *info):
        hits[code] += 1
        if not args.summary:
            print(code, *info)

    expected = {target(p) for p in files('english')}
    for p in expected - set(files('russian')):
        report('FILE', p)
    for k in sorted(en.keys() - ru.keys()):
        report('MISSING', k)
    for k, rows in ru.items():
        p, n, v = rows[0]
        where = f'{p}:{n}'
        if len(rows) > 1:
            report('DUP', where, k)
        if p != (target(en[k][0]) if k in en else EXTRA):
            report('PATH', where, k)
        if args.balance:
            tags = toks(v)
            depth = sum(n for token, n in tags.items() if token.startswith('#')) - 2 * tags['#!']
            if depth:
                report('OPEN_STYLE' if depth > 0 else 'EXTRA_CLOSE', where, k, depth)
        if k not in en:
            continue
        e = en[k][2]
        if toks(v) != expected_tokens(k, e):
            report('TAGS', where, k)
        if keep_original(k, e, protected):
            if v == e:
                continue
            if k in protected:
                report('NAME_SWITCH', where, k)
        # Include visible Concept captions and ignore style flags when checking prose.
        captions = re.findall(r"\[Concept\('[^']+', *'([^']+)'\)", v)
        visible = ' '.join(c for c in captions if not c.startswith(('$', '@')))
        s = TOK.sub(' ', re.sub(r'#\w+(?:;\w+)+(?= )', ' ', v)) + ' ' + visible
        if re.search('[a-zA-Z]{3,}', s):
            report('LATIN' if CYR.search(s) else 'ENGLISH', where, k)
        if re.search(r'[а-яё][a-z]|[a-z][а-яё]', s, re.I):
            report('MIXED', where, k)
        if re.search('[\u3040-\u30ff\u4e00-\u9fff\u0900-\u097f]', s) and v != e:
            report('SCRIPT', where, k)
        if re.search('опечатк|поправляю|перевод:|примечание переводчика', s, re.I):
            report('NOTE', where, k)
    print(len(en), 'source keys,', len(ru), 'Russian keys,', dict(hits))
    if any(hits[x] for x in ('FILE', 'MISSING', 'DUP', 'PATH', 'NAME_SWITCH')) or (args.strict and hits['TAGS']):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
