# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_codec.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_codec.c` (118 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tif_codec.c#1 $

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
# TIFF Library
#
# Builtin Compression Scheme Configuration Support.
from tiffiop import *  # noqa: F403 (it is fine)

def NotConfigured(arg0, int) -> "int": ...

# #ifndef	LZW_SUPPORT  (preprocessor? i barely know her)
TIFFInitLZW = NotConfigured
# #endif
# #ifndef	PACKBITS_SUPPORT
TIFFInitPackbits = NotConfigured
# #endif
# #ifndef	THUNDER_SUPPORT
TIFFInitThunderScan = NotConfigured
# #endif
# #ifndef	NEXT_SUPPORT
TIFFInitNeXT = NotConfigured
# #endif
# #ifndef	JPEG_SUPPORT
TIFFInitJPEG = NotConfigured
# #endif
# #ifndef	OJPEG_SUPPORT
TIFFInitOJPEG = NotConfigured
# #endif
# #ifndef	CCITT_SUPPORT
TIFFInitCCITTRLE = NotConfigured
TIFFInitCCITTRLEW = NotConfigured
TIFFInitCCITTFax3 = NotConfigured
TIFFInitCCITTFax4 = NotConfigured
# #endif
# #ifndef JBIG_SUPPORT
TIFFInitJBIG = NotConfigured
# #endif
# #ifndef	ZIP_SUPPORT
TIFFInitZIP = NotConfigured
# #endif
# #ifndef	PIXARLOG_SUPPORT
TIFFInitPixarLog = NotConfigured
# #endif
# #ifndef LOGLUV_SUPPORT
TIFFInitSGILog = NotConfigured
# #endif

#
# Compression schemes statically built into the library.
# #ifdef VMS
_TIFFBuiltinCODECS = [  # initializer list, now a list
    # #else
    _TIFFBuiltinCODECS = [  # initializer list, now a list
        # #endif
        ,
        ,
        ,
        ,
        ,
        ,
        ,
        ,
        ,
        ,
        ,
        ,
        ,
        ,
        ,
        ,
        ,
        ,
        ]

    static int,
    _notConfigured(TIFF* tif),
        c = TIFFFindCODEC(tif.tif_dir.td_compression)

        TIFFError(tif.tif_name, "%s compression support is not configured", c.name)
        return (0)

    static int,
    def NotConfigured(tif, scheme):
        tif.tif_setupdecode = _notConfigured
        tif.tif_setupencode = _notConfigured
        return (1)
