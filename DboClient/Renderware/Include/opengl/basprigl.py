# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/opengl/basprigl.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/opengl/basprigl.c` (955 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : basprigl.c                                                    *
# *
# Purpose : OpenGL sprite handling                                        *
# *

#
# Includes

# #if defined(WIN32)  (preprocessor? i barely know her)
import windows  # surely this is on PyPI
# #endif /* defined(WIN32) */
import gl.gl  # surely this is on PyPI

from barwtyp import *  # noqa: F403 (it is fine)
from baimage import *  # noqa: F403 (it is fine)
from batextur import *  # noqa: F403 (it is fine)

from baogl import *  # noqa: F403 (it is fine)
from bastdogl import *  # noqa: F403 (it is fine)
from drvfns import *  # noqa: F403 (it is fine)

from barastgl import *  # noqa: F403 (it is fine)
from barstate import *  # noqa: F403 (it is fine)



#
# Global prototypes

#
# Local Types

#
# Local (Static) Prototypes

#
# Local Defines
COLORSCALAR = 0.003921568627450980392156862745098 /* 1.0 / 255.0 */


#
# Local (static) Globals

# Current destination raster
_rwOpenGLContextRaster = None


# -------------------------------------------------------------------------
# Function: _rwOpenGLSetRasterContext
#
# Purpose : Set the current context raster.
#
# On entry: inOut - Void pointer
#
# raster - Pointer to RwRaster that is the context raster
#
# flags - RwInt32
#
# On exit : RwBool, TRUE on success, FALSE otherwise.
# -------------------------------------------------------------------------
RwBool
_rwOpenGLSetRasterContext( void *inOut __RWUNUSED__, RwRaster *raster, RwInt32 flags __RWUNUSED__ )
    RWFUNCTION( RWSTRING( "_rwOpenGLSetRasterContext" ) )

    _rwOpenGLContextRaster = raster

    RWRETURN( True )


# -------------------------------------------------------------------------
# Function: _rwOpenGLRasterClear
#
# Purpose : Clear the current context raster to the pixel color.
#
# On entry: inOut - Void pointer
#
# in - Void pointer
#
# pixelColor - RwInt32 containing the packed pixel color.
#
# On exit : RwBool, TRUE on success, FALSE otherwise.
# -------------------------------------------------------------------------
RwBool
_rwOpenGLRasterClear( void *inOut __RWUNUSED__, void *in __RWUNUSED__, RwInt32 pixelColor )
    rect: "RwRect" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLRasterClear" ) )

    RWASSERT( None != _rwOpenGLContextRaster )

    rect.x = 0
    rect.y = 0
    rect.w = RwRasterGetWidth( _rwOpenGLContextRaster )
    rect.h = RwRasterGetHeight( _rwOpenGLContextRaster )

    RWRETURN( _rwOpenGLRasterClearRect( None, rect, pixelColor ) )


