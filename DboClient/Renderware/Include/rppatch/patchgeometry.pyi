# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatch/patchgeometry.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatch/patchgeometry.h` (147 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef PATCHGEOMETRY_H  (preprocessor? i barely know her)
PATCHGEOMETRY_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpskin import *  # noqa: F403 (it is fine)
from rppatch import *  # noqa: F403 (it is fine)

from patchmesh import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================
PatchGeometryData = struct PatchGeometryData
@dataclass  # was a struct
class PatchGeometryData:
    self.mesh: "PatchMesh" = None
    self.skin: "RpSkin" = None

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================
rpQUADPATCHNUMVERTEXINDICES = rpQUADPATCHNUMCONTROLINDICES
rpTRIPATCHNUMVERTEXINDICES = rpQUADPATCHNUMCONTROLINDICES

rpPATCHTRIPATCHINDEX = (5)
rpPATCHTRIPATCHFLAG = (1e4)
rpPATCHQUADPATCHFLAG = (0)
rpPATCHTRIPATCHUNUSEDINDEX = (0)

_rpTriPatchAssignVertexIndices = lambda triPatch, meshIndices: None
MACRO_START \
{ \
target = 0
\
source = 0
\
\
RWASSERT(None != triPatch); \
RWASSERT(None != meshIndices); \
\
meshIndices[target += 1] = triPatch.cpIndices[source += 1]; \
meshIndices[target += 1] = triPatch.cpIndices[source += 1]; \
meshIndices[target += 1] = triPatch.cpIndices[source += 1]; \
meshIndices[target += 1] = triPatch.cpIndices[source += 1]; \
meshIndices[target += 1] = triPatch.cpIndices[source += 1]; \
meshIndices[target += 1] = triPatch.cpIndices[source += 1]; \
meshIndices[target += 1] = triPatch.cpIndices[source += 1]; \
meshIndices[target += 1] = triPatch.cpIndices[source += 1]; \
meshIndices[target += 1] = triPatch.cpIndices[source += 1]; \
meshIndices[target += 1] = triPatch.cpIndices[source += 1]; \
meshIndices[target += 1] = rpPATCHTRIPATCHUNUSEDINDEX
\
meshIndices[target += 1] = rpPATCHTRIPATCHUNUSEDINDEX
\
meshIndices[target += 1] = rpPATCHTRIPATCHUNUSEDINDEX
\
meshIndices[target += 1] = rpPATCHTRIPATCHUNUSEDINDEX
\
meshIndices[target += 1] = rpPATCHTRIPATCHUNUSEDINDEX
\
meshIndices[target += 1] = rpPATCHTRIPATCHUNUSEDINDEX
\
\
RWASSERT(rpTRIPATCHNUMCONTROLINDICES == source); \
RWASSERT(rpTRIPATCHNUMVERTEXINDICES == target); \
\
MACRO_STOP

_rpQuadPatchAssignVertexIndices = lambda quadPatch, meshIndices: None
MACRO_START \
{ \
index: "RwUInt32" = None
\
\
RWASSERT(None != quadPatch); \
RWASSERT(None != meshIndices); \
\
# Copy the control indices.
\
for index in range(0, rpQUADPATCHNUMCONTROLINDICES):
    \
{ \
meshIndices[index] = \
quadPatch.cpIndices[index]; \
\
\
MACRO_STOP

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RpGeometry *
    _rpPatchGeometryCreateFromPatchMesh( PatchMesh *patchMesh )

    extern PatchMesh *
    _rpPatchGeometryTransferFromPatchMesh( PatchMesh *patchMesh )

    extern void *
    _rpPatchGeometryConstructor( void *object, RwInt32 offset, RwInt32 size )

    extern void *
    _rpPatchGeometryDestructor( void *object, RwInt32 offset, RwInt32 size )

    extern void *
    _rpPatchGeometryCopy( void *dstObject, const void *srcObject, RwInt32 offset, RwInt32 size )

    RwInt32: "extern" = None
    _rpPatchGeometryGetSize( const void *atomic, RwInt32 offset, RwInt32 size )

    extern RwStream *
    _rpPatchGeometryRead( RwStream *stream, RwInt32 length, void *atomic, RwInt32 offset, RwInt32 size )

    extern RwStream *
    _rpPatchGeometryWrite( RwStream *stream, RwInt32 length, const void *atomic, RwInt32 offset, RwInt32 size )

    RwBool: "extern" = None
    _rpPatchGeometryAlways( void *object, RwInt32 offset, RwInt32 size )

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* PATCHGEOMETRY_H */
