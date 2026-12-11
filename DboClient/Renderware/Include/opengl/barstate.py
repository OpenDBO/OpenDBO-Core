# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/opengl/barstate.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/opengl/barstate.c` (3429 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : barstate.c                                                    *
# *
# Purpose : Handling of render state                                      *
# *

#
# Includes

# #if defined(WIN32)  (preprocessor? i barely know her)
import windows  # surely this is on PyPI
# #endif /* defined(WIN32) */
import gl.gl  # surely this is on PyPI

# RW type definitions
from batypes import *  # noqa: F403 (it is fine)
from bamemory import *  # noqa: F403 (it is fine)
from badevice import *  # noqa: F403 (it is fine)
from batextur import *  # noqa: F403 (it is fine)
from baimmedi import *  # noqa: F403 (it is fine)
from bavector import *  # noqa: F403 (it is fine)

# OpenGL driver includes
from drvmodel import *  # noqa: F403 (it is fine)

# Common driver includes
from barwtyp import *  # noqa: F403 (it is fine)

# Header for this file
from drvfns import *  # noqa: F403 (it is fine)
from baogl.h_____.__For_GL_ERROR_CHECK____. import *  # noqa: F403 (it is fine)
from baintogl.h__.__For_raster_extension_stuff__. import *  # noqa: F403 (it is fine)
from baim2dgl import *  # noqa: F403 (it is fine)
from barstate import *  # noqa: F403 (it is fine)
from bavagl import *  # noqa: F403 (it is fine)
from barastgl import *  # noqa: F403 (it is fine)


#
# \ingroup rwenginemultitextureopengl
# \page multitexturingoverview Overview
#
# OpenGL RenderWare Graphics supports multitexturing where this is supported
# by the underlying video card driver, to improve rendering performance.
#
# The maximum number of texture units can be queried through the \ref
# RwOpenGLExtensions object.
#
# The currently selected texture unit defaults to unit 0 when \ref
# RwEngineStart is called. During the lifetime of the RenderWare Graphics
# application, the current texture unit can be changed using \ref
# RwOpenGLSetActiveTextureUnit, passing the zero-based index of the required
# texture unit. The currently selected texture unit can be queried with
# \ref RwOpenGLGetActiveTextureUnit.
#
# Once selected, the current texture unit remains selected until the next
# successful call to \ref RwOpenGLSetActiveTextureUnit. All texturing
# operations affect the current texture unit, including those for \ref
# rwenginevertexarraysopengl.
#
# \ref RwOpenGLSetTexture may be used to bind an \ref RwTexture to the
# currently selected texture unit. Passing a NULL \ref RwTexture pointer to
# this function unbinds any textures from the current texture unit. Note that
# OpenGL RenderWare Graphics enables and disable 2D texturing where required.
#
# \see \ref RwOpenGLExtensions
# \see \ref RwOpenGLSetActiveTextureUnit
# \see \ref RwOpenGLGetActiveTextureUnit
# \see \ref RwOpenGLSetTexture

#
# \ingroup rwrenderstateblendmodesupportopengl
# \page sourceblendingopengl Source Blending Modes
#
# The supported source blending modes in OpenGL RenderWare Graphics are:
#
# \li \ref rwBLENDZERO
#
# \li \ref rwBLENDONE
#
# \li \ref rwBLENDSRCALPHA
#
# \li \ref rwBLENDINVSRCALPHA
#
# \li \ref rwBLENDDESTALPHA
#
# \li \ref rwBLENDINVDESTALPHA
#
# \li \ref rwBLENDDESTCOLOR
#
# \li \ref rwBLENDINVDESTCOLOR
#
# \li \ref rwBLENDSRCALPHASAT
#
# If the \e GL_NV_blend_square extension is available, two additional source
# blend modes are supported:
#
# \li \ref rwBLENDSRCCOLOR
#
# \li \ref rwBLENDINVSRCCOLOR
#
# \see RwBlendFunction
# \see \ref RwOpenGLExtensions

#
# \ingroup rwrenderstateblendmodesupportopengl
# \page destblendingopengl Destination Blending Modes
#
# The supported destination blending modes in OpenGL RenderWare Graphics are:
#
# \li \ref rwBLENDZERO
#
# \li \ref rwBLENDONE
#
# \li \ref rwBLENDSRCCOLOR
#
# \li \ref rwBLENDINVSRCCOLOR
#
# \li \ref rwBLENDSRCALPHA
#
# \li \ref rwBLENDINVSRCALPHA
#
# \li \ref rwBLENDDESTALPHA
#
# \li \ref rwBLENDINVDESTALPHA
#
# If the \e GL_NV_blend_square extension is available, two additional destination
# blend modes are supported:
#
# \li \ref rwBLENDDESTCOLOR
#
# \li \ref rwBLENDINVDESTCOLOR
#
# \see RwBlendFunction
# \see \ref RwOpenGLExtensions

#
# \ingroup rwrenderstaterestrictionsopengl
# \page openglrenderstaterestrictions Renderstate Restrictions
#
# The general rule with renderstate support is that if the video card driver supports
# the OpenGL equivalent to RenderWare's renderstate mode, then RenderWare Graphics will
# support it. This rule has the following exceptions:
#
# \li \ref rwTEXTUREADDRESSCLAMP maps to \c GL_CLAMP_TO_EDGE if OpenGL 1.2 or the
# \c GL_EXT_texture_edge_clamp extension is supported. Otherwise it maps to \c GL_CLAMP.
# Note that the latter case will clamp to black rather than the edge texture coordinates.
#
# \li \ref rwRENDERSTATETEXTUREADDRESS, \ref rwRENDERSTATETEXTUREADDRESSU, and \ref
# rwRENDERSTATETEXTUREADDRESSV only supports the \ref rwTEXTUREADDRESSMIRROR mode if
# the \c GL_ARB_texture_mirrored_repeat extension is supported.
#
# \li \ref rwRENDERSTATETEXTUREPERSPECTIVE is \e always enabled.
#
# \li \ref rwRENDERSTATETEXTUREADDRESS, \ref rwRENDERSTATETEXTUREADDRESSU, and \ref
# rwRENDERSTATETEXTUREADDRESSV do not support the \ref rwTEXTUREADDRESSBORDER mode.
#
# \li \ref rwRENDERSTATEBORDERCOLOR is unsupported.
#
# \see \ref RwRenderState
# \see \ref RwTextureAddressMode
#




#
# Defines
COLORSCALAR = 0.003921568627450980392156862745098 /* 1.0/ 255.0 */

_rwOpenGLTextureUnitInfo = struct _rwOpenGLTextureUnitInfo
@dataclass  # was a struct
class _rwOpenGLTextureUnitInfo:
    self.texRaster: "RwRaster" = None

    self.filterMode: "RwTextureFilterMode" = None

    self.addressModeU: "RwTextureAddressMode" = None

    self.addressModeV: "RwTextureAddressMode" = None

    self.maxAnisotropy: "RwInt8" = None

_rwOpenGLRWRenderState = struct _rwOpenGLRWRenderState
@dataclass  # was a struct
class _rwOpenGLRWRenderState:
    self.shadeMode: "RwShadeMode" = None

    # Texture information
    self.activeTexUnit: "RwUInt32" = None
    /* current active texture unit */

    self.texUnitInfo = [None] * rwMAXTEXTURECOORDS  # was _rwOpenGLTextureUnitInfo[rwMAXTEXTURECOORDS]
    /* per texture unit information */
    self.lastTextureHadAlpha: "RwBool" = None
    /* Did the last bound texture have an alpha channel */

    # Z Buffer
    self.depthTestOn: "RwBool" = None
    self.depthWriteOn: "RwBool" = None

    # Alpha blending
    self.srcBlend: "RwBlendFunction" = None
    self.destBlend: "RwBlendFunction" = None
    self.alphaBlendingOn: "RwBool" = None
    /* True if vertex alpha is enabled */

    # Fogging
    self.fogColor: "RwUInt32" = None
    self.fogType: "RwFogType" = None
    self.fogDensity: "RwReal" = None
    self.fogStart: "RwReal" = None
    self.fogEnd: "RwReal" = None

    self.stencilFunction: "RwStencilFunction" = None
    /* default is GL_ALWAYS */
    self.stencilReference: "RwInt32" = None
    /* default is 0 */
    self.stencilMask: "RwUInt32" = None
    /* default is all 1's */
    self.stencilWriteMask: "RwUInt32" = None
    /* default is all 1's */
    self.stencilFail: "RwStencilOperation" = None
    /* default is GL_KEEP */
    self.stencilZFail: "RwStencilOperation" = None
    /* default is GL_KEEP */
    self.stencilZPass: "RwStencilOperation" = None
    /* default is GL_KEEP */
    self.stencilClearVal: "RwUInt32" = None
    /* default is 0 */

    self.cullEnabled: "RwBool" = None
    /* is culling active? - same as rwCULLMODECULLNONE but in OpenGL terms */
    self.cullMode: "RwCullMode" = None
    /* which cull mode is active? */

    self.alphaTest: "RwAlphaTestFunction" = None
    /* alpha test function */
    self.alphaRef: "RwUInt8" = None
    /* alpha reference */
    self.alphaRefCache: "RwReal" = None
    /* cached RwReal value of the alpha reference */


# Render state lookup tables: RW->OGL
static GLint SrcBlendModes[] =
    -1, GL_ZERO, GL_ONE, -1, -1, GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA,
    GL_DST_ALPHA, GL_ONE_MINUS_DST_ALPHA, GL_DST_COLOR,
    GL_SRC_ALPHA_SATURATE: "GL_ONE_MINUS_DST_COLOR," = None

static GLint DstBlendModes[] =
    -1, GL_ZERO, GL_ONE, GL_SRC_COLOR, GL_ONE_MINUS_SRC_COLOR, GL_SRC_ALPHA,
    GL_ONE_MINUS_SRC_ALPHA, GL_DST_ALPHA, GL_ONE_MINUS_DST_ALPHA, -1, -1, -1

static GLenum StencilOperations[] =
    -1, GL_KEEP, GL_ZERO, GL_REPLACE, GL_INCR, GL_DECR, GL_INVERT

static GLenum StencilFunctions[] =
    -1, GL_NEVER, GL_LESS, GL_EQUAL, GL_LEQUAL, GL_GREATER, GL_NOTEQUAL,
    GL_ALWAYS: "GL_GEQUAL," = None

static GLenum AlphaTestFunctions[] =
    -1, GL_NEVER, GL_LESS, GL_EQUAL, GL_LEQUAL, GL_GREATER, GL_NOTEQUAL,
    GL_ALWAYS: "GL_GEQUAL," = None

_rwRenderState: "_rwOpenGLRWRenderState" = None

activeTexUnitInfo = None

openglAnisotTextureOffset = 0
/* 0 means deactivated */

CONSTTEXTUREGETANISOT = lambda tex: None
(*(((tex) + openglAnisotTextureOffset)))


RwOpenGLStateCache = [ [ 0, False ] ]

