"""Rebuild Russian files by global key. Preview by default."""
import argparse
from collections import Counter
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import expected_tokens, toks, keep_original, protected_names, EXTRA, LINE, TOK, choose, files, parse, source, target


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--write', action='store_true')
    ap.add_argument('--migrate', action='store_true', help='initial DOL import only')
    ap.add_argument('--todo', default='todo.json')
    ap.add_argument('--base', help='git revision before English update')
    a = ap.parse_args()
    en, ru = source(), parse('russian', a.migrate)
    protected = protected_names(en)
    old = {}
    if a.base:
        paths = subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', a.base,
                                         '--', 'localization/english', 'localization/replace/english'],
                                        encoding='utf8')
        for p in sorted(paths.splitlines()):
            if p.endswith('.yml'):
                for line in subprocess.check_output(['git', 'show', a.base + ':' + p],
                                                    encoding='utf-8-sig').splitlines():
                    m = LINE.match(line)
                    if m and (m[2] not in old or '/replace/' in p):
                        old[m[2]] = m[3]
        if not old:
            raise SystemExit('Empty base')
    values = {}
    for k, rows in ru.items():
        if len(rows) > 1 and not a.migrate:
            raise SystemExit('Duplicate Russian key: ' + k)
        p, n, values[k] = choose(k, rows, en[k][2] if k in en else '')
        if len(rows) > 1:
            print('KEEP', k, p, n)
    old_counts = Counter(old.values())
    new_counts = Counter(row[2] for row in en.values())
    renamed = {v: k for k, v in old.items()
               if k not in en and k in values and v.strip()
               and old_counts[v] == new_counts[v] == 1}
    output, todo = {}, []
    for p in files('english'):
        dest = target(p)
        lines = []
        for n, line in enumerate(p.read_text(encoding='utf-8-sig').splitlines(), 1):
            m = LINE.match(line)
            if not m:
                lines.append(line.replace('l_english:', 'l_russian:', 1).rstrip())
                continue
            k, v = m[2], m[3]
            if en[k][:2] != (p, n):
                continue
            result = values.get(k, v)
            if k not in ru and v in renamed:
                result = values[renamed[v]]
                print('RENAME', renamed[v], k)
                todo.append([str(dest), k, 'renamed'])
            elif k not in ru and v:
                todo.append([str(dest), k, 'new'])
            elif old and old.get(k) != v:
                todo.append([str(dest), k, 'changed'])
            elif k in protected and result != v:
                todo.append([str(dest), k, 'restore_original'])
            elif result == v and expected_tokens(k, v) != toks(v):
                todo.append([str(dest), k, 'localize_token'])
            elif result == v and not keep_original(k, v, protected) and any(c.isalpha() for c in TOK.sub('', v)):
                todo.append([str(dest), k, 'review'])
            lines.append((m[1] + result + m[4]).rstrip())
        output[dest] = lines
    extra = sorted(ru.keys() - en.keys())
    if extra:
        if EXTRA in output:
            raise SystemExit('Legacy path collision')
        output[EXTRA] = ['l_russian:', '  # Unmatched keys retained for compatibility'] + [
            f'  {k}: "{values[k]}"' for k in extra]
    Path(a.todo).write_text(json.dumps(todo, ensure_ascii=False, indent=1), encoding='utf8')
    obsolete = set(files('russian')) - output.keys()
    print(len(en), 'keys,', len(extra), 'legacy,', len(todo), 'to review,', len(obsolete), 'obsolete files')
    if a.write:
        for dest, lines in output.items():
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(('\n'.join(lines).rstrip() + '\n').encode('utf-8-sig'))
        for p in obsolete:
            p.unlink()


if __name__ == '__main__':
    main()
