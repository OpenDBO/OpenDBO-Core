# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rptoon/generic/genericedgerender.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rptoon/generic/genericedgerender.h` (112 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File: genericedgerender.h
#
# Purpose: A short description of the file.
#
# Copyright (c) 2002 Criterion Software Ltd.
#

# #ifndef GENERICEDGERENDER_H  (preprocessor? i barely know her)
GENERICEDGERENDER_H = True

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
RPTOON_REALLY_SMALL_EDGE_THRESHOLD = 0.0001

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
    # Generic 3D immediate mode wrapper for edge rendering
    _rpToonGenericVertexBuffer: "RwIm3DVertex" = None

    #
    # Function prototypes
    extern void _rpToonScreenSpaceProjectionInit(ScreenSpaceProjection *projection, const RwMatrix *transform)

    extern void _rpToonGenericEdgeRenderInit(void)
    extern void _rpToonGenericEdgeRenderClean(void)
    extern void _rpToonGenericEdgeRenderPushState(void)
    extern void _rpToonGenericEdgeRenderSubmit(RwInt32 numVerts, RwPrimitiveType primType)
    extern void _rpToonGenericEdgeRenderPopState(void)

    #
    # Functions
    void: "extern" = None
    ScreenSpaceProjectionProjectPoint(RwV2d *v0p, RwV3d *v0, const ScreenSpaceProjection *projection, const RwV3d *point)

    RwReal: "extern" = None
    _rpToonComputePerspectiveScale(const RpToonInk *ink, RwReal camSpaceZ)

    void: "extern" = None
    BackProject(RwV3d *vertex)

    extern RwIm3DVertex *
    _rpToonGenericEdgeRenderAppendIm3dQuad(RwIm3DVertex *ptr, const RwV3d *v0p, const RwV3d *v1p, const RwV3d *v2p, const RwV3d *v3p, RwRGBA color)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# #endif /* GENERICEDGERENDER_H */
