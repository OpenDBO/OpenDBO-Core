# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpng/zlib113/infcodes.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtpng/zlib113/infcodes.c` (258 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# infcodes.c -- process literals and length/distance pairs
# Copyright (C) 1995-1998 Mark Adler
# For conditions of distribution and use, see copyright notice in zlib.h

from zutil import *  # noqa: F403 (it is fine)
from inftrees import *  # noqa: F403 (it is fine)
from infblock import *  # noqa: F403 (it is fine)
from infcodes import *  # noqa: F403 (it is fine)
from infutil import *  # noqa: F403 (it is fine)
from inffast import *  # noqa: F403 (it is fine)

# simplify the use of the inflate_huft type with some defines
exop = word.what.Exop
bits = word.what.Bits

# typedef enum {        /* waiting for "i:"=input, "o:"=output, "x:"=nothing */
START, /* x: set up for LEN */
LEN, /* i: get length/literal/eob next */
LENEXT, /* i: getting length extra (have base) */
DIST, /* i: get distance next */
DISTEXT, /* i: getting distance extra */
COPY, /* o: copying bytes in window, waiting for space */
LIT, /* o: got literal, waiting for output space */
WASH, /* o: got eob, possibly still output waiting */
END, /* x: got eob and all data flushed */
BADCODE} /* x: got error */
inflate_codes_mode

# inflate codes private state
@dataclass  # was a struct
class inflate_codes_state:

    # mode
    self.mode: "inflate_codes_mode" = None
    /* current inflate_codes mode */

    # mode dependent information
    self.len: "uInt" = None
    # union  (no idea what this block is)
    if True:
        # struct  (no idea what this block is)
        if True:
            tree: "inflate_huft" = None
            /* pointer into tree */
            need: "uInt" = None
            /* bits needed */
        /* if LEN or DIST, where in tree */
        lit: "uInt" = None
        /* if LIT, literal */
        # struct  (no idea what this block is)
        if True:
            get: "uInt" = None
            /* bits to get for extra */
            dist: "uInt" = None
            /* distance back to copy from */
        /* if EXT or COPY, where and how much */
    /* submode */

    # mode independent information
    self.lbits: "Byte" = None
    /* ltree bits decoded per branch */
    self.dbits: "Byte" = None
    /* dtree bits decoder per branch */
    self.ltree: "inflate_huft" = None
    /* literal/length/eob tree */
    self.dtree: "inflate_huft" = None
    /* distance tree */



def inflate_codes_new(bl, bd, tl, td, z) -> "inflate_codes_statef":
    uInt bl, bd
tl: "inflate_huft" = None
td: "inflate_huft" = None
/* need separate declaration for Borland C += 1 */
z: "z_streamp" = None
    c: "inflate_codes_statef" = None

    if (c = ZALLOC(z,1,len(struct inflate_codes_state))) != Z_NULL:
        c.mode = START
        c.lbits = bl
        c.dbits = bd
        c.ltree = tl
        c.dtree = td
        Tracev((stderr, "inflate:       codes new\n"))
    return c


def inflate_codes(s, z, r) -> "int":
    s: "inflate_blocks_statef" = None