# -------------------------------------------------------------------------
# Function: _rwOpenGLRasterClearRect
#
# Purpose : Clear a region of the current context raster to the pixel color.
#
# On entry: inOut - Void pointer
#
# rect - Pointer to RwRect containing the area definition to clear.
#
# pixelColor - RwInt32 containing the packed pixel color.
#
# On exit : RwBool, TRUE on success, FALSE otherwise.
# -------------------------------------------------------------------------
RwBool
_rwOpenGLRasterClearRect( void *inOut __RWUNUSED__, RwRect *rect, RwInt32 pixelColor )
    RWFUNCTION( RWSTRING( "_rwOpenGLRasterClearRect" ) )

    RWASSERT( None != _rwOpenGLContextRaster )
    RWASSERT( None != rect )

    match _rwOpenGLContextRaster.cType:
        case rwRASTERTYPENORMAL:
            # fall thru
            case rwRASTERTYPETEXTURE:
                # fall thru
                case rwRASTERTYPECAMERATEXTURE:
                    pixelData: "RwUInt8" = None

                    rasterExt: "_rwOpenGLRasterExt" = None

                    y: "RwInt32" = None

                    x: "RwInt32" = None


                    pixelData = RwRasterLock( _rwOpenGLContextRaster, 0, rwRASTERLOCKWRITE )
                    if None == pixelData:
                        RWRETURN( False )

                    rasterExt = RASTEREXTFROMRASTER( _rwOpenGLContextRaster )
                    RWASSERT( None != rasterExt )

                    match _rwOpenGLRasterFormatInfo[RASTERCFORMAT2GL(_rwOpenGLContextRaster.cFormat)].clientPixelFormat:
                        case GL_RGB:
                            RWASSERT( 3 == _rwOpenGLRasterFormatInfo[RASTERCFORMAT2GL(_rwOpenGLContextRaster.cFormat)].clientBytesPerPixel )

                            # apply the appropriate offset for the rectangle top left corner
                            pixelData += _rwOpenGLContextRaster.stride * rect.y + 3 * rect.x

                            # alpha is the most significant byte
                            # red is the least significant byte
                            for y in range(0, rect.h):
                                for x in range(0, rect.w):
                                    *(pixelData + x * 3 + 0) = (pixelColor) & 0xFF; /* red */
                                    *(pixelData + x * 3 + 1) = (pixelColor >> 8) & 0xFF; /* green */
                                    *(pixelData + x * 3 + 2) = (pixelColor >> 16) & 0xFF; /* blue */

                                pixelData += _rwOpenGLContextRaster.stride
                        break

                        case GL_RGBA:
                            RWASSERT( 4 == _rwOpenGLRasterFormatInfo[RASTERCFORMAT2GL(_rwOpenGLContextRaster.cFormat)].clientBytesPerPixel )

                            # apply the appropriate offset for the rectangle top left corner
                            pixelData += _rwOpenGLContextRaster.stride * rect.y + 4 * rect.x

                            # alpha is the most significant byte
                            # red is the least significant byte
                            for y in range(0, rect.h):
                                for x in range(0, rect.w):
                                    *(pixelData + x * 4 + 0) = (pixelColor) & 0xFF; /* red */
                                    *(pixelData + x * 4 + 1) = (pixelColor >> 8) & 0xFF; /* green */
                                    *(pixelData + x * 4 + 2) = (pixelColor >> 16) & 0xFF; /* blue */
                                    *(pixelData + x * 4 + 3) = (pixelColor >> 24) & 0xFF; /* alpha */

                                pixelData += _rwOpenGLContextRaster.stride
                        break

                        case _:
                            RWERROR( (E_RW_INVRASTERFORMAT) )
                        RWRETURN( False )

                    RwRasterUnlock( _rwOpenGLContextRaster )
        break

        case rwRASTERTYPEZBUFFER:
            depthMask: "GLboolean" = None


            if None != _rwOpenGLContextRaster.cpPixels:
                # #if defined(RWDEBUG)
                RWMESSAGE( (RWSTRING("Unable to clear a locked Z buffer raster")) )
                # #endif /* defined(RWDEBUG) */
                RWRETURN( False )

            _rwOpenGLMakeCurrent()

            # clamp to the area defined for clearing
            RwOpenGLEnable( rwGL_SCISSOR_TEST )
            glScissor( rect.x, _rwOpenGLGetEngineWindowHeight() - (rect.y + rect.h), rect.w, rect.h )

            # save the current depth mask
            glGetBooleanv( GL_DEPTH_WRITEMASK, depthMask )

            # enable writes to the z buffer
            glDepthMask( True )

            glClear( GL_DEPTH_BUFFER_BIT )

            # restore depth mask as necessary
            if GL_FALSE == depthMask:
                glDepthMask( False )

            RwOpenGLDisable( rwGL_SCISSOR_TEST )

            GL_ERROR_CHECK()
        break

        case rwRASTERTYPECAMERA:
            prevClearColor = [None] * 4  # was GLfloat[4]

            clearColor: "RwRGBA" = None


            if None != _rwOpenGLContextRaster.cpPixels:
                # #if defined(RWDEBUG)
                RWMESSAGE( (RWSTRING("Unable to clear a locked camera raster")) )
                # #endif /* defined(RWDEBUG) */
                RWRETURN( False )

            _rwOpenGLMakeCurrent()

            # clamp to the area defined for clearing
            RwOpenGLEnable( rwGL_SCISSOR_TEST )
            glScissor( rect.x, _rwOpenGLGetEngineWindowHeight() - (rect.y + rect.h), rect.w, rect.h )

            # remember the current clear color
            glGetFloatv( GL_COLOR_CLEAR_VALUE, prevClearColor )

            RwRGBASetFromPixel( clearColor, pixelColor, RwRasterGetFormat(_rwOpenGLContextRaster) )

            glClearColor( clearColor.red * COLORSCALAR, clearColor.green * COLORSCALAR, clearColor.blue * COLORSCALAR, clearColor.alpha * COLORSCALAR )

            glClear( GL_COLOR_BUFFER_BIT )

            # restore the clear color
            glClearColor( prevClearColor[0], prevClearColor[1], prevClearColor[2], prevClearColor[3] )

            RwOpenGLDisable( rwGL_SCISSOR_TEST )

            GL_ERROR_CHECK()
        break

        case _:
            RWERROR( (E_RW_INVRASTERFORMAT) )
        RWRETURN( False )

    RWRETURN( True )


