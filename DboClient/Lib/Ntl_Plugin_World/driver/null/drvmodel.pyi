# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/null/drvmodel.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/null/drvmodel.h` (159 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : drvmodel.h (null)                                             *
# *
# Purpose : Driver model description (device specific vertices/polys)     *
# *

# RWPUBLIC
# #ifndef NULL_DRVMODEL_H  (preprocessor? i barely know her)
NULL_DRVMODEL_H = True

#
# \defgroup drivernull NULL
# \ingroup rwcore
#
# NULL drivers

#
# \defgroup nullunsupported Unsupported NULL Functions
# \ingroup drivernull
#
# Unsupported functions

# RWPUBLICEND

#
# Includes

from batypes import *  # noqa: F403 (it is fine)
from bacolor import *  # noqa: F403 (it is fine)

# RWPUBLIC

#
# Defines

# #if (!defined(_MSC_VER))
IsBadReadPtr = lambda _lp, _ucb : None
(None != (_lp))
# #else /* (defined(_MSC_VER)) */
#
# IsBadReadPtr() is defined in
# /Program Files/Microsoft Visual Studio/VC98/Include/WINBASE.H
# #endif /* (defined(_MSC_VER)) */

# Set true depth information (for fogging, eg)
RwIm2DVertexSetCameraX = lambda vert, camx: ((vert).camera.x = (camx))
RwIm2DVertexSetCameraY = lambda vert, camy: ((vert).camera.y = (camy))
RwIm2DVertexSetCameraZ = lambda vert, camz: ((vert).camera.z = (camz))
RwIm2DVertexSetRecipCameraZ = lambda vert, recipz: ((vert).recipZ = (recipz))

RwIm2DVertexGetCameraX = lambda vert: ((vert).camera.x)
RwIm2DVertexGetCameraY = lambda vert: ((vert).camera.y)
RwIm2DVertexGetCameraZ = lambda vert: ((vert).camera.z)
RwIm2DVertexGetRecipCameraZ = lambda vert: ((vert).recipZ)

# Set screen space coordinates in a device vertex
RwIm2DVertexSetScreenX = lambda vert, scrnx: ((vert).screen.x = (scrnx))
RwIm2DVertexSetScreenY = lambda vert, scrny: ((vert).screen.y = (scrny))
RwIm2DVertexSetScreenZ = lambda vert, scrnz: ((vert).screen.z = (scrnz))
RwIm2DVertexGetScreenX = lambda vert: ((vert).screen.x)
RwIm2DVertexGetScreenY = lambda vert: ((vert).screen.y)
RwIm2DVertexGetScreenZ = lambda vert: ((vert).screen.z)

# Set texture coordinates in a device vertex
RwIm2DVertexSetU = lambda vert, u, recipz: ((vert).texU = (u))
RwIm2DVertexSetV = lambda vert, v, recipz: ((vert).texV = (v))
RwIm2DVertexGetU = lambda vert: ((vert).texU)
RwIm2DVertexGetV = lambda vert: ((vert).texV)

# Modify the luminance stuff
RwIm2DVertexSetRealRGBA = lambda vert, r, g, b, a: None
{ \
((vert).col.red = (r)); \
((vert).col.green = (g)); \
((vert).col.blue = (b)); \
((vert).col.alpha = (a)); \
RwIm2DVertexSetIntRGBA = lambda vert, r, g, b, a: None
{ \
((vert).col.red = (r)); \
((vert).col.green = (g)); \
((vert).col.blue = (b)); \
((vert).col.alpha = (a)); \


RwIm2DVertexGetRed = lambda vert: None
(RwInt32FromRealMacro((vert).col.red))
RwIm2DVertexGetGreen = lambda vert: None
(RwInt32FromRealMacro((vert).col.green))
RwIm2DVertexGetBlue = lambda vert: None
(RwInt32FromRealMacro((vert).col.blue))
RwIm2DVertexGetAlpha = lambda vert: None
(RwInt32FromRealMacro((vert).col.alpha))

RwIm2DVertexCopyRGBA = lambda dst, src: None
{ \
((dst).col.red = (src).col.red); \
((dst).col.green = (src).col.green); \
((dst).col.blue = (src).col.blue); \
((dst).col.alpha = (src).col.alpha); \

# Clipper stuff
RwIm2DVertexClipRGBA = lambda out, interp, near, far: None
{ \
(out).col.red = RWSHADCLIP((interp), (near).col.red, (far).col.red); \
(out).col.green = RWSHADCLIP((interp), (near).col.green, (far).col.green); \
(out).col.blue = RWSHADCLIP((interp), (near).col.blue, (far).col.blue); \
(out).col.alpha = RWSHADCLIP((interp), (near).col.alpha, (far).col.alpha); \

#
# Global Types

# Define types used

RwNull2DVertex = struct _RwNull2DVertex
@dataclass  # was a struct
class _RwNull2DVertex:
    self.screen: "RwV3d" = None
    /* Screen space coordinate */
    self.col: "RwRGBAReal" = None
    /* Vertex color */
    RwReal texU, texV
    /* Texture coordinates */
    self.recipZ: "RwReal" = None
    /* Reciprocal Z */
    self.camera: "RwV3d" = None
    /* Camera space coordinate */

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertex
# Typedef for a RenderWare Graphics Immediate Mode 2D Vertex
RwIm2DVertex = RwNull2DVertex

#
# \ingroup rwcoregeneric
# \ref RxVertexIndex
# Typedef for a RenderWare Graphics PowerPipe Immediate Mode Vertex
RxVertexIndex = RwUInt16

#
# \ingroup rwcoregeneric
# \ref RwImVertexIndex
# Typedef for a RenderWare Graphics Immediate Mode Vertex
RwImVertexIndex = RxVertexIndex

# #endif /* NULL_DRVMODEL_H */
# RWPUBLICEND
