# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/opengl/bavagl.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/opengl/bavagl.c` (1077 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  bavagl.c
#
# Purpose: OpenGL Vertex Array
#

# =====================================================================
# Includes
# =====================================================================
# #if defined(WIN32)  (preprocessor? i barely know her)
import windows  # surely this is on PyPI
# #endif /* defined(WIN32) */
import gl.gl  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)
from barwtyp import *  # noqa: F403 (it is fine)

from baogl import *  # noqa: F403 (it is fine)
from drvmodel import *  # noqa: F403 (it is fine)
from drvfns import *  # noqa: F403 (it is fine)
from barstate import *  # noqa: F403 (it is fine)

from bavagl import *  # noqa: F403 (it is fine)


# =====================================================================
# Defines
# =====================================================================


# =====================================================================
# Module specific type definitions
# =====================================================================


# =====================================================================
# Static variables
# =====================================================================
#
# \ingroup rwenginevertexarraysopengl
# \page vertexarrayoverview Overview
#
# OpenGL RenderWare Graphics supports vertex arrays for system memory,
# NVIDIA vertex array range (VAR), and ATI vertex array object (VAO)
# architectures.
#
# VAR and VAO provide server side storage for vertex data and are used
# automatically if OpenGL RenderWare Graphics detects support for them.
#
# To improve performance, an internal vertex array state cache is maintained
# to avoid enabling or disabling client states except where necessary. A
# wrapper is provided to maintain this cache and it is recommended that this
# be used in custom render pipelines.
#
# The wrapper contains two sets of similar functions, due to the similar, but
# not exactly the same, functionality between VAR and VAO. VAO functions are
# postfixed with the characters 'ATI'. There are also corresponding client
# state disabling functions that provide a fast path over their siblings.
#
# \par Positions
# \li \ref RwOpenGLVASetPosition
# \li \ref RwOpenGLVASetPositionATI
# \li \ref RwOpenGLVADisablePosition
#
# \par Normals
# \li \ref RwOpenGLVASetNormal
# \li \ref RwOpenGLVASetNormalATI
# \li \ref RwOpenGLVADisableNormal
#
# \par Colors (prelight)
# \li \ref RwOpenGLVASetColor
# \li \ref RwOpenGLVASetColorATI
# \li \ref RwOpenGLVADisableColor
#
# \par Single texture unit texture coordinates
# \li \ref RwOpenGLVASetTexCoord
# \li \ref RwOpenGLVASetTexCoordATI
#
# \par Multiple texture unit texture coordinates
# \li \ref RwOpenGLVASetMultiTexCoord
# \li \ref RwOpenGLVASetMultiTexCoordATI
# \li \ref RwOpenGLVADisableTexCoord
#
# Note that the texture coordinate functions above will automatically set
# the client active texture unit. As to be expected, the multitexturing
# functions assume that OpenGL 1.2 and/or the multitexturing extension is
# supported, so code paths that call these functions should not be used
# on non-multitexturing systems, or unexpected results may occur.
#
# Note that the \e client active texture unit is set independently of the active
# texture unit, used to bind textures etc. For the latter, see
# \ref RwOpenGLSetActiveTextureUnit.
#
# OpenGL RenderWare Graphics provides no wrapper for drawing vertex data so
# the usual \c glDrawElements or \c glDrawArrays should be used.


# =====================================================================
# Global variables
# =====================================================================
_rwOpenGLVAPositionEnabled: "RwBool" = None
_rwOpenGLVANormalEnabled: "RwBool" = None
_rwOpenGLVAColorEnabled: "RwBool" = None
_rwOpenGLVATexCoordEnabled: "RwBool" = None
_rwOpenGLVATexUnit: "RwUInt32" = None

# =====================================================================
# Static function prototypes
# =====================================================================