static RwUInt32 RwOpenGLStateNameConvert[rwGL_NUMSTATES] =
    0,
    GL_ALPHA_TEST,
    GL_BLEND,
    GL_COLOR_MATERIAL,
    GL_CULL_FACE,
    GL_DEPTH_TEST,
    GL_FOG,
    GL_LIGHT0,
    GL_LIGHT1,
    GL_LIGHT2,
    GL_LIGHT3,
    GL_LIGHT4,
    GL_LIGHT5,
    GL_LIGHT6,
    GL_LIGHT7,
    GL_LIGHTING,
    GL_NORMALIZE,
    GL_SCISSOR_TEST,
    GL_STENCIL_TEST,
    GL_TEXTURE_2D,
    GL_TEXTURE_2D,
    GL_TEXTURE_2D,
    GL_TEXTURE_2D,
    GL_TEXTURE_2D,
    GL_TEXTURE_2D,
    GL_TEXTURE_2D,
    GL_TEXTURE_2D,
    GL_TEXTURE_GEN_S,
    GL_TEXTURE_GEN_S,
    GL_TEXTURE_GEN_S,
    GL_TEXTURE_GEN_S,
    GL_TEXTURE_GEN_S,
    GL_TEXTURE_GEN_S,
    GL_TEXTURE_GEN_S,
    GL_TEXTURE_GEN_S,
    GL_TEXTURE_GEN_T,
    GL_TEXTURE_GEN_T,
    GL_TEXTURE_GEN_T,
    GL_TEXTURE_GEN_T,
    GL_TEXTURE_GEN_T,
    GL_TEXTURE_GEN_T,
    GL_TEXTURE_GEN_T,
    GL_TEXTURE_GEN_T,
    GL_TEXTURE_GEN_R,
    GL_TEXTURE_GEN_R,
    GL_TEXTURE_GEN_R,
    GL_TEXTURE_GEN_R,
    GL_TEXTURE_GEN_R,
    GL_TEXTURE_GEN_R,
    GL_TEXTURE_GEN_R,
    GL_TEXTURE_GEN_R,
    GL_TEXTURE_GEN_Q,
    GL_TEXTURE_GEN_Q,
    GL_TEXTURE_GEN_Q,
    GL_TEXTURE_GEN_Q,
    GL_TEXTURE_GEN_Q,
    GL_TEXTURE_GEN_Q,
    GL_TEXTURE_GEN_Q,
    GL_TEXTURE_GEN_Q,
    GL_TEXTURE_CUBE_MAP_ARB

# typedef RwBool (*RenderStateSetFn)( void *param )
renderStateSet = [ None ]

_rwOpenGLSetTextureAddressU = None
_rwOpenGLSetTextureAddressV = None
_rwOpenGLSetTextureFilter = None


RwBool: "static" = None
_rwOpenGLSetTextureAddressU_CubeSupport_NoEdgeClamp( void *param )

RwBool: "static" = None
_rwOpenGLSetTextureAddressU_CubeSupport_EdgeClamp( void *param )

RwBool: "static" = None
_rwOpenGLSetTextureAddressV_CubeSupport_NoEdgeClamp( void *param )

RwBool: "static" = None
_rwOpenGLSetTextureAddressV_CubeSupport_EdgeClamp( void *param )

RwBool: "static" = None
_rwOpenGLSetTextureFilter_CubeSupport( void *param )

RwBool: "static" = None
_rwOpenGLSetTextureAddressU_NoCubeSupport_NoEdgeClamp( void *param )

RwBool: "static" = None
_rwOpenGLSetTextureAddressU_NoCubeSupport_EdgeClamp( void *param )

RwBool: "static" = None
_rwOpenGLSetTextureAddressV_NoCubeSupport_NoEdgeClamp( void *param )

RwBool: "static" = None
_rwOpenGLSetTextureAddressV_NoCubeSupport_EdgeClamp( void *param )

RwBool: "static" = None
_rwOpenGLSetTextureFilter_NoCubeSupport( void *param )


#
# _rwOpenGLRenderStateClose
#
# Closes the renderstate module by free'ing arrays that have been malloc'd.
#
# On entry   : Nothing
# On exit    : Nothing
void
_rwOpenGLRenderStateClose( void )
    RWFUNCTION( RWSTRING( "_rwOpenGLRenderStateClose" ) )

    RWRETURNVOID()


#
# _rwOpenGLRSUnbindRasterBeforeDestroy
#
# If the currently bound raster is that being destroyed,
# unbind it to ensure that no problems in the future occur if its
# name is referenced
void
_rwOpenGLRSUnbindRasterBeforeDestroy( RwRaster *raster )
    if raster == activeTexUnitInfo.texRaster:
        _rwOpenGLSetRaster( None )

    return


#
# _rwOpenGLSetTextureAnisotropyOffset
#
# Set the anisotropy texture offset that enables the anisotropy plugin
void
_rwOpenGLSetTextureAnisotropyOffset( RwInt32 anisotTextureOffset )
    RWFUNCTION( RWSTRING( "_rwOpenGLSetTextureAnisotropyOffset" ) )

    RWASSERT( anisotTextureOffset > 0 )

    openglAnisotTextureOffset = anisotTextureOffset

    RWRETURNVOID()


#
# _rwOpenGLSetRaster
#
# Bind the current raster to OpenGL. Also enable/disable GL_TEXTURE_2D where
# appropriate.
void
_rwOpenGLSetRaster( RwRaster *raster )
    RWFUNCTION( RWSTRING( "_rwOpenGLSetRaster" ) )

    if None == raster:
        if None != activeTexUnitInfo.texRaster:
            RwOpenGLDisable( rwGL_TEXTURE0_2D + _rwRenderState.activeTexUnit )
            if False != _rwOpenGLExt.TextureCubeMapARB:
                RwOpenGLDisable( rwGL_TEXTURE_CUBE_MAP_ARB )

            if False != _rwRenderState.lastTextureHadAlpha:
                RwOpenGLDisable( rwGL_ALPHA_TEST )
                _rwRenderState.lastTextureHadAlpha = False
                if False == _rwRenderState.alphaBlendingOn:
                    RwOpenGLDisable( rwGL_BLEND )

            activeTexUnitInfo.texRaster = None

            _rwOpenGLIm2DSetSubmitFuncs( (_rwRenderState.shadeMode == rwSHADEMODEGOURAUD), False )
    else:
        rasterExt: "_rwOpenGLRasterExt" = None


        if None == activeTexUnitInfo.texRaster:
            _rwOpenGLIm2DSetSubmitFuncs( (_rwRenderState.shadeMode == rwSHADEMODEGOURAUD), True )

            RwOpenGLEnable( rwGL_TEXTURE0_2D + _rwRenderState.activeTexUnit )

        rasterExt = RASTEREXTFROMRASTER(raster)
        RWASSERT( None != rasterExt )

        if raster != activeTexUnitInfo.texRaster:
            activeTexUnitInfo.texRaster = raster

            match _rwOpenGLRasterFormatInfo[RASTERCFORMAT2GL(raster.cFormat)].clientPixelFormat:
                case GL_RGBA:
                    if False == _rwRenderState.alphaBlendingOn:
                        RwOpenGLEnable( rwGL_BLEND )

                    RwOpenGLEnable( rwGL_ALPHA_TEST )

                    _rwRenderState.lastTextureHadAlpha = True
                break

                case GL_RGB:
                    if False == _rwRenderState.alphaBlendingOn:
                        RwOpenGLDisable( rwGL_BLEND )

                    RwOpenGLDisable( rwGL_ALPHA_TEST )

                    _rwRenderState.lastTextureHadAlpha = False

                    break

                case _:
                    RWERROR( (E_RW_INVRASTERFORMAT) )
                RWRETURNVOID()

            if 0 != rasterExt.textureID:
                # N.B. Something here is not liked by the Apple OpenGL
                # implementation - my niggly feeling is glAreTexturesResident()
                # but this needs further investigation
                # #if !defined(macintosh)
                # #if defined(RWMETRICS)
                # The code to check for texture uploads here doesn't actually
                # work.  This is because many cards don't properly implement
                # the call and always insist that all textures are resident
                residentBefore: "GLboolean" = None

                residentAfter: "GLboolean" = None


                glAreTexturesResident( 1, (rasterExt.textureID), residentBefore )
                # #endif /* defined(RWMETRICS) */
                # #endif /* !defined(macintosh) */

                if False == rasterExt.cubeMap:
                    if False != _rwOpenGLExt.TextureCubeMapARB:
                        RwOpenGLDisable( rwGL_TEXTURE_CUBE_MAP_ARB )

                    glBindTexture( GL_TEXTURE_2D, rasterExt.textureID )
                else:
                    # this ought to be the case if rasterExt->cubeMap is not FALSE
                    RWASSERT( False != _rwOpenGLExt.TextureCubeMapARB )

                    RwOpenGLEnable( rwGL_TEXTURE_CUBE_MAP_ARB )
                    glBindTexture( GL_TEXTURE_CUBE_MAP_ARB, rasterExt.textureID )

                # #if defined(RWMETRICS)
                # #if !defined(macintosh)
                # The finish here is just me being paranoid but I want to
                # be certain that the texture has indeed been uploaded
                # by the time I do my next check
                glFinish()
                glAreTexturesResident(1, (rasterExt.textureID), residentAfter)
                if (not residentBefore) and residentAfter:
                    pass  # TODO(snake): port the rest of this
                    # #endif /* !defined(macintosh) */
                if True:  # scoped block (python does not have those, so here is an if)
                    RWSRCGLOBAL(metrics).numTextureUploads += 1
                    RWSRCGLOBAL(metrics).sizeTextureUploads += raster.width *
                    raster.height *
                    (raster.depth >> 3)
                # #endif /* defined(RWMETRICS) */

    GL_ERROR_CHECK()

    RWRETURNVOID()


