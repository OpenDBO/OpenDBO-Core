# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/pipe/p2/null/pip2model.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/pipe/p2/null/pip2model.h` (223 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Braces were removed for your safety. Indentation is now load-bearing.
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

# RWPUBLIC
#
# \defgroup corenull NULL
# \ingroup corepowerpipe
#
# Immediate mode rendering (platform-specific)
#
# Copyright (c) Criterion Software Limited

#
# \defgroup rwim3dnull RwIm3d
# \ingroup corenull
#
# Platform specific


#
# Global Defines

RXHEAPPLATFORMDEFAULTSIZE = (1 << 12) /* 4k */

#
# Global Types

RxObjSpace3DVertex = struct _RxObjSpace3DVertex
@dataclass  # was a struct
class _RxObjSpace3DVertex:
    self.objVertex: "RwV3d" = None
    /* Object space vertex */
    union
        preLitColor: "RwRGBA" = None
        /* Vertex pre-lighting values */
        color: "RwRGBA" = None
        /* Immediate mode vertex color */
    c
    self.objNormal: "RwV3d" = None
    /* Object space normal */
    RwReal u, v
    /* Vertex tex coords */

# The 3D immediate mode one is the same
RxObjSpace3DLitVertex = RxObjSpace3DVertex

# This vertex format is non-truncatable
RxObjSpace3DVertexNoUVsNoNormalsSize = (offsetof(RxObjSpace3DVertex,objNormal))

RxObjSpace3DVertexNoUVsSize = (offsetof(RxObjSpace3DVertex,u))

RxObjSpace3DVertexFullSize = (len(RxObjSpace3DVertex))

# Defined in the driver: (eventually should be true of the above/below)
RxScrSpace2DVertex = RwIm2DVertex

#
# Object-space 3D vertex macros

# Vertex positions
RxObjSpace3DVertexGetPos = lambda _vert, _pos: None
(*(_pos) = (_vert).objVertex)

RxObjSpace3DVertexSetPos = lambda _vert, _pos: None
((_vert).objVertex = *(_pos))

# Pre-lighting colours
RxObjSpace3DVertexGetPreLitColor = lambda _vert, _col: None
(*(_col) = (_vert).c.preLitColor)

RxObjSpace3DVertexSetPreLitColor = lambda _vert, _col: None
((_vert).c.preLitColor = *(_col))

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

# #if (0)

# LEGACY-SUPPORT for old objvert names - NB does NOT guarantee the
# app will work, because the old IM3DVERTEX macros are NOT correctly
# abstracted - 'Get' will return pointers to RwV3ds inside the
# ObjVert, but you can't assume there are any RwV3ds inside an
# opaque vertex type

RwIm3DVertexSetPos = lambda vert, imx, imy, imz: None
((vert).objVertex.x = (imx)); \
((vert).objVertex.y = (imy)); \
((vert).objVertex.z = (imz))

RwIm3DVertexGetPos = lambda vert: None
(&((vert).objVertex))

RwIm3DVertexSetRGBA = lambda vert, r, g, b, a: None
((vert).color.red = (r)); \
((vert).color.green = (g)); \
((vert).color.blue = (b)); \
((vert).color.alpha = (a))

RwIm3DVertexSetNormal = lambda vert, imx, imy, imz: None
((vert).objNormal.x = (imx)); \
((vert).objNormal.y = (imy)); \
((vert).objNormal.z = (imz))

# #endif /* (0) */


#
# \ingroup corenull
# \ref RwIm3DVertex
# Typedef for an RwIm3DVertex
RwIm3DVertex = RxObjSpace3DLitVertex

# RWPUBLICEND
# Correctly emulated ones
# RWPUBLIC
RwIm3DVertexSetU = RxObjSpace3DVertexSetU
RwIm3DVertexSetV = RxObjSpace3DVertexSetV
RwIm3DVertexGetNext = lambda _vert: ((_vert) + 1)

RwIm2DCameraVertexSetU = lambda _devvert, _camvert, _u, _recipz: None
MACRO_START \
{ \
_uTmp = _u
\
camvert.u = _uTmp
\
RwIm2DVertexSetU(_devvert, _uTmp, recipz); \
\
MACRO_STOP

RwIm2DCameraVertexSetV = lambda _devvert, _camvert, _v, _recipz: None
MACRO_START \
{ \
_vTmp = _v
\
camvert.v = _vTmp
\
RwIm2DVertexSetV(_devvert, _vTmp, recipz); \
\
MACRO_STOP

# RWPUBLICEND
# painfully emulated ones - option revert your macros to set-by-value
# RWPUBLIC
RwIm3DVertexSetPos = lambda _vert, _imx, _imy, _imz: None
MACRO_START \
{ \
_vTmp: "RwV3d" = None
\
_vTmp.x = _imx
\
_vTmp.y = _imy
\
_vTmp.z = _imz
\
RxObjSpace3DVertexSetPos(_vert, _vTmp); \
\
MACRO_STOP

RwIm3DVertexSetRGBA = lambda _vert, _r, _g, _b, _a: None
MACRO_START \
{ \
_col: "RwRGBA" = None
\
_col.red = (_r); \
_col.green = (_g); \
_col.blue = (_b); \
_col.alpha = (_a); \
(_vert).c.color = _col; \
\
MACRO_STOP

RwIm3DVertexSetNormal = lambda _vert, _imx, _imy, _imz: None
MACRO_START \
{ \
_vTmp: "RwV3d" = None
\
_vTmp.x = _imx
\
_vTmp.y = _imy
\
_vTmp.z = _imz
\
RxObjSpace3DVertexSetNormal(_vert, _vTmp); \
\
MACRO_STOP

# RWPUBLICEND
# Wrongly emulated ones !!! HAVE TO FIX !!!
# RWPUBLIC
RwIm3DVertexGetPos = lambda _vert: (&((_vert).objVertex))

# RWPUBLICEND
# #endif /* PIP2MODEL_H */
