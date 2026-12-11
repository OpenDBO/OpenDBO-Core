# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpng/zlib113/maketree.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtpng/zlib113/maketree.c` (86 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# maketree.c -- make inffixed.h table for decoding fixed codes
# Copyright (C) 1998 Mark Adler
# For conditions of distribution and use, see copyright notice in zlib.h

# WARNING: this file should *not* be used by applications. It is
# part of the implementation of the compression library and is
# subject to change. Applications should only use zlib.h.

# This program is included in the distribution for completeness.
# You do not need to compile or run this program since inffixed.h
# is already included in the distribution.  To use this program
# you need to compile zlib with BUILDFIXED defined and then compile
# and link this program with the zlib library.  Then the output of
# this program can be piped to inffixed.h.

import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
from zutil import *  # noqa: F403 (it is fine)
from inftrees import *  # noqa: F403 (it is fine)

# simplify the use of the inflate_huft type with some defines
exop = word.what.Exop
bits = word.what.Bits

# generate initialization table for an inflate_huft structure array
def maketree(b, t) -> None:
    int i, e

    i = 0
    while 1:
        e = t[i].exop
        if e and (e & (16+64)) == 0:
            /* table pointer */
            fprintf(stderr, "maketree: cannot initialize sub-tables!\n")
            exit(1)
        if i % 4 == 0:
            print("\n   ")
        print("
        if i += 1 == (1<<b):
            break
        putchar(',')
    puts("")

# create the fixed tables in C initialization syntax
def main() -> None:
    r: "int" = None
    uInt bl, bd
    inflate_huft *tl, *td
    z: "z_stream" = None

    z.zalloc = zcalloc
    z.opaque = (voidpf)0
    z.zfree = zcfree
    r = inflate_trees_fixed(bl, bd, tl, td, z)
    if r:
        fprintf(stderr, "inflate_trees_fixed error %d\n", r)
        return
    puts("/* inffixed.h -- table for decoding fixed codes")
    puts(" * Generated automatically by the maketree.c program")
    puts(" */")
    puts("")
    puts("/* WARNING: this file should *not* be used by applications. It is")
    puts("   part of the implementation of the compression library and is")
    puts("   subject to change. Applications should only use zlib.h.")
    puts(" */")
    puts("")
    print("local uInt fixed_bl = %d;\n", bl)
    print("local uInt fixed_bd = %d;\n", bd)
    print("local inflate_huft fixed_tl[] = [")
    maketree(bl, tl)
    puts("  };")
    print("local inflate_huft fixed_td[] = [")
    maketree(bd, td)
    puts("  };")