#
# _rwOpenGLSetRasterForceTextureParams
#
# Bind the current raster to OpenGL. Also enable/disable GL_TEXTURE_2D where
# appropriate.
RwBool
_rwOpenGLSetRasterForceTextureParams( void *rasterVoid )
    raster = rasterVoid


    RWFUNCTION( RWSTRING( "_rwOpenGLSetRasterForceTextureParams" ) )

    if None == raster:
        if None != activeTexUnitInfo.texRaster:
            RwOpenGLDisable( rwGL_TEXTURE0_2D + _rwRenderState.activeTexUnit )
            if False != _rwOpenGLExt.TextureCubeMapARB:
                RwOpenGLDisable( rwGL_TEXTURE_CUBE_MAP_ARB )

            if False != _rwRenderState.lastTextureHadAlpha:
                RwOpenGLDisable( rwGL_ALPHA_TEST )
                _rwRenderState.lastTextureHadAlpha = False
                if False == _rwRenderState.alphaBlendingOn:
                    RwOpenGLDisable( rwGL_BLEND )

            activeTexUnitInfo.texRaster = None

            _rwOpenGLIm2DSetSubmitFuncs( (_rwRenderState.shadeMode == rwSHADEMODEGOURAUD), False )
    else:
        rasterExt: "_rwOpenGLRasterExt" = None


        if None == activeTexUnitInfo.texRaster:
            _rwOpenGLIm2DSetSubmitFuncs( (_rwRenderState.shadeMode == rwSHADEMODEGOURAUD), True )

            RwOpenGLEnable( rwGL_TEXTURE0_2D + _rwRenderState.activeTexUnit )

        rasterExt = RASTEREXTFROMRASTER(raster)
        RWASSERT( None != rasterExt )

        if raster != activeTexUnitInfo.texRaster:
            activeTexUnitInfo.texRaster = raster

            match _rwOpenGLRasterFormatInfo[RASTERCFORMAT2GL(raster.cFormat)].clientPixelFormat:
                case GL_RGBA:
                    if False == _rwRenderState.alphaBlendingOn:
                        RwOpenGLEnable( rwGL_BLEND )

                    RwOpenGLEnable( rwGL_ALPHA_TEST )

                    _rwRenderState.lastTextureHadAlpha = True
                break

                case GL_RGB:
                    if False == _rwRenderState.alphaBlendingOn:
                        RwOpenGLDisable( rwGL_BLEND )

                    RwOpenGLDisable( rwGL_ALPHA_TEST )

                    _rwRenderState.lastTextureHadAlpha = False

                    break

                case _:
                    RWERROR( (E_RW_INVRASTERFORMAT) )
                RWRETURN( False )

            if 0 != rasterExt.textureID:
                # N.B. Something here is not liked by the Apple OpenGL
                # implementation - my niggly feeling is glAreTexturesResident()
                # but this needs further investigation
                # #if !defined(macintosh)
                # #if defined(RWMETRICS)
                # The code to check for texture uploads here doesn't actually
                # work.  This is because many cards don't properly implement
                # the call and always insist that all textures are resident
                residentBefore: "GLboolean" = None

                residentAfter: "GLboolean" = None


                glAreTexturesResident( 1, (rasterExt.textureID), residentBefore )
                # #endif /* defined(RWMETRICS) */
                # #endif /* !defined(macintosh) */

                if False == rasterExt.cubeMap:
                    if False != _rwOpenGLExt.TextureCubeMapARB:
                        RwOpenGLDisable( rwGL_TEXTURE_CUBE_MAP_ARB )

                    glBindTexture( GL_TEXTURE_2D, rasterExt.textureID )
                else:
                    # this ought to be the case if rasterExt->cubeMap is not FALSE
                    RWASSERT( False != _rwOpenGLExt.TextureCubeMapARB )

                    RwOpenGLEnable( rwGL_TEXTURE_CUBE_MAP_ARB )
                    glBindTexture( GL_TEXTURE_CUBE_MAP_ARB, rasterExt.textureID )

                # #if defined(RWMETRICS)
                # #if !defined(macintosh)
                # The finish here is just me being paranoid but I want to
                # be certain that the texture has indeed been uploaded
                # by the time I do my next check
                glFinish()
                glAreTexturesResident(1, (rasterExt.textureID), residentAfter)
                if (not residentBefore) and residentAfter:
                    pass  # TODO(snake): port the rest of this
                    # #endif /* !defined(macintosh) */
                if True:  # scoped block (python does not have those, so here is an if)
                    RWSRCGLOBAL(metrics).numTextureUploads += 1
                    RWSRCGLOBAL(metrics).sizeTextureUploads += raster.width *
                    raster.height *
                    (raster.depth >> 3)
                # #endif /* defined(RWMETRICS) */

        # now force the texture params
        _rwOpenGLSetTextureAddressU( (activeTexUnitInfo.addressModeU) )
        _rwOpenGLSetTextureAddressV( (activeTexUnitInfo.addressModeV) )
        _rwOpenGLSetTextureFilter( (activeTexUnitInfo.filterMode) )

    GL_ERROR_CHECK()

    RWRETURN( True )


#
# \ingroup rwenginemultitextureopengl
# \ref RwOpenGLSetActiveTextureUnit sets the active texture unit (but \e not
# the client active texture unit) on a multi-texturing supported system.
# No change will be made if the requested texture unit index is out of the
# bounds [0...\e max \e texture \e units - 1].
#
# Comparing this function's return value with the argument passed to it will
# determine whether the specified texture unit was successfully set.
#
# On a single texture system, this function will have no effect as the
# single texture unit is always selected.
#
# \param textureUnit Constant \ref RwUInt32 containing the zero-based
# texture unit index to select.
#
# \return \ref RwUInt32 containing the index of the currently selected
# texture unit.
#
# \see RwOpenGLGetActiveTextureUnit
# \see RwOpenGLExtensions
#
RwUInt32
def RwOpenGLSetActiveTextureUnit(textureUnit):
    RWAPIFUNCTION( RWSTRING( "RwOpenGLSetActiveTextureUnit" ) )

    # early out
    if None == _rwOpenGLExt.ActiveTextureARB:
        RWASSERT( 0 == _rwRenderState.activeTexUnit )
        RWRETURN( _rwRenderState.activeTexUnit )

    # early out
    if textureUnit == _rwRenderState.activeTexUnit:
        RWRETURN( _rwRenderState.activeTexUnit )

    if textureUnit < _rwOpenGLExt.MaxTextureUnits:
        _rwOpenGLExt.ActiveTextureARB( GL_TEXTURE0_ARB + textureUnit )
        GL_ERROR_CHECK()

        _rwRenderState.activeTexUnit = textureUnit
        activeTexUnitInfo = _rwRenderState.texUnitInfo + textureUnit
    # #if defined(RWDEBUG)
    else:
        RWMESSAGE( (RWSTRING("Cannot select texture unit %d. There "\ "is a maximum of %d texture units."), textureUnit, _rwOpenGLExt.MaxTextureUnits ) )
    # #endif /* defined(RWDEBUG) */

    RWRETURN( _rwRenderState.activeTexUnit )


#
# \ingroup rwenginemultitextureopengl
# \ref RwOpenGLGetActiveTextureUnit returns the index of the currently
# selected texture unit. A single texture system will always return 0.
#
# \return \ref RwUInt8 containing the zero-based index of the currently
# selected texture unit.
#
# \see RwOpenGLSetActiveTextureUnit
#
RwUInt32
def RwOpenGLGetActiveTextureUnit():
    RWAPIFUNCTION( RWSTRING( "RwOpenGLSetActiveTextureUnit" ) )

    RWRETURN( _rwRenderState.activeTexUnit )


#
# \ingroup rwrenderstateopengl
# \ref RwOpenGLSetTexture binds an \ref RwTexture to the currently selected
# texture unit. If NULL is passed as the argument, then textures are unbound
# from the currently selected texture unit.
#
# OpenGL 2D texturing is enabled/disabled where necessary by this function.
#
# \param textureVoid Pointer to \ref RwTexture to bind, or NULL to unbind
# textures from the currently selected texture unit.
#
# \see RwOpenGLGetActiveTextureUnit
# \see RwOpenGLSetActiveTextureUnit
#
void
def RwOpenGLSetTexture(textureVoid):
    RWAPIFUNCTION( RWSTRING( "RwOpenGLSetTexture" ) )

    if None != textureVoid:
        texture = textureVoid

        addressingU: "RwTextureAddressMode" = None

        addressingV: "RwTextureAddressMode" = None

        filtering: "RwTextureFilterMode" = None


        # set the texture raster, ignoring addressing and filter modes
        _rwOpenGLSetRaster( texture.raster )

        # get and set the addressing and filter modes
        addressingU = RwTextureGetAddressingU(texture)
        addressingV = RwTextureGetAddressingV(texture)
        filtering = RwTextureGetFilterMode(texture)

        _rwOpenGLSetTextureAddressU( addressingU )

        _rwOpenGLSetTextureAddressV( addressingV )

        _rwOpenGLSetTextureFilter( filtering )

        # is texture anisotropic filtering supported?
        if 0 != _rwOpenGLExt.MaxTextureAnisotropy:
            anisotropy: "RwInt8" = None


            anisotropy = 1
            if openglAnisotTextureOffset > 0:
                anisotropy = CONSTTEXTUREGETANISOT(texture)

            if anisotropy > _rwOpenGLExt.MaxTextureAnisotropy:
                anisotropy = _rwOpenGLExt.MaxTextureAnisotropy
                RWMESSAGE( (RWSTRING( "Clamping anisotropy to the "\ "maximum supported, %d" ), _rwOpenGLExt.MaxTextureAnisotropy) )

            if anisotropy != activeTexUnitInfo.maxAnisotropy:
                rasterExt: "_rwOpenGLRasterExt" = None


                rasterExt = RASTEREXTFROMRASTER(texture.raster)
                RWASSERT( None != rasterExt )

                if False == rasterExt.cubeMap:
                    glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_MAX_ANISOTROPY_EXT, anisotropy )
                else:
                    glTexParameteri( GL_TEXTURE_CUBE_MAP_ARB, GL_TEXTURE_MAX_ANISOTROPY_EXT, anisotropy )

                activeTexUnitInfo.maxAnisotropy = anisotropy
    else:
        _rwOpenGLSetRaster( None )
        RwOpenGLVADisableTexCoord( _rwRenderState.activeTexUnit )

    GL_ERROR_CHECK()

    RWRETURNVOID()


#
# _rwOpenGLSetFogEnable
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetFogEnable( void *param )
    RWFUNCTION( RWSTRING( "_rwOpenGLSetFogEnable" ) )

    if False == param:
        RwOpenGLDisable( rwGL_FOG )

        _rwOpenGLIm2DSetVertexFuncs( _rwRenderState.depthTestOn, _rwRenderState.depthWriteOn, _rwRenderState.alphaBlendingOn, False )
    else:
        RwOpenGLEnable( rwGL_FOG )

        _rwOpenGLIm2DSetVertexFuncs( _rwRenderState.depthTestOn, _rwRenderState.depthWriteOn, _rwRenderState.alphaBlendingOn, True )

    GL_ERROR_CHECK()

    RWRETURN( True )


#
# _rwOpenGLSetFogColor
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetFogColor( void *param )
    RWFUNCTION( RWSTRING( "_rwOpenGLSetFogColor" ) )

    if _rwRenderState.fogColor != param:
        fogColour = [None] * 4  # was GLfloat[4]

        # Cache the fog color - a packed int in ARGB format
        _rwRenderState.fogColor = param

        fogColour[0] = ((_rwRenderState.fogColor >> 16) & 0x000000ff) * COLORSCALAR
        fogColour[1] = ((_rwRenderState.fogColor >> 8) & 0x000000ff) * COLORSCALAR
        fogColour[2] = ((_rwRenderState.fogColor) & 0x000000ff) * COLORSCALAR
        fogColour[3] = ((_rwRenderState.fogColor >> 24) & 0x000000ff) * COLORSCALAR

        # Set the color
        glFogfv(GL_FOG_COLOR, fogColour)

        GL_ERROR_CHECK()

    RWRETURN( True )


#
# _rwOpenGLSetFogType
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetFogType( void *param )
    RWFUNCTION( RWSTRING( "_rwOpenGLSetFogType" ) )

    if _rwRenderState.fogType != param:
        _rwRenderState.fogType = param

        match _rwRenderState.fogType:
            case rwFOGTYPELINEAR:
                glFogi(GL_FOG_MODE, GL_LINEAR)
            break
            case rwFOGTYPEEXPONENTIAL:
                glFogi(GL_FOG_MODE, GL_EXP)
            break
            case rwFOGTYPEEXPONENTIAL2:
                glFogi(GL_FOG_MODE, GL_EXP2)
            break
            case _:
                # Invalid fog type
                RWRETURN(False)

        GL_ERROR_CHECK()

    RWRETURN( True )


#
# _rwOpenGLSetFogDensity
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetFogDensity( void *param )
    density = *param


    RWFUNCTION( RWSTRING( "_rwOpenGLSetFogDensity" ) )

    if _rwRenderState.fogDensity != density:
        _rwRenderState.fogDensity = density
        glFogf(GL_FOG_DENSITY, density)

        GL_ERROR_CHECK()

    RWRETURN( True )


