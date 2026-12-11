# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/pipe/p2/d3d8/pip2model.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/pipe/p2/d3d8/pip2model.h` (242 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : pip2model.h                                                   *
# *
# Purpose : Pipe structure definition                                     *
# *

# #ifndef PIP2MODEL_H  (preprocessor? i barely know her)
PIP2MODEL_H = True

#
# Includes

from batypes import *  # noqa: F403 (it is fine)
from bacolor import *  # noqa: F403 (it is fine)
from drvmodel import *  # noqa: F403 (it is fine)
from p2core import *  # noqa: F403 (it is fine)

# RWPUBLIC





#
# Global Defines

RXHEAPPLATFORMDEFAULTSIZE = (1 << 12) /* 4k */

#
# Global Types

# We use D3D8 formats for the instanced versions, to allow hardware T&L

#
# \ingroup rwcoregeneric
# \ref RxObjSpace3DVertex
# Typedef for an RxObjSpace3DVertex.
RxObjSpace3DVertex = struct RxObjSpace3DVertex

#
# Structure representing object space vertex.
# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RxObjSpace3DVertex:
    self.objVertex: "RwV3d" = None
    /* position */
    self.objNormal: "RwV3d" = None
    /* normal */
    self.color: "RwUInt32" = None
    /* emissive color*/
    self.u: "RwReal" = None
    /* u */
    self.v: "RwReal" = None
    /* v */
# #endif /* (!defined(DOXYGEN)) */

# This vertex is non truncatable
RxObjSpace3DVertexNoUVsNoNormalsSize = (len(RxObjSpace3DVertex))
RxObjSpace3DVertexNoUVsSize = (len(RxObjSpace3DVertex))
RxObjSpace3DVertexFullSize = (len(RxObjSpace3DVertex))

#
# \ingroup rwcoregeneric
# \ref RxObjSpace3DLitVertex
# Typedef for an RxObjSpace3DLitVertex.
RxObjSpace3DLitVertex = RxObjSpace3DVertex

#
# \ingroup rwim3dvertex
# \ref RwIm3DVertex
# Typedef for an RwIm3DVertex.
RwIm3DVertex = RxObjSpace3DLitVertex

# LEGACY-SUPPORT macro
#
# \ingroup rwcoregeneric
# \ref RxScrSpace2DVertex
# Typedef for an RxScrSpace2DVertex structure
RxScrSpace2DVertex = RwIm2DVertex

#
# Object-space 3D unlit vertex macros

# Vertex positions
RxObjSpace3DVertexGetPos = lambda _vert, _pos: None
(*(_pos) = (_vert).objVertex)
RxObjSpace3DVertexSetPos = lambda _vert, _pos: None
((_vert).objVertex = *(_pos))