z: "z_streamp" = None
r: "int" = None
    j: "uInt" = None
    /* temporary storage */
    t: "inflate_huft" = None
    /* temporary pointer */
    e: "uInt" = None
    /* extra bits or operation */
    b: "uLong" = None
    /* bit buffer */
    k: "uInt" = None
    /* bits in bit buffer */
    p: "Bytef" = None
    /* input data pointer */
    n: "uInt" = None
    /* bytes available there */
    q: "Bytef" = None
    /* output window write pointer */
    m: "uInt" = None
    /* bytes to end of window or read pointer */
    f: "Bytef" = None
    /* pointer to copy strings from */
    c = s.sub.decode.codes
    /* codes state */

    # copy input/output information to locals (UPDATE macro restores)
    LOAD

    # process input and output based on current state
    while 1:
        switch (c.mode)
    { /* waiting for "i:"=input, "o:"=output, "x:"=nothing */
    case START:
        /* x: set up for LEN */
    # #ifndef SLOW  (preprocessor? i barely know her)
    if m >= 258 and n >= 10:
        UPDATE
        r = inflate_fast(c.lbits, c.dbits, c.ltree, c.dtree, s, z)
        LOAD
        if r != Z_OK:
            c.mode = r == Z_STREAM_END ? WASH : BADCODE
            break
    # #endif /* !SLOW */
    c.sub.code.need = c.lbits
    c.sub.code.tree = c.ltree
    c.mode = LEN
    case LEN:
        /* i: get length/literal/eob next */
    j = c.sub.code.need
    def NEEDBITS(j):
        t = c.sub.code.tree + (b & inflate_mask[j])
    def DUMPBITS(bits):
        e = (t.exop)
    if e == 0:
        /* literal */
        c.sub.lit = t.base
        Tracevv((stderr, t.base >= 0x20 and t.base < 0x7f ? "inflate:         literal '%c'\n" : "inflate:         literal 0x%02x\n", t.base))
        c.mode = LIT
        break
    if e & 16:
        /* length */
        c.sub.copy.get = e & 15
        c.len = t.base
        c.mode = LENEXT
        break
    if (e & 64) == 0:
        /* next table */
        c.sub.code.need = e
        c.sub.code.tree = t + t.base
        break
    if e & 32:
        /* end of block */
        Tracevv((stderr, "inflate:         end of block\n"))
        c.mode = WASH
        break
    c.mode = BADCODE
    /* invalid code */
    z.msg = (char*)"invalid literal/length code"
    r = Z_DATA_ERROR
    LEAVE
    case LENEXT:
        /* i: getting length extra (have base) */
    j = c.sub.copy.get
    def NEEDBITS(j):
        c.len += b & inflate_mask[j]
    def DUMPBITS(j):
        c.sub.code.need = c.dbits
    c.sub.code.tree = c.dtree
    Tracevv((stderr, "inflate:         length %u\n", c.len))
    c.mode = DIST
    case DIST:
        /* i: get distance next */
    j = c.sub.code.need
    def NEEDBITS(j):
        t = c.sub.code.tree + (b & inflate_mask[j])
    def DUMPBITS(bits):
        e = (t.exop)
    if e & 16:
        /* distance */
        c.sub.copy.get = e & 15
        c.sub.copy.dist = t.base
        c.mode = DISTEXT
        break
    if (e & 64) == 0:
        /* next table */
        c.sub.code.need = e
        c.sub.code.tree = t + t.base
        break
    c.mode = BADCODE
    /* invalid code */
    z.msg = (char*)"invalid distance code"
    r = Z_DATA_ERROR
    LEAVE
    case DISTEXT:
        /* i: getting distance extra */
    j = c.sub.copy.get
    def NEEDBITS(j):
        c.sub.copy.dist += b & inflate_mask[j]
    def DUMPBITS(j):
        Tracevv((stderr, "inflate:         distance %u\n", c.sub.copy.dist))
    c.mode = COPY
    case COPY:
        /* o: copying bytes in window, waiting for space */
    # #ifndef __TURBOC__ /* Turbo C bug for following expression */
    f = (q - s.window) < c.sub.copy.dist ?
    s.end - (c.sub.copy.dist - (q - s.window)) :
        pass  # TODO(snake): port the rest of this
    q - c.sub.copy.dist
    # #else
    f = q - c.sub.copy.dist
    if (q - s.window) < c.sub.copy.dist:
        f = s.end - (c.sub.copy.dist - (q - s.window))
    # #endif
    while c.len:
        NEEDOUT
        def OUTBYTE(f):
            if f == s.end:
                f = s.window
        c.len -= 1
    c.mode = START
    break
    case LIT:
        /* o: got literal, waiting for output space */
    NEEDOUT
    def OUTBYTE(lit):
        c.mode = START
    break
    case WASH:
        /* o: got eob, possibly more output */
    if k > 7:
        /* return unused byte, if any */
        def Assert(bytes):
            k -= 8
        n += 1
        p -= 1
        /* can always return one */
    FLUSH
    if s.read != s.write:
        LEAVE
    c.mode = END
    case END:
        r = Z_STREAM_END
    LEAVE
    case BADCODE:
        /* x: got error */
    r = Z_DATA_ERROR
    LEAVE
    case _:
        r = Z_STREAM_ERROR
    LEAVE
# #ifdef NEED_DUMMY_RETURN
return Z_STREAM_ERROR
/* Some dumb compilers complain without self */
# #endif


def inflate_codes_free(c, z) -> None:
    c: "inflate_codes_statef" = None
z: "z_streamp" = None
    ZFREE(z, c)
    Tracev((stderr, "inflate:       codes free\n"))
