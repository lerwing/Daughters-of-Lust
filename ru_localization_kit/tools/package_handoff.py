"""Build two review archives from a clean Git revision. Run at the repository root."""
from pathlib import Path
from subprocess import check_output, run
from zipfile import ZipFile, ZIP_DEFLATED
import sys

BASE = '152fd9e67706eeb562aa4293839e7f9af1c3f521'
KIT = 'ru_localization_kit/'
RU = ('localization/russian/', 'localization/replace/russian/')


def git(*args):
    return check_output(['git', *args])


def yaml_paths(rev):
    return {p for p in git('ls-tree', '-r', '--name-only', rev, '--', *RU).decode().splitlines()
            if p.endswith('.yml')}


def main():
    if len(sys.argv) != 2:
        raise SystemExit('Specify a new output directory outside the repository.')
    out = Path(sys.argv[1]).resolve()
    if out.is_relative_to(Path.cwd()) or out.exists():
        raise SystemExit('Use a new directory outside the repository.')
    if git('status', '--porcelain'):
        raise SystemExit('Commit or set aside outstanding changes first.')
    rev = git('rev-parse', 'HEAD').decode().strip()
    changes = git('diff', '--name-only', '--no-renames', BASE, rev).decode().splitlines()
    if any(not p.startswith(RU + (KIT,)) for p in changes):
        raise SystemExit('Changes outside Russian localization and the kit. Review scope and notes.')
    for tool in (['test_tools.py'], ['check.py', '--strict', '--balance', '--summary'], ['spacing.py']):
        run([sys.executable, '-I', KIT + 'tools/' + tool[0], *tool[1:]], check=True)
    current = yaml_paths(rev)
    obsolete = sorted(yaml_paths(BASE) - current)
    if not all(any(p.startswith(root) for p in current) for root in RU):
        raise SystemExit('Missing Russian localization directory.')
    out.mkdir(parents=True)
    with ZipFile(out / 'DOL-Russian.zip', 'x', ZIP_DEFLATED) as z:
        for path in sorted(current):
            z.writestr(path, git('show', rev + ':' + path))
    with ZipFile(out / 'DOL-Notes.zip', 'x', ZIP_DEFLATED) as z:
        for path in ['handoff/SUMMARY.md', 'handoff/ENGLISH_AND_SCRIPT_NOTES.md', 'LILITHISM_HEAD_TITLES.md']:
            z.writestr(Path(path).name, git('show', rev + ':' + KIT + path))
        z.writestr('obsolete-paths.txt', ''.join(path + '\n' for path in obsolete))
        z.writestr('BUILD.txt', f'Base {BASE}\nPackaged {rev}\nRussian YAML files {len(current)}\nObsolete YAML paths {len(obsolete)}\n')
    print(out)


if __name__ == '__main__':
    main()
