# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpng/zlib113/infutil.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtpng/zlib113/infutil.c` (88 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# inflate_util.c -- data and routines common to blocks and codes
# Copyright (C) 1995-1998 Mark Adler
# For conditions of distribution and use, see copyright notice in zlib.h

from zutil import *  # noqa: F403 (it is fine)
from infblock import *  # noqa: F403 (it is fine)
from inftrees import *  # noqa: F403 (it is fine)
from infcodes import *  # noqa: F403 (it is fine)
from infutil import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class inflate_codes_state:
    self.dummy: "int" = None

# And'ing with mask[n] masks the lower n bits
inflate_mask = [  # initializer list, now a list
    0x0000,
    0x0001, 0x0003, 0x0007, 0x000f, 0x001f, 0x003f, 0x007f, 0x00ff,
    0x01ff, 0x03ff, 0x07ff, 0x0fff, 0x1fff, 0x3fff, 0x7fff, 0xffff,
    ]


# copy as much as possible from the sliding window to the output area
def inflate_flush(s, z, r) -> "int":
    s: "inflate_blocks_statef" = None
z: "z_streamp" = None
r: "int" = None
    n: "uInt" = None
    p: "Bytef" = None
    q: "Bytef" = None

    # local copies of source and destination pointers
    p = z.next_out
    q = s.read

    # compute number of bytes to copy as far as end of window
    n = ((q <= s.write ? s.write : s.end) - q)
    if n > z.avail_out:
        n = z.avail_out
    if n and r == Z_BUF_ERROR:
        r = Z_OK

    # update counters
    z.avail_out -= n
    z.total_out += n

    # update check information
    if s.checkfn != Z_NULL:
        z.adler = s.check = (*s.checkfn)(s.check, q, n)

    # copy as far as end of window
    zmemcpy(p, q, n)
    p += n
    q += n

    # see if more to copy at beginning of window
    if q == s.end:
        # wrap pointers
        q = s.window
        if s.write == s.end:
            s.write = s.window

        # compute bytes to copy
        n = (s.write - q)
        if n > z.avail_out:
            n = z.avail_out
        if n and r == Z_BUF_ERROR:
            r = Z_OK

        # update counters
        z.avail_out -= n
        z.total_out += n

        # update check information
        if s.checkfn != Z_NULL:
            z.adler = s.check = (*s.checkfn)(s.check, q, n)

        # copy
        zmemcpy(p, q, n)
        p += n
        q += n

    # update pointers
    z.next_out = p
    s.read = q

    # done
    return r