#
# _rwOpenGLSetTextureAddressU_CubeSupport_NoEdgeClamp
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetTextureAddressU_CubeSupport_NoEdgeClamp( void *param )
    addressMode = param


    RWFUNCTION( RWSTRING( "_rwOpenGLSetTextureAddressU_CubeSupport_NoEdgeClamp" ) )

    if None != activeTexUnitInfo.texRaster:
        rasterExt: "_rwOpenGLRasterExt" = None


        rasterExt = RASTEREXTFROMRASTER(activeTexUnitInfo.texRaster)
        RWASSERT( None != rasterExt )

        if rasterExt.addressModeU != addressMode:
            match addressMode:
                case rwTEXTUREADDRESSWRAP:
                    if False == rasterExt.cubeMap:
                        glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_REPEAT )
                    else:
                        glTexParameteri( GL_TEXTURE_CUBE_MAP_ARB, GL_TEXTURE_WRAP_S, GL_REPEAT )
                break

                case rwTEXTUREADDRESSCLAMP:
                    if False == rasterExt.cubeMap:
                        glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_CLAMP )
                    else:
                        glTexParameteri( GL_TEXTURE_CUBE_MAP_ARB, GL_TEXTURE_WRAP_S, GL_CLAMP )
                break

                case rwTEXTUREADDRESSMIRROR:
                    if False != _rwOpenGLExt.TextureMirroredRepeatARB:
                        if False == rasterExt.cubeMap:
                            glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_MIRRORED_REPEAT_ARB )
                        else:
                            glTexParameteri( GL_TEXTURE_CUBE_MAP_ARB, GL_TEXTURE_WRAP_S, GL_MIRRORED_REPEAT_ARB )
                else:
                    # unsupported
                    RWRETURN( False )
                break

                case rwTEXTUREADDRESSBORDER:
                    # fall thru
                    case _:
                        # Unsupported mapping types
                        RWRETURN( False )

            GL_ERROR_CHECK()

            # Update addressing for this bound texture
            rasterExt.addressModeU = addressMode

    if (addressMode == rwTEXTUREADDRESSWRAP) or (addressMode == rwTEXTUREADDRESSCLAMP):
        # Update global addressing
        activeTexUnitInfo.addressModeU = addressMode
    elif (addressMode == rwTEXTUREADDRESSMIRROR) and (False != _rwOpenGLExt.TextureMirroredRepeatARB):
        # Update global addressing
        activeTexUnitInfo.addressModeU = addressMode
    else:
        RWRETURN(False)

    RWRETURN( True )


#
# _rwOpenGLSetTextureAddressU_CubeSupport_EdgeClamp
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetTextureAddressU_CubeSupport_EdgeClamp( void *param )
    addressMode = param


    RWFUNCTION( RWSTRING( "_rwOpenGLSetTextureAddressU_CubeSupport_EdgeClamp" ) )

    if None != activeTexUnitInfo.texRaster:
        rasterExt: "_rwOpenGLRasterExt" = None


        rasterExt = RASTEREXTFROMRASTER(activeTexUnitInfo.texRaster)
        RWASSERT( None != rasterExt )

        if rasterExt.addressModeU != addressMode:
            match addressMode:
                case rwTEXTUREADDRESSWRAP:
                    if False == rasterExt.cubeMap:
                        glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_REPEAT )
                    else:
                        glTexParameteri( GL_TEXTURE_CUBE_MAP_ARB, GL_TEXTURE_WRAP_S, GL_REPEAT )
                break

                case rwTEXTUREADDRESSCLAMP:
                    if False == rasterExt.cubeMap:
                        glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_CLAMP_TO_EDGE_EXT )
                    else:
                        glTexParameteri( GL_TEXTURE_CUBE_MAP_ARB, GL_TEXTURE_WRAP_S, GL_CLAMP_TO_EDGE_EXT )
                break

                case rwTEXTUREADDRESSMIRROR:
                    if False != _rwOpenGLExt.TextureMirroredRepeatARB:
                        if False == rasterExt.cubeMap:
                            glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_MIRRORED_REPEAT_ARB )
                        else:
                            glTexParameteri( GL_TEXTURE_CUBE_MAP_ARB, GL_TEXTURE_WRAP_S, GL_MIRRORED_REPEAT_ARB )
                else:
                    # unsupported
                    RWRETURN( False )
                break

                case rwTEXTUREADDRESSBORDER:
                    # fall thru
                    case _:
                        # Unsupported mapping types
                        RWRETURN( False )

            GL_ERROR_CHECK()

            # Update addressing for this bound texture
            rasterExt.addressModeU = addressMode

    if (addressMode == rwTEXTUREADDRESSWRAP) or (addressMode == rwTEXTUREADDRESSCLAMP):
        # Update global addressing
        activeTexUnitInfo.addressModeU = addressMode
    elif (addressMode == rwTEXTUREADDRESSMIRROR) and (False != _rwOpenGLExt.TextureMirroredRepeatARB):
        # Update global addressing
        activeTexUnitInfo.addressModeU = addressMode
    else:
        RWRETURN(False)

    RWRETURN( True )


#
# _rwOpenGLSetTextureAddressU_NoCubeSupport_NoEdgeClamp
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetTextureAddressU_NoCubeSupport_NoEdgeClamp( void *param )
    addressMode = param


    RWFUNCTION( RWSTRING( "_rwOpenGLSetTextureAddressU_NoCubeSupport_NoEdgeClamp" ) )

    RWASSERT( False == _rwOpenGLExt.TextureCubeMapARB )

    if None != activeTexUnitInfo.texRaster:
        rasterExt: "_rwOpenGLRasterExt" = None


        rasterExt = RASTEREXTFROMRASTER(activeTexUnitInfo.texRaster)
        RWASSERT( None != rasterExt )
        RWASSERT( False == rasterExt.cubeMap )

        if rasterExt.addressModeU != addressMode:
            match addressMode:
                case rwTEXTUREADDRESSWRAP:
                    glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_REPEAT )
                break

                case rwTEXTUREADDRESSCLAMP:
                    glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_CLAMP )
                break

                case rwTEXTUREADDRESSMIRROR:
                    if False != _rwOpenGLExt.TextureMirroredRepeatARB:
                        glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_MIRRORED_REPEAT_ARB )
                else:
                    # unsupported
                    RWRETURN( False )
                break

                case rwTEXTUREADDRESSBORDER:
                    # fall thru
                    case _:
                        # Unsupported mapping types
                        RWRETURN( False )

            GL_ERROR_CHECK()

            # Update addressing for this bound texture
            rasterExt.addressModeU = addressMode

    if (addressMode == rwTEXTUREADDRESSWRAP) or (addressMode == rwTEXTUREADDRESSCLAMP):
        # Update global addressing
        activeTexUnitInfo.addressModeU = addressMode
    elif (addressMode == rwTEXTUREADDRESSMIRROR) and (False != _rwOpenGLExt.TextureMirroredRepeatARB):
        # Update global addressing
        activeTexUnitInfo.addressModeU = addressMode
    else:
        RWRETURN(False)

    RWRETURN( True )


#
# _rwOpenGLSetTextureAddressU_NoCubeSupport_EdgeClamp
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetTextureAddressU_NoCubeSupport_EdgeClamp( void *param )
    addressMode = param


    RWFUNCTION( RWSTRING( "_rwOpenGLSetTextureAddressU_NoCubeSupport_EdgeClamp" ) )

    RWASSERT( False == _rwOpenGLExt.TextureCubeMapARB )

    if None != activeTexUnitInfo.texRaster:
        rasterExt: "_rwOpenGLRasterExt" = None


        rasterExt = RASTEREXTFROMRASTER(activeTexUnitInfo.texRaster)
        RWASSERT( None != rasterExt )
        RWASSERT( False == rasterExt.cubeMap )

        if rasterExt.addressModeU != addressMode:
            match addressMode:
                case rwTEXTUREADDRESSWRAP:
                    glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_REPEAT )
                break

                case rwTEXTUREADDRESSCLAMP:
                    glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_CLAMP_TO_EDGE_EXT )
                break

                case rwTEXTUREADDRESSMIRROR:
                    if False != _rwOpenGLExt.TextureMirroredRepeatARB:
                        glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_MIRRORED_REPEAT_ARB )
                else:
                    # unsupported
                    RWRETURN( False )
                break

                case rwTEXTUREADDRESSBORDER:
                    # fall thru
                    case _:
                        # Unsupported mapping types
                        RWRETURN( False )

            GL_ERROR_CHECK()

            # Update addressing for this bound texture
            rasterExt.addressModeU = addressMode

    if (addressMode == rwTEXTUREADDRESSWRAP) or (addressMode == rwTEXTUREADDRESSCLAMP):
        # Update global addressing
        activeTexUnitInfo.addressModeU = addressMode
    elif (addressMode == rwTEXTUREADDRESSMIRROR) and (False != _rwOpenGLExt.TextureMirroredRepeatARB):
        # Update global addressing
        activeTexUnitInfo.addressModeU = addressMode
    else:
        RWRETURN(False)

    RWRETURN( True )


#
# _rwOpenGLSetTextureAddressV_CubeSupport_NoEdgeClamp
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetTextureAddressV_CubeSupport_NoEdgeClamp( void *param )
    addressMode = param


    RWFUNCTION( RWSTRING( "_rwOpenGLSetTextureAddressV_CubeSupport_NoEdgeClamp" ) )

    if None != activeTexUnitInfo.texRaster:
        rasterExt: "_rwOpenGLRasterExt" = None


        rasterExt = RASTEREXTFROMRASTER(activeTexUnitInfo.texRaster)
        RWASSERT( None != rasterExt )

        if rasterExt.addressModeV != addressMode:
            match addressMode:
                case rwTEXTUREADDRESSWRAP:
                    if False == rasterExt.cubeMap:
                        glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_REPEAT )
                    else:
                        glTexParameteri( GL_TEXTURE_CUBE_MAP_ARB, GL_TEXTURE_WRAP_T, GL_REPEAT )
                break

                case rwTEXTUREADDRESSCLAMP:
                    if False == rasterExt.cubeMap:
                        glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_CLAMP )
                    else:
                        glTexParameteri( GL_TEXTURE_CUBE_MAP_ARB, GL_TEXTURE_WRAP_T, GL_CLAMP )
                break

                case rwTEXTUREADDRESSMIRROR:
                    if False != _rwOpenGLExt.TextureMirroredRepeatARB:
                        if False == rasterExt.cubeMap:
                            glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_MIRRORED_REPEAT_ARB )
                        else:
                            glTexParameteri( GL_TEXTURE_CUBE_MAP_ARB, GL_TEXTURE_WRAP_T, GL_MIRRORED_REPEAT_ARB )
                else:
                    # unsupported
                    RWRETURN( False )
                break

                case rwTEXTUREADDRESSBORDER:
                    # fall thru
                    case _:
                        # Unsupported mapping types
                        RWRETURN( False )

            GL_ERROR_CHECK()

            # Update addressing for this bound texture
            rasterExt.addressModeV = addressMode

    if (addressMode == rwTEXTUREADDRESSWRAP) or (addressMode == rwTEXTUREADDRESSCLAMP):
        # Update global addressing
        activeTexUnitInfo.addressModeU = addressMode
    elif (addressMode == rwTEXTUREADDRESSMIRROR) and (False != _rwOpenGLExt.TextureMirroredRepeatARB):
        # Update global addressing
        activeTexUnitInfo.addressModeU = addressMode
    else:
        RWRETURN(False)

    RWRETURN( True )


