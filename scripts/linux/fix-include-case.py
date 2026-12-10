#!/usr/bin/env python3
"""Make every quoted #include match the real case of the file on disk (Linux
file systems are case-sensitive, Windows is not). Windows builds are unaffected.

A path is resolved the way the compilers do: first relative to the including
file, then against the project include directories (any directory of the tree
that holds headers). Only includes that resolve case-insensitively to exactly
one real file are rewritten; others are listed as unresolved.

Idempotent. Keeps bytes/line endings. Usage: python scripts/linux/fix-include-case.py [--check]
"""
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DIRS = ['DboServer/Server', 'DboShared', 'NtlLib/Shared', 'NtlLib/Server']
SKIP = ('PathEngine', 'NtlPathEngine')
SRC_EXTS = ('.h', '.hpp', '.cpp', '.inl', '.c')
RE_INC = re.compile(rb'^([ \t]*#[ \t]*include[ \t]*")([^"\r\n]+)(")', re.M)


def walk():
    for d in DIRS:
        for base, dirs, files in os.walk(os.path.join(ROOT, d)):
            dirs[:] = [x for x in dirs if not any(s in x for s in SKIP) and x not in ('x64', 'Release', 'Debug', '.vs')]
            yield base, files


def real_case(base, rel):
    """Return the real-case relative path of rel under base, or None."""
    cur = base
    out = []
    for part in rel.split('/'):
        if part in ('.', '..'):
            cur = os.path.normpath(os.path.join(cur, part))
            out.append(part)
            continue
        try:
            names = os.listdir(cur)
        except OSError:
            return None
        if part in names:
            hit = part
        else:
            hits = [n for n in names if n.lower() == part.lower()]
            if len(hits) != 1:
                return None
            hit = hits[0]
        cur = os.path.join(cur, hit)
        out.append(hit)
    return '/'.join(out) if os.path.isfile(cur) else None


def _check_flags(allowed):
    bad = [a for a in sys.argv[1:] if a.startswith('-') and a not in allowed]
    if bad:
        sys.exit('unknown option(s): %s (allowed: %s)' % (' '.join(bad), ' '.join(sorted(allowed))))


def _generated(name):
    # MIDL output of the Windows build (gitignored): never rewrite it
    return name.endswith(('_h.h', '_i.c', '_p.c')) or name == 'dlldata.c'


def main():
    _check_flags({'--verbose', '--check'})
    check = '--check' in sys.argv
    tree = list(walk())
    inc_dirs = [b for b, files in tree if any(f.endswith(('.h', '.hpp', '.inl')) for f in files)]
    # parent dirs too, so "NtlNavi/NtlNaviDefine.h" style includes resolve
    inc_dirs += sorted({os.path.dirname(b) for b in inc_dirs})
    changed, unresolved = [], set()
    for base, files in tree:
        for f in files:
            if not f.endswith(SRC_EXTS) or _generated(f):
                continue
            p = os.path.join(base, f)
            with open(p, 'rb') as fh:
                old = fh.read()

            def repl(m):
                rel = m.group(2).decode('latin-1')
                if '\\' in rel:
                    return m.group(0)  # fix-msvc-isms.py handles separators first
                for d in [base] + inc_dirs:
                    if os.path.isfile(os.path.join(d, rel)):
                        exact = real_case(d, rel)
                        if exact is not None:
                            return m.group(1) + exact.encode('latin-1') + m.group(3)
                for d in [base] + inc_dirs:
                    fixed = real_case(d, rel)
                    if fixed is not None:
                        return m.group(1) + fixed.encode('latin-1') + m.group(3)
                unresolved.add(rel)
                return m.group(0)

            new = RE_INC.sub(repl, old)
            if new != old:
                changed.append(os.path.relpath(p, ROOT))
                if not check:
                    with open(p, 'wb') as fh:
                        fh.write(new)
    for c in changed:
        print(c)
    print('%s %d file(s); %d include name(s) not found in the tree (system/third-party or missing)'
          % ('would change' if check else 'changed', len(changed), len(unresolved)))
    if '--verbose' in sys.argv:
        for u in sorted(unresolved):
            print('  unresolved:', u)
    return 1 if (check and changed) else 0


if __name__ == '__main__':
    sys.exit(main())
