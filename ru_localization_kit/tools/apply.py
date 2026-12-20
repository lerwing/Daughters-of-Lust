#!/usr/bin/env python3
"""Check and write translations made from make_chunks.py chunks.

    python3 -I ru_localization_kit/tools/apply.py --work work/            # check only
    python3 -I ru_localization_kit/tools/apply.py --work work/ --write    # check, then write

Reads work/items.json and every work/tr*.txt ("<number> <Russian text>" per line; a later file
overrides an earlier one for the same number). A translation is refused, and nothing is written, if
its links and tags differ from the English: the same [...] , $...$ , @icon! , #tag , #! and \\n,
the same number of times. Write only after this reports "bad 0".
"""
import argparse, collections, glob, json, os, re

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import expected_tokens, LINE, source, target, toks


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--work', default='work')
    ap.add_argument('--write', action='store_true')
    a = ap.parse_args()
    items = json.load(open(os.path.join(a.work, 'items.json'), encoding='utf8'))
    tr = {}
    for f in sorted(glob.glob(os.path.join(a.work, 'tr*.txt'))):
        for l in open(f, encoding='utf-8'):
            l = l.rstrip('\n')
            if l.strip():
                i, t = l.split(' ', 1); tr[int(i)] = t
    en = source()
    bad = 0
    for i, t in tr.items():
        if not 0 <= i < len(items):
            raise SystemExit('Unknown item number')
        f, k, e, _ = items[i]
        if k not in en or str(target(en[k][0])) != f or en[k][2] != e:
            raise SystemExit('Stale or invalid item: ' + k)
        if '"' in t or not t.strip():
            raise SystemExit('Invalid quotes or empty value: ' + k)
        if expected_tokens(k, e) != toks(t):
            bad += 1
            print('MISMATCH', i, items[i][1], '\n  missing:', dict(expected_tokens(k, e) - toks(t)), '\n  extra:  ', dict(toks(t) - expected_tokens(k, e)))
    print('translated', len(tr), 'of', len(items), '- bad', bad)
    if bad:
        raise SystemExit(1)
    if not a.write:
        return
    by_file = collections.defaultdict(dict)
    for i, t in tr.items():
        by_file[items[i][0]][items[i][1]] = t
    pending = {}
    for f, m in by_file.items():
        raw = open(f, encoding='utf-8-sig', newline='').read()
        nl = '\r\n' if '\r\n' in raw else '\n'
        lines = raw.split(nl); done = set()
        for n, l in enumerate(lines):
            mm = LINE.match(l)
            if mm and mm.group(2) in m and mm.group(2) not in done:
                lines[n] = mm.group(1) + m[mm.group(2)] + mm.group(4); done.add(mm.group(2))
        missing = [k for k in m if k not in done]
        if missing:
            raise SystemExit(f'Missing in {f}: {missing}')
        pending[f] = nl.join(lines)
    for f, content in pending.items():
        open(f, 'w', encoding='utf-8-sig', newline='').write(content)
    print('written')


if __name__ == '__main__':
    main()
