#!/usr/bin/env python3
"""Turn todo.json (from rebuild.py) into numbered chunks of English text to translate.

    python3 -I ru_localization_kit/tools/make_chunks.py --todo todo.json --out work/

Writes work/items.json and work/chunk00.txt, chunk01.txt ... Each chunk line is
    <number> TAB <key> TAB <English text>
Translate each line into a file work/tr00.txt, tr01.txt ... as
    <number> SPACE <Russian text>
and apply them with apply.py. Lines with nothing to translate (only links, or the strings listed in
KEEP below) are skipped.
"""
import argparse, json, os, re

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import source, target, expected_tokens, toks
KEEP = {'dol_bloodline_desc_invisible'}
ONLY_LINKS = re.compile(r'(\s*(\[[^\]]*\]|\$[^$]*\$|\\n)\s*)*')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--todo', default='todo.json')
    ap.add_argument('--out', default='work')
    ap.add_argument('--size', type=int, default=15000, help='characters of English per chunk')
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    if any(Path(a.out).glob('tr*.txt')):
        raise SystemExit('Use a fresh work directory to avoid mixing translations')
    en, items = source(), []
    for rf, k, why in json.load(open(a.todo, encoding='utf8')):
        p, _, v = en[k]
        if str(target(p)) != rf:
            raise SystemExit('Stale todo: ' + k)
        if k in KEEP or (ONLY_LINKS.fullmatch(v) and expected_tokens(k, v) == toks(v)):
            continue
        items.append([rf, k, v, why])
    json.dump(items, open(os.path.join(a.out, 'items.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=0)
    c = n = 0; buf = []; prev = None
    for i, (rf, k, v, why) in enumerate(items):
        if rf != prev:
            buf.append('## ' + rf); prev = rf
        buf.append(f'{i}\t{k}\t{v}'); n += len(v)
        if n > a.size:
            open(os.path.join(a.out, f'chunk{c:02d}.txt'), 'w', encoding='utf8').write('\n'.join(buf) + '\n')
            c += 1; n = 0; buf = []; prev = None
    if buf:
        open(os.path.join(a.out, f'chunk{c:02d}.txt'), 'w', encoding='utf8').write('\n'.join(buf) + '\n'); c += 1
    print(len(items), 'strings,', c, 'chunks,', sum(len(x[2]) for x in items), 'characters')


if __name__ == '__main__':
    main()
