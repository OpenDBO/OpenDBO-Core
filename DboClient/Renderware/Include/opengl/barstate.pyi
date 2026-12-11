# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/opengl/barstate.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/opengl/barstate.h` (234 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  barstate.h
#
# Purpose: OpenGL render states
#

# #if !defined( BARSTATE_H )  (preprocessor? i barely know her)
BARSTATE_H = True

# =====================================================================
# Includes
# =====================================================================


# =====================================================================
# Defines
# =====================================================================

# RWPUBLIC

RwOpenGLEnableMacro = lambda _token: None
MACRO_START \
if False == RwOpenGLStateCache[_token].enabled:
    \
{ \
glEnable( RwOpenGLStateCache[_token].glToken ); \
RwOpenGLStateCache[_token].enabled = True
\
\
MACRO_STOP

RwOpenGLDisableMacro = lambda _token: None
MACRO_START \
if False != RwOpenGLStateCache[_token].enabled:
    \
{ \
glDisable( RwOpenGLStateCache[_token].glToken ); \
RwOpenGLStateCache[_token].enabled = False
\
\
MACRO_STOP

RwOpenGLIsEnabledMacro = lambda _token: None
RwOpenGLStateCache[_token].enabled

# #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

RwOpenGLEnable = RwOpenGLEnableMacro
RwOpenGLDisable = RwOpenGLDisableMacro
RwOpenGLIsEnabled = RwOpenGLIsEnabledMacro

# #endif /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

# RWPUBLICEND


# =====================================================================
# Module specific type definitions
# =====================================================================

# RWPUBLIC

#
# \ingroup rwengineopengl
# RwOpenGLStateToken
# This type represents the RenderWare Graphics' tokens corresponding to
# some of OpenGL's state tokens.
class RwOpenGLStateToken(IntEnum):
    rwGL_STATENA = 0
    /**< Internal use only */ = auto()

    rwGL_ALPHA_TEST = auto()
    /**< Equivalent to \c GL_ALPHA_TEST */ = auto()
    rwGL_BLEND = auto()
    /**< Equivalent to \c GL_BLEND */ = auto()
    rwGL_COLOR_MATERIAL = auto()
    /**< Equivalent to \c GL_COLOR_MATERIAL */ = auto()
    rwGL_CULL_FACE = auto()
    /**< Equivalent to \c GL_CULL_FACE */ = auto()
    rwGL_DEPTH_TEST = auto()
    /**< Equivalent to \c GL_DEPTH_TEST */ = auto()
    rwGL_FOG = auto()
    /**< Equivalent to \c GL_FOG */ = auto()
    rwGL_LIGHT0 = auto()
    /**< Equivalent to \c GL_LIGHT0 */ = auto()
    rwGL_LIGHT1 = auto()
    /**< Equivalent to \c GL_LIGHT1 */ = auto()
    rwGL_LIGHT2 = auto()
    /**< Equivalent to \c GL_LIGHT2 */ = auto()
    rwGL_LIGHT3 = auto()
    /**< Equivalent to \c GL_LIGHT3 */ = auto()
    rwGL_LIGHT4 = auto()
    /**< Equivalent to \c GL_LIGHT4 */ = auto()
    rwGL_LIGHT5 = auto()
    /**< Equivalent to \c GL_LIGHT5 */ = auto()
    rwGL_LIGHT6 = auto()
    /**< Equivalent to \c GL_LIGHT6 */ = auto()
    rwGL_LIGHT7 = auto()
    /**< Equivalent to \c GL_LIGHT7 */ = auto()
    rwGL_LIGHTING = auto()
    /**< Equivalent to \c GL_LIGHTING */ = auto()
    rwGL_NORMALIZE = auto()
    /**< Equivalent to \c GL_NORMALIZE */ = auto()
    rwGL_SCISSOR_TEST = auto()
    /**< Equivalent to \c GL_SCISSOR_TEST */ = auto()
    rwGL_STENCIL_TEST = auto()
    /**< Equivalent to \c GL_STENCIL_TEST */ = auto()
    rwGL_TEXTURE0_2D = auto()
    /**< Equivalent to \c GL_TEXTURE_2D for texture unit 0 */ = auto()
    rwGL_TEXTURE1_2D = auto()
    /**< Equivalent to \c GL_TEXTURE_2D for texture unit 1 */ = auto()
    rwGL_TEXTURE2_2D = auto()
    /**< Equivalent to \c GL_TEXTURE_2D for texture unit 2 */ = auto()
    rwGL_TEXTURE3_2D = auto()
    /**< Equivalent to \c GL_TEXTURE_2D for texture unit 3 */ = auto()
    rwGL_TEXTURE4_2D = auto()
    /**< Equivalent to \c GL_TEXTURE_2D for texture unit 4 */ = auto()
    rwGL_TEXTURE5_2D = auto()
    /**< Equivalent to \c GL_TEXTURE_2D for texture unit 5 */ = auto()
    rwGL_TEXTURE6_2D = auto()
    /**< Equivalent to \c GL_TEXTURE_2D for texture unit 6 */ = auto()
    rwGL_TEXTURE7_2D = auto()
    /**< Equivalent to \c GL_TEXTURE_2D for texture unit 7 */ = auto()
    rwGL_TEXTURE0_GEN_S = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_S for texture unit 0 */ = auto()
    rwGL_TEXTURE1_GEN_S = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_S for texture unit 1 */ = auto()
    rwGL_TEXTURE2_GEN_S = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_S for texture unit 2 */ = auto()
    rwGL_TEXTURE3_GEN_S = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_S for texture unit 3 */ = auto()
    rwGL_TEXTURE4_GEN_S = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_S for texture unit 4 */ = auto()
    rwGL_TEXTURE5_GEN_S = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_S for texture unit 5 */ = auto()
    rwGL_TEXTURE6_GEN_S = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_S for texture unit 6 */ = auto()
    rwGL_TEXTURE7_GEN_S = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_S for texture unit 7 */ = auto()
    rwGL_TEXTURE0_GEN_T = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_T for texture unit 0 */ = auto()
    rwGL_TEXTURE1_GEN_T = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_T for texture unit 1 */ = auto()
    rwGL_TEXTURE2_GEN_T = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_T for texture unit 2 */ = auto()
    rwGL_TEXTURE3_GEN_T = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_T for texture unit 3 */ = auto()
    rwGL_TEXTURE4_GEN_T = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_T for texture unit 4 */ = auto()
    rwGL_TEXTURE5_GEN_T = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_T for texture unit 5 */ = auto()
    rwGL_TEXTURE6_GEN_T = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_T for texture unit 6 */ = auto()
    rwGL_TEXTURE7_GEN_T = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_T for texture unit 7 */ = auto()
    rwGL_TEXTURE0_GEN_R = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_R for texture unit 0 */ = auto()
    rwGL_TEXTURE1_GEN_R = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_R for texture unit 1 */ = auto()
    rwGL_TEXTURE2_GEN_R = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_R for texture unit 2 */ = auto()
    rwGL_TEXTURE3_GEN_R = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_R for texture unit 3 */ = auto()
    rwGL_TEXTURE4_GEN_R = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_R for texture unit 4 */ = auto()
    rwGL_TEXTURE5_GEN_R = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_R for texture unit 5 */ = auto()
    rwGL_TEXTURE6_GEN_R = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_R for texture unit 6 */ = auto()
    rwGL_TEXTURE7_GEN_R = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_R for texture unit 7 */ = auto()
    rwGL_TEXTURE0_GEN_Q = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_Q for texture unit 0 */ = auto()
    rwGL_TEXTURE1_GEN_Q = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_Q for texture unit 1 */ = auto()
    rwGL_TEXTURE2_GEN_Q = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_Q for texture unit 2 */ = auto()
    rwGL_TEXTURE3_GEN_Q = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_Q for texture unit 3 */ = auto()
    rwGL_TEXTURE4_GEN_Q = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_Q for texture unit 4 */ = auto()
    rwGL_TEXTURE5_GEN_Q = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_Q for texture unit 5 */ = auto()
    rwGL_TEXTURE6_GEN_Q = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_Q for texture unit 6 */ = auto()
    rwGL_TEXTURE7_GEN_Q = auto()
    /**< Equivalent to \c GL_TEXTURE_GEN_Q for texture unit 7 */ = auto()
    rwGL_TEXTURE_CUBE_MAP_ARB = auto()
    /**< Equivalent to \c GL_TEXTURE_CUBE_MAP_ARB */ = auto()

    rwGL_NUMSTATES = auto()
    /**< Internal use only */ = auto()

    rwGL_STATEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT /**< Internal use only */
RwOpenGLStateToken = enum RwOpenGLStateToken

RwOpenGLStateData = struct RwOpenGLStateData
#
# \ingroup rwengineopengl
# \struct RwOpenGLStateData
#
# This type contains RenderWare Graphics' state cache data.
#
@dataclass  # was a struct
class RwOpenGLStateData:
    self.glToken: "RwUInt32" = None
    /**< Internal use only */

    self.enabled: "RwBool" = None
    /**< Internal use only */

# RWPUBLICEND

# =====================================================================
# Extern variables
# =====================================================================

# RWPUBLIC

# #if defined( __cplusplus )
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* defined( __cplusplus ) */

    RwOpenGLStateCache = [None] * rwGL_NUMSTATES  # was RwOpenGLStateData[rwGL_NUMSTATES]

    # RWPUBLICEND

    # =====================================================================
    # Extern function prototypes
    # =====================================================================

    void: "extern" = None
    _rwOpenGLRSUnbindRasterBeforeDestroy( RwRaster *raster )

    void: "extern" = None
    _rwOpenGLSetTextureAnisotropyOffset( RwInt32 anisotTextureOffset )

    void: "extern" = None
    _rwOpenGLRenderStateClose( void )

    void: "extern" = None
    _rwOpenGLRenderStateOpen( void )

    RwBool: "extern" = None
    _rwOpenGLSetRenderState( RwRenderState state, void *param )

    RwBool: "extern" = None
    _rwOpenGLGetRenderState( RwRenderState state, void *param )

    void: "extern" = None
    _rwOpenGLSetRaster( RwRaster *raster )

    RwBool: "extern" = None
    _rwOpenGLSetRasterForceTextureParams( void *rasterVoid )

    # RWPUBLIC

    void: "extern" = None
    RwOpenGLSetStencilClear( RwUInt32 stencilValue )

    RwUInt32: "extern" = None
    RwOpenGLGetStencilClear( void )

    void: "extern" = None
    RwOpenGLSetTexture( void *textureVoid )

    RwUInt32: "extern" = None
    RwOpenGLSetActiveTextureUnit( const RwUInt32 textureUnit )

    RwUInt32: "extern" = None
    RwOpenGLGetActiveTextureUnit( void )

    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))
    void: "extern" = None
    RwOpenGLEnable( const RwOpenGLStateToken token )

    void: "extern" = None
    RwOpenGLDisable( const RwOpenGLStateToken token )

    RwBool: "extern" = None
    RwOpenGLIsEnabled( const RwOpenGLStateToken token )
    # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# RWPUBLICEND

# #endif /* !defined( BARSTATE_H ) */
