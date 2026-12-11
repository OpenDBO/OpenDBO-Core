# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/opengl/bastdogl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/opengl/bastdogl.h` (175 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : bastdogl.h                                                    *
# *
# Purpose : Standard function handling                                    *
# *

# #ifndef RWSTDOGL_H  (preprocessor? i barely know her)
RWSTDOGL_H = True

#
# Includes
from badevice.h_.__For_RwStandardFunc__. import *  # noqa: F403 (it is fine)


#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */


    # INSTALL STANDARD FUNCTIONS
    void: "extern" = None
    _rwOpenGLSetStandards(RwStandardFunc *funcs, RwInt32 numFuncs)

    # CAMERA OPERATIONS
    RwBool: "extern" = None
    _rwOpenGLCameraClear(void *inOut, void *in, RwInt32 colour)
    RwBool: "extern" = None
    _rwOpenGLCameraBeginUpdate(void *out,void *camera, RwInt32 in)
    RwBool: "extern" = None
    _rwOpenGLCameraEndUpdate(void *out,void *camera, RwInt32 in)

    # RASTER <-> IMAGE CONVERSIONS
    RwBool: "extern" = None
    _rwOpenGLImageSetRaster( RwImage *image, RwRaster *raster, RwInt32 flags )

    RwBool: "extern" = None
    _rwOpenGLRasterSetImage( RwRaster *raster, RwImage *image, RwInt32 flags )

    RwBool: "extern" = None
    _rwOpenGLRGBToPixel( RwUInt32 *pixelColor, RwRGBA *RGBAcolor, RwInt32 rasterFormat )

    RwBool: "extern" = None
    _rwOpenGLPixelToRGB( RwRGBA *RGBAcolor, RwUInt32 *pixelColor, RwInt32 rasterFormat )

    RwBool: "extern" = None
    _rwOpenGLImageFindRasterFormat( RwRaster *raster, RwImage *image, RwInt32 flags )

    # RASTER BLITTING OPERATIONS
    RwBool: "extern" = None
    _rwOpenGLSetRasterContext( void *inOut, RwRaster *raster, RwInt32 flags )

    RwBool: "extern" = None
    _rwOpenGLRasterClear( void *inOut, void *in, RwInt32 pixelColor )

    RwBool: "extern" = None
    _rwOpenGLRasterClearRect( void *inOut, RwRect *rect, RwInt32 pixelColor )

    RwBool: "extern" = None
    _rwOpenGLRasterRender( RwRaster *raster, RwRect *rect, RwInt32 flags )

    RwBool: "extern" = None
    _rwOpenGLRasterRenderFast( RwRaster *raster, RwRect *rect, RwInt32 flags )

    RwBool: "extern" = None
    _rwOpenGLRasterRenderScaled( RwRaster *raster, RwRect *rect, RwInt32 flags )

    # MATIVE TEXTURE SERIALISAITON
    RwBool: "extern" = None
    _rwOpenGLNativeTextureGetSize( RwUInt32 *size, RwTexture *texture, RwInt32 flags )

    RwBool: "extern" = None
    _rwOpenGLNativeTextureRead( RwStream *stream, RwTexture **texture, RwUInt32 size )

    RwBool: "extern" = None
    _rwOpenGLNativeTextureWrite( RwStream *stream, RwTexture *texture, RwUInt32 length )


    # GENERAL RASTER OPERATIONS
    RwBool: "extern" = None
    _rwOpenGLRasterCreate( void *inOut, RwRaster *raster, RwInt32 flags )

    RwBool: "extern" = None
    _rwOpenGLRasterDestroy( void *inOut, RwRaster *raster, RwInt32 flags )

    RwBool: "extern" = None
    _rwOpenGLRasterLock( RwUInt8 **pixels, RwRaster *raster, RwInt32 access )

    RwBool: "extern" = None
    _rwOpenGLRasterUnlock( void *inOut, RwRaster *raster, RwInt32 flags )

    RwBool: "extern" = None
    _rwOpenGLRasterLockPalette( RwUInt8 **palette, RwRaster *raster, RwInt32 accessMode )

    RwBool: "extern" = None
    _rwOpenGLRasterUnlockPalette( void *inOut, RwRaster *raster, RwInt32 flags )

    RwBool: "extern" = None
    _rwOpenGLRasterGetMipLevels( RwInt32 *numMipLevels, RwRaster *raster, RwInt32 flags )

    RwBool: "extern" = None
    _rwOpenGLRasterShowRaster(void *inOut, void *inA, RwInt32 inB)

    RwBool: "extern" = None
    _rwOpenGLRasterSubRaster( RwRaster *subRaster, RwRaster *raster, RwInt32 flags )

    # GENERAL STANDARD FUNCTIONS
    RwBool: "extern" = None
    _rwOpenGLHintRenderFront2Back(void *pInOut, void *pIn, RwInt32 flags)

    RwBool: "extern" = None
    _rwOpenGLTextureSetRaster( RwTexture *texture, RwRaster *raster, RwInt32 flags )

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* RWSTDOGL_H */
