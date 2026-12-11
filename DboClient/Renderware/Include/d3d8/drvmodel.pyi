# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/d3d8/drvmodel.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/d3d8/drvmodel.h` (205 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : drvmodel.h (D3D8)                                             *
# *
# Purpose : Driver model description (device specific vertices/polys)     *
# *

# RWPUBLIC
# #ifndef D3D8_DRVMODEL_H  (preprocessor? i barely know her)
D3D8_DRVMODEL_H = True

# #if (defined(__ICL))
# Avoid voluminous
# 'warning #344: typedef name has already been declared (with same type)'
# warnings from MS include files
# #pragma warning( disable : 344 )
# #endif /* (defined(__ICL)) */


# RWPUBLICEND

#
# Includes

from batypes import *  # noqa: F403 (it is fine)
from baraster import *  # noqa: F403 (it is fine)
from bamatrix import *  # noqa: F403 (it is fine)

# RWPUBLIC
# #if (defined(RWDEBUG))
# #if (defined(RWMEMDEBUG) && !defined(_CRTDBG_MAP_ALLOC))
_CRTDBG_MAP_ALLOC = True
# #endif /* defined(RWMEMDEBUG) && !defined(_CRTDBG_MAP_ALLOC)) */
import crtdbg  # surely this is on PyPI
ERR_WRAP = lambda A: (_rwRePrintErrorDDD3D((A), __FILE__, __LINE__))
# #endif /* (defined(RWDEBUG)) */

# #if (!defined(ERR_WRAP))
ERR_WRAP = lambda A: (A)
# #endif /* (!defined(ERR_WRAP)) */

#
# Defines

# Set true depth information (for fogging, eg)
RwIm2DVertexSetCameraX = lambda vert, camx: /* Nothing */
RwIm2DVertexSetCameraY = lambda vert, camy: /* Nothing */
RwIm2DVertexSetCameraZ = lambda vert, camz: /* Nothing */

RwIm2DVertexSetRecipCameraZ = lambda vert, recipz: ((vert).rhw = recipz)

RwIm2DVertexGetCameraX = lambda vert: (cause an error)
RwIm2DVertexGetCameraY = lambda vert: (cause an error)
RwIm2DVertexGetCameraZ = lambda vert: (cause an error)
RwIm2DVertexGetRecipCameraZ = lambda vert: ((vert).rhw)

# Set screen space coordinates in a device vertex
RwIm2DVertexSetScreenX = lambda vert, scrnx: ((vert).x = (scrnx))
RwIm2DVertexSetScreenY = lambda vert, scrny: ((vert).y = (scrny))
RwIm2DVertexSetScreenZ = lambda vert, scrnz: ((vert).z = (scrnz))
RwIm2DVertexGetScreenX = lambda vert: ((vert).x)
RwIm2DVertexGetScreenY = lambda vert: ((vert).y)
RwIm2DVertexGetScreenZ = lambda vert: ((vert).z)

# Set texture coordinates in a device vertex
RwIm2DVertexSetU = lambda vert, texU, recipz: ((vert).u = (texU))
RwIm2DVertexSetV = lambda vert, texV, recipz: ((vert).v = (texV))
RwIm2DVertexGetU = lambda vert: ((vert).u)
RwIm2DVertexGetV = lambda vert: ((vert).v)

# Modify the luminance stuff
RwIm2DVertexSetRealRGBA = lambda vert, red, green, blue, alpha: None
((vert).emissiveColor = \ (((RwFastRealToUInt32(alpha)) << 24) | \ ((RwFastRealToUInt32(red)) << 16) | \ ((RwFastRealToUInt32(green)) << 8) | \ ((RwFastRealToUInt32(blue)))))

RwIm2DVertexSetIntRGBA = lambda vert, red, green, blue, alpha: None
((vert).emissiveColor = \ ((((alpha)) << 24) | \ (((red)) << 16) | \ (((green)) << 8) | \ (((blue)))))

RwIm2DVertexGetRed = lambda vert: None
(((vert).emissiveColor >> 16) & 0xFF)

RwIm2DVertexGetGreen = lambda vert: None
(((vert).emissiveColor >> 8) & 0xFF)