# =====================================================================
# Global function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: _rwOpenGLVAOpen
#
# Purpose : Open the OpenGL vertex array module.
#
# On entry: Nothing.
#
# On exit : RwBool, TRUE if successfully opened the module, FALSE otherwise.
# ---------------------------------------------------------------------
RwBool
_rwOpenGLVAOpen( void )
    texUnit: "RwUInt8" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLVAOpen" ) )

    # initialize state cache
    if GL_FALSE == glIsEnabled( GL_VERTEX_ARRAY ):
        _rwOpenGLVAPositionEnabled = False
    else:
        _rwOpenGLVAPositionEnabled = True

    if GL_FALSE == glIsEnabled( GL_NORMAL_ARRAY ):
        _rwOpenGLVANormalEnabled = False
    else:
        _rwOpenGLVANormalEnabled = True

    if GL_FALSE == glIsEnabled( GL_COLOR_ARRAY ):
        _rwOpenGLVAColorEnabled = False
    else:
        _rwOpenGLVAColorEnabled = True

    _rwOpenGLVATexCoordEnabled = RwDriverMalloc( len(RwBool) * _rwOpenGLExt.MaxTextureUnits, rwID_DRIVERMODULE | rwMEMHINTDUR_GLOBAL)
    if None == _rwOpenGLVATexCoordEnabled:
        RWRETURN( False )

    if 1 == _rwOpenGLExt.MaxTextureUnits:
        _rwOpenGLVATexUnit = 0
        if GL_FALSE == glIsEnabled( GL_TEXTURE_COORD_ARRAY ):
            _rwOpenGLVATexCoordEnabled[0] = False
        else:
            _rwOpenGLVATexCoordEnabled[0] = True
    else:
        _rwOpenGLVATexUnit = -1
        for texUnit in range(0, _rwOpenGLExt.MaxTextureUnits):
            RwOpenGLVASetTexUnitMacro( texUnit )
            if GL_FALSE == glIsEnabled( GL_TEXTURE_COORD_ARRAY ):
                _rwOpenGLVATexCoordEnabled[texUnit] = False
            else:
                _rwOpenGLVATexCoordEnabled[texUnit] = True
        RwOpenGLVASetTexUnitMacro( 0 )

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: _rwOpenGLVAClose
#
# Purpose : Close the OpenGL vertex array module.
#
# On entry: Nothing.
#
# On exit : Nothing.
# ---------------------------------------------------------------------
void
_rwOpenGLVAClose( void )
    texUnit: "RwUInt8" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLVAClose" ) )

    if False != _rwOpenGLVANormalEnabled:
        glDisableClientState( GL_NORMAL_ARRAY )

    if False != _rwOpenGLVAColorEnabled:
        glDisableClientState( GL_COLOR_ARRAY )

    if 1 == _rwOpenGLExt.MaxTextureUnits:
        if False != _rwOpenGLVATexCoordEnabled[0]:
            glDisableClientState( GL_TEXTURE_COORD_ARRAY )
    else:
        for texUnit in range(0, _rwOpenGLExt.MaxTextureUnits):
            if False != _rwOpenGLVATexCoordEnabled[texUnit]:
                RwOpenGLVASetTexUnitMacro( texUnit )
                glDisableClientState( GL_TEXTURE_COORD_ARRAY )
        RwOpenGLVASetTexUnitMacro( 0 )

    RwDriverFree( _rwOpenGLVATexCoordEnabled )
    _rwOpenGLVATexCoordEnabled = None

    glDisableClientState( GL_VERTEX_ARRAY )

    RWRETURNVOID()


# #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

#
# \ingroup rwenginevertexarraysopengl
# \ref RwOpenGLVASetPosition is used to set the vertex array position data for
# OpenGL's \c GL_VERTEX_ARRAY. This function is suitable for use with system
# memory or NVIDIA Vertex Array Range vertex arrays.
#
# The \c GL_VERTEX_ARRAY client state is enabled (if it is not already).
#
# The enable state of \c GL_VERTEX_ARRAY is cached internally by RenderWare
# Graphics to avoid unnecessary state changes.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \param numComponents Constant \ref RwUInt32 containing the number of
# components in the position, minimum of 2, maximum of 4.
#
# \param baseType Constant \ref RwInt32 mapped onto one of the OpenGL types:
# \c GL_SHORT, \c GL_INT, \c GL_FLOAT or \c GL_DOUBLE.
#
# \param stride Constant \ref RwUInt32 containing the vertex stride. Note that
# 0 means \e numComponents * sizeof(\e baseType).
#
# \param memAddr Void pointer, such that \e memAddr refers to the \e start of
# the position data.
#
# \see \ref RwOpenGLVASetPositionATI
# \see \ref RwOpenGLVADisablePosition
void
def RwOpenGLVASetPosition(numComponents, baseType, stride, memAddr):
    RWAPIFUNCTION( RWSTRING( "RwOpenGLVASetPosition" ) )

    RWASSERT( numComponents >= 2 )
    RWASSERT( numComponents <= 4 )
    RWASSERT( (GL_SHORT == baseType) or (GL_INT == baseType) or (GL_FLOAT == baseType) or (GL_DOUBLE == baseType) )

    RwOpenGLVASetPositionMacro( numComponents, baseType, stride, memAddr )

    RWRETURNVOID()