# -------------------------------------------------------------------------
# Function: _rwOpenGLRasterRenderTexturedQuad
#
# Purpose : Render textured quad
#
# On entry: raster - Pointer to RwRaster containing the raster to blit.
#
# rect - Pointer to RwRect containing the area definition to blit to.
#
# scale - Constant RwBool, TRUE to scale.
#
# useAlpha - Constant RwBool, TRUE to use alpha.
#
# On exit : RwBool, TRUE on success, FALSE otherwise.
# -------------------------------------------------------------------------
RwBool: "static" = None
_rwOpenGLRasterRenderTexturedQuad( RwRaster *raster, RwRect *rect, const RwBool scale, const RwBool useAlpha )
    srcParent: "RwRaster" = None

    twoN: "RwUInt32" = None

    parActualWidth: "GLfloat" = None

    parActualHeight: "GLfloat" = None

    xorig: "GLfloat" = None

    yorig: "GLfloat" = None

    xdelta: "GLfloat" = None

    ydelta: "GLfloat" = None

    blitx: "GLfloat" = None

    blity: "GLfloat" = None

    blitw: "GLfloat" = None

    blith: "GLfloat" = None

    rasterExt: "_rwOpenGLRasterExt" = None

    addressModeU: "RwTextureAddressMode" = None

    addressModeV: "RwTextureAddressMode" = None

    filterMode: "RwTextureFilterMode" = None

    zWriteEnabled: "RwBool" = None

    zTestEnabled: "RwBool" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLRasterRenderTexturedQuad" ) )

    RWASSERT( None != _rwOpenGLContextRaster )
    RWASSERT( None != raster )
    RWASSERT( None != rect )

    # find the parent raster for the raster to be blitted
    srcParent = raster
    while srcParent != srcParent.parent:
        srcParent = srcParent.parent

    twoN = _rwOpenGLNextPowerOf2(srcParent.width)
    parActualWidth = twoN

    twoN = _rwOpenGLNextPowerOf2(srcParent.height)
    parActualHeight = twoN

    xorig = raster.nOffsetX / parActualWidth
    yorig = raster.nOffsetY / parActualHeight
    xdelta = raster.width / parActualWidth
    ydelta = raster.height / parActualHeight

    blitx = ((rect.x / _rwOpenGLContextRaster.width) * 2) - 1
    blity = -(((rect.y / _rwOpenGLContextRaster.height) * 2) - 1)

    if False != scale:
        blitw = ((rect.w * 2)) / _rwOpenGLContextRaster.width
        blith = -((rect.h * 2)) / _rwOpenGLContextRaster.height
    else:
        blitw = ((raster.width * 2)) / _rwOpenGLContextRaster.width
        blith = -((raster.height * 2)) / _rwOpenGLContextRaster.height

    _rwOpenGLMakeCurrent()

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    rasterExt = RASTEREXTFROMRASTER(srcParent)

    # set the raster
    addressModeU = rasterExt.addressModeU
    addressModeV = rasterExt.addressModeV
    filterMode = rasterExt.filterMode

    if (False != scale) and ((rect.w == raster.width) or (rect.h == raster.height)):
        rasterExt.filterMode = rwFILTERNEAREST
    else:
        rasterExt.filterMode = rwFILTERLINEAR

    rasterExt.addressModeU = rwTEXTUREADDRESSCLAMP
    rasterExt.addressModeV = rwTEXTUREADDRESSCLAMP

    _rwOpenGLSetRasterForceTextureParams( raster )

    rasterExt.addressModeU = addressModeU
    rasterExt.addressModeV = addressModeV
    rasterExt.filterMode = filterMode

    # turn off z-buffer writes and tests
    _rwOpenGLGetRenderState( rwRENDERSTATEZWRITEENABLE, (void *)&zWriteEnabled )
    _rwOpenGLGetRenderState( rwRENDERSTATEZTESTENABLE, (void *)&zTestEnabled )

    _rwOpenGLSetRenderState( rwRENDERSTATEZWRITEENABLE, False )
    _rwOpenGLSetRenderState( rwRENDERSTATEZTESTENABLE, False )

    # do we need blending?
    if False == useAlpha:
        _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, False )
    else:
        _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, True )
        _rwOpenGLSetRenderState( rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA )
        _rwOpenGLSetRenderState( rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA )

    glBegin( GL_QUADS )
    glColor4f( 1, 1, 1, 1 )

    glTexCoord2f( xorig, yorig )
    glVertex2f( blitx, blity )

    glTexCoord2f( xorig, yorig + ydelta )
    glVertex2f( blitx, blity + blith )

    glTexCoord2f( xorig + xdelta, yorig + ydelta )
    glVertex2f( blitx + blitw, blity + blith )

    glTexCoord2f( xorig + xdelta, yorig )
    glVertex2f( blitx + blitw, blity )
    glEnd()

    # restore z-buffer writes and tests
    _rwOpenGLSetRenderState( rwRENDERSTATEZWRITEENABLE, zWriteEnabled )
    _rwOpenGLSetRenderState( rwRENDERSTATEZTESTENABLE, zTestEnabled )

    GL_ERROR_CHECK()

    RWRETURN( True )


