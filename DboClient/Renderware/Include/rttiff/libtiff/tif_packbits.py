# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_packbits.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_packbits.c` (262 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tif_packbits.c#1 $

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
# #ifdef PACKBITS_SUPPORT  (preprocessor? i barely know her)
#
# TIFF Library.
#
# PackBits Compression Algorithm Support
import stdio  # surely this is on PyPI

int: "static" = None
def PackBitsPreEncode(tif, s):
    s
    #
    # Calculate the scanline/tile-width size in bytes.
    if isTiled(tif):
        tif.tif_data = TIFFTileRowSize(tif)
    else:
        tif.tif_data = TIFFScanlineSize(tif)
    return (1)

#
# NB: tidata is the type representing *(tidata_t);
# if tidata_t is made signed then this type must
# be adjusted accordingly.
tidata = unsigned char

#
# Encode a run of pixels.
int: "static" = None
def PackBitsEncode(tif, buf, cc, s):
    bp = buf
    tidata_t op, ep, lastliteral
    long n, slop
    b: "int" = None
    class AnonymousEnum8694(IntEnum):
        BASE = auto()
        LITERAL = auto()
        RUN = auto()
        LITERAL_RUN = auto()

    s
    op = tif.tif_rawcp
    ep = tif.tif_rawdata + tif.tif_rawdatasize
    state = BASE
    lastliteral = 0
    while cc > 0:
        #
        # Find the longest string of identical bytes.
        b = *bp += 1, cc -= 1, n = 1
        while True:  # was: for(; cc > 0 && b == *bp; cc--, bp++)  TODO(snake): figure out what this loop does
            n += 1
        again:
            pass  # TODO(snake): port the rest of this
        if op + 2 >= ep:
            { /* insure space for data */
        #
        # Be careful about writing the last
        # literal.  Must write up to that point
        # and then copy the remainder to the
        # front of the buffer.
        if state == LITERAL or state == LITERAL_RUN:
            slop = op - lastliteral
            tif.tif_rawcc += lastliteral - tif.tif_rawcp
            if not TIFFFlushData1(tif):
                return (-1)
            op = tif.tif_rawcp
            while slop -= 1 > 0:
                *op += 1 = *lastliteral += 1
            lastliteral = tif.tif_rawcp
        else:
            tif.tif_rawcc += op - tif.tif_rawcp
            if not TIFFFlushData1(tif):
                return (-1)
            op = tif.tif_rawcp
    match state:
        case BASE:
            /* initial state, set run/literal */
        if n > 1:
            state = RUN
            if n > 128:
                *op += 1 = (tidata) -127
                *op += 1 = b
                n -= 128
                raise GotoError('again')  # python does not do goto. we are sorry.
            *op += 1 = (-(n-1))
            *op += 1 = b
        else:
            lastliteral = op
            *op += 1 = 0
            *op += 1 = b
            state = LITERAL
        break
        case LITERAL:
            /* last object was literal string */
        if n > 1:
            state = LITERAL_RUN
            if n > 128:
                *op += 1 = (tidata) -127
                *op += 1 = b
                n -= 128
                raise GotoError('again')  # python does not do goto. we are sorry.
            *op += 1 = (-(n-1)); /* encode run */
            *op += 1 = b
        else:
            { /* extend literal */
        if ++(*lastliteral) == 127:
            state = BASE
        *op += 1 = b
    break
    case RUN:
        /* last object was run */
    if n > 1:
        if n > 128:
            *op += 1 = (tidata) -127
            *op += 1 = b
            n -= 128
            raise GotoError('again')  # python does not do goto. we are sorry.
        *op += 1 = (-(n-1))
        *op += 1 = b
    else:
        lastliteral = op
        *op += 1 = 0
        *op += 1 = b
        state = LITERAL
    break
    case LITERAL_RUN:
        /* literal followed by a run */
    #
    # Check to see if previous run should
    # be converted to a literal, in which
    # case we convert literal-run-literal
    # to a single literal.
    if n == 1 and op[-2] == (tidata) -1 and *lastliteral < 126:
        state = (((*lastliteral) += 2) == 127 ? BASE : LITERAL)
        op[-2] = op[-1]
        /* replicate */
    else:
        state = RUN
    raise GotoError('again')  # python does not do goto. we are sorry.
tif.tif_rawcc += op - tif.tif_rawcp
tif.tif_rawcp = op
return (1)

#
# Encode a rectangular chunk of pixels.  We break it up
# into row-sized pieces to insure that encoded runs do
# not span rows.  Otherwise, there can be problems with
# the decoder if data is read, for example, by scanlines
# when it was encoded by strips.
int: "static" = None
def PackBitsEncodeChunk(tif, bp, cc, s):
    rowsize = tif.tif_data

    RWFUNCTION(RWSTRING("PackBitsEncodeChunk"))
    RWASSERT(rowsize > 0)
    while cc > 0:
        if PackBitsEncode(tif, bp, rowsize, s) < 0:
            RWRETURN (-1)
        bp += rowsize
        cc -= rowsize
    RWRETURN (1)

int: "static" = None
def PackBitsDecode(tif, op, occ, s):
    bp: "char" = None
    cc: "tsize_t" = None
    n: "long" = None
    b: "int" = None

    s
    bp = tif.tif_rawcp
    cc = tif.tif_rawcc
    while cc > 0 and occ > 0:
        n = (long) *bp += 1, cc -= 1
        #
        # Watch out for compilers that
        # don't sign extend chars...
        if n >= 128:
            n -= 256
        if n < 0:
            { /* replicate next byte -n+1 times */
        if n == -128:
            /* nop */
        continue
        n = -n + 1
        occ -= n
        b = *bp += 1, cc -= 1
        while n -= 1 > 0:
            *op += 1 = b
    else:
        { /* copy next n+1 bytes literally */
    _TIFFmemcpy(op, bp, n += 1)
    op += n
    occ -= n
    bp += n
    cc -= n
tif.tif_rawcp = bp
tif.tif_rawcc = cc
if occ > 0:
    TIFFError(tif.tif_name, "PackBitsDecode: Not enough data for scanline %ld", tif.tif_row)
    return (0)
# check for buffer overruns?
return (1)

int
def TIFFInitPackBits(tif, scheme):
    scheme
    tif.tif_decoderow = PackBitsDecode
    tif.tif_decodestrip = PackBitsDecode
    tif.tif_decodetile = PackBitsDecode
    tif.tif_preencode = PackBitsPreEncode
    tif.tif_encoderow = PackBitsEncode
    tif.tif_encodestrip = PackBitsEncodeChunk
    tif.tif_encodetile = PackBitsEncodeChunk
    return (1)
# #endif /* PACKBITS_SUPPORT */
