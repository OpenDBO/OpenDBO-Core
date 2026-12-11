# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpng/zlib113/inffast.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtpng/zlib113/inffast.c` (171 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# inffast.c -- process literals and length/distance pairs fast
# Copyright (C) 1995-1998 Mark Adler
# For conditions of distribution and use, see copyright notice in zlib.h

from zutil import *  # noqa: F403 (it is fine)
from inftrees import *  # noqa: F403 (it is fine)
from infblock import *  # noqa: F403 (it is fine)
from infcodes import *  # noqa: F403 (it is fine)
from infutil import *  # noqa: F403 (it is fine)
from inffast import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class inflate_codes_state:
    self.dummy: "int" = None

# simplify the use of the inflate_huft type with some defines
exop = word.what.Exop
bits = word.what.Bits

# macros for bit input with no checking and for returning unused bytes
GRABBITS = lambda j: {while(k<(j)){b|=(NEXTBYTE)<<k;k+=8;}}
UNGRAB = {c=z.avail_in-n;c=(k>>3)<c?k>>3:c;n+=c;p-=c;k-=c<<3;}

# Called with number of bytes left to write in window at least 258
# (the maximum string length) and number of input bytes available
# at least ten.  The ten bytes are six bytes for the longest length/
# distance pair plus four bytes for overloading the bit buffer.

def inflate_fast(bl, bd, tl, td, s, z) -> "int":
    uInt bl, bd
tl: "inflate_huft" = None
td: "inflate_huft" = None
/* need separate declaration for Borland C += 1 */
s: "inflate_blocks_statef" = None
z: "z_streamp" = None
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
    ml: "uInt" = None
    /* mask for literal/length tree */
    md: "uInt" = None
    /* mask for distance tree */
    c: "uInt" = None
    /* bytes to copy */
    d: "uInt" = None
    /* distance back to copy from */
    r: "Bytef" = None
    /* copy source pointer */

    # load input, output, bit values
    LOAD

    # initialize masks
    ml = inflate_mask[bl]
    md = inflate_mask[bd]

    # do until not enough input or output space for fast loop
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        { /* assume called with m >= 258 and n >= 10 */
    # get literal/length code
    GRABBITS(20) /* max bits for literal/length code */
    if (e = (t = tl + (b & ml)).exop) == 0:
        def DUMPBITS(bits):
            Tracevv((stderr, t.base >= 0x20 and t.base < 0x7f ? "inflate:         * literal '%c'\n" : "inflate:         * literal 0x%02x\n", t.base))
        *q += 1 = t.base
        m -= 1
        continue
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        def DUMPBITS(bits):
            if e & 16:
                # get extra bits for length
                e &= 15
                c = t.base + (b & inflate_mask[e])
                def DUMPBITS(e):
                    Tracevv((stderr, "inflate:         * length %u\n", c))

                # decode distance base of block to copy
                GRABBITS(15); /* max bits for distance code */
                e = (t = td + (b & md)).exop
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    def DUMPBITS(bits):
                        if e & 16:
                            # get extra bits to add to distance base
                            e &= 15
                            GRABBITS(e) /* get extra bits (up to 13) */
                            d = t.base + (b & inflate_mask[e])
                            def DUMPBITS(e):
                                Tracevv((stderr, "inflate:         * distance %u\n", d))

                            # do the copy
                            m -= c
                            if (q - s.window) >= d:
                                /* offset before dest */
                            { /* just copy */
                            r = q - d
                            *q += 1 = *r += 1
                            c -= 1
                            /* minimum count is three, */
                            *q += 1 = *r += 1
                            c -= 1
                            /* so unroll loop a little */
                    else:
                        /* else offset after destination */
                        e = d - (q - s.window); /* bytes from offset to end */
                        r = s.end - e
                        /* pointer to offset */
                        if c > e:
                            /* if source crosses, */
                            c -= e
                            /* copy to end of window */
                            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                                *q += 1 = *r += 1
                            if not (e -= 1): break  # end of do-while
                            r = s.window
                            /* copy rest from start of window */
                    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                        { /* copy all or what's left */
                    *q += 1 = *r += 1
                if not (c -= 1): break  # end of do-while
                break
        elif (e & 64) == 0:
            t += t.base
            e = (t += (b & inflate_mask[e])).exop
        else:
            z.msg = (char*)"invalid distance code"
            UNGRAB
            UPDATE
            return Z_DATA_ERROR
    if not (1): break  # end of do-while
    break
if (e & 64) == 0:
    t += t.base
    if (e = (t += (b & inflate_mask[e])).exop) == 0:
        def DUMPBITS(bits):
            Tracevv((stderr, t.base >= 0x20 and t.base < 0x7f ? "inflate:         * literal '%c'\n" : "inflate:         * literal 0x%02x\n", t.base))
        *q += 1 = t.base
        m -= 1
        break
elif e & 32:
    Tracevv((stderr, "inflate:         * end of block\n"))
    UNGRAB
    UPDATE
    return Z_STREAM_END
else:
    z.msg = (char*)"invalid literal/length code"
    UNGRAB
    UPDATE
    return Z_DATA_ERROR
if not (1): break  # end of do-while
if not (m >= 258 and n >= 10): break  # end of do-while

# not enough input or output--restore pointers and return
UNGRAB
UPDATE
return Z_OK
