"""Read-only Russian spacing audit. Optional --words needs pymorphy3."""
import argparse
from collections import Counter
from functools import lru_cache
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CYR, TOK, parse

WORD = re.compile('[А-Яа-яЁё]+')
PUNCT = re.compile(r'[,;:!?».)](?=[А-Яа-яЁё])')


def mask(text):
    return TOK.sub(lambda match: ' ' * len(match[0]), text)


def gaps(text):
    visible = mask(text)
    for match in PUNCT.finditer(visible):
        j = match.end()
        if text[j-1] == '.' and (text[:j].endswith('...') or
                                 re.match(r'[а-я]\.[а-я]\.', text[j-2:j+2], re.I)):
            continue
        yield 'PUNCT', j
    for match in TOK.finditer(text):
        i, j = match.span()
        token = match[0]
        if i and visible[i-1] == ',' and token.startswith('[') and not token.startswith(('[Select', '[Add')):
            yield 'PUNCT', i
        if i and CYR.match(text[i-1]) and (token.startswith(('#', '$')) and token != '#!' or
                                          token == '[dol_grace_i]'):
            yield 'BEFORE', i
        if j < len(text) and CYR.match(text[j]) and (
            token == '#!' or token.startswith('$') and token not in ('$EFFECT_LIST_BULLET$', '$BULLET_WITH_TAB$')
            and not token.endswith('_building_desc$')
        ):
            yield 'AFTER', j


def candidates(words, known):
    """Propose cuts only. A compound or name may have several plausible analyses."""
    for word in words:
        if len(word) < 4 or known(word):
            continue
        for i in range(1, len(word)):
            a, b = word[:i], word[i:]
            if known(a) and known(b):
                yield word, i, words[a], words[b]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--words', action='store_true')
    args = parser.parse_args()
    words, first = Counter(), {}
    for key, rows in parse('russian').items():
        for path, number, text in rows:
            loc = f'{path}:{number}'
            for reason, j in gaps(text):
                print(reason, loc, key, text[max(0, j-22):j] + '·' + text[j:j+22], sep='\t')
            if args.words:
                for m in WORD.finditer(mask(text)):
                    word = m[0].lower()
                    words[word] += 1
                    first.setdefault(word, (loc, key, m.start()))
    if args.words:
        try:
            import pymorphy3
        except ImportError:
            parser.error('Install pymorphy3 for --words')
        morph = pymorphy3.MorphAnalyzer()

        @lru_cache(None)
        def known(w):
            if len(w) == 1:
                return w in 'яивсукоабж'
            return morph.word_is_known(w)

        for word, i, left, right in candidates(words, known):
            loc, key, start = first[word]
            print('WORD', loc, key, word[:i] + '·' + word[i:], left, right, start+i, sep='\t')


if __name__ == '__main__':
    main()
