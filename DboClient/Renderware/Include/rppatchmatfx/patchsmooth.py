# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchmatfx/patchsmooth.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rppatchmatfx/patchsmooth.c` (368 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   patchsmooth.c                                              -*
# -                                                                         -*
# -  Purpose :   General patch handling.                                    -*
# -                                                                         -*
# ===========================================================================

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import string  # surely this is on PyPI

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rppatch import *  # noqa: F403 (it is fine)

from patchsmooth import *  # noqa: F403 (it is fine)
from patch import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Types -----------------------------------------------------------*
# ===========================================================================
PatchIdxTable = struct PatchIdxTable
@dataclass  # was a struct
class PatchIdxTable:
    self.count: "RwUInt32" = None
    self.size: "RwUInt32" = None
    self.idx: "RxVertexIndex" = None

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================
# ===========================================================================
# --- Local Defines ---------------------------------------------------------*
# ===========================================================================
PATCHSMOOTHIDXTABLESIZE = (8)

# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================

#
# PatchSmoothIdxTableCreate
#
# Inputs : size - Size of index table.
# Outputs: PatchIdxTable - Constructed table.
static PatchIdxTable *
def PatchSmoothIdxTableCreate(size):
    idxTable: "PatchIdxTable" = None
    sizeTotal: "RwUInt32" = None

    RWFUNCTION(RWSTRING("PatchSmoothIdxTableCreate"))

    # How much memory.
    sizeTotal = size * len(PatchIdxTable)

    # Grab some.
    idxTable = RwMalloc(sizeTotal, rwID_PATCHPLUGIN | rwMEMHINTDUR_EVENT)
    RWASSERT(None != idxTable)

    # Init the idx table.
    memset(idxTable, 0, sizeTotal)

    RWRETURN(idxTable)

#
# PatchSmoothIdxTableDestroy
#
# Inputs : idxTable - Table to destroy
# Outputs: RwBool - TRUE if successful.
RwBool: "static" = None
def PatchSmoothIdxTableDestroy(idxTable, size):
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("PatchSmoothIdxTableDestroy"))
    RWASSERT(None != idxTable)

    for i in range(0, size):
        if idxTable[i].idx != None:
            RwFree(idxTable[i].idx)

        idxTable[i].idx = None
        idxTable[i].count = 0
        idxTable[i].size = 0

    RwFree(idxTable)

    RWRETURN(True)

#
# PatchSmoothIdxTableAddIdx
#
# Inputs : idxTable - Index table to add an index to.
# i       - Element in table.
# j       - Index.
# Outputs: PatchIdxTable - The table if successful.
static PatchIdxTable *
def PatchSmoothIdxTableAddIdx(idxTable, i, j):
    newSize: "RwUInt32" = None
    newIdx: "RxVertexIndex" = None
    oldIdx: "RxVertexIndex" = None

    RWFUNCTION(RWSTRING("PatchSmoothIdxTableAddIdx"))
    RWASSERT(None != idxTable)

    if idxTable[i].count == idxTable[i].size:
        oldIdx = idxTable[i].idx

        newSize = idxTable[i].size + PATCHSMOOTHIDXTABLESIZE
        newIdx = RwMalloc(newSize * len(RxVertexIndex), rwID_PATCHPLUGIN | rwMEMHINTDUR_EVENT)
        RWASSERT(None != newIdx)

        if oldIdx != None:
            memcpy(newIdx, oldIdx, idxTable[i].count * len(RxVertexIndex))

            RwFree(oldIdx)

        idxTable[i].size = newSize
        idxTable[i].idx = newIdx

    idxTable[i].idx[idxTable[i].count] = j
    idxTable[i].count += 1

    RWRETURN(idxTable)

#
# PatchSmoothIdxTablePopulate
#
# Inputs : vertPosTol - Control point position tolerance.
# positions  - The positions to smooth.
# numControlPoints - Number of control points.
# idxTable   - Index table to populate.
# Outputs: PatchIdxTable - PatchTable on success.
static PatchIdxTable *
def PatchSmoothIdxTablePopulate(vertPosTol, positions, numControlPoints, idxTable):
    RwReal dx, dy, dz
    RwUInt32 i,j

    RWFUNCTION(RWSTRING("PatchSmoothIdxTablePopulate"))
    RWASSERT(None != positions)
    RWASSERT(None != idxTable)

    for i in range(0, numControlPoints):
        for j in range((i + 1), numControlPoints):
            dx = positions[i].x - positions[j].x
            dy = positions[i].y - positions[j].y
            dz = positions[i].z - positions[j].z

            if ( (dx >= -vertPosTol) and (dx <= vertPosTol) ) and ( (dy >= -vertPosTol) and (dy <= vertPosTol) ) and ( (dz >= -vertPosTol) and (dz <= vertPosTol) ):
                idxTable = PatchSmoothIdxTableAddIdx(idxTable, i, j)
                RWASSERT(None != idxTable)
                idxTable = PatchSmoothIdxTableAddIdx(idxTable, j, i)
                RWASSERT(None != idxTable)

    RWRETURN(idxTable)