#
# \ingroup rwenginevertexarraysopengl
# \ref RwOpenGLVASetPositionATI is used to set the vertex array position data
# for OpenGL's \c GL_VERTEX_ARRAY. This function is suitable for use with ATI
# vertex array objects only.
#
# The \c GL_VERTEX_ARRAY client state is enabled (if it is not already).
#
# The enable state of \c GL_VERTEX_ARRAY is cached internally by RenderWare
# Graphics to avoid unnecessary state changes.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \param numComponents Constant \ref RwUInt32 containing the number of
# components in the position, minimum of 2, maximum of 4.
#
# \param baseType Constant \ref RwInt32 mapped onto one of the OpenGL types:
# \c GL_SHORT, \c GL_INT, \c GL_FLOAT or \c GL_DOUBLE.
#
# \param stride Constant \ref RwUInt32 containing the vertex stride. Note that
# 0 means \e numComponents * sizeof(\e baseType).
#
# \param vaoName Constant \ref RwUInt32 containing the OpenGL assigned vertex
# array object (VAO) name that contains the position data.
#
# \param offset Void pointer, such that \e offset contains the offset, in
# bytes, in the VAO at which the position data begins.
#
# \see \ref RwOpenGLVASetPosition
# \see \ref RwOpenGLVADisablePosition
void
def RwOpenGLVASetPositionATI(numComponents, baseType, stride, vaoName, offset):
    RWAPIFUNCTION( RWSTRING( "RwOpenGLVASetPositionATI" ) )

    RWASSERT( numComponents >= 2 )
    RWASSERT( numComponents <= 4 )
    RWASSERT( (GL_SHORT == baseType) or (GL_INT == baseType) or (GL_FLOAT == baseType) or (GL_DOUBLE == baseType) )
    RWASSERT( None != _rwOpenGLExt.IsObjectBufferATI )
    RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( vaoName ) )

    RwOpenGLVASetPositionATIMacro( numComponents, baseType, stride, vaoName, offset )

    RWRETURNVOID()


#
# \ingroup rwenginevertexarraysopengl
# \ref RwOpenGLVASetNormal is used to set the vertex array normal data for
# OpenGL's \c GL_NORMAL_ARRAY. This function is suitable for use with system
# memory or NVIDIA Vertex Array Range vertex arrays.
#
# If \e enableTest evaluates to TRUE, then the \c GL_NORMAL_ARRAY client state
# is enabled (if it is not already), and the normal data set. If \e enableTest
# evaluates to FALSE, \c GL_NORMAL_ARRAY is disabled (if it is not already)
# and all other arguments are ignored.
#
# The enable state of \c GL_NORMAL_ARRAY is cached internally by RenderWare
# Graphics to avoid unnecessary state changes.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \param enableTest Constant \ref RwBool containing TRUE to enable normals and
# set the specified data, or FALSE to disable normals.
#
# \param baseType Constant \ref RwInt32 mapped onto one of the OpenGL types:
# \c GL_BYTE, \c GL_SHORT, \c GL_INT, \c GL_FLOAT or
# \c GL_DOUBLE.
#
# \param stride Constant \ref RwUInt32 containing the vertex stride. Note that
# 0 means \e numComponents * sizeof(\e baseType).
#
# \param memAddr Void pointer, such that \e memAddr refers to the \e start of
# the normal data.
#
# \see \ref RwOpenGLVASetNormalATI
# \see \ref RwOpenGLVADisableNormal
void
def RwOpenGLVASetNormal(enableTest, baseType, stride, memAddr):
    RWAPIFUNCTION( RWSTRING( "RwOpenGLVASetNormal" ) )

    RWASSERT( (GL_BYTE == baseType) or (GL_SHORT == baseType) or (GL_INT == baseType) or (GL_FLOAT == baseType) or (GL_DOUBLE == baseType) )

    RwOpenGLVASetNormalMacro( enableTest, baseType, stride, memAddr )

    RWRETURNVOID()