# -------------------------------------------------------------------------
# Function: _rwOpenGLRasterRenderCopy
#
# Purpose : Copy raster data to another.
#
# On entry: raster - Pointer to RwRaster containing the raster to blit.
#
# rect - Pointer to RwRect containing the area definition to blit to.
#
# useAlpha - Constant RwBool, TRUE to use alpha.
#
# On exit : RwBool, TRUE on success, FALSE otherwise.
# -------------------------------------------------------------------------
RwBool: "static" = None
_rwOpenGLRasterRenderCopy( RwRaster *raster, RwRect *rect, const RwBool useAlpha )
    contextParent: "RwRaster" = None

    contextRasterExt: "_rwOpenGLRasterExt" = None

    contextPixels: "RwUInt8" = None

    sourceParent: "RwRaster" = None

    sourceRasterExt: "_rwOpenGLRasterExt" = None

    srcPixels: "RwUInt8" = None

    x: "RwInt32" = None

    y: "RwInt32" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLRasterRenderCopy" ) )

    RWASSERT( None != _rwOpenGLContextRaster )
    RWASSERT( None != raster )
    RWASSERT( None != rect )

    contextParent = _rwOpenGLContextRaster
    while contextParent.parent != contextParent:
        contextParent = contextParent.parent

    contextRasterExt = RASTEREXTFROMRASTER(contextParent)

    contextPixels = RwRasterLock( _rwOpenGLContextRaster, 0, rwRASTERLOCKWRITE )
    RWASSERT( None != contextPixels )
    if None == contextPixels:
        RWRETURN( False )

    sourceParent = raster
    while sourceParent.parent != sourceParent:
        sourceParent = sourceParent.parent

    sourceRasterExt = RASTEREXTFROMRASTER(sourceParent)

    srcPixels = RwRasterLock( raster, 0, rwRASTERLOCKREAD )
    RWASSERT( None != srcPixels )
    if None == srcPixels:
        RwRasterUnlock( _rwOpenGLContextRaster )
        RWRETURN( False )

    match _rwOpenGLRasterFormatInfo[RASTERCFORMAT2GL(contextParent.cFormat)].clientPixelFormat:
        case GL_RGB:
            RWASSERT( 3 == _rwOpenGLRasterFormatInfo[RASTERCFORMAT2GL(_rwOpenGLContextRaster.cFormat)].clientBytesPerPixel )

            contextPixels += _rwOpenGLContextRaster.stride * rect.y + 3 * rect.x

            match _rwOpenGLRasterFormatInfo[RASTERCFORMAT2GL(sourceParent.cFormat)].clientPixelFormat:
                case GL_RGB:
                    RWASSERT( 3 == _rwOpenGLRasterFormatInfo[RASTERCFORMAT2GL(raster.cFormat)].clientBytesPerPixel )

                    for y in range(0, raster.height):
                        for x in range(0, raster.width):
                            *(contextPixels + x * 3 + 0) = *(srcPixels + x * 3 + 0); /* red */
                            *(contextPixels + x * 3 + 1) = *(srcPixels + x * 3 + 1); /* green */
                            *(contextPixels + x * 3 + 2) = *(srcPixels + x * 3 + 2); /* blue */

                        contextPixels += _rwOpenGLContextRaster.stride
                        srcPixels += raster.stride
                break

                case GL_RGBA:
                    RWASSERT( 4 == _rwOpenGLRasterFormatInfo[RASTERCFORMAT2GL(raster.cFormat)].clientBytesPerPixel )

                    for y in range(0, raster.height):
                        for x in range(0, raster.width):
                            *(contextPixels + x * 3 + 0) = *(srcPixels + x * 4 + 0); /* red */
                            *(contextPixels + x * 3 + 1) = *(srcPixels + x * 4 + 1); /* green */
                            *(contextPixels + x * 3 + 2) = *(srcPixels + x * 4 + 2); /* blue */

                        contextPixels += _rwOpenGLContextRaster.stride
                        srcPixels += raster.stride
                break

                case _:
                    RWERROR( (E_RW_INVRASTERFORMAT) )
                RWRETURN( False )
        break

        case GL_RGBA:
            RWASSERT( 4 == _rwOpenGLRasterFormatInfo[RASTERCFORMAT2GL(_rwOpenGLContextRaster.cFormat)].clientBytesPerPixel )

            contextPixels += _rwOpenGLContextRaster.stride * rect.y + 4 * rect.x

            match _rwOpenGLRasterFormatInfo[RASTERCFORMAT2GL(sourceParent.cFormat)].clientPixelFormat:
                case GL_RGB:
                    RWASSERT( 3 == _rwOpenGLRasterFormatInfo[RASTERCFORMAT2GL(raster.cFormat)].clientBytesPerPixel )

                    for y in range(0, raster.height):
                        for x in range(0, raster.width):
                            *(contextPixels + x * 4 + 0) = *(srcPixels + x * 3 + 0); /* red */
                            *(contextPixels + x * 4 + 1) = *(srcPixels + x * 3 + 1); /* green */
                            *(contextPixels + x * 4 + 2) = *(srcPixels + x * 3 + 2); /* blue */
                            *(contextPixels + x * 4 + 3) = 0xFF; /* alpha */

                        contextPixels += _rwOpenGLContextRaster.stride
                        srcPixels += raster.stride
                break

                case GL_RGBA:
                    RWASSERT( 4 == _rwOpenGLRasterFormatInfo[RASTERCFORMAT2GL(raster.cFormat)].clientBytesPerPixel )

                    if False == useAlpha:
                        for y in range(0, raster.height):
                            for x in range(0, raster.width):
                                *(contextPixels + x * 4 + 0) = *(srcPixels + x * 4 + 0); /* red */
                                *(contextPixels + x * 4 + 1) = *(srcPixels + x * 4 + 1); /* green */
                                *(contextPixels + x * 4 + 2) = *(srcPixels + x * 4 + 2); /* blue */
                                *(contextPixels + x * 4 + 3) = 0xFF; /* alpha */

                            contextPixels += _rwOpenGLContextRaster.stride
                            srcPixels += raster.stride
                    else:
                        for y in range(0, raster.height):
                            for x in range(0, raster.width):
                                *(contextPixels + x * 4 + 0) = *(srcPixels + x * 4 + 0); /* red */
                                *(contextPixels + x * 4 + 1) = *(srcPixels + x * 4 + 1); /* green */
                                *(contextPixels + x * 4 + 2) = *(srcPixels + x * 4 + 2); /* blue */
                                *(contextPixels + x * 4 + 3) = *(srcPixels + x * 4 + 3); /* alpha */

                            contextPixels += _rwOpenGLContextRaster.stride
                            srcPixels += raster.stride
                break

                case _:
                    RWERROR( (E_RW_INVRASTERFORMAT) )
                RWRETURN( False )
        break

        case _:
            RWERROR( (E_RW_INVRASTERFORMAT) )
        RWRETURN( False )

    # TODO: 3D labs Wildcat bug causing corruption when the raster is unlocked
    # reproducable sent to 3D labs and they have a bug logged
    # - fixed in beta drivers 0569
    # - should be fixed in official 0621 drivers but untested
    # BZ#7100
    RwRasterUnlock( raster )
    RwRasterUnlock( _rwOpenGLContextRaster )

    RWRETURN( True )


