# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_dumpmode.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_dumpmode.c` (122 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tif_dumpmode.c#1 $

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

#
# TIFF Library.
#
# "Null" Compression Algorithm Support.
from tiffiop import *  # noqa: F403 (it is fine)

#
# Encode a hunk of pixels.
int: "static" = None
def DumpModeEncode(tif, pp, cc, s):
    RWFUNCTION(RWSTRING("DumpModeEncode"))

    s


    while cc > 0:
        n: "tsize_t" = None

        n = cc
        if tif.tif_rawcc + n > tif.tif_rawdatasize:
            n = tif.tif_rawdatasize - tif.tif_rawcc

        RWASSERT( n > 0 )

        #
        # Avoid copy if client has setup raw
        # data buffer to avoid extra copy.
        if tif.tif_rawcp != pp:
            _TIFFmemcpy(tif.tif_rawcp, pp, n)
        tif.tif_rawcp += n
        tif.tif_rawcc += n
        pp += n
        cc -= n
        if tif.tif_rawcc >= tif.tif_rawdatasize and not TIFFFlushData1(tif):
            RWRETURN (-1)
    RWRETURN (1)

#
# Decode a hunk of pixels.
int: "static" = None
def DumpModeDecode(tif, buf, cc, s):
    s
    if tif.tif_rawcc < cc:
        TIFFError(tif.tif_name, "DumpModeDecode: Not enough data for scanline %d", tif.tif_row)
        return (0)
    #
    # Avoid copy if client has setup raw
    # data buffer to avoid extra copy.
    if tif.tif_rawcp != buf:
        _TIFFmemcpy(buf, tif.tif_rawcp, cc)
    tif.tif_rawcp += cc
    tif.tif_rawcc -= cc
    return (1)

#
# Seek forwards nrows in the current strip.
int: "static" = None
def DumpModeSeek(tif, nrows):
    tif.tif_rawcp += nrows * tif.tif_scanlinesize
    tif.tif_rawcc -= nrows * tif.tif_scanlinesize
    return (1)

#
# Initialize dump mode.
int
def TIFFInitDumpMode(tif, scheme):
    scheme
    tif.tif_decoderow = DumpModeDecode
    tif.tif_decodestrip = DumpModeDecode
    tif.tif_decodetile = DumpModeDecode
    tif.tif_encoderow = DumpModeEncode
    tif.tif_encodestrip = DumpModeEncode
    tif.tif_encodetile = DumpModeEncode
    tif.tif_seek = DumpModeSeek
    return (1)