#
# \ingroup rwenginevertexarraysopengl
# \ref RwOpenGLVASetNormalATI is used to set the vertex array normal data for
# OpenGL's \c GL_NORMAL_ARRAY. This function is suitable for use with ATI
# vertex array objects only.
#
# If \e enableTest evaluates to TRUE, then the \c GL_NORMAL_ARRAY client state
# is enabled (if it is not already), and the normal data set. If \e enableTest
# evaluates to FALSE, \c GL_NORMAL_ARRAY is disabled (if it is not already)
# and all other arguments are ignored.
#
# The enable state of \c GL_NORMAL_ARRAY is cached internally by RenderWare
# Graphics to avoid unnecessary state changes.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \param enableTest Constant \ref RwBool containing TRUE to enable normals and
# set the specified data, or FALSE to disable normals.
#
# \param baseType Constant \ref RwInt32 mapped onto one of the OpenGL types:
# \c GL_BYTE, \c GL_SHORT, \c GL_INT, \c GL_FLOAT or
# \c GL_DOUBLE.
#
# \param stride Constant \ref RwUInt32 containing the vertex stride. Note that
# 0 means \e numComponents * sizeof(\e baseType).
#
# \param vaoName Constant \ref RwUInt32 containing the OpenGL assigned vertex
# array object (VAO) name that contains the normal data.
#
# \param offset Void pointer, such that \e offset contains the offset, in
# bytes, in the VAO at which the normal data begins.
#
# \see \ref RwOpenGLVASetNormal
# \see \ref RwOpenGLVADisableNormal
void
def RwOpenGLVASetNormalATI(enableTest, baseType, stride, vaoName, offset):
    RWAPIFUNCTION( RWSTRING( "RwOpenGLVASetNormalATI" ) )

    RWASSERT( (GL_BYTE == baseType) or (GL_SHORT == baseType) or (GL_INT == baseType) or (GL_FLOAT == baseType) or (GL_DOUBLE == baseType) )
    RWASSERT( None != _rwOpenGLExt.IsObjectBufferATI )
    RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( vaoName ) )

    RwOpenGLVASetNormalATIMacro( enableTest, baseType, stride, vaoName, offset )

    RWRETURNVOID()


#
# \ingroup rwenginevertexarraysopengl
# \ref RwOpenGLVASetColor is used to set the vertex array color data for
# OpenGL's \c GL_COLOR_ARRAY. This function is suitable for use with system
# memory or NVIDIA Vertex Array Range vertex arrays.
#
# If \e enableTest evaluates to TRUE, then the \c GL_COLOR_ARRAY client state
# is enabled (if it is not already), and the color data set. If \e enableTest
# evaluates to FALSE, \c GL_COLOR_ARRAY is disabled (if it is not already)
# and all other arguments are ignored.
#
# The enable state of \c GL_COLOR_ARRAY is cached internally by RenderWare
# Graphics to avoid unnecessary state changes.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \param enableTest Constant \ref RwBool containing TRUE to enable colors and
# set the specified data, or FALSE to disable colors.
#
# \param numComponents Constant \ref RwUInt32 containing the number of
# components in the color, minimum of 3, maximum of 4.
#
# \param baseType Constant \ref RwInt32 mapped onto one of the OpenGL types:
# \c GL_BYTE, \c GL_UNSIGNED_BYTE, \c GL_SHORT,
# \c GL_UNSIGNED_SHORT, \c GL_INT, \c GL_UNSIGNED_INT,
# \c GL_FLOAT or \c GL_DOUBLE.
#
# \param stride Constant \ref RwUInt32 containing the vertex stride. Note that
# 0 means \e numComponents * sizeof(\e baseType).
#
# \param memAddr Void pointer, such that \e memAddr refers to the \e start of
# the color data.
#
# \see \ref RwOpenGLVASetColorATI
# \see \ref RwOpenGLVADisableColor
void
def RwOpenGLVASetColor(enableTest, numComponents, baseType, stride, memAddr):
    RWAPIFUNCTION( RWSTRING( "RwOpenGLVASetColor" ) )

    RWASSERT( numComponents >= 3 )
    RWASSERT( numComponents <= 4 )
    RWASSERT( (GL_BYTE == baseType) or (GL_UNSIGNED_BYTE == baseType) or (GL_SHORT == baseType) or (GL_UNSIGNED_SHORT == baseType) or (GL_INT == baseType) or (GL_UNSIGNED_INT == baseType) or (GL_FLOAT == baseType) or (GL_DOUBLE == baseType) )

    RwOpenGLVASetColorMacro( enableTest, numComponents, baseType, stride, memAddr )

    RWRETURNVOID()


