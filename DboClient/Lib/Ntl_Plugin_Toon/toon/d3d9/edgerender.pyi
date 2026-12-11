# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_Toon/toon/d3d9/edgerender.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_Toon/toon/d3d9/edgerender.h` (153 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File: edgerender.h
#
# Purpose: A short description of the file.
#
# Copyright (c) 2002 Criterion Software Ltd.
#

# #ifndef EDGERENDER_H  (preprocessor? i barely know her)
EDGERENDER_H = True

#
# Includes
from toonink import *  # noqa: F403 (it is fine)
from toonpaint import *  # noqa: F403 (it is fine)
from toonmaterial import *  # noqa: F403 (it is fine)
from toongeo import *  # noqa: F403 (it is fine)

#
# Defines
# limits we're stuck with because of renderware geometries/world sectors
RPTOON_MAX_VERTICES = 65535
RPTOON_MAX_FACES = 65535
RPTOON_MAX_EDGES = 65535

# threshold to check whether edge is too short to attempt to normalize
RPTOON_REALLY_SMALL_EDGE_THRESHOLD = 0.001

#
# Enums

#
# Typedef Enums

#
# Typedef Structs
ScreenSpaceProjection = struct ScreenSpaceProjectionTag

#
# Function Pointers

#
# Structs
# project a 3D vertex down to 2D
@dataclass  # was a struct
class ScreenSpaceProjectionTag:
    self.matrix: "RwMatrix" = None

# #ifdef     __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif  /* __cplusplus */

    #
    # Global Variables

    #
    # Function prototypes

    extern void _rpToonEdgeRenderInit(void)
    extern void _rpToonEdgeRenderClean(void)
    extern void _rpToonEdgeRenderPushState(void)
    extern void _rpToonEdgeRenderPopState(void)


    void: "extern" = None
    GetScreenSpaceProjection(ScreenSpaceProjection *projection, const RwMatrix *transform)

    void: "extern" = None
    _rpToonEdgeRenderPrepareSubmit(RwUInt32 maxNumEdges)

    void: "extern" = None
    _rpToonEdgeRenderAppendQuad(const RwV3d *vIn0, const RwV3d *vIn1, const RwV2d *vOut0, const RwV2d *vOut1, RwRGBA color)

    void: "extern" = None
    _rpToonEdgeRenderSubmit(void)

    void: "extern" = None
    _rpToonEdgeRenderPrepareFlatSubmit(RwUInt32 maxNumEdges, RwRGBA color)

    void: "extern" = None
    _rpToonEdgeRenderAppendFlatQuad(const RwV3d *vIn0, const RwV3d *vIn1, const RwV2d *vOut0, const RwV2d *vOut1)

    void: "extern" = None
    _rpToonEdgeRenderFlatSubmit(void)

    void: "extern" = None
    _rpToonEdgeRenderPrepareVertexShaderSubmit(RwUInt32 maxNumEdges)

    void: "extern" = None
    _rpToonEdgeRenderAppendVertexShaderQuad(const RwV3d *vPos0, const RwV3d *vPos1, const RwV3d *vNormal0, const RwV3d *vNormal1, RwReal vertexThicknesses0, RwReal vertexThicknesses1, const RpToonInk *ink)

    void: "extern" = None
    _rpToonEdgeRenderVertexShaderSubmit(void)

    void: "extern" = None
    _rpToonEdgeRenderPrepareVertexShaderFlatSubmit(RwUInt32 maxNumEdges, RwRGBA color)

    void: "extern" = None
    _rpToonEdgeRenderAppendVertexShaderFlatQuad(const RwV3d *vPos0, const RwV3d *vPos1, const RwV3d *vNormal0, const RwV3d *vNormal1, RwReal vertexThicknesses0, RwReal vertexThicknesses1)

    void: "extern" = None
    _rpToonEdgeRenderVertexShaderFlatSubmit(void)

    # Computes perspective scale factor per vertex given camera space z value & precomputed coefficients
    RwReal: "_inline" = None
    _rpToonComputePerspectiveScale(const RpToonInk *ink, RwReal camSpaceZ)
        RWFUNCTION(RWSTRING("_rpToonComputePerspectiveScale"))
        RWASSERT(ink)
        RWRETURN(ink.perspectiveScale_a + ink.perspectiveScale_b * (camSpaceZ - ink.perspectiveScale_zMin) )

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# #endif /* EDGERENDER_H */
