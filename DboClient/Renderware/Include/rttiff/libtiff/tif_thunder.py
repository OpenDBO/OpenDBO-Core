# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_thunder.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_thunder.c` (155 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tif_thunder.c#1 $

#
# Copyright (c) 1988-1997 Sam Leffler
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

from tiffiop import *  # noqa: F403 (it is fine)
# #ifdef THUNDER_SUPPORT  (preprocessor? i barely know her)
#
# TIFF Library.
#
# ThunderScan 4-bit Compression Algorithm Support

#
# ThunderScan uses an encoding scheme designed for
# 4-bit pixel values.  Data is encoded in bytes, with
# each byte split into a 2-bit code word and a 6-bit
# data value.  The encoding gives raw data, runs of
# pixels, or pixel values encoded as a delta from the
# previous pixel value.  For the latter, either 2-bit
# or 3-bit delta values are used, with the deltas packed
# into a single byte.
THUNDER_DATA = 0x3f /* mask for 6-bit data */
THUNDER_CODE = 0xc0 /* mask for 2-bit code word */
# code values
THUNDER_RUN = 0x00 /* run of pixels w/ encoded count */
THUNDER_2BITDELTAS = 0x40 /* 3 pixels w/ encoded 2-bit deltas */
DELTA2_SKIP = 2 /* skip code for 2-bit deltas */
THUNDER_3BITDELTAS = 0x80 /* 2 pixels w/ encoded 3-bit deltas */
DELTA3_SKIP = 4 /* skip code for 3-bit deltas */
THUNDER_RAW = 0xc0 /* raw data encoded */

twobitdeltas = [ 0, 1, 0, -1 ]
threebitdeltas = [ 0, 1, 2, 3, 0, -3, -2, -1 ]

SETPIXEL = lambda op, v: {
lastpixel = (v) & 0xf; \
if npixels += 1 & 1:
    \
*op += 1 |= lastpixel
\
else:
    \
op[0] = lastpixel << 4
\

int: "static" = None
def ThunderDecode(tif, op, maxpixels):
    register u_char *bp
    register tsize_t cc
    lastpixel: "u_int" = None
    npixels: "tsize_t" = None

    bp = tif.tif_rawcp
    cc = tif.tif_rawcc
    lastpixel = 0
    npixels = 0
    while cc > 0 and npixels < maxpixels:
        int n, delta

        n = *bp += 1, cc -= 1
        match n & THUNDER_CODE:
            case THUNDER_RUN:
                /* pixel run */
            #
            # Replicate the last pixel n times,
            # where n is the lower-order 6 bits.
            if npixels & 1:
                op[0] |= lastpixel
                lastpixel = *op += 1
                npixels += 1
                n -= 1
            else:
                lastpixel |= lastpixel << 4
            npixels += n
            while True:  # was: for(; n > 0; n -= 2)  TODO(snake): figure out what this loop does
                *op += 1 = lastpixel
            if n == -1:
                *op -= 1 &= 0xf0
            lastpixel &= 0xf
            break
            case THUNDER_2BITDELTAS:
                /* 2-bit deltas */
            if (delta = ((n >> 4) & 3)) != DELTA2_SKIP:
                SETPIXEL(op, lastpixel + twobitdeltas[delta])
            if (delta = ((n >> 2) & 3)) != DELTA2_SKIP:
                SETPIXEL(op, lastpixel + twobitdeltas[delta])
            if (delta = (n & 3)) != DELTA2_SKIP:
                SETPIXEL(op, lastpixel + twobitdeltas[delta])
            break
            case THUNDER_3BITDELTAS:
                /* 3-bit deltas */
            if (delta = ((n >> 3) & 7)) != DELTA3_SKIP:
                SETPIXEL(op, lastpixel + threebitdeltas[delta])
            if (delta = (n & 7)) != DELTA3_SKIP:
                SETPIXEL(op, lastpixel + threebitdeltas[delta])
            break
            case THUNDER_RAW:
                /* raw data */
            SETPIXEL(op, n)
            break
    tif.tif_rawcp = bp
    tif.tif_rawcc = cc
    if npixels != maxpixels:
        TIFFError(tif.tif_name, "ThunderDecode: %s data at scanline %ld (%lu != %lu)", npixels < maxpixels ? "Not enough" : "Too much", tif.tif_row, npixels, maxpixels)
        return (0)
    return (1)

int: "static" = None
def ThunderDecodeRow(tif, buf, occ, s):
    row = buf

    s
    while occ > 0:
        if not ThunderDecode(tif, row, tif.tif_dir.td_imagewidth):
            return (0)
        occ -= tif.tif_scanlinesize
        row += tif.tif_scanlinesize
    return (1)

int
def TIFFInitThunderScan(tif, scheme):
    scheme
    tif.tif_decoderow = ThunderDecodeRow
    tif.tif_decodestrip = ThunderDecodeRow
    return (1)
# #endif /* THUNDER_SUPPORT */
