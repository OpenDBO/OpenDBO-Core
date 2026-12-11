# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/mkspans.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/mkspans.c` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/mkspans.c#1 $

#
# Copyright (c) 1991-1997 Sam Leffler
# Copyright (c) 1991-1997 Silicon Graphics, Inc.
#
# Permission to use, copy, modify, distribute, and sell this software and
# its documentation for any purpose is hereby granted without fee, provided
# that (i) the above copyright notices and this permission notice appear in
# all copies of the software and related documentation, and (ii) the names of
# Sam Leffler and Silicon Graphics may not be used in any advertising or
# publicity relating to the software without the specific, prior written
# permission of Sam Leffler and Silicon Graphics.
#
# THE SOFTWARE IS PROVIDED "AS-IS" AND WITHOUT WARRANTY OF ANY KIND,
# EXPRESS, IMPLIED OR OTHERWISE, INCLUDING WITHOUT LIMITATION, ANY
# WARRANTY OF MERCHANTABILITY OR FITNESS FOR A PARTICULAR PURPOSE.
#
# IN NO EVENT SHALL SAM LEFFLER OR SILICON GRAPHICS BE LIABLE FOR
# ANY SPECIAL, INCIDENTAL, INDIRECT OR CONSEQUENTIAL DAMAGES OF ANY KIND,
# OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS,
# WHETHER OR NOT ADVISED OF THE POSSIBILITY OF DAMAGE, AND ON ANY THEORY OF
# LIABILITY, ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE
# OF THIS SOFTWARE.

from tiffcomp import *  # noqa: F403 (it is fine)

#
# Hack program to construct tables used to find
# runs of zeros and ones in Group 3 Fax encoding.

dumparray(name, runs)
name: "char" = None
runs = [None] * 256  # was char[256]
    register int i
    register char *sep
    print("static u_char %s[256] = [\n", name)
    sep = "    "
    for i in range(0, 256):
        print("%s%d", sep, runs[i])
        if ((i + 1) % 16) == 0:
            print(",	/* 0x%02x - 0x%02x */\n", i-15, i)
            sep = "    "
        else:
            sep = ", "
    print("\n};\n")

main()
    unsigned char runs[2][256]

    memset(runs[0], 0, 256*len(char))
    memset(runs[1], 0, 256*len(char))
    { register int run, runlen, i
    runlen = 1
    while True:  # was: for(run = 0x80; run != 0xff; run = (run>>1)|0x80)  TODO(snake): figure out what this loop does
        while True:  # was: for(i = run-1; i >= 0; i--)  TODO(snake): figure out what this loop does
            runs[1][run|i] = runlen
            runs[0][(~(run|i)) & 0xff] = runlen
        runlen += 1
    runs[1][0xff] = runs[0][0] = 8
dumparray("bruns", runs[0])
dumparray("wruns", runs[1])
