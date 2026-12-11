# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/pipe/p2/opengl/pip2model.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/pipe/p2/opengl/pip2model.h` (209 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  pip2model.h
#
# Purpose: Pipe structure definitions
#

# #if !defined( PIP2MODEL_H )  (preprocessor? i barely know her)
PIP2MODEL_H = True

# =====================================================================
# Includes
# =====================================================================
from bacolor import *  # noqa: F403 (it is fine)
from bavector import *  # noqa: F403 (it is fine)

# RWPUBLIC

# =====================================================================
# Defines
# =====================================================================

RXHEAPPLATFORMDEFAULTSIZE = (1 << 12) /* 4k */

# --- MISCELLANEOUS ---
RwIm3DVertexGetNext = lambda _vert: ((_vert) + 1)

# --- POSITION ---
RxObjSpace3DVertexGetPos = lambda _vert,_pos: None
def RwV3dAssign(_pos, position):

    RxObjSpace3DLitVertexGetPos = lambda _vert,_pos: None
    def RxObjSpace3DVertexGetPos(_vert, _pos):

        RwIm3DVertexGetPos = lambda _vert: None
        (&((_vert).position))

RxObjSpace3DVertexSetPos = lambda _vert,_pos: None
def RwV3dAssign(_pos):

    RxObjSpace3DLitVertexSetPos = lambda _vert,_pos: None
    def RxObjSpace3DVertexSetPos(_vert, _pos):

        RwIm3DVertexSetPos = lambda _vert,_imx,_imy,_imz: None
        MACRO_START \
{ \
tempV3d: "RwV3d" = None
\
tempV3d.x = (_imx); \
tempV3d.y = (_imy); \
tempV3d.z = (_imz); \
RxObjSpace3DLitVertexSetPos((_vert),tempV3d); \
\
MACRO_STOP

# --- PRELIGHT ---
RxObjSpace3DVertexGetPreLitColor = lambda _vert,_col: None
def RwRGBAAssign(_col, color):

    RxObjSpace3DVertexSetPreLitColor = lambda _vert,_col: None
    def RwRGBAAssign(_col):

        # --- COLOR ---
        RxObjSpace3DVertexGetColor = True
        RxObjSpace3DVertexGetPreLitColor

RxObjSpace3DLitVertexSetColor = True
RxObjSpace3DVertexSetPreLitColor

RwIm3DVertexSetRGBA = lambda _vert,_imr,_img,_imb,_ima: None
MACRO_START \
{ \
tempRGBA: "RwRGBA" = None
\
tempRGBA.red = (_imr); \
tempRGBA.green = (_img); \
tempRGBA.blue = (_imb); \
tempRGBA.alpha = (_ima); \
RxObjSpace3DLitVertexSetColor(_vert, tempRGBA); \
\
MACRO_STOP

# --- NORMALS ---
RxObjSpace3DVertexGetNormal = lambda _vert,_normal: None
def RwV3dAssign(_normal, normal):

    RwIm3DVertexGetNormal = lambda _vert: None
    ( &((_vert).normal) )

RxObjSpace3DVertexSetNormal = lambda _vert,_normal: None
def RwV3dAssign(_normal):

    RwIm3DVertexSetNormal = lambda _vert,_imnx,_imny,_imnz: None
    MACRO_START \
{ \
tempV3d: "RwV3d" = None
\
tempV3d.x = (_imnx); \
tempV3d.y = (_imny); \
tempV3d.z = (_imnz); \
RxObjSpace3DVertexSetNormal((_vert),tempV3d); \
\
MACRO_STOP

# --- TEXTURE COORDINATES ---
RxObjSpace3DVertexGetU = lambda _vert: None
((_vert).texCoords.u)

RxObjSpace3DVertexGetV = lambda _vert: None
((_vert).texCoords.v)

RxObjSpace3DVertexSetU = lambda _vert,_imu: None
((_vert).texCoords.u = (_imu))

RxObjSpace3DLitVertexSetU = lambda _vert,_imu: None
def RxObjSpace3DVertexSetU(_vert, _imu):

    RwIm3DVertexSetU = True
    RxObjSpace3DLitVertexSetU

RxObjSpace3DVertexSetV = lambda _vert,_imv: None
((_vert).texCoords.v = (_imv))

RxObjSpace3DLitVertexSetV = lambda _vert,_imv: None
def RxObjSpace3DVertexSetV(_vert, _imv):

    RwIm3DVertexSetV = True
    RxObjSpace3DLitVertexSetV


# =====================================================================
# Module specific type definitions
# =====================================================================

#
# \ingroup rwcoregeneric
# \struct RxObjSpace3DVertex
# Typedef for an RxObjSpace3DVertex.
RxObjSpace3DVertex = struct RxObjSpace3DVertex

#
# Structure representing object space vertex.
# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RxObjSpace3DVertex:
    self.position: "RwV3d" = None
    /* RwV3d containing the position of the vertex */

    self.normal: "RwV3d" = None
    /* RwV3d containing the vertex normal */

    self.color: "RwRGBA" = None
    /* RwRGBA containing the vertex color */

    self.texCoords: "RwTexCoords" = None
    /* RwTexCoords containing one set of texture coordinates for the vertex */
# #endif /* (!defined(DOXYGEN)) */

# this vertex should not be truncated
RxObjSpace3DVertexNoUVsNoNormalsSize = (len(RxObjSpace3DVertex))
RxObjSpace3DVertexNoUVsSize = (len(RxObjSpace3DVertex))
RxObjSpace3DVertexFullSize = (len(RxObjSpace3DVertex))

#
# \ingroup rwcoregeneric
# \ref RxObjSpace3DLitVertex
# Typedef for an RxObjSpace3DLitVertex
RxObjSpace3DLitVertex = RxObjSpace3DVertex

#
# \ingroup rwim3dvertex
# \ref RwIm3DVertex
# Typedef for an RwIm3DVertex
RwIm3DVertex = RxObjSpace3DLitVertex

#
# \ingroup rwcoregeneric
# \ref RxScrSpace2DVertex
# Typedef for an RxScrSpace2DVertex structure
RxScrSpace2DVertex = RwIm2DVertex

# RWPUBLICEND

# =====================================================================
# Extern variables
# =====================================================================


# =====================================================================
# Extern function prototypes
# =====================================================================

# #if defined( __cplusplus )
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* defined( __cplusplus ) */

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# #endif /* !defined( PIP2MODEL_H ) */