#
# PatchSmoothIdxTableSmoothNormal
#
# Inputs : vertNrmTol    - Vertex normal tolerance.
# sourceNormals - Source normals.
# targetNormals - Target normals.
# numControlPoints - Number of control points (normals).
# idxTable      - Index table to smooth the normals.
# Outputs: PatchIdxTable - Index table on success.
static PatchIdxTable *
def PatchSmoothIdxTableSmoothNormal(vertNrmTol, sourceNormals, targetNormals, numControlPoints, idxTable):
    avgnrm: "RwV3d" = None
    dot: "RwReal" = None
    length: "RwReal" = None

    idx: "RxVertexIndex" = None

    RwUInt32 i,j

    RWFUNCTION(RWSTRING("PatchSmoothIdxTableSmoothNormal"))
    RWASSERT(None != sourceNormals)
    RWASSERT(None != targetNormals)
    RWASSERT(None != idxTable)

    for i in range(0, numControlPoints):
        if idxTable[i].count > 0:
            avgnrm.x = sourceNormals[i].x
            avgnrm.y = sourceNormals[i].y
            avgnrm.z = sourceNormals[i].z

            idx = idxTable[i].idx

            for j in range(0, idxTable[i].count):
                dot = RwV3dDotProduct( sourceNormals[i], sourceNormals[*idx] )

                if dot >= vertNrmTol:
                    avgnrm.x += sourceNormals[*idx].x
                    avgnrm.y += sourceNormals[*idx].y
                    avgnrm.z += sourceNormals[*idx].z

                idx += 1

            length = RwV3dLength(avgnrm)

            if length > (RwReal)0.0:
                RwV3dScale( targetNormals[i], avgnrm, ((RwReal)1.0 / length) )
        elif targetNormals != sourceNormals:
            targetNormals[i].x = sourceNormals[i].x
            targetNormals[i].y = sourceNormals[i].y
            targetNormals[i].z = sourceNormals[i].z

    RWRETURN(idxTable)

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================

#
# _rpPatchSmoothNormal
#
# Smooth the patch meshes normals.
#
# Inputs :   patchMesh     - PatchMesh to smooth.
# vertPosTol    - Control point position tolerance.
# vertNrmTol    - Control point normal tolerance.
# sourceNormals - Location of normals to smooth.
# targetNormals - Destination of smoothed normals.
# Outputs:   PatchMesh - Returns the PatchMesh on success.
PatchMesh *
_rpPatchSmoothNormal( PatchMesh *patchMesh, RwReal vertPosTol, RwReal vertNrmTol, RwV3d *sourceNormals, RwV3d *targetNormals )
    idxTable: "PatchIdxTable" = None

    positions: "RwV3d" = None

    cp: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpPatchSmoothNormal"))
    RWASSERT(None != patchMesh)

    # Check we've got a source.
    if None == sourceNormals:
        RWASSERT(_rpPatchMeshCheckFlag(patchMesh, rpPATCHMESHNORMALS))
        sourceNormals = patchMesh.userMesh.normals

    # Check we've got a target.
    if None == targetNormals:
        RWASSERT(_rpPatchMeshCheckFlag(patchMesh, rpPATCHMESHNORMALS))
        targetNormals = patchMesh.userMesh.normals

    # First build an index array of co-incident points.
    cp = _rpPatchMeshGetNumControlPoints(patchMesh)

    idxTable = PatchSmoothIdxTableCreate(cp)
    RWASSERT(None != idxTable)

    RWASSERT(_rpPatchMeshCheckFlag(patchMesh, rpPATCHMESHPOSITIONS))
    positions = patchMesh.userMesh.positions

    # Collect co-incident points.
    idxTable = PatchSmoothIdxTablePopulate( vertPosTol, positions, cp, idxTable )
    RWASSERT(None != idxTable)

    # Smooth the normals.
    idxTable = PatchSmoothIdxTableSmoothNormal( vertNrmTol, sourceNormals, targetNormals, cp, idxTable )
    RWASSERT(None != idxTable)

    PatchSmoothIdxTableDestroy(idxTable, cp)

    RWRETURN(patchMesh)

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================
