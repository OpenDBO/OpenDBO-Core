# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtltmap/sample.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtltmap/sample.h` (109 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   sample.h                                                   -*
# -                                                                         -*
# -  Purpose :   RtLtMap toolkit                                            -*
# -                                                                         -*
# ===========================================================================

# #ifndef SAMPLE_H  (preprocessor? i barely know her)
SAMPLE_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

# Needed for memset
from string import *  # noqa: F403 (it is fine)

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rprandom import *  # noqa: F403 (it is fine)

from rpcollis import *  # noqa: F403 (it is fine)
from rtbary import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rppvs import *  # noqa: F403 (it is fine)
# We need to use the non-INCGEN-d version of rpltmap.h
from rpltmap import *  # noqa: F403 (it is fine)
from rtltmap import *  # noqa: F403 (it is fine)


# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================


# ===========================================================================
# --- Local defines ---------------------------------------------------------*
# ===========================================================================

# This is used to access vectors as arrays (handy for
# for processing all three axes in a compact loop)
rtLTMAPGETCOORD = lambda _vctr, _axs: ( (_vctr)[_axs] )

# ===========================================================================
# --- Local types -----------------------------------------------------------*
# ===========================================================================

# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    pos: "RwV3d" = None
    normal: "RwV3d" = None
    color: "RwRGBAReal" = None
LtMapSamplePoint

# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    sampleCB: "RtLtMapIlluminateSampleCallBack" = None
    progressCB: "RtLtMapIlluminateProgressCallBack" = None

    camera: "RwCamera" = None
LtMapLightingData

# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    world: "RpWorld" = None
    objectData: "LtMapObjectData" = None
    matList: "RpMaterialList" = None
    numTriangles: "RwUInt32" = None
    triangles: "RpTriangle" = None
    bSphere: "RwSphere" = None
    matrix: "RwMatrix" = None
    matListWindowBase: "RwUInt32" = None
    numVertices: "RwUInt32" = None
    vertices: "RwV3d" = None
    normals: "RwV3d" = None
    packedNormals: "RpVertexNormal" = None
    texCoords: "RwTexCoords" = None
    preLights: "RwRGBA" = None
    lights: "RpLight" = None
    numLights: "RwUInt32" = None
LtMapObjectSampleData

# ===========================================================================
# --- Toolkit SPI Functions -------------------------------------------------*
# ===========================================================================

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RwSphere *
    _rtLtMapTriangleMakeSphere(RwSphere *sphere, RwV3d *triVerts)

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* SAMPLE_H */