#
# \ingroup rwenginevertexarraysopengl
# \ref RwOpenGLVASetColorATI is used to set the vertex array color data for
# OpenGL's \c GL_COLOR_ARRAY. This function is suitable for use with ATI
# vertex array objects only.
#
# If \e enableTest evaluates to TRUE, then the \c GL_COLOR_ARRAY client state
# is enabled (if it is not already), and the color data set. If \e enableTest
# evaluates to FALSE, \c GL_COLOR_ARRAY is disabled (if it is not already)
# and all other arguments are ignored.
#
# The enable state of \c GL_COLOR_ARRAY is cached internally by RenderWare
# Graphics to avoid unnecessary state changes.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \param enableTest Constant \ref RwBool containing TRUE to enable colors and
# set the specified data, or FALSE to disable colors.
#
# \param numComponents Constant \ref RwUInt32 containing the number of
# components in the color, minimum of 3, maximum of 4.
#
# \param baseType Constant \ref RwInt32 mapped onto one of the OpenGL types:
# \c GL_BYTE, \c GL_UNSIGNED_BYTE, \c GL_SHORT,
# \c GL_UNSIGNED_SHORT, \c GL_INT, \c GL_UNSIGNED_INT,
# \c GL_FLOAT or \c GL_DOUBLE.
#
# \param stride Constant \ref RwUInt32 containing the vertex stride. Note that
# 0 means \e numComponents * sizeof(\e baseType).
#
# \param vaoName Constant \ref RwUInt32 containing the OpenGL assigned vertex
# array object (VAO) name that contains the color data.
#
# \param offset Void pointer, such that \e offset contains the offset, in
# bytes, in the VAO at which the color data begins.
#
# \see \ref RwOpenGLVASetColor
# \see \ref RwOpenGLVADisableColor
void
def RwOpenGLVASetColorATI(enableTest, numComponents, baseType, stride, vaoName, offset):
    RWAPIFUNCTION( RWSTRING( "RwOpenGLVASetColorATI" ) )

    RWASSERT( numComponents >= 3 )
    RWASSERT( numComponents <= 4 )
    RWASSERT( (GL_BYTE == baseType) or (GL_UNSIGNED_BYTE == baseType) or (GL_SHORT == baseType) or (GL_UNSIGNED_SHORT == baseType) or (GL_INT == baseType) or (GL_UNSIGNED_INT == baseType) or (GL_FLOAT == baseType) or (GL_DOUBLE == baseType) )
    RWASSERT( None != _rwOpenGLExt.IsObjectBufferATI )
    RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( vaoName ) )

    RwOpenGLVASetColorATIMacro( enableTest, numComponents, baseType, stride, vaoName, offset )

    RWRETURNVOID()


#
# \ingroup rwenginevertexarraysopengl
# \ref RwOpenGLVASetTexCoord is used to set the vertex array texture
# coordinate data for OpenGL's \c GL_TEXTURE_COORD_ARRAY. This function is
# suitable for use with system memory or NVIDIA Vertex Array Range vertex
# arrays.
#
# \note This function only affects the \e first texture unit. See \ref
# RwOpenGLVASetMultiTexCoord to set the texture coordinates for other
# available texture units.
#
# If \e enableTest evaluates to TRUE, then the \c GL_TEXTURE_COORD_ARRAY
# client state is enabled (if it is not already), and the texture coordinate
# data set. If \e enableTest evaluates to FALSE, \c GL_TEXTURE_COORD_ARRAY is
# disabled (if it is not already) and all other arguments are ignored.
#
# The enable state of \c GL_TEXTURE_COORD_ARRAY is cached internally by
# RenderWare Graphics to avoid unnecessary state changes.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \param enableTest Constant \ref RwBool containing TRUE to enable texture
# coordinates and set the specified data, or FALSE to
# disable texture coordinates.
#
# \param numComponents Constant \ref RwUInt32 containing the number of
# components in the texture coordinates, minimum of 1,
# maximum of 4.
#
# \param baseType Constant \ref RwInt32 mapped onto one of the OpenGL types:
# \c GL_SHORT, \c GL_INT, \c GL_FLOAT or \c GL_DOUBLE.
#
# \param stride Constant \ref RwUInt32 containing the vertex stride. Note that
# 0 means \e numComponents * sizeof(\e baseType).
#
# \param memAddr Void pointer, such that \e memAddr refers to the \e start of
# the texture coordinate data.
#
# \see \ref RwOpenGLVASetTexCoordATI
# \see \ref RwOpenGLVASetMultiTexCoord
# \see \ref RwOpenGLVASetMultiTexCoordATI
# \see \ref RwOpenGLVADisableTexCoord
void
def RwOpenGLVASetTexCoord(enableTest, numComponents, baseType, stride, memAddr):
    RWAPIFUNCTION( RWSTRING( "RwOpenGLVASetTexCoord" ) )

    RWASSERT( numComponents >= 1 )
    RWASSERT( numComponents <= 4 )
    RWASSERT( (GL_SHORT == baseType) or (GL_INT == baseType) or (GL_FLOAT == baseType) or (GL_DOUBLE == baseType) )

    RwOpenGLVASetTexCoordMacro( enableTest, numComponents, baseType, stride, memAddr )

    RWRETURNVOID()