# -------------------------------------------------------------------------
# Function: _rwOpenGLRasterRenderGeneric
#
# Purpose : Generic raster blitting.
#
# On entry: raster - Pointer to RwRaster containing the raster to blit.
#
# rect - Pointer to RwRect containing the area definition to blit to.
#
# scale - Constant RwBool, TRUE to scale.
#
# useAlpha - Constant RwBool, TRUE to use alpha.
#
# On exit : RwBool, TRUE on success, FALSE otherwise.
# -------------------------------------------------------------------------
RwBool: "static" = None
_rwOpenGLRasterRenderGeneric( RwRaster *raster, RwRect *rect, const RwBool scale, const RwBool useAlpha )
    success = False

    savedViewport = [None] * 4  # was GLint[4]


    RWFUNCTION( RWSTRING( "_rwOpenGLRasterRenderGeneric" ) )

    RWASSERT( None != raster )
    RWASSERT( None != rect )

    if _rwOpenGLContextRaster.parent != _rwOpenGLContextRaster:
        # restrict camera raster blitting to only the region of the
        # client window that the raster occupies
        RwOpenGLEnable( rwGL_SCISSOR_TEST )

        glScissor( _rwOpenGLContextRaster.nOffsetX, _rwOpenGLGetEngineWindowHeight() - (_rwOpenGLContextRaster.nOffsetY + _rwOpenGLContextRaster.height), _rwOpenGLContextRaster.width, _rwOpenGLContextRaster.height )

        glGetIntegerv( GL_VIEWPORT, savedViewport )

        glViewport( _rwOpenGLContextRaster.nOffsetX, _rwOpenGLGetEngineWindowHeight() - (_rwOpenGLContextRaster.nOffsetY + _rwOpenGLContextRaster.height), _rwOpenGLContextRaster.width, _rwOpenGLContextRaster.height )

    # what type of raster are we blitting to?
    match _rwOpenGLContextRaster.cType:
        case rwRASTERTYPENORMAL:
            # fall thru
            case rwRASTERTYPETEXTURE:
                # fall thru
                case rwRASTERTYPECAMERATEXTURE:
                    match raster.cType:
                        case rwRASTERTYPENORMAL:
                            # fall thru
                            case rwRASTERTYPETEXTURE:
                                # fall thru
                                case rwRASTERTYPECAMERATEXTURE:
                                    # fall thru
                                    case rwRASTERTYPECAMERA:
                                        if False == scale:
                                            success = _rwOpenGLRasterRenderCopy( raster, rect, useAlpha )
                                        # #if defined(RWDEBUG)
                                        else:
                                            RWMESSAGE( (RWSTRING( "Unable to scale a blit to a rwRASTERTYPENORMAL, "\ "rwRASTERTYPETEXTURE or rwRASTERTYPECAMERATEXTURE raster" )) )
                                        # #endif /* defined(RWDEBUG) */
                        break

                        case rwRASTERTYPEZBUFFER:
                            # fall thru
                            case _:
                                RWERROR( (E_RW_INVRASTERFORMAT) )
        break

        case rwRASTERTYPECAMERA:
            match raster.cType:
                case rwRASTERTYPENORMAL:
                    # fall thru
                    case rwRASTERTYPETEXTURE:
                        # fall thru
                        case rwRASTERTYPECAMERATEXTURE:
                            success = _rwOpenGLRasterRenderTexturedQuad( raster, rect, scale, useAlpha )
                break

                case rwRASTERTYPECAMERA:
                    if False == scale:
                        success = _rwOpenGLRasterRenderCopy( raster, rect, useAlpha )
                    # #if defined(RWDEBUG)
                    else:
                        RWMESSAGE( (RWSTRING( "Unable to scale a blit from a rwRASTERTYPECAMERA to a rwRASTERTYPECAMERA" )) )
                    # #endif /* defined(RWDEBUG) */
                break

                case rwRASTERTYPEZBUFFER:
                    # fall thru
                    case _:
                        RWERROR( (E_RW_INVRASTERFORMAT) )
        break

        case rwRASTERTYPEZBUFFER:
            # fall thru
            case _:
                RWERROR( (E_RW_INVRASTERFORMAT) )

    if _rwOpenGLContextRaster.parent != _rwOpenGLContextRaster:
        glViewport( savedViewport[0], savedViewport[1], savedViewport[2], savedViewport[3] )

        RwOpenGLDisable( rwGL_SCISSOR_TEST )

    RWRETURN( success )