RwIm2DVertexGetBlue = lambda vert: None
((vert).emissiveColor & 0xFF)

RwIm2DVertexGetAlpha = lambda vert: None
(((vert).emissiveColor >> 24) & 0xFF)

RwIm2DVertexCopyRGBA = lambda dst, src: None
((dst).emissiveColor = (src).emissiveColor)

# Clipper stuff

RwIm2DVertexClipRGBA = lambda o, i, n, f: None
MACRO_START \
{ \
_factor = \
(RwFastRealToUInt32(i * (255))) & 255; \
\
(o).emissiveColor = \
(((((RwIm2DVertexGetAlpha(f) - RwIm2DVertexGetAlpha(n)) * \ _factor) >> 8) + RwIm2DVertexGetAlpha(n)) << 24) | \
(((((RwIm2DVertexGetRed(f) - RwIm2DVertexGetRed(n)) * \ _factor) >> 8) + RwIm2DVertexGetRed(n)) << 16) | \
(((((RwIm2DVertexGetGreen(f) - RwIm2DVertexGetGreen(n)) * \ _factor) >> 8) + RwIm2DVertexGetGreen(n)) << 8) | \
(((((RwIm2DVertexGetBlue(f) - RwIm2DVertexGetBlue(n)) * \ _factor) >> 8) + RwIm2DVertexGetBlue(n))); \
\
MACRO_STOP

#
# Global Types

# We use RwD3D8Vertex to drive the hardware in 2D mode

#
# D3D8 vertex structure definition for 2D geometry
# #if !defined(RWADOXYGENEXTERNAL)
RwD3D8Vertex = struct RwD3D8Vertex
#
# \ingroup rwim2dd3d8
# \struct RwD3D8Vertex
# D3D8 vertex structure definition for 2D geometry
@dataclass  # was a struct
class RwD3D8Vertex:
    self.x: "RwReal" = None
    /**< Screen X */
    self.y: "RwReal" = None
    /**< Screen Y */
    self.z: "RwReal" = None
    /**< Screen Z */
    self.rhw: "RwReal" = None
    /**< Reciprocal of homogeneous W */

    self.emissiveColor: "RwUInt32" = None
    /**< Vertex color */

    self.u: "RwReal" = None
    /**< Texture coordinate U */
    self.v: "RwReal" = None
    /**< Texture coordinate V */
# #endif /* !defined(RWADOXYGENEXTERNAL) */

# Define types used

# #if !defined(RWADOXYGENEXTERNAL)
#
# \ingroup rwim2dvertex
# \ref RwIm2DVertex
# Typedef for a RenderWare Graphics Immediate Mode 2D Vertex
RwIm2DVertex = RwD3D8Vertex
# #endif /* !defined(RWADOXYGENEXTERNAL) */

# #if !defined(RWADOXYGENEXTERNAL)
#
# \ingroup rwcoregeneric
# \ref RxVertexIndex
#
# Typedef for a RenderWare Graphics Powe   rPipe Immediate
# Mode Vertex
RxVertexIndex = RwUInt16
# #endif /* !defined(RWADOXYGENEXTERNAL) */

# #if !defined(RWADOXYGENEXTERNAL)
#
# \ingroup rwcoregeneric
# \ref RwImVertexIndex
# Typedef for a RenderWare Graphics Immediate Mode Vertex.
RwImVertexIndex = RxVertexIndex
# #endif /* !defined(RWADOXYGENEXTERNAL) */

# #if !defined(RWADOXYGENEXTERNAL)
#
# \ingroup rwengined3d8
# \struct RwD3D8Metrics
# Structure containing metrics counters
# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    numRenderStateChanges: "RwUInt32" = None
    /**< Number of Render States changed */
    numTextureStageStateChanges: "RwUInt32" = None
    /**< Number of Texture Stage States changed */
    numMaterialChanges: "RwUInt32" = None
    /**< Number of Material changes */
    numLightsChanged: "RwUInt32" = None
    /**< Number of Lights changed */
    numVBSwitches: "RwUInt32" = None
    /**< Number of Vertex Buffer switches */
RwD3D8Metrics
# #endif /* !defined(RWADOXYGENEXTERNAL) */

# #endif /* D3D8_DRVMODEL_H */
# RWPUBLICEND