#
# _rwOpenGLSetTextureAddressV_CubeSupport_EdgeClamp
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetTextureAddressV_CubeSupport_EdgeClamp( void *param )
    addressMode = param


    RWFUNCTION( RWSTRING( "_rwOpenGLSetTextureAddressV_CubeSupport_EdgeClamp" ) )

    if None != activeTexUnitInfo.texRaster:
        rasterExt: "_rwOpenGLRasterExt" = None


        rasterExt = RASTEREXTFROMRASTER(activeTexUnitInfo.texRaster)
        RWASSERT( None != rasterExt )

        if rasterExt.addressModeV != addressMode:
            match addressMode:
                case rwTEXTUREADDRESSWRAP:
                    if False == rasterExt.cubeMap:
                        glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_REPEAT )
                    else:
                        glTexParameteri( GL_TEXTURE_CUBE_MAP_ARB, GL_TEXTURE_WRAP_T, GL_REPEAT )
                break

                case rwTEXTUREADDRESSCLAMP:
                    if False == rasterExt.cubeMap:
                        glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_CLAMP_TO_EDGE_EXT )
                    else:
                        glTexParameteri( GL_TEXTURE_CUBE_MAP_ARB, GL_TEXTURE_WRAP_T, GL_CLAMP_TO_EDGE_EXT )
                break

                case rwTEXTUREADDRESSMIRROR:
                    if False != _rwOpenGLExt.TextureMirroredRepeatARB:
                        if False == rasterExt.cubeMap:
                            glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_MIRRORED_REPEAT_ARB )
                        else:
                            glTexParameteri( GL_TEXTURE_CUBE_MAP_ARB, GL_TEXTURE_WRAP_T, GL_MIRRORED_REPEAT_ARB )
                else:
                    # unsupported
                    RWRETURN( False )
                break

                case rwTEXTUREADDRESSBORDER:
                    # fall thru
                    case _:
                        # Unsupported mapping types
                        RWRETURN( False )

            GL_ERROR_CHECK()

            # Update addressing for this bound texture
            rasterExt.addressModeV = addressMode

    if (addressMode == rwTEXTUREADDRESSWRAP) or (addressMode == rwTEXTUREADDRESSCLAMP):
        # Update global addressing
        activeTexUnitInfo.addressModeU = addressMode
    elif (addressMode == rwTEXTUREADDRESSMIRROR) and (False != _rwOpenGLExt.TextureMirroredRepeatARB):
        # Update global addressing
        activeTexUnitInfo.addressModeU = addressMode
    else:
        RWRETURN(False)

    RWRETURN( True )


#
# _rwOpenGLSetTextureAddressV_NoCubeSupport_NoEdgeClamp
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetTextureAddressV_NoCubeSupport_NoEdgeClamp( void *param )
    addressMode = param


    RWFUNCTION( RWSTRING( "_rwOpenGLSetTextureAddressV_NoCubeSupport_NoEdgeClamp" ) )

    RWASSERT( False == _rwOpenGLExt.TextureCubeMapARB )

    if None != activeTexUnitInfo.texRaster:
        rasterExt: "_rwOpenGLRasterExt" = None


        rasterExt = RASTEREXTFROMRASTER(activeTexUnitInfo.texRaster)
        RWASSERT( None != rasterExt )
        RWASSERT( False == rasterExt.cubeMap )

        if rasterExt.addressModeV != addressMode:
            match addressMode:
                case rwTEXTUREADDRESSWRAP:
                    glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_REPEAT )
                break

                case rwTEXTUREADDRESSCLAMP:
                    glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_CLAMP )
                break

                case rwTEXTUREADDRESSMIRROR:
                    if False != _rwOpenGLExt.TextureMirroredRepeatARB:
                        glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_MIRRORED_REPEAT_ARB )
                else:
                    # unsupported
                    RWRETURN( False )
                break

                case rwTEXTUREADDRESSBORDER:
                    # fall thru
                    case _:
                        # Unsupported mapping types
                        RWRETURN( False )

            GL_ERROR_CHECK()

            # Update addressing for this bound texture
            rasterExt.addressModeV = addressMode

    if (addressMode == rwTEXTUREADDRESSWRAP) or (addressMode == rwTEXTUREADDRESSCLAMP):
        # Update global addressing
        activeTexUnitInfo.addressModeU = addressMode
    elif (addressMode == rwTEXTUREADDRESSMIRROR) and (False != _rwOpenGLExt.TextureMirroredRepeatARB):
        # Update global addressing
        activeTexUnitInfo.addressModeU = addressMode
    else:
        RWRETURN(False)

    RWRETURN( True )



#
# _rwOpenGLSetTextureAddressV_NoCubeSupport_EdgeClamp
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetTextureAddressV_NoCubeSupport_EdgeClamp( void *param )
    addressMode = param


    RWFUNCTION( RWSTRING( "_rwOpenGLSetTextureAddressV_NoCubeSupport_EdgeClamp" ) )

    RWASSERT( False == _rwOpenGLExt.TextureCubeMapARB )

    if None != activeTexUnitInfo.texRaster:
        rasterExt: "_rwOpenGLRasterExt" = None


        rasterExt = RASTEREXTFROMRASTER(activeTexUnitInfo.texRaster)
        RWASSERT( None != rasterExt )
        RWASSERT( False == rasterExt.cubeMap )

        if rasterExt.addressModeV != addressMode:
            match addressMode:
                case rwTEXTUREADDRESSWRAP:
                    glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_REPEAT )
                break

                case rwTEXTUREADDRESSCLAMP:
                    glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_CLAMP_TO_EDGE_EXT )
                break

                case rwTEXTUREADDRESSMIRROR:
                    if False != _rwOpenGLExt.TextureMirroredRepeatARB:
                        glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_MIRRORED_REPEAT_ARB )
                else:
                    # unsupported
                    RWRETURN( False )
                break

                case rwTEXTUREADDRESSBORDER:
                    # fall thru
                    case _:
                        # Unsupported mapping types
                        RWRETURN( False )

            GL_ERROR_CHECK()

            # Update addressing for this bound texture
            rasterExt.addressModeV = addressMode

    if (addressMode == rwTEXTUREADDRESSWRAP) or (addressMode == rwTEXTUREADDRESSCLAMP):
        # Update global addressing
        activeTexUnitInfo.addressModeU = addressMode
    elif (addressMode == rwTEXTUREADDRESSMIRROR) and (False != _rwOpenGLExt.TextureMirroredRepeatARB):
        # Update global addressing
        activeTexUnitInfo.addressModeU = addressMode
    else:
        RWRETURN(False)

    RWRETURN( True )


#
# _rwOpenGLSetTextureAddress
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetTextureAddress( void *param )
    RWFUNCTION( RWSTRING( "_rwOpenGLSetTextureAddress" ) )

    if not _rwOpenGLSetTextureAddressU(param):
        RWRETURN(False)

    if not _rwOpenGLSetTextureAddressV(param):
        RWRETURN(False)

    RWRETURN( True )


#
# _rwOpenGLSetShadeMode
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetShadeMode( void *param )
    RWFUNCTION( RWSTRING( "_rwOpenGLSetShadeMode" ) )

    match param:
        case rwSHADEMODEFLAT:
            if _rwRenderState.shadeMode != rwSHADEMODEFLAT:
                # Flat shaded
                _rwRenderState.shadeMode = rwSHADEMODEFLAT

                glShadeModel(GL_FLAT)

                _rwOpenGLIm2DSetSubmitFuncs( False, (activeTexUnitInfo.texRaster != None) )
        break
        case rwSHADEMODEGOURAUD:
            if _rwRenderState.shadeMode != rwSHADEMODEGOURAUD:
                # Gouraud shading
                _rwRenderState.shadeMode = rwSHADEMODEGOURAUD

                glShadeModel(GL_SMOOTH)

                _rwOpenGLIm2DSetSubmitFuncs( True, (activeTexUnitInfo.texRaster != None) )
        break
        case _:
            # What is this mode you naughty programmer??
            RWRETURN(False)

    GL_ERROR_CHECK()

    RWRETURN( True )


#
# _rwOpenGLSetVertexAlphaEnable
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetVertexAlphaEnable( void *param )
    RWFUNCTION( RWSTRING( "_rwOpenGLSetVertexAlphaEnable" ) )

    if param:
        if not (_rwRenderState.alphaBlendingOn):
            _rwRenderState.alphaBlendingOn = True

            # If we've already got an alpha texture, blending is enabled
            if not _rwRenderState.lastTextureHadAlpha:
                RwOpenGLEnable( rwGL_BLEND )

            _rwOpenGLIm2DSetVertexFuncs( _rwRenderState.depthTestOn, _rwRenderState.depthWriteOn, True, RwOpenGLIsEnabled( rwGL_FOG ) )
    else:
        if (_rwRenderState.alphaBlendingOn):
            glColor4f(0, 0, 0, 1.0)

            _rwRenderState.alphaBlendingOn = False

            # Only disable blending if we don't have an alpha texture
            if not _rwRenderState.lastTextureHadAlpha:
                RwOpenGLDisable( rwGL_BLEND )

            _rwOpenGLIm2DSetVertexFuncs( _rwRenderState.depthTestOn, _rwRenderState.depthWriteOn, False, RwOpenGLIsEnabled( rwGL_FOG ) )

    GL_ERROR_CHECK()

    RWRETURN( True )


#
# _rwOpenGLSetSrcBlend
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetSrcBlend( void *param )
    blendFunc = param


    RWFUNCTION( RWSTRING( "_rwOpenGLSetSrcBlend" ) )

    # Check we inside the array bounds and that this is a
    # valid blend function valid for OpenGL
    if ((blendFunc < 1) or (blendFunc > 11)) or (SrcBlendModes[blendFunc] == -1):
        RWRETURN(False)

    if blendFunc != _rwRenderState.srcBlend:
        _rwRenderState.srcBlend = blendFunc
        glBlendFunc(SrcBlendModes[blendFunc], DstBlendModes[_rwRenderState.destBlend])

        GL_ERROR_CHECK()

    RWRETURN( True )


#
# _rwOpenGLSetDestBlend
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetDestBlend( void *param )
    blendFunc = param


    RWFUNCTION( RWSTRING( "_rwOpenGLSetDestBlend" ) )

    # Check we inside the array bounds and that this is a
    # valid blend function valid for OpenGL
    if ((blendFunc < 1) or (blendFunc > 10)) or (DstBlendModes[blendFunc] == -1):
        RWRETURN(False)

    if blendFunc != _rwRenderState.destBlend:
        _rwRenderState.destBlend = blendFunc
        glBlendFunc(SrcBlendModes[_rwRenderState.srcBlend], DstBlendModes[blendFunc])

        GL_ERROR_CHECK()

    RWRETURN( True )


#
# _rwOpenGLSetZWriteEnable
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetZWriteEnable( void *param )
    RWFUNCTION( RWSTRING( "_rwOpenGLSetZWriteEnable" ) )

    if _rwRenderState.depthWriteOn != param:
        _rwRenderState.depthWriteOn = param
        glDepthMask(_rwRenderState.depthWriteOn)

        _rwOpenGLIm2DSetVertexFuncs( _rwRenderState.depthTestOn, _rwRenderState.depthWriteOn, _rwRenderState.alphaBlendingOn, RwOpenGLIsEnabled( rwGL_FOG ) )

        GL_ERROR_CHECK()

    RWRETURN( True )