#
# \ingroup rwenginevertexarraysopengl
# \ref RwOpenGLVASetTexCoordATI is used to set the vertex array texture
# coordinate data for OpenGL's \c GL_TEXTURE_COORD_ARRAY. This function is
# suitable for use with ATI vertex array objects only.
#
# \note This function only affects the \e first texture unit. See \ref
# RwOpenGLVASetMultiTexCoordATI to set the texture coordinates for other
# available texture units.
#
# If \e enableTest evaluates to TRUE, then the \c GL_TEXTURE_COORD_ARRAY
# client state is enabled (if it is not already), and the texture coordinate
# data set. If \e enableTest evaluates to FALSE, \c GL_TEXTURE_COORD_ARRAY is
# disabled (if it is not already) and all other arguments are ignored.
#
# The enable state of \c GL_TEXTURE_COORD_ARRAY is cached internally by
# RenderWare Graphics to avoid unnecessary state changes.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \param enableTest Constant \ref RwBool containing TRUE to enable texture
# coordinates and set the specified data, or FALSE to
# disable texture coordinates.
#
# \param numComponents Constant \ref RwUInt32 containing the number of
# components in the texture coordinates, minimum of 1,
# maximum of 4.
#
# \param baseType Constant \ref RwInt32 mapped onto one of the OpenGL types:
# \c GL_SHORT, \c GL_INT, \c GL_FLOAT or \c GL_DOUBLE.
#
# \param stride Constant \ref RwUInt32 containing the vertex stride. Note that
# 0 means \e numComponents * sizeof(\e baseType).
#
# \param vaoName Constant \ref RwUInt32 containing the OpenGL assigned vertex
# array object (VAO) name that contains the texture coordinate
# data.
#
# \param offset Void pointer, such that \e offset contains the offset, in
# bytes, in the VAO at which the texture coordinate data begins.
#
# \see \ref RwOpenGLVASetTexCoord
# \see \ref RwOpenGLVASetMultiTexCoord
# \see \ref RwOpenGLVASetMultiTexCoordATI
# \see \ref RwOpenGLVADisableTexCoord
void
def RwOpenGLVASetTexCoordATI(enableTest, numComponents, baseType, stride, vaoName, offset):
    RWAPIFUNCTION( RWSTRING( "RwOpenGLVASetTexCoordATI" ) )

    RWASSERT( numComponents >= 1 )
    RWASSERT( numComponents <= 4 )
    RWASSERT( (GL_SHORT == baseType) or (GL_INT == baseType) or (GL_FLOAT == baseType) or (GL_DOUBLE == baseType) )
    RWASSERT( None != _rwOpenGLExt.IsObjectBufferATI )
    RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( vaoName ) )

    RwOpenGLVASetTexCoordATIMacro( enableTest, numComponents, baseType, stride, vaoName, offset )

    RWRETURNVOID()