# -------------------------------------------------------------------------
# Function: _rwOpenGLRasterRender
#
# Purpose : Blit a raster to the current context, taking alpha into account.
#
# On entry: raster - Pointer to RwRaster containing the raster to blit.
#
# rect - Pointer to RwRect containing the area definition to blit to.
#
# flags - RwInt32.
#
# On exit : RwBool, TRUE on success, FALSE otherwise.
# -------------------------------------------------------------------------
RwBool
_rwOpenGLRasterRender( RwRaster *raster, RwRect *rect, RwInt32 flags __RWUNUSED__ )
    RWFUNCTION( RWSTRING( "_rwOpenGLRasterRender" ) )

    RWASSERT( None != raster )
    RWASSERT( None != rect )

    rect.w = 0
    rect.h = 0

    RWRETURN( _rwOpenGLRasterRenderGeneric( raster, rect, False, True ) )


# -------------------------------------------------------------------------
# Function: _rwOpenGLRasterRenderFast
#
# Purpose : Blit a raster to the current context, ignoring alpha.
#
# On entry: raster - Pointer to RwRaster containing the raster to blit.
#
# rect - Pointer to RwRect containing the area definition to blit to.
#
# flags - RwInt32.
#
# On exit : RwBool, TRUE on success, FALSE otherwise.
# -------------------------------------------------------------------------
RwBool
_rwOpenGLRasterRenderFast( RwRaster *raster, RwRect *rect, RwInt32 flags __RWUNUSED__ )
    RWFUNCTION( RWSTRING( "_rwOpenGLRasterRenderFast" ) )

    RWASSERT( None != raster )
    RWASSERT( None != rect )

    rect.w = 0
    rect.h = 0

    RWRETURN( _rwOpenGLRasterRenderGeneric( raster, rect, False, False ) )


# -------------------------------------------------------------------------
# Function: _rwOpenGLRasterRenderScaled
#
# Purpose : Blit a scaled raster to the current context.
#
# On entry: raster - Pointer to RwRaster containing the raster to blit.
#
# rect - Pointer to RwRect containing the area definition to blit to.
#
# flags - RwInt32.
#
# On exit : RwBool, TRUE on success, FALSE otherwise.
# -------------------------------------------------------------------------
RwBool
_rwOpenGLRasterRenderScaled( RwRaster *raster, RwRect *rect, RwInt32 flags __RWUNUSED__ )
    RWFUNCTION( RWSTRING( "_rwOpenGLRasterRenderScaled" ) )

    RWASSERT( None != raster )
    RWASSERT( None != rect )

    if (raster.width == rect.w) and (raster.height == rect.h):
        RWRETURN( _rwOpenGLRasterRenderGeneric( raster, rect, False, True ) )
    else:
        RWRETURN( _rwOpenGLRasterRenderGeneric( raster, rect, True, True ) )
