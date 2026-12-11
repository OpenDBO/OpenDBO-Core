# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/opengl/badxtgl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/opengl/badxtgl.h` (83 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : badxtgl.h                                                     *
# *
# Purpose : OpenGL DXT decompression support                              *
# *

# #if !defined(RWDXTGL_H)  (preprocessor? i barely know her)
RWDXTGL_H = True

#
# Includes

#
# Defines
DDS_FOURCC = 0x00000004
DDS_RGB = 0x00000040
DDS_RGBA = 0x00000041
DDS_DEPTH = 0x00800000

DDSCAPS_COMPLEX = 0x00000008
DDSCAPS_TEXTURE = 0x00001000
DDSCAPS_MIPMAP = 0x00400000

DDSCAPS2_CUBEMAP = 0x00000200
DDSCAPS2_CUBEMAP_POSITIVEX = 0x00000400
DDSCAPS2_CUBEMAP_NEGATIVEX = 0x00000800
DDSCAPS2_CUBEMAP_POSITIVEY = 0x00001000
DDSCAPS2_CUBEMAP_NEGATIVEY = 0x00002000
DDSCAPS2_CUBEMAP_POSITIVEZ = 0x00004000
DDSCAPS2_CUBEMAP_NEGATIVEZ = 0x00008000
DDSCAPS2_VOLUME = 0x00200000

FOURCC_DXT1 = 0x31545844 /* (MAKEFOURCC('D','X','T','1')) */
FOURCC_DXT3 = 0x33545844 /* (MAKEFOURCC('D','X','T','3')) */
FOURCC_DXT5 = 0x35545844 /* (MAKEFOURCC('D','X','T','5')) */


#
# Global Types

# #if defined(__cplusplus)
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* defined(__cplusplus) */

    #
    # Globals


    #
    # Function prototypes

    RwBool: "extern" = None
    _rwOpenGLDecompressDXT1toARGB( const RwUInt32 width, const RwUInt32 height, RwUInt8 *destPixels, RwUInt8 *srcPixels )

    void: "extern" = None
    _rwOpenGLDecompressDXT3toARGB( const RwUInt32 width, const RwUInt32 height, RwUInt8 *destPixels, RwUInt8 *srcPixels )

    void: "extern" = None
    _rwOpenGLDecompressDXT5toARGB( const RwUInt32 width, const RwUInt32 height, RwUInt8 *destPixels, RwUInt8 *srcPixels )

    # #if defined(__cplusplus)
# #endif /* defined(__cplusplus) */

# #endif /* !defined(RWDXTGL_H) */
