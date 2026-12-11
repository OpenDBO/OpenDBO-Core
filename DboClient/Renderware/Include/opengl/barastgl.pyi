# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/opengl/barastgl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/opengl/barastgl.h` (163 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : barastgl.h                                                    *
# *
# Purpose : OpenGL raster functionality                                   *
# *

# #if !defined(RWRASTGL_H)  (preprocessor? i barely know her)
RWRASTGL_H = True

#
# Includes

#
# Defines
RWPIXELFORMAT2GL = lambda _rasFmt: None
( ((_rasFmt) & rwRASTERFORMATPIXELFORMATMASK) >> 8 )

RASTERCFORMAT2GL = lambda _rasFmt: None
def RWPIXELFORMAT2GL(_rasFmt):

    # handles up to 4096 * 4096
    MAX_MIPLEVELS = (13)


    #
    # Global Types

    _rwOpenGLRasterExt = struct _rwOpenGLRasterExt
@dataclass  # was a struct
class _rwOpenGLRasterExt:
    # OpenGL texture object
    self.textureID: "RwUInt32" = None

    # texture's current address U mode
    self.addressModeU: "RwTextureAddressMode" = None

    # texture's current address V mode
    self.addressModeV: "RwTextureAddressMode" = None

    # texture's current filter mode
    self.filterMode: "RwTextureFilterMode" = None

    # mipmap level currently locked
    self.lockedMipLevel: "RwUInt8" = None

    # for supporting multiple display windows
    self.window: "void" = None
    self.context: "void" = None

    # can we call glGetTexImage?
    self.canFetchServerData = [None] * MAX_MIPLEVELS  # was RwBool[MAX_MIPLEVELS]

    # internal texture format
    self.serverPixelFormat: "RwUInt32" = None

    # 0 = not compressed, 1 = DXT1, 3 = DXT3, 5 = DXT5
    self.dxtCompressedType: "RwUInt32" = None

    # are we using hardware mip generation?
    self.hardwareMipGen: "RwBool" = None

    # is this a cubemap?
    self.cubeMap: "RwBool" = None

RASTEREXTFROMRASTER = lambda _raster: None
((((_raster)) + _rwOpenGLRasterExtOffset))

_rwOpenGLRasterFmt = struct _rwOpenGLRasterFmt
@dataclass  # was a struct
class _rwOpenGLRasterFmt:
    self.colorDepth: "RwUInt32" = None

    self.clientBytesPerPixel: "RwUInt32" = None

    self.clientPixelFormat: "RwUInt32" = None

# RWPUBLIC

# #if defined(__cplusplus)
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* defined(__cplusplus) */

    # RWPUBLICEND

    #
    # Globals

    # Raster extensions offset
    _rwOpenGLRasterExtOffset: "RwInt32" = None

    _rwOpenGLRasterFormatInfo = [None] * 0  # was _rwOpenGLRasterFmt[]


    #
    # Function prototypes

    RwBool: "extern" = None
    RwFexist( const RwChar * name )

    RwBool: "extern" = None
    _rwOpenGLRasterOpen( void )

    void: "extern" = None
    _rwOpenGLRasterClose( void )

    RwBool: "extern" = None
    _rwOpenGLRasterSetFormat( RwRaster *raster, RwInt32 flags )

    RwInt32: "extern" = None
    _rwOpenGLDetermineMaxMipLevel( RwInt32 width, RwInt32 height )

    RwBool: "extern" = None
    _rwOpenGLDescribeMipLevel( RwInt32 mipLevel, RwInt32 width, RwInt32 height, RwInt32 bytesPerPixel, RwInt32 *mipWidth, RwInt32 *mipHeight, RwInt32 *stride )

    RwUInt32: "extern" = None
    _rwOpenGLRasterGetDXTRasterSize( const RwUInt32 width, const RwUInt32 height, const RwUInt32 dxtCompressedType )

    # RWPUBLIC

    extern void *
    RwOpenGLRasterStreamReadDDS( RwStream *stream )

    extern void *
    RwOpenGLDDSTextureRead( const RwChar *name, const RwChar *maskname )

    void: "extern" = None
    RwOpenGLRasterSetGenericTextureCompression( const RwBool enable )

    RwBool: "extern" = None
    RwOpenGLRasterGetGenericTextureCompression( void )

    RwBool: "extern" = None
    RwOpenGLRasterIsCubeMap( void *rasterVoid )

    # #if defined(__cplusplus)
# #endif /* defined(__cplusplus) */

# RWPUBLICEND

# #endif /* !defined(RWRASTGL_H) */