#
# \ingroup rwenginevertexarraysopengl
# \ref RwOpenGLVASetMultiTexCoord is used to set the vertex array texture
# coordinate data for OpenGL's \c GL_TEXTURE_COORD_ARRAY for a specified texture
# unit. This function is suitable for use with system memory or NVIDIA Vertex
# Array Range vertex arrays.
#
# If \e enableTest evaluates to TRUE, then the \c GL_TEXTURE_COORD_ARRAY
# client state is enabled (if it is not already), and the texture coordinate
# data set. If \e enableTest evaluates to FALSE, \c GL_TEXTURE_COORD_ARRAY is
# disabled (if it is not already) and all other arguments are ignored.
#
# The enable state of \c GL_TEXTURE_COORD_ARRAY is cached internally by
# RenderWare Graphics to avoid unnecessary state changes.
#
# \e texUnit must lie in the range [0...max texture units - 1]. (See
# \ref RwOpenGLExtensions for querying the maximum number of texture units
# supported.) \ref RwOpenGLVASetMultiTexCoord does \e not change the active
# texture unit for binding textures, but does change the client active texture
# unit for specifying vertex arrays.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \param enableTest Constant \ref RwBool containing TRUE to enable texture
# coordinates and set the specified data, or FALSE to
# disable texture coordinates.
#
# \param texUnit Constant \ref RwInt32 containing the texture unit to
# set the texture coordinates for, in the range
# [0...max texture units - 1].
#
# \param numComponents Constant \ref RwUInt32 containing the number of
# components in the texture coordinates, minimum of 1,
# maximum of 4.
#
# \param baseType Constant \ref RwInt32 mapped onto one of the OpenGL types:
# \c GL_SHORT, \c GL_INT, \c GL_FLOAT or \c GL_DOUBLE.
#
# \param stride Constant \ref RwUInt32 containing the vertex stride. Note that
# 0 means \e numComponents * sizeof(\e baseType).
#
# \param memAddr Void pointer, such that \e memAddr refers to the \e start of
# the texture coordinate data.
#
# \see \ref RwOpenGLVASetMultiTexCoordATI
# \see \ref RwOpenGLVADisableTexCoord
# \see \ref RwOpenGLExtensions
void
def RwOpenGLVASetMultiTexCoord(enableTest, texUnit, numComponents, baseType, stride, memAddr):
    RWAPIFUNCTION( RWSTRING( "RwOpenGLVASetMultiTexCoord" ) )

    RWASSERT( texUnit >= 0 )
    RWASSERT( texUnit < _rwOpenGLExt.MaxTextureUnits )
    RWASSERT( numComponents >= 1 )
    RWASSERT( numComponents <= 4 )
    RWASSERT( (GL_SHORT == baseType) or (GL_INT == baseType) or (GL_FLOAT == baseType) or (GL_DOUBLE == baseType) )

    RwOpenGLVASetMultiTexCoordMacro( enableTest, texUnit, numComponents, baseType, stride, memAddr )

    RWRETURNVOID()


#
# \ingroup rwenginevertexarraysopengl
# \ref RwOpenGLVASetMultiTexCoordATI is used to set the vertex array texture
# coordinate data for OpenGL's \c GL_TEXTURE_COORD_ARRAY for a specified
# texture unit. This function is suitable for use with with ATI vertex array
# objects only.
#
# If \e enableTest evaluates to TRUE, then the \c GL_TEXTURE_COORD_ARRAY
# client state is enabled (if it is not already), and the texture coordinate
# data set. If \e enableTest evaluates to FALSE, \c GL_TEXTURE_COORD_ARRAY is
# disabled (if it is not already) and all other arguments are ignored.
#
# The enable state of \c GL_TEXTURE_COORD_ARRAY is cached internally by
# RenderWare Graphics to avoid unnecessary state changes.
#
# \e texUnit must lie in the range [0...max texture units - 1]. (See
# \ref RwOpenGLExtensions for querying the maximum number of texture units
# supported.) \ref RwOpenGLVASetMultiTexCoordATI does \e not change the active
# texture unit for binding textures, but does change the client active texture
# unit for specifying vertex arrays.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \param enableTest Constant \ref RwBool containing TRUE to enable texture
# coordinates and set the specified data, or FALSE to
# disable texture coordinates.
#
# \param texUnit Constant \ref RwInt32 containing the texture unit to
# set the texture coordinates for, in the range
# [0...max texture units - 1].
#
# \param numComponents Constant \ref RwUInt32 containing the number of
# components in the texture coordinates, minimum of 1,
# maximum of 4.
#
# \param baseType Constant \ref RwInt32 mapped onto one of the OpenGL types:
# \c GL_SHORT, \c GL_INT, \c GL_FLOAT or \c GL_DOUBLE.
#
# \param stride Constant \ref RwUInt32 containing the vertex stride. Note that
# 0 means \e numComponents * sizeof(\e baseType).
#
# \param vaoName Constant \ref RwUInt32 containing the OpenGL assigned vertex
# array object (VAO) name that contains the texture coordinate
# data.
#
# \param offset Void pointer, such that \e offset contains the offset, in
# bytes, in the VAO at which the texture coordinate data begins.
#
# \see \ref RwOpenGLVASetMultiTexCoord
# \see \ref RwOpenGLVADisableTexCoord
# \see \ref RwOpenGLExtensions
void
def RwOpenGLVASetMultiTexCoordATI(enableTest, texUnit, numComponents, baseType, stride, vaoName, offset):
    RWAPIFUNCTION( RWSTRING( "RwOpenGLVASetMultiTexCoordATI" ) )

    RWASSERT( texUnit >= 0 )
    RWASSERT( texUnit < _rwOpenGLExt.MaxTextureUnits )
    RWASSERT( numComponents >= 1 )
    RWASSERT( numComponents <= 4 )
    RWASSERT( (GL_SHORT == baseType) or (GL_INT == baseType) or (GL_FLOAT == baseType) or (GL_DOUBLE == baseType) )
    RWASSERT( None != _rwOpenGLExt.IsObjectBufferATI )
    RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( vaoName ) )

    RwOpenGLVASetMultiTexCoordATIMacro( enableTest, texUnit, numComponents, baseType, stride, vaoName, offset )

    RWRETURNVOID()


