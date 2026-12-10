#!/usr/bin/env python3
"""Phase L2: make wide text portable (Windows wchar_t is 2 bytes, Linux 4 bytes).

  L"text"        -> NTL_W("text")      (L"..." on Windows, u"..." on Linux)
  L'c'           -> NTL_W('c')
  std::wstring   -> NtlWString         (std::wstring on Windows, std::u16string on Linux)
  wchar_t        -> WCHAR              (wchar_t on Windows, char16_t on Linux)
  std::to_wstring-> NtlToWString

On Windows NTL_W(x) is L##x and NtlWString is std::wstring, so the compiler
sees exactly the same tokens. Every rewritten file gets
  #include "<relative path>/NtlLib/Shared/NtlPlatform/NtlWide.h"
after its first #include, so it works whatever the project's include paths are
(the client also compiles DboShared). .inl files get no include: their
includer provides it (reported, and the compiler catches any miss).

Comments, string/char literals and raw strings are skipped by a small lexer.
Idempotent; keeps bytes and line endings.
Usage: python scripts/linux/fix-wide-literals.py [--check] [paths...]
"""
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DIRS = ['DboServer/Server', 'DboShared', 'NtlLib/Shared', 'NtlLib/Server']
SKIP_DIRS = ('PathEngine', 'NtlPathEngine', 'NtlPlatform', 'mysql57', 'Lua', 'Zip', 'x64', 'Release', 'Debug', '.vs')
EXTS = ('.h', '.hpp', '.cpp', '.inl')
WIDE_H = os.path.join(ROOT, 'NtlLib', 'Shared', 'NtlPlatform', 'NtlWide.h')
IDENT = re.compile(rb'[A-Za-z_][A-Za-z0-9_]*')
STD_REPL = {b'wstring': b'NtlWString', b'to_wstring': b'NtlToWString'}


def scan_string(data, i, quote):
    """i points at the opening quote; return index after the closing quote."""
    n = len(data)
    i += 1
    while i < n:
        c = data[i:i + 1]
        if c == b'\\':
            i += 2
            continue
        if c == quote or c in (b'\n',):
            return i + 1
        i += 1
    return n


def rewrite(data):
    out = []
    i, n, last = 0, len(data), 0
    count = 0
    while i < n:
        c = data[i:i + 1]
        if c == b'/' and data[i + 1:i + 2] == b'/':
            j = data.find(b'\n', i)
            i = n if j < 0 else j
            continue
        if c == b'/' and data[i + 1:i + 2] == b'*':
            j = data.find(b'*/', i + 2)
            i = n if j < 0 else j + 2
            continue
        if c in (b'"', b"'"):
            i = scan_string(data, i, c)
            continue
        m = IDENT.match(data, i)
        if m:
            word = m.group(0)
            j = m.end()
            nxt = data[j:j + 1]
            # raw strings: R"d(...)d", LR"...", u8R"..."
            if word.endswith(b'R') and nxt == b'"':
                k = data.find(b'(', j)
                delim = data[j + 1:k]
                end = data.find(b')' + delim + b'"', k)
                i = n if end < 0 else end + len(delim) + 2
                continue
            if word == b'L' and nxt in (b'"', b"'"):
                k = scan_string(data, j, nxt)
                out.append(data[last:i])
                out.append(b'NTL_W(' + data[j:k] + b')')
                last = i = k
                count += 1
                continue
            if word in (b'u', b'U', b'u8') and nxt in (b'"', b"'"):
                i = scan_string(data, j, nxt)
                continue
            if word == b'std' and data[j:j + 2] == b'::':
                m2 = IDENT.match(data, j + 2)
                if m2 and m2.group(0) in STD_REPL:
                    out.append(data[last:i])
                    out.append(STD_REPL[m2.group(0)])
                    last = i = m2.end()
                    count += 1
                    continue
            if word == b'wchar_t' and data[i - 1:i] != b'_':
                out.append(data[last:i])
                out.append(b'WCHAR')
                last = i = j
                count += 1
                continue
            i = j
            continue
        i += 1
    out.append(data[last:])
    return b''.join(out), count


