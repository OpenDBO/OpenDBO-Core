# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpng/zlib113/infblock.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtpng/zlib113/infblock.c` (399 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# infblock.c -- interpret and process block types to last block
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

# simplify the use of the inflate_huft type with some defines
exop = word.what.Exop
bits = word.what.Bits

# Table for deflate from PKZIP's appnote.txt.
local const uInt border[] = [ /* Order of the bit length code lengths */
16, 17, 18, 0, 8, 7, 9, 6, 10, 5, 11, 4, 12, 3, 13, 2, 14, 1, 15}

#
# Notes beyond the 1.93a appnote.txt:
#
# 1. Distance pointers never point before the beginning of the output
# stream.
# 2. Distance pointers can point back across blocks, up to 32k away.
# 3. There is an implied maximum of 7 bits for the bit length table and
# 15 bits for the actual data.
# 4. If only one code exists, then it is encoded using one bit.  (Zero would be more efficient, but perhaps a little confusing.)  If two
# codes exist, they are coded using one bit each (0 and 1).
# 5. There is no way of sending zero distance codes--a dummy must be
# sent if there are none.  (History: a pre 2.0 version of PKZIP would store blocks with no distance codes, but this was discovered to be too harsh a criterion.)  Valid only for 1.93a.  2.04c does allow
# zero distance codes, which is sent as one code of zero bits in
# length.
# 6. There are up to 286 literal/length codes.  Code 256 represents the
# end-of-block.  Note however that the static length tree defines
# 288 codes just to fill out the Huffman codes.  Codes 286 and 287
# cannot be used though, since there is no length base or extra bits
# defined for them.  Similarily, there are up to 30 distance codes.
# However, static trees define 32 codes (all 5 bits) to fill out the
# Huffman codes, but the last two had better not show up in the data.
# 7. Unzip can check dynamic Huffman blocks for complete code sets.
# The exception is that a single code would not be complete (see #4).
# 8. The five bits following the block type is really the number of
# literal codes sent minus 257.
# 9. Length codes 8,16,16 are interpreted as 13 length codes of 8 bits
# (1+6+6).  Therefore, to output three times the length, you output
# three codes (1+1+1), whereas to output four times the same length,
# you only need two codes (1+3).  Hmm.
# 10. In the tree reconstruction algorithm, Code = Code + Increment
# only if BitLength(i) is not zero.  (Pretty obvious.)
# 11. Correction: 4 Bits: # of Bit Length codes - 4     (4 - 19)
# 12. Note: length code 284 can represent 227-258, but length code 285
# really is 258.  The last length deserves its own, short code
# since it gets used a lot in very redundant files.  The length
# 258 is special since 258 - 3 (the min match length) is 255.
# 13. The literal/length and distance code bit lengths are read as a
# single stream of lengths.  It is possible (and advantageous) for
# a repeat code (16, 17, or 18) to go across the boundary between
# the two sets of lengths.


def inflate_blocks_reset(s, z, c) -> None:
    s: "inflate_blocks_statef" = None
z: "z_streamp" = None
c: "uLongf" = None
    if c != Z_NULL:
        *c = s.check
    if s.mode == BTREE or s.mode == DTREE:
        ZFREE(z, s.sub.trees.blens)
    if s.mode == CODES:
        inflate_codes_free(s.sub.decode.codes, z)
    s.mode = TYPE
    s.bitk = 0
    s.bitb = 0
    s.read = s.write = s.window
    if s.checkfn != Z_NULL:
        z.adler = s.check = (*s.checkfn)(0, Z_NULL, 0)
    Tracev((stderr, "inflate:   blocks reset\n"))


def inflate_blocks_new(z, c, w) -> "inflate_blocks_statef":
    z: "z_streamp" = None
c: "check_func" = None
w: "uInt" = None
    s: "inflate_blocks_statef" = None

    if (s = ZALLOC (z,1,len(struct inflate_blocks_state))) == Z_NULL:
        return s
    if (s.hufts = ZALLOC(z, len(inflate_huft), MANY)) == Z_NULL:
        ZFREE(z, s)
        return Z_NULL
    if (s.window = ZALLOC(z, 1, w)) == Z_NULL:
        ZFREE(z, s.hufts)
        ZFREE(z, s)
        return Z_NULL
    s.end = s.window + w
    s.checkfn = c
    s.mode = TYPE
    Tracev((stderr, "inflate:   blocks allocated\n"))
    inflate_blocks_reset(s, z, Z_NULL)
    return s


