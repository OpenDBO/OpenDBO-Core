#!/usr/bin/env python3
"""Download, verify and unpack the build dependencies listed in scripts/deps/deps.json.

Each archive is downloaded from its official URL (see deps.json) and checked against the
SHA-256 recorded there before anything is unpacked.

  python scripts/deps/fetch-deps.py                 # deps for this OS
  python scripts/deps/fetch-deps.py --all           # every dep (e.g. to prepare a Docker host)
  python scripts/deps/fetch-deps.py --only pugixml  # one dep (repeatable)
  python scripts/deps/fetch-deps.py --from DIR      # use archives already in DIR (offline)
  python scripts/deps/fetch-deps.py --check         # report what is missing, change nothing

Archives are cached in .deps-cache/ (gitignored) and always checked against the SHA-256
in deps.json before anything is unpacked. A dep whose `creates` folder exists is left
alone (delete the folder to re-extract it).
"""
import argparse
import hashlib
import json
import os
import shutil
import sys
import tarfile
import urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
MANIFEST = os.path.join(ROOT, 'scripts', 'deps', 'deps.json')
CACHE = os.path.join(ROOT, '.deps-cache')


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def download(url, dest):
    req = urllib.request.Request(url, headers={'User-Agent': 'fetch-deps'})
    with urllib.request.urlopen(req) as r, open(dest + '.part', 'wb') as f:
        shutil.copyfileobj(r, f)
    os.replace(dest + '.part', dest)


def safe_extract(archive, dest):
    dest = os.path.abspath(dest)
    with tarfile.open(archive, 'r:*') as t:
        members = [m for m in t.getmembers() if m.isfile() or m.isdir()]  # links/devices are never extracted
        for m in members:
            target = os.path.abspath(os.path.join(dest, m.name))
            if not target.startswith(dest + os.sep):
                sys.exit('refusing unsafe path in %s: %s' % (archive, m.name))
        os.makedirs(dest, exist_ok=True)
        t.extractall(dest, members=members)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--all', action='store_true', help='every dep, not only the ones for this OS')
    ap.add_argument('--only', action='append', default=[], help='dep name (repeatable)')
    ap.add_argument('--from', dest='src', help='directory that already holds the archives')
    ap.add_argument('--check', action='store_true', help='report only')
    a = ap.parse_args()

    m = json.load(open(MANIFEST, encoding='utf-8'))
    plat = 'windows' if os.name == 'nt' else 'linux'
    deps = [d for d in m['deps'] if (a.all or plat in d['platforms']) and (not a.only or d['name'] in a.only)]
    unknown = set(a.only) - {d['name'] for d in m['deps']}
    if unknown:
        sys.exit('unknown dep(s): %s' % ', '.join(sorted(unknown)))

    missing = 0
    for d in deps:
        created = os.path.join(ROOT, d['creates'])
        if os.path.isdir(created):
            print('[ok]      %-18s %s' % (d['name'], d['creates']))
            continue
        missing += 1
        if a.check:
            print('[missing] %-18s %s' % (d['name'], d['creates']))
            continue
        os.makedirs(CACHE, exist_ok=True)
        arc = os.path.join(CACHE, d['asset'])
        if a.src and os.path.isfile(os.path.join(a.src, d['asset'])):
            shutil.copyfile(os.path.join(a.src, d['asset']), arc)
        if not os.path.isfile(arc) or sha256(arc) != d['sha256']:
            print('[get]     %-18s %s' % (d['name'], d['url']))
            download(d['url'], arc)
        got = sha256(arc)
        if got != d['sha256']:
            os.remove(arc)
            sys.exit('SHA-256 mismatch for %s: %s (expected %s)' % (d['asset'], got, d['sha256']))
        print('[unpack]  %-18s -> %s' % (d['name'], d['extract_to']))
        safe_extract(arc, os.path.join(ROOT, d['extract_to']))
        if not os.path.isdir(created):
            sys.exit('%s did not create %s' % (d['asset'], d['creates']))
    if a.check and missing:
        sys.exit(1)


if __name__ == '__main__':
    main()