#
# \ingroup rwenginevertexarraysopengl
# \ref RwOpenGLVADisablePosition is a fast path method of disabling the
# \c GL_VERTEX_ARRAY client state, maintaining an internal cache to avoid
# unnecessary state changes.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \see \ref RwOpenGLVASetPosition
# \see \ref RwOpenGLVASetPositionATI
void
def RwOpenGLVADisablePosition():
    RWAPIFUNCTION( RWSTRING( "RwOpenGLVADisablePosition" ) )

    RwOpenGLVADisablePositionMacro()

    RWRETURNVOID()


#
# \ingroup rwenginevertexarraysopengl
# \ref RwOpenGLVADisableNormal is a fast path method of disabling the
# \c GL_NORMAL_ARRAY client state, maintaining an internal cache to avoid
# unnecessary state changes.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \see \ref RwOpenGLVASetNormal
# \see \ref RwOpenGLVASetNormalATI
void
def RwOpenGLVADisableNormal():
    RWAPIFUNCTION( RWSTRING( "RwOpenGLVADisableNormal" ) )

    RwOpenGLVADisableNormalMacro()

    RWRETURNVOID()


#
# \ingroup rwenginevertexarraysopengl
# \ref RwOpenGLVADisableColor is a fast path method of disabling the
# \c GL_COLOR_ARRAY client state, maintaining an internal cache to avoid
# unnecessary state changes.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \see \ref RwOpenGLVASetColor
# \see \ref RwOpenGLVASetColorATI
void
def RwOpenGLVADisableColor():
    RWAPIFUNCTION( RWSTRING( "RwOpenGLVADisableColor" ) )

    RwOpenGLVADisableColorMacro()

    RWRETURNVOID()


#
# \ingroup rwenginevertexarraysopengl
# \ref RwOpenGLVADisableTexCoord is a fast path method of disabling the
# \c GL_TEXTURE_COORD_ARRAY client state for the specified texture unit,
# maintaining an internal cache to avoid unnecessary state changes.
#
# \e texUnit must lie in the range [0...\e max \e texture \e units - 1]. (See
# \ref RwOpenGLExtensions for querying the maximum number of texture units
# supported.) \ref RwOpenGLVADisableTexCoord does \e not change the active
# texture unit for binding textures, but does change the client active texture
# unit for specifying vertex arrays.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \param texUnit Constant \ref RwInt32 containing the zero-based index of the
# texture unit to set the texture coordinates for, in the
# range [0...\e max \e texture \e units - 1].
#
# \see \ref RwOpenGLVASetTexCoord
# \see \ref RwOpenGLVASetTexCoordATI
# \see \ref RwOpenGLVASetMultiTexCoord
# \see \ref RwOpenGLVASetMultiTexCoordATI
# \see \ref RwOpenGLExtensions
void
def RwOpenGLVADisableTexCoord(texUnit):
    RWAPIFUNCTION( RWSTRING( "RwOpenGLVADisableTexCoord" ) )

    RWASSERT( texUnit >= 0 )
    RWASSERT( texUnit < _rwOpenGLExt.MaxTextureUnits )

    RwOpenGLVADisableTexCoordMacro( texUnit )

    RWRETURNVOID()

# #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */


# =====================================================================
# Static function definitions
# =====================================================================
