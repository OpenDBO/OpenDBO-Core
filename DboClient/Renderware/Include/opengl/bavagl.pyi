# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/opengl/bavagl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/opengl/bavagl.h` (492 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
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

# #if !defined( BAVAGL_H )  (preprocessor? i barely know her)
BAVAGL_H = True

# =====================================================================
# Includes
# =====================================================================


# =====================================================================
# Defines
# =====================================================================

# RWPUBLIC

# Macros for GL_VERTEX_ARRAY
RwOpenGLVASetPositionMacro = (_numComponents,_baseType,
_stride,_memAddr) \
MACRO_START \
{ \
if False == _rwOpenGLVAPositionEnabled:
    \
{ \
glEnableClientState( GL_VERTEX_ARRAY ); \
_rwOpenGLVAPositionEnabled = True
\
\
glVertexPointer((_numComponents),(_baseType),(_stride),_memAddr); \
\
MACRO_STOP

RwOpenGLVASetPositionATIMacro = (_numComponents,_baseType,
_stride,_vaoName,_offset) \
MACRO_START \
{ \
if False == _rwOpenGLVAPositionEnabled:
    \
{ \
glEnableClientState( GL_VERTEX_ARRAY ); \
_rwOpenGLVAPositionEnabled = True
\
\
_rwOpenGLExt.ArrayObjectATI( GL_VERTEX_ARRAY, \ (_numComponents), \ (_baseType), \ (_stride), \ (_vaoName), \ (_offset) ); \
\
MACRO_STOP

# Macros for GL_NORMAL_ARRAY
RwOpenGLVASetNormalMacro = (_enableTest,_baseType,
_stride,_memAddr) \
MACRO_START \
{ \
if False != (_enableTest):
    \
{ \
if False == _rwOpenGLVANormalEnabled:
    \
{ \
glEnableClientState( GL_NORMAL_ARRAY ); \
_rwOpenGLVANormalEnabled = True
\
\
glNormalPointer((_baseType),(_stride),_memAddr); \
\
elif False != _rwOpenGLVANormalEnabled:
    \
{ \
glDisableClientState( GL_NORMAL_ARRAY ); \
_rwOpenGLVANormalEnabled = False
\
\
\
MACRO_STOP


RwOpenGLVASetNormalATIMacro = (_enableTest,_baseType,
_stride,_vaoName,_offset) \
MACRO_START \
{ \
if False != (_enableTest):
    \
{ \
if False == _rwOpenGLVANormalEnabled:
    \
{ \
glEnableClientState( GL_NORMAL_ARRAY ); \
_rwOpenGLVANormalEnabled = True
\
\
_rwOpenGLExt.ArrayObjectATI( GL_NORMAL_ARRAY, \ 3, \ (_baseType), \ (_stride), \ (_vaoName), \ (_offset) ); \
\
elif False != _rwOpenGLVANormalEnabled:
    \
{ \
glDisableClientState( GL_NORMAL_ARRAY ); \
_rwOpenGLVANormalEnabled = False
\
\
\
MACRO_STOP

# Macros for GL_COLOR_ARRAY
RwOpenGLVASetColorMacro = (_enableTest,_numComponents,_baseType,
_stride,_memAddr) \
MACRO_START \
{ \
if False != (_enableTest):
    \
{ \
if False == _rwOpenGLVAColorEnabled:
    \
{ \
glEnableClientState( GL_COLOR_ARRAY ); \
_rwOpenGLVAColorEnabled = True
\
\
glColorPointer((_numComponents),(_baseType), \ (_stride),_memAddr); \
\
elif False != _rwOpenGLVAColorEnabled:
    \
{ \
glDisableClientState( GL_COLOR_ARRAY ); \
_rwOpenGLVAColorEnabled = False
\
\
\
MACRO_STOP

RwOpenGLVASetColorATIMacro = (_enableTest,_numComponents,
_baseType,_stride,_vaoName, \
_offset) \
MACRO_START \
{ \
if False != (_enableTest):
    \
{ \
if False == _rwOpenGLVAColorEnabled:
    \
{ \
glEnableClientState( GL_COLOR_ARRAY ); \
_rwOpenGLVAColorEnabled = True
\
\
_rwOpenGLExt.ArrayObjectATI( GL_COLOR_ARRAY, \ (_numComponents), \ (_baseType), \ (_stride), \ (_vaoName), \ (_offset) ); \
\
elif False != _rwOpenGLVAColorEnabled:
    \
{ \
glDisableClientState( GL_COLOR_ARRAY ); \
_rwOpenGLVAColorEnabled = False
\
\
\
MACRO_STOP

# Macros for GL_TEXTURE_COORD_ARRAY
RwOpenGLVASetTexUnitMacro = lambda _texUnit: None
MACRO_START \
{ \
if (_texUnit) != _rwOpenGLVATexUnit:
    \
{ \
if None != _rwOpenGLExt.ClientActiveTextureARB:
    \
{ \
_rwOpenGLExt.ClientActiveTextureARB( GL_TEXTURE0_ARB + (_texUnit) );\
_rwOpenGLVATexUnit = (_texUnit); \
\
\
\
MACRO_STOP

RwOpenGLVASetTexCoordMacro = (_enableTest,_numComponents,
_baseType,_stride,_memAddr) \
MACRO_START \
{ \
RwOpenGLVASetTexUnitMacro(0); \
if False != (_enableTest):
    \
{ \
if False == _rwOpenGLVATexCoordEnabled[0]:
    \
{ \
glEnableClientState( GL_TEXTURE_COORD_ARRAY ); \
_rwOpenGLVATexCoordEnabled[0] = True
\
\
glTexCoordPointer((_numComponents),(_baseType),(_stride), \ _memAddr); \
\
elif False != _rwOpenGLVATexCoordEnabled[0]:
    \
{ \
glDisableClientState( GL_TEXTURE_COORD_ARRAY ); \
_rwOpenGLVATexCoordEnabled[0] = False
\
\
\
MACRO_STOP


RwOpenGLVASetTexCoordATIMacro = (_enableTest,_numComponents,
_baseType,_stride,_vaoName, \
_offset) \
MACRO_START \
{ \
RwOpenGLVASetTexUnitMacro(0); \
if False != (_enableTest):
    \
{ \
if False == _rwOpenGLVATexCoordEnabled[0]:
    \
{ \
glEnableClientState( GL_TEXTURE_COORD_ARRAY ); \
_rwOpenGLVATexCoordEnabled[0] = True
\
\
_rwOpenGLExt.ArrayObjectATI( GL_TEXTURE_COORD_ARRAY, \ (_numComponents), \ (_baseType), \ (_stride), \ (_vaoName), \ (_offset) ); \
\
elif False != _rwOpenGLVATexCoordEnabled[0]:
    \
{ \
glDisableClientState( GL_TEXTURE_COORD_ARRAY ); \
_rwOpenGLVATexCoordEnabled[0] = False
\
\
\
MACRO_STOP


# Macros for multitexture GL_TEXTURE_COORD_ARRAY
RwOpenGLVASetMultiTexCoordMacro = (_enableTest,_texUnit,
_numComponents,_baseType, \
_stride,_memAddr) \
MACRO_START \
{ \
RwOpenGLVASetTexUnitMacro(_texUnit); \
if False != (_enableTest):
    \
{ \
if False == _rwOpenGLVATexCoordEnabled[(_texUnit)]:
    \
{ \
glEnableClientState( GL_TEXTURE_COORD_ARRAY ); \
_rwOpenGLVATexCoordEnabled[(_texUnit)] = True; \
\
glTexCoordPointer((_numComponents),(_baseType),(_stride), \ _memAddr); \
\
elif False != _rwOpenGLVATexCoordEnabled[(_texUnit)]:
    \
{ \
glDisableClientState( GL_TEXTURE_COORD_ARRAY ); \
_rwOpenGLVATexCoordEnabled[(_texUnit)] = False; \
\
\
MACRO_STOP

RwOpenGLVASetMultiTexCoordATIMacro = (_enableTest,_texUnit,
_numComponents,_baseType, \
_stride,_vaoName, \
_offset) \
MACRO_START \
{ \
RwOpenGLVASetTexUnitMacro(_texUnit); \
if False != (_enableTest):
    \
{ \
if False == _rwOpenGLVATexCoordEnabled[(_texUnit)]:
    \
{ \
glEnableClientState( GL_TEXTURE_COORD_ARRAY ); \
_rwOpenGLVATexCoordEnabled[(_texUnit)] = True; \
\
_rwOpenGLExt.ArrayObjectATI( GL_TEXTURE_COORD_ARRAY, \ (_numComponents), \ (_baseType), \ (_stride), \ (_vaoName), \ (_offset) ); \
\
elif False != _rwOpenGLVATexCoordEnabled[(_texUnit)]:
    \
{ \
glDisableClientState( GL_TEXTURE_COORD_ARRAY ); \
_rwOpenGLVATexCoordEnabled[(_texUnit)] = False; \
\
\
MACRO_STOP


RwOpenGLVADisablePositionMacro = lambda : None
MACRO_START \
if False != _rwOpenGLVAPositionEnabled:
    \
{ \
glDisableClientState( GL_VERTEX_ARRAY ); \
_rwOpenGLVAPositionEnabled = False
\
\
MACRO_STOP

RwOpenGLVADisableNormalMacro = lambda : None
MACRO_START \
if False != _rwOpenGLVANormalEnabled:
    \
{ \
glDisableClientState( GL_NORMAL_ARRAY ); \
_rwOpenGLVANormalEnabled = False
\
\
MACRO_STOP

RwOpenGLVADisableColorMacro = lambda : None
MACRO_START \
if False != _rwOpenGLVAColorEnabled:
    \
{ \
glDisableClientState( GL_COLOR_ARRAY ); \
_rwOpenGLVAColorEnabled = False
\
\
MACRO_STOP

RwOpenGLVADisableTexCoordMacro = lambda _texUnit: None
MACRO_START \
{ \
RwOpenGLVASetTexUnitMacro(_texUnit); \
if False != _rwOpenGLVATexCoordEnabled[(_texUnit)]:
    \
{ \
glDisableClientState( GL_TEXTURE_COORD_ARRAY ); \
_rwOpenGLVATexCoordEnabled[(_texUnit)] = False; \
\
\
MACRO_STOP

# #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

RwOpenGLVASetPosition = True
RwOpenGLVASetPositionMacro

RwOpenGLVASetPositionATI = True
RwOpenGLVASetPositionATIMacro

RwOpenGLVASetNormal = True
RwOpenGLVASetNormalMacro

RwOpenGLVASetNormalATI = True
RwOpenGLVASetNormalATIMacro

RwOpenGLVASetColor = True
RwOpenGLVASetColorMacro

RwOpenGLVASetColorATI = True
RwOpenGLVASetColorATIMacro

RwOpenGLVASetTexCoord = True
RwOpenGLVASetTexCoordMacro

RwOpenGLVASetTexCoordATI = True
RwOpenGLVASetTexCoordATIMacro

RwOpenGLVASetMultiTexCoord = True
RwOpenGLVASetMultiTexCoordMacro

RwOpenGLVASetMultiTexCoordATI = True
RwOpenGLVASetMultiTexCoordATIMacro

RwOpenGLVADisablePosition = True
RwOpenGLVADisablePositionMacro

RwOpenGLVADisableNormal = True
RwOpenGLVADisableNormalMacro

RwOpenGLVADisableColor = True
RwOpenGLVADisableColorMacro

RwOpenGLVADisableTexCoord = True
RwOpenGLVADisableTexCoordMacro

# #endif /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

# RWPUBLICEND


# =====================================================================
# Module specific type definitions
# =====================================================================


# =====================================================================
# Extern variables
# =====================================================================

# RWPUBLIC

# #if defined( __cplusplus )
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* defined( __cplusplus ) */

    _rwOpenGLVAPositionEnabled: "RwBool" = None
    _rwOpenGLVANormalEnabled: "RwBool" = None
    _rwOpenGLVAColorEnabled: "RwBool" = None
    _rwOpenGLVATexCoordEnabled: "RwBool" = None
    _rwOpenGLVATexUnit: "RwUInt32" = None

    # RWPUBLICEND

    # =====================================================================
    # Extern function prototypes
    # =====================================================================

    RwBool: "extern" = None
    _rwOpenGLVAOpen( void )

    void: "extern" = None
    _rwOpenGLVAClose( void )

    # RWPUBLIC

    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

    void: "extern" = None
    RwOpenGLVASetPosition( const RwUInt32 numComponents, const RwInt32 baseType, const RwUInt32 stride, const void *memAddr )
    void: "extern" = None
    RwOpenGLVASetPositionATI( const RwUInt32 numComponents, const RwInt32 baseType, const RwUInt32 stride, const RwUInt32 vaoName, const void *offset )

    void: "extern" = None
    RwOpenGLVASetNormal( const RwBool enableTest, const RwInt32 baseType, const RwUInt32 stride, const void *memAddr )
    void: "extern" = None
    RwOpenGLVASetNormalATI( const RwBool enableTest, const RwInt32 baseType, const RwUInt32 stride, const RwUInt32 vaoName, const void *offset )

    void: "extern" = None
    RwOpenGLVASetColor( const RwBool enableTest, const RwUInt32 numComponents, const RwInt32 baseType, const RwUInt32 stride, const void *memAddr )
    void: "extern" = None
    RwOpenGLVASetColorATI( const RwBool enableTest, const RwUInt32 numComponents, const RwInt32 baseType, const RwUInt32 stride, const RwUInt32 vaoName, const void *offset )

    void: "extern" = None
    RwOpenGLVASetTexCoord( const RwBool enableTest, const RwUInt32 numComponents, const RwInt32 baseType, const RwUInt32 stride, const void *memAddr )
    void: "extern" = None
    RwOpenGLVASetTexCoordATI( const RwBool enableTest, const RwUInt32 numComponents, const RwInt32 baseType, const RwUInt32 stride, const RwUInt32 vaoName, const void *offset )

    void: "extern" = None
    RwOpenGLVASetMultiTexCoord( const RwBool enableTest, const RwInt32 texUnit, const RwUInt32 numComponents, const RwInt32 baseType, const RwUInt32 stride, const void *memAddr )
    void: "extern" = None
    RwOpenGLVASetMultiTexCoordATI( const RwBool enableTest, const RwInt32 texUnit, const RwUInt32 numComponents, const RwInt32 baseType, const RwUInt32 stride, const RwUInt32 vaoName, const void *offset )

    void: "extern" = None
    RwOpenGLVADisablePosition( void )

    void: "extern" = None
    RwOpenGLVADisableNormal( void )

    void: "extern" = None
    RwOpenGLVADisableColor( void )

    void: "extern" = None
    RwOpenGLVADisableTexCoord( const RwInt32 texUnit )

    # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# RWPUBLICEND

# #endif /* !defined( BAVAGL_H ) */
