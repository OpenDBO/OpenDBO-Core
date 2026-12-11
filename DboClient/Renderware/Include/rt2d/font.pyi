# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2d/font.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rt2d/font.h` (141 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : pen.h                                                        *
# *
# Purpose :                                                              *
# *

# #ifndef FONT_H  (preprocessor? i barely know her)
FONT_H = True

#
# Includes

#
# Defines
rtFONTVERSION = 1

rtFONTMAXPAGES = 4
rtFONTCHARCOUNT = (1<<(len(RwChar)<<3))
rtFONTCHARBATCH = 32

rtFONTACHARINDEXSIZE = 128

rtFONTFLAG_SINGLEPAGE = 0x01
rtFONTFLAG_UNICODE = 0x02


FontCharGetCode = lambda _code, _c, _font: None
MACRO_START \
if (_c) >= rtFONTACHARINDEXSIZE:
    \
{ \
(_code) = (_c) - (_font).uCharOffset; \
if ((_code) >= 0) and ((_code) < (_font).uCharIndexCount):
    \
{ \
(_code) = (_font).uCharIndex[(_code)]; \
\
else:
    \
{ \
(_code) = -1; \
\
\
else:
    \
{ \
(_code) = (_font).aCharIndex[(_c)]; \
\
MACRO_STOP

# #ifdef rwBIGENDIAN

FontStrGetChar = lambda _c, _s, _m, _i, _o1, _o2: None
(_c) = ((((_s)[0] << (_o1)) | (((_s)[(_i)] & (_m)) << (_o2))))


# #else /* rwBIGENDIAN */

FontStrGetChar = lambda _c, _s, _m, _i, _o1, o2: None
(_c) = (((_s)[0] | (((_s)[(_i)] & (_m)) << 8)))

# #endif /* rwBIGENDIAN */

#
# Global Types

#
# Font rendering callback
# typedef Rt2dFont   *(*Rt2dFontShowCallBack)
(Rt2dFont * font, const RwChar * string, RwReal height, RwV2d * anchor, Rt2dBrush * brush)

rt2dCharRect = struct rt2dCharRect
@dataclass  # was a struct
class rt2dCharRect:
    self.width: "RwReal" = None
    self.tex: "RwTexture" = None
    self.uv = [None] * 2  # was RwV2d[2]
    self.path: "Rt2dPath" = None
    self.charpage: "RwInt8" = None

@dataclass  # was a struct
class Rt2dFont:
    self.isOutline: "RwBool" = None
    RwReal height, baseline
    self.intergap: "RwReal" = None

    self.flag: "RwUInt32" = None

    self.textures = [None] * rtFONTMAXPAGES  # was RwTexture[rtFONTMAXPAGES]

    self.aCharIndex = [None] * rtFONTACHARINDEXSIZE  # was RwInt16[rtFONTACHARINDEXSIZE]

    self.uCharOffset: "RwInt32" = None
    self.uCharIndexCount: "RwInt32" = None
    self.uCharIndex: "RwInt16" = None

    self.charCount: "RwInt32" = None
    self.charMap: "RwSList" = None

    self.fontshowCB: "Rt2dFontShowCallBack" = None

    self.nextBatch: "Rt2dFont" = None
    self.strCache: "void" = None

@dataclass  # was a struct
class _rt2dFontDictionaryNode:
    self.name: "RwChar" = None
    self.font: "Rt2dFont" = None
    self.next: "_rt2dFontDictionaryNode" = None

# Force to unsigned char, assuming wchar_t is also unsigned

# #ifdef RWUNICODE
Rt2dFontChar = wchar_t
# #else /* RWUNICODE */
Rt2dFontChar = unsigned char
# #endif /* RWUNICODE */

#
# Function prototypes
def _rt2dFontGetStringInfo(font, string, width, l) -> "Rt2dFont": ...

def _rt2dFontOpen() -> "RwBool": ...

def _rt2dFontClose() -> None: ...

extern _rt2dFontDictionaryNode *
_rt2dFontDictionaryLookup(const RwChar* fontName)

# #endif /* FONT_H */