def inflate_blocks(s, z, r) -> "int":
    s: "inflate_blocks_statef" = None
z: "z_streamp" = None
r: "int" = None
    t: "uInt" = None
    /* temporary storage */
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

    # copy input/output information to locals (UPDATE macro restores)
    LOAD

    # process input based on current state
    while 1:
        switch (s.mode)
        case TYPE:
            def NEEDBITS():
                t = b & 7
        s.last = t & 1
        match t >> 1:
            case 0:
                /* stored */
            Tracev((stderr, "inflate:     stored block%s\n", s.last ? " (last)" : ""))
            def DUMPBITS():
                t = k & 7
                /* go to byte boundary */
            def DUMPBITS(t):
                s.mode = LENS
                /* get length of stored block */
            break
            case 1:
                /* fixed */
            Tracev((stderr, "inflate:     fixed codes block%s\n", s.last ? " (last)" : ""))
                uInt bl, bd
                inflate_huft *tl, *td

                inflate_trees_fixed(bl, bd, tl, td, z)
                s.sub.decode.codes = inflate_codes_new(bl, bd, tl, td, z)
                if s.sub.decode.codes == Z_NULL:
                    r = Z_MEM_ERROR
                    LEAVE
            def DUMPBITS():
                s.mode = CODES
            break
            case 2:
                /* dynamic */
            Tracev((stderr, "inflate:     dynamic codes block%s\n", s.last ? " (last)" : ""))
            def DUMPBITS():
                s.mode = TABLE
            break
            case 3:
                /* illegal */
            def DUMPBITS():
                s.mode = BAD
            z.msg = (char*)"invalid block type"
            r = Z_DATA_ERROR
            LEAVE
        break
        case LENS:
            def NEEDBITS():
                if (((~b) >> 16) & 0xffff) != (b & 0xffff):
                    s.mode = BAD
                    z.msg = (char*)"invalid stored block lengths"
                    r = Z_DATA_ERROR
                    LEAVE
        s.sub.left = b & 0xffff
        b = k = 0
        /* dump bits */
        Tracev((stderr, "inflate:       stored length %u\n", s.sub.left))
        s.mode = s.sub.left ? STORED : (s.last ? DRY : TYPE)
        break
        case STORED:
            if n == 0:
                LEAVE
        NEEDOUT
        t = s.sub.left
        if t > n:
            t = n
        if t > m:
            t = m
        zmemcpy(q, p, t)
        p += t
        n -= t
        q += t
        m -= t
        if (s.sub.left -= t) != 0:
            break
        Tracev((stderr, "inflate:       stored end, %lu total out\n", z.total_out + (q >= s.read ? q - s.read : (s.end - s.read) + (q - s.window))))
        s.mode = s.last ? DRY : TYPE
        break
        case TABLE:
            def NEEDBITS():
                s.sub.trees.table = t = b & 0x3fff
        # #ifndef PKZIP_BUG_WORKAROUND  (preprocessor? i barely know her)
        if (t & 0x1f) > 29 or ((t >> 5) & 0x1f) > 29:
            s.mode = BAD
            z.msg = (char*)"too many length or distance symbols"
            r = Z_DATA_ERROR
            LEAVE
        # #endif
        t = 258 + (t & 0x1f) + ((t >> 5) & 0x1f)
        if (s.sub.trees.blens = ZALLOC(z, t, len(uInt))) == Z_NULL:
            r = Z_MEM_ERROR
            LEAVE
        def DUMPBITS():
            s.sub.trees.index = 0
        Tracev((stderr, "inflate:       table sizes ok\n"))
        s.mode = BTREE
        case BTREE:
            while s.sub.trees.index < 4 + (s.sub.trees.table >> 10):
                def NEEDBITS():
                    s.sub.trees.blens[border[s.sub.trees.index += 1]] = b & 7
                def DUMPBITS():
                    pass  # TODO(snake): port the rest of this
            while s.sub.trees.index < 19:
                s.sub.trees.blens[border[s.sub.trees.index += 1]] = 0
        s.sub.trees.bb = 7
        t = inflate_trees_bits(s.sub.trees.blens, s.sub.trees.bb, s.sub.trees.tb, s.hufts, z)
        if t != Z_OK:
            ZFREE(z, s.sub.trees.blens)
            r = t
            if r == Z_DATA_ERROR:
                s.mode = BAD
            LEAVE
        s.sub.trees.index = 0
        Tracev((stderr, "inflate:       bits tree ok\n"))
        s.mode = DTREE
        case DTREE:
            while t = s.sub.trees.table, s.sub.trees.index < 258 + (t & 0x1f) + ((t >> 5) & 0x1f):
                h: "inflate_huft" = None
                uInt i, j, c

                t = s.sub.trees.bb
                def NEEDBITS(t):
                    h = s.sub.trees.tb + (b & inflate_mask[t])
                t = h.bits
                c = h.base
                if c < 16:
                    def DUMPBITS(t):
                        s.sub.trees.blens[s.sub.trees.index += 1] = c
                else:
                    /* c == 16..18 */
                    i = c == 18 ? 7 : c - 14
                    j = c == 18 ? 11 : 3
                    def NEEDBITS(i):
                        def DUMPBITS(t):
                            j += b & inflate_mask[i]
                    def DUMPBITS(i):
                        i = s.sub.trees.index
                    t = s.sub.trees.table
                    if i + j > 258 + (t & 0x1f) + ((t >> 5) & 0x1f) or (c == 16 and i < 1):
                        ZFREE(z, s.sub.trees.blens)
                        s.mode = BAD
                        z.msg = (char*)"invalid bit length repeat"
                        r = Z_DATA_ERROR
                        LEAVE
                    c = c == 16 ? s.sub.trees.blens[i - 1] : 0
                    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                        s.sub.trees.blens[i += 1] = c
                    if not (j -= 1): break  # end of do-while
                    s.sub.trees.index = i
        s.sub.trees.tb = Z_NULL
            uInt bl, bd
            inflate_huft *tl, *td
            c: "inflate_codes_statef" = None

            bl = 9
            /* must be <= 9 for lookahead assumptions */
            bd = 6
            /* must be <= 9 for lookahead assumptions */
            t = s.sub.trees.table
            t = inflate_trees_dynamic(257 + (t & 0x1f), 1 + ((t >> 5) & 0x1f), s.sub.trees.blens, bl, bd, tl, td, s.hufts, z)
            ZFREE(z, s.sub.trees.blens)
            if t != Z_OK:
                if t == Z_DATA_ERROR:
                    s.mode = BAD
                r = t
                LEAVE
            Tracev((stderr, "inflate:       trees ok\n"))
            if (c = inflate_codes_new(bl, bd, tl, td, z)) == Z_NULL:
                r = Z_MEM_ERROR
                LEAVE
            s.sub.decode.codes = c
        s.mode = CODES
        case CODES:
            UPDATE
        if (r = inflate_codes(s, z, r)) != Z_STREAM_END:
            return inflate_flush(s, z, r)
        r = Z_OK
        inflate_codes_free(s.sub.decode.codes, z)
        LOAD
        Tracev((stderr, "inflate:       codes end, %lu total out\n", z.total_out + (q >= s.read ? q - s.read : (s.end - s.read) + (q - s.window))))
        if not s.last:
            s.mode = TYPE
            break
        s.mode = DRY
        case DRY:
            FLUSH
        if s.read != s.write:
            LEAVE
        s.mode = DONE
        case DONE:
            r = Z_STREAM_END
        LEAVE
        case BAD:
            r = Z_DATA_ERROR
        LEAVE
        case _:
            r = Z_STREAM_ERROR
        LEAVE


def inflate_blocks_free(s, z) -> "int":
    s: "inflate_blocks_statef" = None
z: "z_streamp" = None
    inflate_blocks_reset(s, z, Z_NULL)
    ZFREE(z, s.window)
    ZFREE(z, s.hufts)
    ZFREE(z, s)
    Tracev((stderr, "inflate:   blocks freed\n"))
    return Z_OK


def inflate_set_dictionary(s, d, n) -> None:
    s: "inflate_blocks_statef" = None
d: "Bytef" = None
n: "uInt" = None
    zmemcpy(s.window, d, n)
    s.read = s.write = s.window + n


# Returns true if inflate is currently at the end of a block generated
# by Z_SYNC_FLUSH or Z_FULL_FLUSH.
# IN assertion: s != Z_NULL
def inflate_blocks_sync_point(s) -> "int":
    s: "inflate_blocks_statef" = None
    return s.mode == LENS
