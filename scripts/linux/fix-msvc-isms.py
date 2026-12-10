#!/usr/bin/env python3
"""Rewrite MSVC-only syntax in the server sources into standard C++ that MSVC
compiles to exactly the same thing (Linux port).

Rewrites (types/values confirmed with MSVC 14.29):
  * integer suffixes  0xFFui8 -> ((unsigned char)0xFF), ui16 -> unsigned short,
    ui32 -> unsigned int, ui64 -> ULL, i64 -> ((long long)N), i32 -> ((int)N),
    i16 -> ((short)N), i8 -> ((signed char)N)
  * #include "..\\dir\\file.h"  ->  #include "../dir/file.h"
  * in-class constructors written as  T::T(...)  ->  T(...)

Idempotent. Keeps line endings and encoding (works on bytes).
Usage: python scripts/linux/fix-msvc-isms.py [--check]
"""
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DIRS = ['DboServer/Server', 'DboShared', 'NtlLib/Shared', 'NtlLib/Server']
SKIP = ('PathEngine', 'NtlPathEngine')
EXTS = ('.h', '.hpp', '.cpp', '.inl')

CASTS = {b'ui8': b'unsigned char', b'ui16': b'unsigned short', b'ui32': b'unsigned int',
         b'i8': b'signed char', b'i16': b'short', b'i32': b'int', b'i64': b'long long'}
RE_LIT = re.compile(rb'\b(0[xX][0-9a-fA-F]+|[0-9]+)(ui8|ui16|ui32|ui64|i8|i16|i32|i64)\b')
RE_INC = re.compile(rb'^([ \t]*#[ \t]*include[ \t]*")([^"\r\n]*\\[^"\r\n]*)(")', re.M)
RE_QUAL = re.compile(rb'^([ \t]+)(\w+)::\2([ \t]*\()', re.M)


def fix_lit(m):
    num, suf = m.group(1), m.group(2)
    if suf == b'ui64':
        return num + b'ULL'
    return b'((' + CASTS[suf] + b')' + num + b')'


def fix_qual(data):
    # Only an in-class definition: the line must come after "struct T {" / "class T {" with no "};" closing it
    # in between. Out-of-class definitions (e.g. indented inside a namespace in a .cpp) are left alone.
    def repl(m):
        name = m.group(2)
        before = data[:m.start()]
        decl = None
        for d in re.finditer(rb'\b(?:struct|class)[ \t]+' + name + rb'\b[^;{]*\{', before):
            decl = d
        if decl is None or b'\n};' in before[decl.end():] or b'\r\n};' in before[decl.end():]:
            return m.group(0)
        return m.group(1) + name + m.group(3)
    return RE_QUAL.sub(repl, data)


def fix(data, header):
    # The suffix pattern never shows up inside strings or comments in this tree.
    data = RE_LIT.sub(fix_lit, data)
    data = RE_INC.sub(lambda m: m.group(1) + m.group(2).replace(b'\\', b'/') + m.group(3), data)
    if header:
        data = fix_qual(data)
    return data


def _check_flags(allowed):
    bad = [a for a in sys.argv[1:] if a.startswith('-') and a not in allowed]
    if bad:
        sys.exit('unknown option(s): %s (allowed: %s)' % (' '.join(bad), ' '.join(sorted(allowed))))


def _generated(name):
    # MIDL output of the Windows build (gitignored): never rewrite it
    return name.endswith(('_h.h', '_i.c', '_p.c')) or name == 'dlldata.c'


def main():
    _check_flags({'--check'})
    check = '--check' in sys.argv
    changed = []
    for d in DIRS:
        for base, dirs, files in os.walk(os.path.join(ROOT, d)):
            dirs[:] = [x for x in dirs if not any(s in x for s in SKIP) and x not in ('x64', 'Release', 'Debug')]
            for f in files:
                if not f.endswith(EXTS) or _generated(f):
                    continue
                p = os.path.join(base, f)
                with open(p, 'rb') as fh:
                    old = fh.read()
                new = fix(old, f.endswith(('.h', '.hpp')))
                if new != old:
                    changed.append(os.path.relpath(p, ROOT))
                    if not check:
                        with open(p, 'wb') as fh:
                            fh.write(new)
    for c in changed:
        print(c)
    print('%s %d file(s)' % ('would change' if check else 'changed', len(changed)))
    return 1 if (check and changed) else 0


if __name__ == '__main__':
    sys.exit(main())