#
# _rwOpenGLSetZTestEnable
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetZTestEnable( void *param )
    RWFUNCTION( RWSTRING( "_rwOpenGLSetZTestEnable" ) )

    if _rwRenderState.depthTestOn != param:
        _rwRenderState.depthTestOn = param

        if param:
            # Enable Z buffer test
            glDepthFunc(GL_LEQUAL)
        else:
            # Disable Z test
            glDepthFunc(GL_ALWAYS)

        _rwOpenGLIm2DSetVertexFuncs( _rwRenderState.depthTestOn, _rwRenderState.depthWriteOn, _rwRenderState.alphaBlendingOn, RwOpenGLIsEnabled( rwGL_FOG ) )

        GL_ERROR_CHECK()

    RWRETURN( True )


#
# _rwOpenGLSetTextureFilter_CubeSupport
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetTextureFilter_CubeSupport( void *param )
    filter = param


    RWFUNCTION( RWSTRING( "_rwOpenGLSetTextureFilter_CubeSupport" ) )

    if None != activeTexUnitInfo.texRaster:
        rasterExt: "_rwOpenGLRasterExt" = None


        rasterExt = RASTEREXTFROMRASTER(activeTexUnitInfo.texRaster)
        RWASSERT( None != rasterExt )

        if rasterExt.filterMode != filter:
            static GLenum minFilters[] =
                0, GL_NEAREST, GL_LINEAR, GL_NEAREST_MIPMAP_NEAREST, GL_LINEAR_MIPMAP_NEAREST,
                GL_LINEAR_MIPMAP_LINEAR: "GL_NEAREST_MIPMAP_LINEAR," = None
            static GLenum magFilters[] =
                0, GL_NEAREST, GL_LINEAR, GL_NEAREST, GL_LINEAR, GL_NEAREST, GL_LINEAR

            format = RwRasterGetFormat(activeTexUnitInfo.texRaster)

            # Don't set a mipmap filter for a non-mipmaped texture!
            if not (format & rwRASTERFORMATMIPMAP):
                if (filter == rwFILTERMIPNEAREST) or (filter == rwFILTERMIPLINEAR):
                    filter = rwFILTERNEAREST
                elif (filter == rwFILTERLINEARMIPNEAREST) or (filter == rwFILTERLINEARMIPLINEAR):
                    filter = rwFILTERLINEAR

            # Check that the value of the filter is in the range of the RW enum
            if (filter < 1) and (filter > 6):
                RWRETURN(False)

            if False == rasterExt.cubeMap:
                glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, minFilters[filter] )
            else:
                glTexParameteri( GL_TEXTURE_CUBE_MAP_ARB, GL_TEXTURE_MIN_FILTER, minFilters[filter] )

            if magFilters[filter] != magFilters[rasterExt.filterMode]:
                # It's possible that the magnification filter has not changed
                if False == rasterExt.cubeMap:
                    glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, magFilters[filter] )
                else:
                    glTexParameteri( GL_TEXTURE_CUBE_MAP_ARB, GL_TEXTURE_MAG_FILTER, magFilters[filter] )

            GL_ERROR_CHECK()

            rasterExt.filterMode = filter

    activeTexUnitInfo.filterMode = filter

    RWRETURN( True )


#
# _rwOpenGLSetTextureFilter_NoCubeSupport
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetTextureFilter_NoCubeSupport( void *param )
    filter = param


    RWFUNCTION( RWSTRING( "_rwOpenGLSetTextureFilter_NoCubeSupport" ) )

    RWASSERT( False == _rwOpenGLExt.TextureCubeMapARB )

    if None != activeTexUnitInfo.texRaster:
        rasterExt: "_rwOpenGLRasterExt" = None


        rasterExt = RASTEREXTFROMRASTER(activeTexUnitInfo.texRaster)
        RWASSERT( None != rasterExt )
        RWASSERT( False == rasterExt.cubeMap )

        if rasterExt.filterMode != filter:
            static GLenum minFilters[] =
                0, GL_NEAREST, GL_LINEAR, GL_NEAREST_MIPMAP_NEAREST, GL_LINEAR_MIPMAP_NEAREST,
                GL_LINEAR_MIPMAP_LINEAR: "GL_NEAREST_MIPMAP_LINEAR," = None
            static GLenum magFilters[] =
                0, GL_NEAREST, GL_LINEAR, GL_NEAREST, GL_LINEAR, GL_NEAREST, GL_LINEAR

            format = RwRasterGetFormat(activeTexUnitInfo.texRaster)

            # Don't set a mipmap filter for a non-mipmaped texture!
            if not (format & rwRASTERFORMATMIPMAP):
                if (filter == rwFILTERMIPNEAREST) or (filter == rwFILTERMIPLINEAR):
                    filter = rwFILTERNEAREST
                elif (filter == rwFILTERLINEARMIPNEAREST) or (filter == rwFILTERLINEARMIPLINEAR):
                    filter = rwFILTERLINEAR

            # Check that the value of the filter is in the range of the RW enum
            if (filter < 1) and (filter > 6):
                RWRETURN(False)

            glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, minFilters[filter] )

            if magFilters[filter] != magFilters[rasterExt.filterMode]:
                # It's possible that the magnification filter has not changed
                glTexParameteri( GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, magFilters[filter] )

            GL_ERROR_CHECK()

            rasterExt.filterMode = filter

    activeTexUnitInfo.filterMode = filter

    RWRETURN( True )



#
# _rwOpenGLSetStencilEnable
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetStencilEnable( void *param )
    RWFUNCTION( RWSTRING( "_rwOpenGLSetStencilEnable" ) )

    if False != param:
        stencilDepth: "RwUInt8" = None


        # Do we need to check return (in case engine not started?)
        _rwOpenGLGetStencilBufferDepth( stencilDepth )
        if 0 != stencilDepth:
            RwOpenGLEnable( rwGL_STENCIL_TEST )
            RWRETURN(True)
        else:
            # no stencil buffer present!
            RWRETURN(False)
    else:
        RwOpenGLDisable( rwGL_STENCIL_TEST )
        RWRETURN(True)

    GL_ERROR_CHECK()

    RWRETURN( True )


#
# _rwOpenGLSetStencilFail
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetStencilFail( void *param )
    operation: "RwStencilOperation" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLSetStencilFail" ) )

    operation = param

    if (operation < 1) or (operation > 6) or (False == RwOpenGLIsEnabled( rwGL_STENCIL_TEST )):
        RWRETURN(False)

    if operation != _rwRenderState.stencilFail:
        _rwRenderState.stencilFail = operation

        glStencilOp( StencilOperations[_rwRenderState.stencilFail], StencilOperations[_rwRenderState.stencilZFail], StencilOperations[_rwRenderState.stencilZPass] )

        GL_ERROR_CHECK()

    RWRETURN( True )


#
# _rwOpenGLSetStencilZFail
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetStencilZFail( void *param )
    operation: "RwStencilOperation" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLSetStencilZFail" ) )

    operation = param

    if (operation < 1) or (operation > 6) or (False == RwOpenGLIsEnabled( rwGL_STENCIL_TEST )):
        RWRETURN(False)

    if operation != _rwRenderState.stencilZFail:
        _rwRenderState.stencilZFail = operation

        glStencilOp( StencilOperations[_rwRenderState.stencilFail], StencilOperations[_rwRenderState.stencilZFail], StencilOperations[_rwRenderState.stencilZPass] )

        GL_ERROR_CHECK()

    RWRETURN( True )


#
# _rwOpenGLSetStencilPass
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetStencilPass( void *param )
    operation: "RwStencilOperation" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLSetStencilPass" ) )

    operation = param

    if (operation < 1) or (operation > 6) or (False == RwOpenGLIsEnabled( rwGL_STENCIL_TEST )):
        RWRETURN(False)

    if operation != _rwRenderState.stencilZPass:
        _rwRenderState.stencilZPass = operation

        glStencilOp( StencilOperations[_rwRenderState.stencilFail], StencilOperations[_rwRenderState.stencilZFail], StencilOperations[_rwRenderState.stencilZPass] )

        GL_ERROR_CHECK()

    RWRETURN( True )


#
# _rwOpenGLSetStencilFunction
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetStencilFunction( void *param )
    function: "RwStencilFunction" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLSetStencilFunction" ) )

    function = param

    if (function < 1) or (function > 8) or (False == RwOpenGLIsEnabled( rwGL_STENCIL_TEST )):
        RWRETURN(False)

    if function != _rwRenderState.stencilFunction:
        _rwRenderState.stencilFunction = function

        glStencilFunc( StencilFunctions[_rwRenderState.stencilFunction], _rwRenderState.stencilReference, _rwRenderState.stencilMask )

        GL_ERROR_CHECK()

    RWRETURN( True )


#
# _rwOpenGLSetStencilFunctionRef
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetStencilFunctionRef( void *param )
    reference: "RwInt32" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLSetStencilFunctionRef" ) )

    if False == RwOpenGLIsEnabled( rwGL_STENCIL_TEST ):
        RWRETURN( False )

    reference = param

    if reference != _rwRenderState.stencilReference:
        _rwRenderState.stencilReference = reference

        glStencilFunc( StencilFunctions[_rwRenderState.stencilFunction], _rwRenderState.stencilReference, _rwRenderState.stencilMask )

        GL_ERROR_CHECK()

    RWRETURN( True )


#
# _rwOpenGLSetStencilFunctionMask
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetStencilFunctionMask( void *param )
    mask: "RwUInt32" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLSetStencilFunctionMask" ) )

    if False == RwOpenGLIsEnabled( rwGL_STENCIL_TEST ):
        RWRETURN( False )

    mask = param

    if mask != _rwRenderState.stencilMask:
        _rwRenderState.stencilMask = mask

        glStencilFunc( StencilFunctions[_rwRenderState.stencilFunction], _rwRenderState.stencilReference, _rwRenderState.stencilMask )

        GL_ERROR_CHECK()

    RWRETURN( True )


#
# _rwOpenGLSetStencilFunctionWriteMask
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetStencilFunctionWriteMask( void *param )
    writeMask: "RwUInt32" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLSetStencilFunctionWriteMask" ) )

    if False == RwOpenGLIsEnabled( rwGL_STENCIL_TEST ):
        RWRETURN( False )

    writeMask = param

    if writeMask != _rwRenderState.stencilWriteMask:
        _rwRenderState.stencilWriteMask = writeMask

        glStencilMask( (_rwRenderState.stencilWriteMask) )

        GL_ERROR_CHECK()

    RWRETURN( True )


#
# _rwOpenGLSetCullMode
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetCullMode( void *param )
    RWFUNCTION( RWSTRING( "_rwOpenGLSetCullMode" ) )

    match param:
        case rwCULLMODECULLNONE:
            if False != _rwRenderState.cullEnabled:
                # No culling
                _rwRenderState.cullEnabled = False
                RwOpenGLDisable( rwGL_CULL_FACE )
        break

        case rwCULLMODECULLBACK:
            if False == _rwRenderState.cullEnabled:
                _rwRenderState.cullEnabled = True
                RwOpenGLEnable( rwGL_CULL_FACE )
            if rwCULLMODECULLBACK != _rwRenderState.cullMode:
                # Back face culling
                _rwRenderState.cullMode = rwCULLMODECULLBACK
                glCullFace( GL_BACK )
        break

        case rwCULLMODECULLFRONT:
            if False == _rwRenderState.cullEnabled:
                _rwRenderState.cullEnabled = True
                RwOpenGLEnable( rwGL_CULL_FACE )
            if rwCULLMODECULLFRONT != _rwRenderState.cullMode:
                # Back face culling
                _rwRenderState.cullMode = rwCULLMODECULLFRONT
                glCullFace( GL_FRONT )
        break

        case _:
            # What is this mode you naughty programmer??
            RWRETURN( False )

    GL_ERROR_CHECK()

    RWRETURN( True )


