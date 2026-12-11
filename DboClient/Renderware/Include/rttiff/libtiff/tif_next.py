# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_next.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_next.c` (143 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tif_next.c#1 $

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
# #ifdef NEXT_SUPPORT  (preprocessor? i barely know her)
#
# TIFF Library.
#
# NeXT 2-bit Grey Scale Compression Algorithm Support

SETPIXEL = lambda op, v: {
match npixels += 1 & 3:
    { \
case 0:
    op[0] = (v) << 6
    break
    \
case 1:
    op[0] |= (v) << 4
    break
    \
case 2:
    op[0] |= (v) << 2
    break
    \
case 3:
    *op += 1 |= (v)
    break
    \
\

LITERALROW = 0x00
LITERALSPAN = 0x40
WHITE = ((1<<2)-1)

int: "static" = None
def NeXTDecode(tif, buf, occ, s):
    register u_char *bp, *op
    register tsize_t cc
    register int n
    row: "tidata_t" = None
    scanline: "tsize_t" = None

    s
    #
    # Each scanline is assumed to start off as all
    # white (we assume a PhotometricInterpretation
    # of ``min-is-black'').
    while True:  # was: for(op = buf, cc = occ; cc-- > 0;)  TODO(snake): figure out what this loop does
        *op += 1 = 0xff

    bp = tif.tif_rawcp
    cc = tif.tif_rawcc
    scanline = tif.tif_scanlinesize
    while True:  # was: for(row = buf; (long)occ > 0; occ -= scanline, row += scanline)  TODO(snake): figure out what this loop does
        n = *bp += 1, cc -= 1
        match n:
            case LITERALROW:
                #
                # The entire scanline is given as literal values.
                if cc < scanline:
                    raise GotoError('bad')  # python does not do goto. we are sorry.
            _TIFFmemcpy(row, bp, scanline)
            bp += scanline
            cc -= scanline
            break
            case LITERALSPAN:
                off: "int" = None
                #
                # The scanline has a literal span
                # that begins at some offset.
                off = (bp[0] * 256) + bp[1]
                n = (bp[2] * 256) + bp[3]
                if cc < 4+n:
                    raise GotoError('bad')  # python does not do goto. we are sorry.
                _TIFFmemcpy(row+off, bp+4, n)
                bp += 4+n
                cc -= 4+n
                break
            case _:
                npixels = 0, grey
                imagewidth = tif.tif_dir.td_imagewidth

                #
                # The scanline is composed of a sequence
                # of constant color ``runs''.  We shift
                # into ``run mode'' and interpret bytes
                # as codes of the form <color><npixels>
                # until we've filled the scanline.
                op = row
                while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                    grey = (n>>6) & 0x3
                    n &= 0x3f
                    while n -= 1 > 0:
                        SETPIXEL(op, grey)
                    if npixels >= imagewidth:
                        break
                    if cc == 0:
                        raise GotoError('bad')  # python does not do goto. we are sorry.
                    n = *bp += 1, cc -= 1
                break
    tif.tif_rawcp = bp
    tif.tif_rawcc = cc
    return (1)
    bad:
        pass  # TODO(snake): port the rest of this
    TIFFError(tif.tif_name, "NeXTDecode: Not enough data for scanline %ld", tif.tif_row)
    return (0)

int
def TIFFInitNeXT(tif, scheme):
    scheme
    tif.tif_decoderow = NeXTDecode
    tif.tif_decodestrip = NeXTDecode
    tif.tif_decodetile = NeXTDecode
    return (1)
# #endif /* NEXT_SUPPORT */
