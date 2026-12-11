# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatch/patchexpander.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatch/patchexpander.h` (124 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _PATCHEXPANDER_H  (preprocessor? i barely know her)
_PATCHEXPANDER_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rtbezpat import *  # noqa: F403 (it is fine)
from rppatch import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================
rpPATCHNUMCONTROLINDICES = rpQUADPATCHNUMCONTROLINDICES

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================
RpPatchInstanceMesh = struct RpPatchInstanceMesh
@dataclass  # was a struct
class RpPatchInstanceMesh:
    self.indices: "RxVertexIndex" = None
    self.numIndices: "RwUInt32" = None
    self.minVert: "RwUInt32" = None
    self.numVerts: "RwUInt32" = None
    self.material: "RpMaterial" = None
    self.mesh: "RpMesh" = None

RpPatchInstanceAtomic = struct RpPatchInstanceAtomic
@dataclass  # was a struct
class RpPatchInstanceAtomic:
    self.serialNum: "RwUInt32" = None
    /* Serial # - combination of elements contributing to
    * instanced data. Enables us to detect when a
    * re-instance is necessary.
    */

    self.indices: "RxVertexIndex" = None
    /* Vertex index buffer. */

    self.meshFlags: "RpPatchMeshFlag" = None
    /* Format of the vertex */
    self.stride: "RwUInt32" = None
    /* Size of each vertex in bytes */

    self.vertices: "void" = None
    /* We also keep the vertices around for
    * generic nodes and software lighting
    * to play around with.
    */

    self.numMeshes: "RwInt32" = None
    /* The number of meshes. */
    self.totalIndices: "RwInt32" = None
    /* The total number of indices. */
    self.totalVerts: "RwInt32" = None
    /* The total number of verts. */
    self.res: "RwInt32" = None
    /* Resolution of the facetting. */
    self.meshes = [None] * 1  # was RpPatchInstanceMesh[1]
    /* The meshes. */

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Functions -----------------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RwV3d*
    _rpPatchRefineTriVector(RwV3d *vert, RwUInt32 stride, RtBezierMatrix cptPos, RwInt32 res)

    extern RwRGBA*
    _rpPatchRefineTriColor(RwRGBA *color, RwUInt32 stride, RtBezierMatrix cptCol, RwInt32 res)

    extern RwTexCoords*
    _rpPatchRefineTriTexCoords(RwTexCoords *texCoords, RwUInt32 stride, const RwTexCoords *cptTexCoords, RwInt32 res)

    extern RwV3d *
    _rpPatchRefineQuadVector(RwV3d *vert, RwUInt32 stride, RtBezierMatrix cptVec, RwInt32 res)

    extern RwRGBA*
    _rpPatchRefineQuadColor(RwRGBA *color, RwUInt32 stride, RtBezierMatrix cptCol, RwInt32 res)

    extern RwTexCoords*
    _rpPatchRefineQuadTexCoords(RwTexCoords *texCoords, RwUInt32 stride, const RwTexCoords *cptTexCoords, RwInt32 res)

    extern RxVertexIndex *
    _rpPatchGenerateTriIndex(RxVertexIndex *indices, RwInt32 base, RwInt32 res)

    extern RxVertexIndex*
    _rpPatchGenerateQuadIndex(RxVertexIndex *indices, RwInt32 base, RwInt32 res)

    RwBool: "extern" = None
    _rpPatchInstanceAtomic( RpPatchInstanceAtomic *instAtomic, RpGeometry *geom, RwInt32 res )

    RwBool: "extern" = None
    _rpPatchReInstanceAtomic( RpPatchInstanceAtomic *instAtomic, const RpGeometry *geom, RwInt32 res )

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* _PATCHEXPANDER_H */