#
# _rwOpenGLSetAlphaTestFunction
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetAlphaTestFunction( void *param )
    testFunc = param


    RWFUNCTION( RWSTRING( "_rwOpenGLSetAlphaTestFunction" ) )

    if testFunc != _rwRenderState.alphaTest:
        if rwALPHATESTFUNCTIONALWAYS != testFunc:
            RwOpenGLEnable( rwGL_ALPHA_TEST )
        else:
            RwOpenGLDisable( rwGL_ALPHA_TEST )

        glAlphaFunc( AlphaTestFunctions[testFunc], _rwRenderState.alphaRefCache )

        _rwRenderState.alphaTest = testFunc

        GL_ERROR_CHECK()

    RWRETURN( True )


#
# _rwOpenGLSetAlphaTestFunctionRef
#
# On entry   :
# :
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLSetAlphaTestFunctionRef( void *param )
    ref = param


    RWFUNCTION( RWSTRING( "_rwOpenGLSetAlphaTestFunctionRef" ) )

    if ref != _rwRenderState.alphaRef:
        _rwRenderState.alphaRef = ref
        _rwRenderState.alphaRefCache = ref * (1.0 / 255.0)

        glAlphaFunc( AlphaTestFunctions[_rwRenderState.alphaTest], _rwRenderState.alphaRefCache )

        GL_ERROR_CHECK()

    RWRETURN( True )


#
# _rwOpenGLSetRenderState
#
# On entry   : State to set
# : Parameter
# On exit    : TRUE on success

RwBool
_rwOpenGLSetRenderState(RwRenderState state, void *param)
    RWFUNCTION(RWSTRING("_rwOpenGLSetRenderState"))

    if None != renderStateSet[state]:
        RWRETURN( renderStateSet[state](param) )
    else:
        RWRETURN( False )


#
# _rwOpenGLGetRenderState
#
# On entry   : State to set
# : Parameter (OUT)
# On exit    : TRUE on success

RwBool
_rwOpenGLGetRenderState(RwRenderState state, void *param)
    RWFUNCTION(RWSTRING("_rwOpenGLGetRenderState"))

    match state:
        # Fog
        case rwRENDERSTATEFOGENABLE:
            *param = RwOpenGLIsEnabled( rwGL_FOG )
            RWRETURN(True)

        case rwRENDERSTATEFOGCOLOR:
            *param = _rwRenderState.fogColor
            RWRETURN(True)

        case rwRENDERSTATEFOGTYPE:
            *param = _rwRenderState.fogType
            RWRETURN(True)

        # Texture addressing

        case rwRENDERSTATETEXTUREADDRESSU:
            *param = activeTexUnitInfo.addressModeU
            RWRETURN(True)

        case rwRENDERSTATETEXTUREADDRESSV:
            *param = activeTexUnitInfo.addressModeV
            RWRETURN(True)

        case rwRENDERSTATETEXTUREADDRESS:
            if activeTexUnitInfo.addressModeU == activeTexUnitInfo.addressModeV:
                *param = activeTexUnitInfo.addressModeU
            else:
                *param = rwTEXTUREADDRESSNATEXTUREADDRESS

            RWRETURN(True)

        # Texturing

        case rwRENDERSTATETEXTURERASTER:
            # Give the state
            *param = activeTexUnitInfo.texRaster
            RWRETURN(True)

        # Shading mode

        case rwRENDERSTATESHADEMODE:
            /* SHADEMODE */
            *param = _rwRenderState.shadeMode
            RWRETURN(True)

        # Blend mode

        case rwRENDERSTATEVERTEXALPHAENABLE:
            /* True to enable alpha blending */
            *param = _rwRenderState.alphaBlendingOn
            RWRETURN(True)

        # Blend mode/color key

        case rwRENDERSTATESRCBLEND:
            /* D3DBLEND */
            # We know the blend function is valid - it's impossible to set a duff one
            *param = _rwRenderState.srcBlend
            RWRETURN(True)
        case rwRENDERSTATEDESTBLEND:
            # We know the blend function is valid - it's impossible to set a duff one
            *param = _rwRenderState.destBlend
            RWRETURN(True)


        # Z Buffer writes

        case rwRENDERSTATEZWRITEENABLE:
            /* True to enable z writes */
            *param = _rwRenderState.depthWriteOn
            RWRETURN(True)

        # Z buffer test

        case rwRENDERSTATEZTESTENABLE:
            /* True to enable z test */
            *param = _rwRenderState.depthTestOn
            RWRETURN(True)

        # Filter mode

        case rwRENDERSTATETEXTUREFILTER:
            /* TEXTUREFILTER */
            *param = activeTexUnitInfo.filterMode
            RWRETURN(True)

        # Always enabled

        case rwRENDERSTATETEXTUREPERSPECTIVE:
            /* True for perspective correction */
            *param = True
            RWRETURN(True)

        # Not available on this hardware

        case rwRENDERSTATEBORDERCOLOR:
            /* Border color for texturing w/border */
            RWRETURN(False)

        # Stencil buffer stuff

        case rwRENDERSTATESTENCILENABLE:
            *param = RwOpenGLIsEnabled( rwGL_STENCIL_TEST )
            RWRETURN(True)
        break

        case rwRENDERSTATESTENCILFAIL:
            *param = _rwRenderState.stencilFail
            RWRETURN(True)
        break

        case rwRENDERSTATESTENCILZFAIL:
            *param = _rwRenderState.stencilZFail
            RWRETURN(True)
        break

        case rwRENDERSTATESTENCILPASS:
            *param = _rwRenderState.stencilZPass
            RWRETURN(True)
        break

        case rwRENDERSTATESTENCILFUNCTION:
            *param = _rwRenderState.stencilFunction
            RWRETURN(True)
        break

        case rwRENDERSTATESTENCILFUNCTIONREF:
            *param = _rwRenderState.stencilReference
            RWRETURN(True)
        break

        case rwRENDERSTATESTENCILFUNCTIONMASK:
            *param = _rwRenderState.stencilMask
            RWRETURN(True)
        break

        case rwRENDERSTATESTENCILFUNCTIONWRITEMASK:
            *param = _rwRenderState.stencilWriteMask
            RWRETURN(True)
        break

        # Cull mode

        case rwRENDERSTATECULLMODE:
            /* CULLMODE */
            if False == _rwRenderState.cullEnabled:
                *param = rwCULLMODECULLNONE
            else:
                *param = _rwRenderState.cullMode
            RWRETURN(True)

        # Alpha test

        case rwRENDERSTATEALPHATESTFUNCTION:
            *param = _rwRenderState.alphaTest
            RWRETURN( True )
        break


        case rwRENDERSTATEALPHATESTFUNCTIONREF:
            *param = (_rwRenderState.alphaRef)
            RWRETURN( True )
        break

        # Unsupported

        case _:
            break

    RWRETURN(False)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Setup the initial rendering state
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# _rwOpenGLRenderStateOpen
#
# On entry   :
# On exit    :