# Pre-lighting colours
RxObjSpace3DVertexGetPreLitColor = lambda _vert, _col: None
MACRO_START \
{ \
(_col).alpha = ((_vert).color >> 24) & 0xFF; \
(_col).red = ((_vert).color >> 16) & 0xFF; \
(_col).green = ((_vert).color >> 8) & 0xFF; \
(_col).blue = ((_vert).color ) & 0xFF; \
\
MACRO_STOP

RxObjSpace3DVertexSetPreLitColor = lambda _vert, _col: None
((_vert).color = (((_col).alpha) << 24) | \ (((_col).red) << 16) | \ (((_col).green) << 8) | \ (((_col).blue) ))

# This uses the same slot as color (they are mutually exclusive)
RxObjSpace3DVertexGetColor = RxObjSpace3DVertexGetPreLitColor

# Normals
RxObjSpace3DVertexGetNormal = lambda _vert, _normal: None
(*(_normal) = (_vert).objNormal)
RxObjSpace3DVertexSetNormal = lambda _vert, _normal: None
((_vert).objNormal = *(_normal))

# Us and Vs
RxObjSpace3DVertexGetU = lambda _vert: None
((_vert).u)
RxObjSpace3DVertexGetV = lambda _vert: None
((_vert).v)
RxObjSpace3DVertexSetU = lambda _vert, _imu: None
((_vert).u = (_imu))
RxObjSpace3DVertexSetV = lambda _vert, _imv: None
((_vert).v = (_imv))

#
# Object-space 3D lit vertex macros

# Vertex positions
RxObjSpace3DLitVertexGetPos = lambda _vert, _pos: None
(*(_pos) = (_vert).objVertex)
RxObjSpace3DLitVertexSetPos = lambda _vert, _pos: None
((_vert).objVertex = *(_pos))

# Vertex colours
RxObjSpace3DLitVertexGetColor = lambda _vert, _col: None
MACRO_START \
{ \
(_col).red = ((_vert).color >> 16) & 0xFF; \
(_col).green = ((_vert).color >> 8) & 0xFF; \
(_col).blue = ((_vert).color ) & 0xFF; \
(_col).alpha = ((_vert).color >> 24) & 0xFF; \
\
MACRO_STOP
RxObjSpace3DLitVertexSetColor = lambda _vert, _col: None
((_vert).color = (((_col).alpha) << 24) | \ (((_col).red) << 16) | \ (((_col).green) << 8) | \ (((_col).blue) ))

# Us and Vs
RxObjSpace3DLitVertexGetU = lambda _vert: None
((_vert).u)
RxObjSpace3DLitVertexGetV = lambda _vert: None
((_vert).v)
RxObjSpace3DLitVertexSetU = lambda _vert, _imu: None
((_vert).u = (_imu))
RxObjSpace3DLitVertexSetV = lambda _vert, _imv: None
((_vert).v = (_imv))

# LEGACY-SUPPORT for old objvert names - NB does NOT guarantee the
# app will work, because the old IM3DVERTEX macros are NOT correctly
# abstracted - 'Get' will return pointers to RwV3ds inside the
# ObjVert, but you can't assume there are any RwV3ds inside an
# opaque vertex type

# RWPUBLICEND
# Correctly emulated ones
# RWPUBLIC
RwIm3DVertexSetU = RxObjSpace3DLitVertexSetU
RwIm3DVertexSetV = RxObjSpace3DLitVertexSetV
RwIm3DVertexGetNext = lambda _vert: ((_vert) + 1)

RwIm2DCameraVertexSetU = lambda _devvert, _camvert, _u, _recipz: None
MACRO_START \
{ \
_uTmp = _u
\
_camvert.u = _uTmp
\
RwIm2DVertexSetU(_devvert, _uTmp, _recipz); \
\
MACRO_STOP
RwIm2DCameraVertexSetV = lambda _devvert, _camvert, _v, _recipz: None
MACRO_START \
{ \
_vTmp = _v
\
_camvert.v = _vTmp
\
RwIm2DVertexSetV(_devvert, _vTmp, _recipz); \
\
MACRO_STOP

# RWPUBLICEND
# painfully emulated ones - option revert your macros to set-by-value
# RWPUBLIC
RwIm3DVertexSetPos = lambda _vert, _imx, _imy, _imz: None
MACRO_START \
{ \
(_vert).objVertex.x = _imx; \
(_vert).objVertex.y = _imy; \
(_vert).objVertex.z = _imz; \
\
MACRO_STOP

RwIm3DVertexSetNormal = lambda vert, imx, imy, imz: None
MACRO_START \
{ \
packed: "RwV3d" = None
\
packed.x = imx
\
packed.y = imy
\
packed.z = imz
\
RxObjSpace3DVertexSetNormal(vert, packed); \
\
MACRO_STOP

RwIm3DVertexSetRGBA = lambda _vert, _r, _g, _b, _a: None
MACRO_START \
{ \
((_vert).color = ((_a) << 24) | \ ((_r) << 16) | \ ((_g) << 8) | \ ((_b))); \
\
MACRO_STOP

# RWPUBLICEND
# wrongly emulated ones !!! HAVE TO FIX !!!
# RWPUBLIC
RwIm3DVertexGetPos = lambda _vert: (&((_vert).objVertex))
RwIm3DVertexGetNormal = lambda vert: (&((vert).objNormal))

RwIm3DVertexCopyRGBA = lambda _dst, _src: (((_dst).color) = ((_src).color))

# RWPUBLICEND
# #endif /* PIP2MODEL_H */
