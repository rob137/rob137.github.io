"""Validate the staged site or every new commit in a push."""
import re
import subprocess
import sys


def git(*args):
    return subprocess.check_output(['git', *args])


def check_tree(tree):
    names = git('ls-tree', '-rz', '--name-only', tree)
    check = subprocess.run(['git', 'check-ignore', '--no-index', '--stdin', '-z'],
                           input=names, stdout=subprocess.PIPE)
    if check.returncode not in (0, 1):
        raise SystemExit('Could not check site paths.')
    if check.stdout:
        raise SystemExit('Outside site layout: ' + repr(check.stdout.split(b'\0')[0]))


def check_changes(base, tree):
    files = git('diff', '--no-renames', '--diff-filter=ACMT', '--name-only',
                '-z', base, tree).decode().split('\0')
    for name in filter(None, files):
        if name.startswith('_posts/'):
            if not re.fullmatch(r'_posts/\d{4}-\d{2}-\d{2}-[a-z0-9-]+\.md', name):
                raise SystemExit('Check post filename: ' + name)
            post = git('show', tree + ':' + name)
            if not post.startswith(b'---\n') or b'\n---\n' not in post:
                raise SystemExit('Missing post front matter: ' + name)
        if name.startswith('assets/images/'):
            check_image(name, git('show', tree + ':' + name))


def check_image(name, data):
    # Optimise exports before adding them to the site.
    if any(tag in data for tag in (b'Exif\0\0', b'eXIf', b'EXIF', b'GPSLatitude', b'GPSLongitude')):
        raise SystemExit('Export without camera metadata: ' + name)


def check_push():
    for update in sys.stdin:
        _, tip, _, base = update.split()
        if not int(tip, 16):
            continue
        if not int(base, 16):
            base = 'refs/remotes/origin/main'
        if subprocess.call(['git', 'merge-base', '--is-ancestor', base, tip]):
            raise SystemExit('Fetch the latest site and rebase before pushing.')
        for line in git('rev-list', '--parents', base + '..' + tip).decode().splitlines():
            parts = line.split()
            if len(parts) != 2:
                raise SystemExit('Keep site history linear. Rebase before pushing.')
            check_tree(parts[0])
            check_changes(parts[1], parts[0])


if __name__ == '__main__':
    if sys.argv[1] == 'push':
        check_push()
    else:
        staged = git('write-tree').decode().strip()
        check_tree(staged)
        check_changes('HEAD', staged)
