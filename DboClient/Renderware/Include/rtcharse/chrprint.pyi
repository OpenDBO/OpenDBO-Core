# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtcharse/chrprint.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtcharse/chrprint.h` (102 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : chrprint.h                                                    *
# *
# Purpose : Charset handling                                              *
# *

# #ifndef CHRPRINT_H  (preprocessor? i barely know her)
CHRPRINT_H = True

@dataclass  # was a struct
class _RtCharsetBuffer:
    self.initialised: "RwBool" = None
    self.charSet: "RtCharset" = None
    self.numChars: "RwUInt32" = None
    self.vertices: "RwIm2DVertex" = None
    self.indices: "RwImVertexIndex" = None
RtCharsetBuffer = struct _RtCharsetBuffer

_rtgBuffer: "RtCharsetBuffer" = None

BUFFERNUMCHARS = ( 1024 )
CHARSET_TEXEL_BORDER_SIZE = ( 1 )

BASE = (' ')

#
# Includes

#
# Function prototypes

# RWPUBLIC

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    # #if (defined(_IBM_CHAR))

    # Size of characters

    rtIBMCHARSETHEIGHT = ( 9 )
    rtIBMCHARSETWIDTH = ( 8 )

    RtGlyphRow = RwUInt8
    RtIBMGlyph = RtGlyphRow

    extern const RtGlyphRow *_rtCharsetIBMFontGet(RtCharsetDesc * desc, RwInt32 * rasSize)

    GETCHARSETBITS = lambda _desc_ptr, rasSizePtr: None
    _rtCharsetIBMFontGet((_desc_ptr), (rasSizePtr))

    # #elif (defined(_CEE_FAX_CHAR))

    # Size of characters

    rtCEEFAXCHARSETHEIGHT = ( 24 )
    rtCEEFAXCHARSETWIDTH = ( 20 )

    RtGlyphRow = RwUInt32
    RtCeeFaxGlyph = RtGlyphRow

    extern const RtGlyphRow *_rtCharsetCeeFaxFontGet(RtCharsetDesc * desc, RwInt32 * rasSize)

    GETCHARSETBITS = lambda _desc_ptr, rasSizePtr: None
    _rtCharsetCeeFaxFontGet((_desc_ptr), (rasSizePtr))

    # #else                           /* (defined(_IBM_CHAR)) */

    # Size of characters

    rtATARICHARSETHEIGHT = ( 14 )
    rtATARICHARSETWIDTH = ( 8 )

    RtGlyphRow = RwUInt8
    RtAtariGlyph = RtGlyphRow

    extern const RtGlyphRow *_rtCharsetAtariFontGet(RtCharsetDesc * desc, RwInt32 * rasSize)

    GETCHARSETBITS = lambda _desc_ptr, rasSizePtr: None
    _rtCharsetAtariFontGet((_desc_ptr), (rasSizePtr))

    # #endif                          /* (defined(_IBM_CHAR)) */

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif                          /* CHRPRINT_H */
