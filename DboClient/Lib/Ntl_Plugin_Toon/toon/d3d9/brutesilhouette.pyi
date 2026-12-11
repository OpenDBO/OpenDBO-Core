# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_Toon/toon/d3d9/brutesilhouette.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_Toon/toon/d3d9/brutesilhouette.h` (85 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File: brutesilhouette.h
#
# Purpose: A short description of the file.
#
# Copyright (c) 2002 Criterion Software Ltd.
#

# #ifndef BRUTESILHOUETTE_H  (preprocessor? i barely know her)
BRUTESILHOUETTE_H = True

#
# Includes

#
# Defines

#
# Enums

#
# Typedef Enums

#
# Typedef Structs

# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    camspaceInnerVertex: "RwV3d" = None
    /* Used temporary also as eyespace */
    camspaceOuterVertex: "RwV2d" = None
    ink: "RpToonInk" = None

#
# Function Pointers

#
# Structs

# #ifdef     __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif  /* __cplusplus */

    #
    # Global Variables
    _rpToonD3D9VertexCache: "_rpToonVertexCache" = None

    _rpToonD3D9IsFrontFace: "RwUInt8" = None
    /* scratch area for dot product tests */

    #
    # Function prototypes
    extern void _rpToonBruteSilhouetteInit(void)
    extern void _rpToonBruteSilhouetteClean(void)
    extern void _rpToonBruteSilhouetteRender(RpToonGeo *toonGeo, const RwV3d *verts, const RwV3d *normals, RwBool faceNormalsInvalid, const RwMatrix *transform, const ScreenSpaceProjection *ssp)

    extern void _rpToonBruteSilhouetteRenderOptimized(RpToonGeo *toonGeo, const RwV3d *verts, const RwV3d *normals, RwBool faceNormalsInvalid, const RwMatrix *transform, const ScreenSpaceProjection *ssp)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# #endif /* BRUTESILHOUETTE_H */