RE_DIRECTIVE = re.compile(rb'^[ \t]*#[ \t]*(\w+)[^\r\n]*', re.M)
RE_NAMESPACE = re.compile(rb'^[ \t]*(namespace\b|BEGIN_NAMESPACE\b|extern[ \t]+"C"[ \t]*\{)', re.M)


def add_include(data, path):
    """Insert after the first file-level #include, never inside a namespace
    (some headers include others inside BEGIN_NAMESPACE)."""
    if b'NtlWide.h"' in data:
        return data
    rel = os.path.relpath(WIDE_H, os.path.dirname(path)).replace('\\', '/')
    nl = b'\r\n' if b'\r\n' in data else b'\n'
    line = b'#include "' + rel.encode() + b'"' + nl
    ns = RE_NAMESPACE.search(data)
    limit = ns.start() if ns else len(data)

    def after(d):
        eol = data.find(b'\n', d.end())
        return len(data) if eol < 0 else eol + 1

    depth, base = 0, 0
    directives = [d for d in RE_DIRECTIVE.finditer(data) if d.start() < limit]
    if len(directives) >= 2 and directives[0].group(1) == b'ifndef' and directives[1].group(1) == b'define':
        base = 1  # include guard
    for d in directives:
        kind = d.group(1)
        if kind in (b'if', b'ifdef', b'ifndef'):
            depth += 1
        elif kind == b'endif':
            depth -= 1
        elif kind == b'include' and depth == base:
            pos = after(d)
            return data[:pos] + line + data[pos:]
    for d in directives:  # no include at file level: after #pragma once / guard
        if d.group(0).strip().startswith(b'#pragma once') or (base and d.group(1) == b'define'):
            pos = after(d)
            return data[:pos] + line + data[pos:]
    if ns:  # before the namespace, at the start of its line
        return data[:ns.start()] + line + data[ns.start():]
    return line + data


def files(args):
    if args:
        for a in args:
            yield os.path.abspath(a)
        return
    for d in DIRS:
        for base, dirs, fs in os.walk(os.path.join(ROOT, d)):
            dirs[:] = [x for x in dirs if not any(s in x for s in SKIP_DIRS)]
            for f in fs:
                if f.endswith(EXTS) and not _generated(f):
                    yield os.path.join(base, f)


def _check_flags(allowed):
    bad = [a for a in sys.argv[1:] if a.startswith('-') and a not in allowed]
    if bad:
        sys.exit('unknown option(s): %s (allowed: %s)' % (' '.join(bad), ' '.join(sorted(allowed))))


def _generated(name):
    # MIDL output of the Windows build (gitignored): never rewrite it
    return name.endswith(('_h.h', '_i.c', '_p.c')) or name == 'dlldata.c'


def main():
    _check_flags({'--check'})
    argv = [a for a in sys.argv[1:] if not a.startswith('--')]
    check = '--check' in sys.argv
    changed, total, inl = [], 0, []
    for p in files(argv):
        with open(p, 'rb') as fh:
            old = fh.read()
        new, cnt = rewrite(old)
        if not cnt:
            continue
        if p.endswith('.inl'):
            inl.append(os.path.relpath(p, ROOT))
        else:
            new = add_include(new, p)
        if new != old:
            total += cnt
            changed.append(os.path.relpath(p, ROOT))
            if not check:
                with open(p, 'wb') as fh:
                    fh.write(new)
    print('%s %d file(s), %d rewrite(s)' % ('would change' if check else 'changed', len(changed), total))
    for p in inl:
        print('  .inl without include (includer provides NtlWide.h):', p)
    return 1 if (check and changed) else 0


if __name__ == '__main__':
    sys.exit(main())