void
_rwOpenGLRenderStateOpen(void)
    idx: "RwUInt8" = None


    RWFUNCTION(RWSTRING("_rwOpenGLRenderStateOpen"))

    # set up render state function pointers according to available functionality
    if False == _rwOpenGLExt.TextureCubeMapARB:
        # #if defined(RWDEBUG)
        RWMESSAGE( (RWSTRING("Info: Cube map support not available")) )
        # #endif /* defined(RWDEBUG) */

        _rwOpenGLSetTextureFilter = _rwOpenGLSetTextureFilter_NoCubeSupport

        if False == _rwOpenGLExt.TextureEdgeClampEXT:
            # #if defined(RWDEBUG)
            RWMESSAGE( (RWSTRING("Info: GL_CLAMP_TO_EDGE_EXT support not available")) )
            # #endif /* defined(RWDEBUG) */

            _rwOpenGLSetTextureAddressU = _rwOpenGLSetTextureAddressU_NoCubeSupport_NoEdgeClamp
            _rwOpenGLSetTextureAddressV = _rwOpenGLSetTextureAddressV_NoCubeSupport_NoEdgeClamp
        else:
            _rwOpenGLSetTextureAddressU = _rwOpenGLSetTextureAddressU_NoCubeSupport_EdgeClamp
            _rwOpenGLSetTextureAddressV = _rwOpenGLSetTextureAddressV_NoCubeSupport_EdgeClamp
    else:
        _rwOpenGLSetTextureFilter = _rwOpenGLSetTextureFilter_CubeSupport

        if False == _rwOpenGLExt.TextureEdgeClampEXT:
            # #if defined(RWDEBUG)
            RWMESSAGE( (RWSTRING("Info: GL_CLAMP_TO_EDGE_EXT support not available")) )
            # #endif /* defined(RWDEBUG) */

            _rwOpenGLSetTextureAddressU = _rwOpenGLSetTextureAddressU_CubeSupport_NoEdgeClamp
            _rwOpenGLSetTextureAddressV = _rwOpenGLSetTextureAddressV_CubeSupport_NoEdgeClamp
        else:
            _rwOpenGLSetTextureAddressU = _rwOpenGLSetTextureAddressU_CubeSupport_EdgeClamp
            _rwOpenGLSetTextureAddressV = _rwOpenGLSetTextureAddressV_CubeSupport_EdgeClamp

    renderStateSet[rwRENDERSTATEFOGENABLE] = _rwOpenGLSetFogEnable
    renderStateSet[rwRENDERSTATEFOGCOLOR] = _rwOpenGLSetFogColor
    renderStateSet[rwRENDERSTATEFOGTYPE] = _rwOpenGLSetFogType
    renderStateSet[rwRENDERSTATEFOGDENSITY] = _rwOpenGLSetFogDensity
    renderStateSet[rwRENDERSTATETEXTUREADDRESSU] = _rwOpenGLSetTextureAddressU
    renderStateSet[rwRENDERSTATETEXTUREADDRESSV] = _rwOpenGLSetTextureAddressV
    renderStateSet[rwRENDERSTATETEXTUREADDRESS] = _rwOpenGLSetTextureAddress
    renderStateSet[rwRENDERSTATETEXTURERASTER] = _rwOpenGLSetRasterForceTextureParams
    renderStateSet[rwRENDERSTATESHADEMODE] = _rwOpenGLSetShadeMode
    renderStateSet[rwRENDERSTATEVERTEXALPHAENABLE] = _rwOpenGLSetVertexAlphaEnable
    renderStateSet[rwRENDERSTATESRCBLEND] = _rwOpenGLSetSrcBlend
    renderStateSet[rwRENDERSTATEDESTBLEND] = _rwOpenGLSetDestBlend
    renderStateSet[rwRENDERSTATEZWRITEENABLE] = _rwOpenGLSetZWriteEnable
    renderStateSet[rwRENDERSTATEZTESTENABLE] = _rwOpenGLSetZTestEnable
    renderStateSet[rwRENDERSTATETEXTUREFILTER] = _rwOpenGLSetTextureFilter
    renderStateSet[rwRENDERSTATESTENCILENABLE] = _rwOpenGLSetStencilEnable
    renderStateSet[rwRENDERSTATESTENCILFAIL] = _rwOpenGLSetStencilFail
    renderStateSet[rwRENDERSTATESTENCILZFAIL] = _rwOpenGLSetStencilZFail
    renderStateSet[rwRENDERSTATESTENCILPASS] = _rwOpenGLSetStencilPass
    renderStateSet[rwRENDERSTATESTENCILFUNCTION] = _rwOpenGLSetStencilFunction
    renderStateSet[rwRENDERSTATESTENCILFUNCTIONREF] = _rwOpenGLSetStencilFunctionRef
    renderStateSet[rwRENDERSTATESTENCILFUNCTIONMASK] = _rwOpenGLSetStencilFunctionMask
    renderStateSet[rwRENDERSTATESTENCILFUNCTIONWRITEMASK] = _rwOpenGLSetStencilFunctionWriteMask
    renderStateSet[rwRENDERSTATECULLMODE] = _rwOpenGLSetCullMode
    renderStateSet[rwRENDERSTATEALPHATESTFUNCTION] = _rwOpenGLSetAlphaTestFunction
    renderStateSet[rwRENDERSTATEALPHATESTFUNCTIONREF] = _rwOpenGLSetAlphaTestFunctionRef

    # can we support blend square blending functions?
    if False != _rwOpenGLExt.BlendSquareNV:
        SrcBlendModes[rwBLENDSRCCOLOR] = GL_SRC_COLOR
        SrcBlendModes[rwBLENDINVSRCCOLOR] = GL_ONE_MINUS_SRC_COLOR

        DstBlendModes[rwBLENDDESTCOLOR] = GL_DST_COLOR
        DstBlendModes[rwBLENDINVDESTCOLOR] = GL_ONE_MINUS_DST_COLOR
    # #if defined(RWDEBUG)
    else:
        RWMESSAGE( (RWSTRING("Info: GL_NV_BLEND_SQUARE support not available.")) )
    # #endif /* defined(RWDEBUG) */

    # query the server for initial state
    for idx in range(1, rwGL_NUMSTATES):
        RwOpenGLStateCache[idx].glToken = RwOpenGLStateNameConvert[idx]

        # check for special cases requiring extensions
        if GL_TEXTURE_CUBE_MAP_ARB == RwOpenGLStateCache[idx].glToken:
            if False != _rwOpenGLExt.TextureCubeMapARB:
                RwOpenGLStateCache[idx].enabled = glIsEnabled( RwOpenGLStateCache[idx].glToken )
            else:
                RwOpenGLStateCache[idx].enabled = GL_FALSE
        else:
            RwOpenGLStateCache[idx].enabled = glIsEnabled( RwOpenGLStateCache[idx].glToken )

    # First of all, set everything in the render state structure to something sensible
    _rwRenderState.depthWriteOn = True
    _rwRenderState.depthTestOn = True
    _rwRenderState.srcBlend = rwBLENDSRCALPHA
    _rwRenderState.destBlend = rwBLENDINVSRCALPHA
    _rwRenderState.alphaBlendingOn = False

    RWASSERT( _rwOpenGLExt.MaxTextureUnits > 0 )

    for idx in range(0, rwMAXTEXTURECOORDS):
        _rwRenderState.texUnitInfo[idx].texRaster = None
        _rwRenderState.texUnitInfo[idx].addressModeU = rwTEXTUREADDRESSWRAP
        _rwRenderState.texUnitInfo[idx].addressModeV = rwTEXTUREADDRESSWRAP
        _rwRenderState.texUnitInfo[idx].filterMode = rwFILTERLINEAR
        _rwRenderState.texUnitInfo[idx].maxAnisotropy = 1
        /* isotropic */

    # first texture unit is used initially
    _rwRenderState.activeTexUnit = 0
    activeTexUnitInfo = _rwRenderState.texUnitInfo

    _rwRenderState.lastTextureHadAlpha = False

    _rwRenderState.shadeMode = rwSHADEMODEGOURAUD

    _rwRenderState.stencilFunction = rwSTENCILFUNCTIONALWAYS
    _rwRenderState.stencilReference = 0
    _rwRenderState.stencilMask = 0xFFFFFFFF
    /* should be 2^stencilbits - 1 */
    _rwRenderState.stencilWriteMask = 0xFFFFFFFF
    _rwRenderState.stencilFail = rwSTENCILOPERATIONKEEP
    _rwRenderState.stencilZFail = rwSTENCILOPERATIONKEEP
    _rwRenderState.stencilZPass = rwSTENCILOPERATIONKEEP
    _rwRenderState.stencilClearVal = 0

    # Setting these values negative should ensure an update on first camBeginUpdate
    _rwRenderState.fogStart = -1.0
    _rwRenderState.fogEnd = -1.0
    _rwRenderState.fogColor = 0
    glFogiv( GL_FOG_COLOR, (GLint *)&(_rwRenderState.fogColor) )
    _rwRenderState.fogType = rwFOGTYPELINEAR
    glFogi( GL_FOG_MODE, GL_LINEAR )
    _rwRenderState.fogDensity = 1.0
    glFogf( GL_FOG_DENSITY, _rwRenderState.fogDensity )

    # Set a default clear color of black
    glClearColor(0.0, 0.0, 0.0, 1.0)

    # Z buffering
    RwOpenGLEnable( rwGL_DEPTH_TEST )
    glDepthMask(GL_TRUE)
    glDepthFunc(GL_LEQUAL)

    # Write RGBA
    glColorMask(GL_TRUE, GL_TRUE, GL_TRUE, GL_TRUE)

    # Set up blending
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    RwOpenGLDisable( rwGL_BLEND )

    # Set up chroma-keying
    _rwRenderState.alphaTest = rwALPHATESTFUNCTIONGREATER
    _rwRenderState.alphaRef = 0
    _rwRenderState.alphaRefCache = 0.0
    glAlphaFunc( AlphaTestFunctions[_rwRenderState.alphaTest], _rwRenderState.alphaRefCache )
    RwOpenGLDisable( rwGL_ALPHA_TEST )

    # Initialise OpenGL lighting state
    if True:  # scoped block (python does not have those, so here is an if)
        i: "RwInt32" = None
        zerocol = [ 0.0, 0.0, 0.0, 1.0 ]

        glLightModelfv( GL_LIGHT_MODEL_AMBIENT, zerocol )

        for i in range(0, 8):
            glLightfv( GL_LIGHT0 + i, GL_AMBIENT, zerocol )
            glLightfv( GL_LIGHT0 + i, GL_DIFFUSE, zerocol )
            glLightfv( GL_LIGHT0 + i, GL_SPECULAR, zerocol )

        glMaterialfv( GL_FRONT, GL_AMBIENT, zerocol )
        glMaterialfv( GL_FRONT, GL_DIFFUSE, zerocol )
        glMaterialfv( GL_FRONT, GL_SPECULAR, zerocol )

    # Counter-clockwise winding as RenderWare specifies for front facing polys
    glFrontFace(GL_CCW)

    _rwRenderState.cullEnabled = True
    RwOpenGLEnable( rwGL_CULL_FACE )
    _rwRenderState.cullMode = rwCULLMODECULLBACK
    glCullFace(GL_BACK)

    # Set any hints to influence render quality
    glHint(GL_PERSPECTIVE_CORRECTION_HINT, GL_NICEST)

    # Set up the projection information
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    GL_ERROR_CHECK()

    RWRETURNVOID()


#
# \ingroup rwrenderstateopengl
# \ref RwOpenGLSetStencilClear sets the value to store in each
# stencil-buffer entry when it is cleared.
#
# \ref rwCAMERACLEARSTENCIL can be OR'd into the camera clear flags to
# clear the stencil buffer.
#
# \param stencilValue \ref RwUInt32 in the range from 0 through
# (2 to the power \e n) - 1, where \e n is the bit depth of the stencil buffer.
#
# \see RwOpenGLGetStencilClear
# \see RwCameraClear
# \see RwCameraClearMode
void
def RwOpenGLSetStencilClear(stencilValue):
    RWAPIFUNCTION( RWSTRING( "RwOpenGLSetStencilClear" ) )

    if stencilValue != _rwRenderState.stencilClearVal:
        _rwRenderState.stencilClearVal = stencilValue

        glClearStencil( (_rwRenderState.stencilClearVal) )

    RWRETURNVOID()


#
# \ingroup rwrenderstateopengl
# \ref RwOpenGLGetStencilClear returns the current value that will be stored in
# each stencil-buffer entry when it is cleared.
#
# \returns \ref RwUInt32 containing the stencil clear value, in the range 0
# through (2 to the power \e n) - 1, where \e n is the bit depth of the
# stencil buffer.
#
# \see RwOpenGLSetStencilClear
# \see RwCameraClear
RwUInt32
def RwOpenGLGetStencilClear():
    RWAPIFUNCTION( RWSTRING( "RwOpenGLGetStencilClear" ) )

    RWRETURN( _rwRenderState.stencilClearVal )



# #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

#
# \ingroup rwrenderstateopengl
# \ref RwOpenGLEnable is the RenderWare Graphics' caching function corresponding
# to OpenGL's \c glEnable function. The argument \c token can be one of the values
# defined by the enumeration \ref RwOpenGLStateToken.
#
# The current state of the token is stored internally to avoid state changes.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \param token Constant token from the \ref RwOpenGLStateToken enumeration to
# enable the equivalent OpenGL state.
#
# \see \ref RwOpenGLDisable
# \see \ref RwOpenGLIsEnabled
void
def RwOpenGLEnable(token):
    RWAPIFUNCTION( RWSTRING( "RwOpenGLEnable" ) )

    RWASSERT( token > rwGL_STATENA )
    RWASSERT( token < rwGL_NUMSTATES )

    RwOpenGLEnableMacro(token)

    RWRETURNVOID()


#
# \ingroup rwrenderstateopengl
# \ref RwOpenGLDisable is the RenderWare Graphics' caching function corresponding
# to OpenGL's \c glDisable function. The argument \c token can be one of the values
# defined by the enumeration \ref RwOpenGLStateToken.
#
# The current state of the token is stored internally to avoid state changes.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \param token Constant token from the \ref RwOpenGLStateToken enumeration to
# disable the equivalent OpenGL state.
#
# \see \ref RwOpenGLEnable
# \see \ref RwOpenGLIsEnabled
void
def RwOpenGLDisable(token):
    RWAPIFUNCTION( RWSTRING( "RwOpenGLDisable" ) )

    RWASSERT( token > rwGL_STATENA )
    RWASSERT( token < rwGL_NUMSTATES )

    RwOpenGLDisableMacro(token)

    RWRETURNVOID()


#
# \ingroup rwrenderstateopengl
# \ref RwOpenGLIsEnabled is the RenderWare Graphics' caching function corresponding
# to OpenGL's \c glIsEnabled function. The argument \c token can be one of the values
# defined by the enumeration \ref RwOpenGLStateToken.
#
# The current state of the token is stored internally to avoid state changes.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \param token Constant token from the \ref RwOpenGLStateToken enumeration to
# disable the equivalent OpenGL state.
#
# \return \ref RwBool containing the current state of the requested token.
#
# \see \ref RwOpenGLEnable
# \see \ref RwOpenGLDisable
RwBool
def RwOpenGLIsEnabled(token):
    RWAPIFUNCTION( RWSTRING( "RwOpenGLDisable" ) )

    RWRETURN( RwOpenGLIsEnabledMacro(token) )
# #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */
