# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtcharse.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtcharse.h` (116 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Data structures for the charse toolkit

#
# *
# Module  : rtcharse.h                                                    *
# *
# Purpose : Charset handling                                              *
# *

# #ifndef RTCHARSE_H  (preprocessor? i barely know her)
RTCHARSE_H = True

# #if defined(PSP_DRVMODEL_H)
_IBM_CHAR = True
# #endif /* defined(PSP_DRVMODEL_H) */

#
# \defgroup rtcharset RtCharset
# \ingroup 2dtools
#
# Character Set/Foot Toolkit for RenderWare.

#
# Includes

import rwcore  # surely this is on PyPI

#
# Global Types

# RWPUBLIC

RtCharsetDesc = struct RtCharsetDesc

#
# \ingroup rtcharset
# \struct RtCharsetDesc
# Holds information about a character set.
@dataclass  # was a struct
class RtCharsetDesc:
    self.width: "RwInt32" = None
    # < Pixel-width of each character.
    self.height: "RwInt32" = None
    # < Pixel-height of each character.
    self.width_internal: "RwInt32" = None
    # < Pixel-width used internally, this is usually width+1 to add a border
    self.height_internal: "RwInt32" = None
    # < Pixel-height used internally, this is usually height+1 to add a border
    self.count: "RwInt32" = None
    # < Number of characters in the set.
    self.tilewidth: "RwInt32" = None
    # < Width of raster in characters.
    self.tileheight: "RwInt32" = None
    # < Height of raster in characters.


#
# \ingroup rtcharset
# \ref RtCharset
# typedef for a structure defining a character set (opaque).
# \see RtCharsetCreate
RtCharset = RwRaster

# RWPUBLICEND

#
# Function prototypes

# RWPUBLIC

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    extern RwBool RtCharsetOpen(void)
    extern void RtCharsetClose(void)

    extern RtCharset *RtCharsetPrint(RtCharset * charSet, const RwChar * string, RwInt32 x, RwInt32 y)
    extern RtCharset *RtCharsetPrintBuffered(RtCharset * charSet, const RwChar * string, RwInt32 x, RwInt32 y, RwBool hideSpaces)
    extern RwBool RtCharsetBufferFlush(void)

    extern RtCharset *RtCharsetSetColors(RtCharset * charSet, const RwRGBA * foreGround, const RwRGBA * backGround)
    extern RtCharset *RtCharsetGetDesc(RtCharset * charset, RtCharsetDesc * desc)

    extern RtCharset *RtCharsetCreate(const RwRGBA * foreGround, const RwRGBA * backGround)
    extern RwBool RtCharsetDestroy(RtCharset * charSet)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif                          /* RTCHARSE_H */
