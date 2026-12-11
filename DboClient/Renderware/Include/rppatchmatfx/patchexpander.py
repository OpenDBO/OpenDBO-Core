# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchmatfx/patchexpander.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rppatchmatfx/patchexpander.c` (1231 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rppatch import *  # noqa: F403 (it is fine)
from rtbezpat import *  # noqa: F403 (it is fine)

from patch import *  # noqa: F403 (it is fine)
from patchmesh import *  # noqa: F403 (it is fine)

from patchexpander import *  # noqa: F403 (it is fine)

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

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================
# ===========================================================================
# --- Local Defines ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================

#
# PatchRefineTriVector
#
# Generate the trig refinememt.
#
# Inputs:
# Outputs:
RwV3d *
_rpPatchRefineTriVector( RwV3d *vert, RwUInt32 stride, RtBezierMatrix cptPos, RwInt32 res )
    quad: "RtBezierMatrix" = None
    weight: "RtBezierMatrix" = None
    diffPos: "RtBezierMatrix" = None

    rowPos = [None] * 4  # was RwV3d[4]

    RwInt32 i, j
    recipRes: "RwReal" = None

    pt: "RwV3d" = None

    RWFUNCTION(RWSTRING("_rpPatchRefineTriVector"))

    recipRes = ((RwReal) 1) / (res)

    RtBezierQuadFromTriangle(quad, cptPos)
    RtBezierQuadBernsteinWeight3d(weight, quad)
    RtBezierQuadOriginDifference3d(diffPos, weight, recipRes, recipRes)

    pt = vert

    j = res + 1
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        # Pos
        rowPos[0].x = diffPos[0][0].x
        rowPos[0].y = diffPos[0][0].y
        rowPos[0].z = diffPos[0][0].z

        rowPos[1].x = diffPos[0][1].x
        rowPos[1].y = diffPos[0][1].y
        rowPos[1].z = diffPos[0][1].z

        rowPos[2].x = diffPos[0][2].x
        rowPos[2].y = diffPos[0][2].y
        rowPos[2].z = diffPos[0][2].z

        rowPos[3].x = diffPos[0][3].x
        rowPos[3].y = diffPos[0][3].y
        rowPos[3].z = diffPos[0][3].z

        i = j
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            # Write the point into the buffer.
            pt.x = rowPos[0].x
            pt.y = rowPos[0].y
            pt.z = rowPos[0].z

            pt = ((pt) + stride)

            i -= 1
            if i:
                RtBezierQuadDifferenceStepU3dMacro(rowPos)
        while i:

            j -= 1
        if j:
            RtBezierQuadDifferenceStepV3dMacro(diffPos)
    while j:

        RWRETURN(vert)

#
# _rpPatchRefineTriColor
#
# Generate the trig refinememt.
#
# Inputs:
# Outputs:
RwRGBA *
_rpPatchRefineTriColor( RwRGBA *color, RwUInt32 stride, RtBezierMatrix cptCol, RwInt32 res )

    quad: "RtBezierMatrix" = None
    weight: "RtBezierMatrix" = None
    diffCol: "RtBezierMatrix" = None

    rowCol: "RtBezierRow" = None

    RwInt32 i, j
    recipRes: "RwReal" = None

    pt: "RwRGBA" = None

    RWFUNCTION(RWSTRING("_rpPatchRefineTriColor"))

    recipRes = ((RwReal) 1) / (res)

    RtBezierQuadFromTriangle(quad, cptCol)
    RtBezierQuadBernsteinWeight4d(weight, quad)
    RtBezierQuadOriginDifference4d(diffCol, weight, recipRes, recipRes)

    pt = color

    for j in range(0, res + 1):
        rowCol[0].x = diffCol[0][0].x
        rowCol[0].y = diffCol[0][0].y
        rowCol[0].z = diffCol[0][0].z
        rowCol[0].w = diffCol[0][0].w

        rowCol[1].x = diffCol[0][1].x
        rowCol[1].y = diffCol[0][1].y
        rowCol[1].z = diffCol[0][1].z
        rowCol[1].w = diffCol[0][1].w

        rowCol[2].x = diffCol[0][2].x
        rowCol[2].y = diffCol[0][2].y
        rowCol[2].z = diffCol[0][2].z
        rowCol[2].w = diffCol[0][2].w

        rowCol[3].x = diffCol[0][3].x
        rowCol[3].y = diffCol[0][3].y
        rowCol[3].z = diffCol[0][3].z
        rowCol[3].w = diffCol[0][3].w

        for i in range(0, (res - j) + 1):
            pt.red = RwInt32FromRealMacro(rowCol[0].x)
            pt.green = RwInt32FromRealMacro(rowCol[0].y)
            pt.blue = RwInt32FromRealMacro(rowCol[0].z)
            pt.alpha = RwInt32FromRealMacro(rowCol[0].w)

            RtBezierQuadDifferenceStepU4dMacro(rowCol)

            pt = ((pt) + stride)

        RtBezierQuadDifferenceStepV4dMacro(diffCol)

    RWRETURN(color)

#
# _rpPatchRefineTriTexCoords
#
# Generate the trig refinememt.
#
# Inputs:
# Outputs:
RwTexCoords *
_rpPatchRefineTriTexCoords( RwTexCoords *texCoords, RwUInt32 stride, const RwTexCoords *cptTexCoords, RwInt32 res )
    RwInt32 i, j, l2
    RwReal u0, u1, u2, v0, v1, v2, t0, t1, t2
    recipRes: "RwReal" = None

    pt: "RwTexCoords" = None

    RWFUNCTION(RWSTRING("_rpPatchRefineTriTexCoords"))

    recipRes = ((RwReal) 1) / (res)

    u0 = cptTexCoords[0].u
    v0 = cptTexCoords[0].v

    u1 = cptTexCoords[1].u
    v1 = cptTexCoords[1].v

    u2 = cptTexCoords[2].u
    v2 = cptTexCoords[2].v

    pt = texCoords

    for j in range(0, res + 1):
        t0 = recipRes * j

        for i in range(0, (res - j) + 1):
            # compute barycentric coords
            l2 = res - j - i

            t1 = recipRes * l2
            t2 = (RwReal)1.0 - (t0 + t1)

            # Write the point into the buffer.

            pt.u = t1 * u0 + t0 * u1 + t2 * u2
            pt.v = t1 * v0 + t0 * v1 + t2 * v2

            pt = ((pt) + stride)

    RWRETURN(texCoords)

#
# _rpPatchRefineQuadVector
#
# Generate the quad refinememt.
#
# Inputs:
# Outputs:
RwV3d *
_rpPatchRefineQuadVector( RwV3d * vert, RwUInt32 stride, RtBezierMatrix cptVec, RwInt32 res )
    weight: "RtBezierMatrix" = None
    diffVec: "RtBezierMatrix" = None

    rowVec = [None] * 4  # was RwV3d[4]

    RwInt32 i, j

    recipRes: "RwReal" = None

    pt: "RwV3d" = None

    RWFUNCTION(RWSTRING("_rpPatchRefineQuadVector"))

    recipRes = (RwReal) 1.0 / res

    RtBezierQuadBernsteinWeight3d(weight, cptVec)
    RtBezierQuadOriginDifference3d(diffVec, weight, recipRes, recipRes)

    pt = vert

    j = res + 1
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        # Pos
        rowVec[0].x = diffVec[0][0].x
        rowVec[0].y = diffVec[0][0].y
        rowVec[0].z = diffVec[0][0].z

        rowVec[1].x = diffVec[0][1].x
        rowVec[1].y = diffVec[0][1].y
        rowVec[1].z = diffVec[0][1].z

        rowVec[2].x = diffVec[0][2].x
        rowVec[2].y = diffVec[0][2].y
        rowVec[2].z = diffVec[0][2].z

        rowVec[3].x = diffVec[0][3].x
        rowVec[3].y = diffVec[0][3].y
        rowVec[3].z = diffVec[0][3].z

        i = res + 1
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            # Write the point into the buffer.
            pt.x = rowVec[0].x
            pt.y = rowVec[0].y
            pt.z = rowVec[0].z

            pt = ((pt) + stride)

            i -= 1
            if i:
                RtBezierQuadDifferenceStepU3dMacro(rowVec)
        while i:

            j -= 1
        if j:
            RtBezierQuadDifferenceStepV3dMacro(diffVec)
    while j:

        RWRETURN(vert)

#
# _rpPatchRefineQuadColor
#
# Generate the quad refinememt.
#
# Inputs:
# Outputs:
RwRGBA *
_rpPatchRefineQuadColor( RwRGBA *color, RwUInt32 stride, RtBezierMatrix cptCol, RwInt32 res )
    weight: "RtBezierMatrix" = None
    diffCol: "RtBezierMatrix" = None

    rowCol: "RtBezierRow" = None

    RwInt32 i, j

    recipRes: "RwReal" = None

    pt: "RwRGBA" = None

    RWFUNCTION(RWSTRING("_rpPatchRefineQuadColor"))

    recipRes = (RwReal)1.0 / res

    RtBezierQuadBernsteinWeight4d(weight, cptCol)
    RtBezierQuadOriginDifference4d(diffCol, weight, recipRes, recipRes)

    pt = color
    for j in range(0, res + 1):
        rowCol[0].x = diffCol[0][0].x
        rowCol[0].y = diffCol[0][0].y
        rowCol[0].z = diffCol[0][0].z
        rowCol[0].w = diffCol[0][0].w

        rowCol[1].x = diffCol[0][1].x
        rowCol[1].y = diffCol[0][1].y
        rowCol[1].z = diffCol[0][1].z
        rowCol[1].w = diffCol[0][1].w

        rowCol[2].x = diffCol[0][2].x
        rowCol[2].y = diffCol[0][2].y
        rowCol[2].z = diffCol[0][2].z
        rowCol[2].w = diffCol[0][2].w

        rowCol[3].x = diffCol[0][3].x
        rowCol[3].y = diffCol[0][3].y
        rowCol[3].z = diffCol[0][3].z
        rowCol[3].w = diffCol[0][3].w

        for i in range(0, res + 1):
            pt.red = RwInt32FromRealMacro(rowCol[0].x)
            pt.green = RwInt32FromRealMacro(rowCol[0].y)
            pt.blue = RwInt32FromRealMacro(rowCol[0].z)
            pt.alpha = RwInt32FromRealMacro(rowCol[0].w)

            RtBezierQuadDifferenceStepU4dMacro(rowCol)

            pt = ((pt) + stride)

        RtBezierQuadDifferenceStepV4dMacro(diffCol)

    RWRETURN(color)

#
# _rpPatchRefineQuadTexCoords
#
# Generate the quad refinememt.
#
# Inputs:
# Outputs:
RwTexCoords *
_rpPatchRefineQuadTexCoords( RwTexCoords *texCoords, RwUInt32 stride, const RwTexCoords *cptTexCoords, RwInt32 res )
    RwInt32 i, j

    du0: "RwReal" = None
    du1: "RwReal" = None
    du: "RwReal" = None
    dv0: "RwReal" = None
    dv1: "RwReal" = None
    dv: "RwReal" = None
    recipRes: "RwReal" = None
    u0: "RwReal" = None
    u1: "RwReal" = None
    v0: "RwReal" = None
    v1: "RwReal" = None

    pt: "RwTexCoords" = None

    RWFUNCTION(RWSTRING("_rpPatchRefineQuadTexCoords"))

    recipRes = (RwReal)1.0 / res

    dv0 = (cptTexCoords[2].v - cptTexCoords[0].v) * recipRes
    dv1 = (cptTexCoords[3].v - cptTexCoords[1].v) * recipRes
    du0 = (cptTexCoords[2].u - cptTexCoords[0].u) * recipRes
    du1 = (cptTexCoords[3].u - cptTexCoords[1].u) * recipRes
    pt = texCoords
    for j in range(0, res + 1):
        # Interpolate the left edge.
        u0 = cptTexCoords[0].u + (j * du0)
        v0 = cptTexCoords[0].v + (j * dv0)

        # Interpolate the right edge.
        u1 = cptTexCoords[1].u + (j * du1)
        v1 = cptTexCoords[1].v + (j * dv1)
        dv = (v1 - v0) * recipRes
        du = (u1 - u0) * recipRes

        for i in range(0, res + 1):
            pt.u = u0 + (i * du)
            pt.v = v0 + (i * dv)

            pt = ((pt) + stride)

    RWRETURN(texCoords)

#
# _rpPatchGenerateTriIndex
#
# Generate the trig refinememt index.
#
# Inputs:
# Outputs:
RxVertexIndex *
_rpPatchGenerateTriIndex(RxVertexIndex * indices, RwInt32 base, RwInt32 res)
    RwInt32 odd, step, idx_buf_stride, i, j
    RxVertexIndex *idx, *idx_buf

    RWFUNCTION(RWSTRING("_rpPatchGenerateTriIndex"))

    # RWCRTCHECKMEMORY();

    # This is a bit messy, but we need to generate vertex index depending
    # suitable for a long strip.
    #
    # So this mean we will be writing the buffer alternating left to right
    # and right to left for each scan line.
    #
    # Assuming a 4 x 4 refinement we would have the following indices
    #
    # 0   1   2   3
    # 4   5   6
    # 7   8
    # 9
    #
    # This will give a strip index of
    #
    # 0   4   1   5   2   6   3
    # 6   8   5   7   4
    # 7   9   8
    # [8]
    #
    # For even lines, write left to right
    # For odd lines, write right to left.
    idx = indices
    idx_buf = indices

    odd = 1
    step = 1

    for j in range(0, res):
        for i in range(0, (res - j)):
            # RWCRTCHECKMEMORY();
            *idx = base
            # RWCRTCHECKMEMORY();
            idx += step

            # RWCRTCHECKMEMORY();
            *idx = (base + res + 1 - j)
            # RWCRTCHECKMEMORY();
            idx += step

            base += 1

        # RWCRTCHECKMEMORY();
        *idx = base
        # RWCRTCHECKMEMORY();
        idx += step
        base += 1

        idx_buf_stride = (res - j) * 2 + 1

        idx_buf += idx_buf_stride
        idx = idx_buf + (odd * (idx_buf_stride - 2 - step))

        odd = not odd
        step *= -1

    # If odd res, then duplicate the last index. This preserve the winding order for the
    # start of the next patch.
    if res & 0x01:
        idx[0] = idx[-1]

    # RWCRTCHECKMEMORY();

    RWRETURN(indices)

#
# _rpPatchGenerateQuadIndex
#
# Generate the quad refinememt index.
#
# Inputs:
# Outputs:
RxVertexIndex *
_rpPatchGenerateQuadIndex(RxVertexIndex * indices, RwInt32 base, RwInt32 res)
    RwInt32 odd, step, idx_buf_stride, i, j
    RxVertexIndex *idx, *idx_buf

    RWFUNCTION(RWSTRING("_rpPatchGenerateQuadIndex"))

    # RWCRTCHECKMEMORY();

    # This is a bit messy, but we need to generate vertex index depending
    # suitable for a long strip.
    #
    # So this mean we will be writing the buffer alternating left to right
    # and right to left for each scan line.
    #
    # Assuming a 4 x 4 refinement we would have the following indices
    #
    # 0   1   2   3
    # 4   5   6   7
    # 8   9  10  11
    # 12  13  14  15
    #
    # This will give a strip index of
    #
    # 0   4   1   5   2   6   3   7
    # 11   7   6  10   5   9   4   8
    # 8  12   9  13  10  14  11  15
    #
    # For even lines, write left to right
    # For odd lines, write right to left.
    idx = indices
    idx_buf = indices
    idx_buf_stride = (res + 1) * 2
    odd = 1
    step = 1
    for j in range(0, res):
        for i in range(0, res + 1):
            # RWCRTCHECKMEMORY();
            *idx = base
            # RWCRTCHECKMEMORY();
            idx += step
            # RWCRTCHECKMEMORY();
            *idx = (base + res + 1)
            # RWCRTCHECKMEMORY();
            idx += step
            base += 1

        idx_buf += idx_buf_stride
        idx = idx_buf + (odd * (idx_buf_stride - step))
        odd = not odd
        step *= -1

    # RWCRTCHECKMEMORY();

    RWRETURN(indices)

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================

#
# _rpPatchInstanceAtomic
#
# Generate the atomic refinememt.
#
# Inputs:
# Outputs:
RwBool
_rpPatchInstanceAtomic( RpPatchInstanceAtomic *instAtomic, RpGeometry *geom, RwInt32 res )
    meshHeader: "RpMeshHeader" = None
    mesh: "RpMesh" = None

    instMesh: "RpPatchInstanceMesh" = None

    cptPos: "RtBezierMatrix" = None
    cptNrm: "RtBezierMatrix" = None
    cptPreLit: "RtBezierMatrix" = None

    base: "RwInt32" = None
    firstpatch: "RwInt32" = None
    i: "RwInt32" = None
    j: "RwInt32" = None
    k: "RwInt32" = None
    l: "RwInt32" = None
    minVert: "RwInt32" = None
    numCtrlIndices: "RwInt32" = None
    numMesh: "RwInt32" = None
    numQuadIndices: "RwInt32" = None
    numQuadVerts: "RwInt32" = None
    numTriIndices: "RwInt32" = None
    numTriVerts: "RwInt32" = None
    numTextureCoords: "RwInt32" = None
    numTextureCoordsPatch: "RwInt32" = None

    cptTexCoords = [None] * 4  # was RwTexCoords[4]
    vert: "RwV3d" = None
    nrm: "RwV3d" = None
    preLit: "RwRGBA" = None

    meshFlags: "RpPatchMeshFlag" = None
    stride: "RwUInt32" = None
    pt: "RwUInt8" = None
    cptIdx: "RxVertexIndex" = None
    idx: "RxVertexIndex" = None

    RWFUNCTION(RWSTRING("_rpPatchInstanceAtomic"))

    vert = geom.morphTarget[0].verts
    nrm = geom.morphTarget[0].normals
    preLit = geom.preLitLum

    meshHeader = geom.mesh
    mesh = ((meshHeader + 1) + meshHeader.firstMeshOffset)
    numMesh = meshHeader.numMeshes

    meshFlags = instAtomic.meshFlags
    stride = instAtomic.stride
    pt = instAtomic.vertices
    idx = instAtomic.indices
    instMesh = instAtomic.meshes
    numTextureCoordsPatch = _rpPatchMeshFlagGetNumTexCoords(meshFlags)

    # Calculate patch result info
    numQuadIndices = PATCHQUADNUMINDEX((res + 1))
    numQuadVerts = PATCHQUADNUMVERT((res + 1))
    numTriIndices = PATCHTRINUMINDEX((res + 1))
    numTriVerts = PATCHTRINUMVERT((res + 1))
    minVert = 0

    numTextureCoords = RpGeometryGetNumTexCoordSets(geom)

    #
    # We write an index for tri patches for odd number of patches.
    # This is to preserve the winding order.
    if res & 0x01:
        numTriIndices += 1

    while numMesh:
        firstpatch = 1
        base = 0
        instMesh.indices = idx
        instMesh.material = mesh.material
        instMesh.mesh = mesh
        instMesh.numIndices = 0
        instMesh.minVert = minVert
        instMesh.numVerts = 0
        numCtrlIndices = mesh.numIndices
        cptIdx = mesh.indices
        # Extract the quad control points from the mesh index.
        while numCtrlIndices > 0:
            vertex = pt

            # Duplicate the last index of the previous and the first
            # index of the next patch. This connects the two together
            # into a single tristrip.
            if not firstpatch:
                idx[0] = idx[-1]
                idx[1] = base
                idx += 2
                instMesh.numIndices += 2

            # We use the fifth texCoords to flag if its a quad or tri
            # patch
            if numTextureCoords and geom.texCoords[0][cptIdx[5]].u != (RwReal)0.0:
                # Tri patch.

                # Set up the control point array.
                l = 0
                for j in range(0, 4):
                    for i in range(0, (4 - j)):
                        k = cptIdx[l]
                        cptPos[i][j].x = vert[k].x
                        cptPos[i][j].y = vert[k].y
                        cptPos[i][j].z = vert[k].z
                        l += 1

                    while True:  # was: for(; i < 4; i++)  TODO(snake): figure out what this loop does
                        cptPos[i][j].x = (RwReal) 0.0
                        cptPos[i][j].y = (RwReal) 0.0
                        cptPos[i][j].z = (RwReal) 0.0

                _rpPatchRefineTriVector( vertex, stride, cptPos, res)

                vertex += len(RwV3d)

                # Set up the normals
                if meshFlags & rpPATCHMESHNORMALS:
                    if nrm != None:
                        l = 0
                        for j in range(0, 4):
                            for i in range(0, (4 - j)):
                                k = cptIdx[l]
                                cptNrm[i][j].x = nrm[k].x
                                cptNrm[i][j].y = nrm[k].y
                                cptNrm[i][j].z = nrm[k].z
                                l += 1

                            while True:  # was: for(; i < 4; i++)  TODO(snake): figure out what this loop does
                                cptNrm[i][j].x = (RwReal) 0.0
                                cptNrm[i][j].y = (RwReal) 0.0
                                cptNrm[i][j].z = (RwReal) 0.0

                        _rpPatchRefineTriVector( vertex, stride, cptNrm, res )

                    vertex += len(RwV3d)

                # Set up the prelit.
                if meshFlags & rpPATCHMESHPRELIGHTS:
                    if preLit != None:
                        l = 0
                        for j in range(0, 4):
                            for i in range(0, (4 - j)):
                                k = cptIdx[l]
                                cptPreLit[i][j].x = preLit[k].red
                                cptPreLit[i][j].y = preLit[k].green
                                cptPreLit[i][j].z = preLit[k].blue
                                cptPreLit[i][j].w = preLit[k].alpha
                                l += 1

                            while True:  # was: for(; i < 4; i++)  TODO(snake): figure out what this loop does
                                cptPreLit[i][j].x = (RwReal) 0.0
                                cptPreLit[i][j].y = (RwReal) 0.0
                                cptPreLit[i][j].z = (RwReal) 0.0
                                cptPreLit[i][j].w = (RwReal) 0.0

                        _rpPatchRefineTriColor( vertex, stride, cptPreLit, res )

                    vertex += len(RwRGBA)

                # Set up the texccords.
                for i in range(0, numTextureCoords and i < numTextureCoordsPatch):
                    texCoords = geom.texCoords[i]

                    cptTexCoords[0] = texCoords[cptIdx[0]]
                    cptTexCoords[1] = texCoords[cptIdx[9]]
                    cptTexCoords[2] = texCoords[cptIdx[3]]

                    _rpPatchRefineTriTexCoords( vertex, stride, cptTexCoords, res )

                    vertex += len(RwTexCoords)

                _rpPatchGenerateTriIndex(idx, base, res)

                base += numTriVerts
                pt += numTriVerts * stride
                idx += numTriIndices
                instMesh.numVerts += numTriVerts
                instMesh.numIndices += numTriIndices
                minVert += numTriVerts
                firstpatch = 0
            else:
                # Quad patch.

                # Set up the control point array.
                for i in range(0, 4):
                    for j in range(0, 4):
                        k = cptIdx[(j << 2) + i]
                        cptPos[i][j].x = vert[k].x
                        cptPos[i][j].y = vert[k].y
                        cptPos[i][j].z = vert[k].z

                _rpPatchRefineQuadVector( vertex, stride, cptPos, res )

                vertex += len(RwV3d)

                # Set up normals
                if meshFlags & rpPATCHMESHNORMALS:
                    if nrm != None:
                        for i in range(0, 4):
                            for j in range(0, 4):
                                k = cptIdx[(j << 2) + i]
                                cptNrm[i][j].x = nrm[k].x
                                cptNrm[i][j].y = nrm[k].y
                                cptNrm[i][j].z = nrm[k].z

                        _rpPatchRefineQuadVector( vertex, stride, cptNrm, res )

                    vertex += len(RwV3d)

                # Set up the prelit.
                if meshFlags & rpPATCHMESHPRELIGHTS:
                    if preLit != None:
                        for i in range(0, 4):
                            for j in range(0, 4):
                                k = cptIdx[(j << 2) + i]
                                cptPreLit[i][j].x = preLit[k].red
                                cptPreLit[i][j].y = preLit[k].green
                                cptPreLit[i][j].z = preLit[k].blue
                                cptPreLit[i][j].w = preLit[k].alpha

                        _rpPatchRefineQuadColor( vertex, stride, cptPreLit, res )

                    vertex += len(RwRGBA)

                # Set up the texccords.
                for i in range(0, numTextureCoords and i < numTextureCoordsPatch):
                    texCoords = geom.texCoords[i]

                    cptTexCoords[0] = texCoords[cptIdx[0]]
                    cptTexCoords[1] = texCoords[cptIdx[3]]
                    cptTexCoords[2] = texCoords[cptIdx[12]]
                    cptTexCoords[3] = texCoords[cptIdx[15]]

                    _rpPatchRefineQuadTexCoords( vertex, stride, cptTexCoords, res )

                    vertex += len(RwTexCoords)

                _rpPatchGenerateQuadIndex(idx, base, res)

                base += numQuadVerts
                pt += numQuadVerts * stride
                idx += numQuadIndices
                instMesh.numVerts += numQuadVerts
                instMesh.numIndices += numQuadIndices
                minVert += numQuadVerts
                firstpatch = 0

            numCtrlIndices -= rpPATCHNUMCONTROLINDICES
            cptIdx += rpPATCHNUMCONTROLINDICES

        instMesh += 1
        mesh += 1
        numMesh -= 1

    # #if defined(RWDEBUG)  (preprocessor? i barely know her)
    if len(RxVertexIndex) < 4 and minVert >= (1 << (8 * len(RxVertexIndex))):
        RwDebugSendMessage(rwDEBUGMESSAGE, "Patch plugin", "The number of vertices generated in this LOD for this atomic is too high.")
    # #endif

    RWRETURN(True)

#
# _rpPatchUpdatePositions
#
# Used when only the vertex position and normals have been changed.
#
# I.e. patch skin
#
# Inputs:
# Outputs:
RwBool
_rpPatchReInstanceAtomic( RpPatchInstanceAtomic *instAtomic, const RpGeometry *geom, RwInt32 res )
    vert: "RwV3d" = None
    nrm: "RwV3d" = None

    mesh: "RpMesh" = None
    meshHeader: "RpMeshHeader" = None

    numMesh: "RwInt32" = None
    meshFlags: "RpPatchMeshFlag" = None
    stride: "RwUInt32" = None
    pt: "RwUInt8" = None

    numQuadVerts: "RwInt32" = None
    numTriVerts: "RwInt32" = None
    numTextureCoords: "RwInt32" = None

    cptPos: "RtBezierMatrix" = None
    cptNrm: "RtBezierMatrix" = None

    cptIdx: "RxVertexIndex" = None
    numCtrlIndices: "RwInt32" = None

    i: "RwInt32" = None
    j: "RwInt32" = None
    k: "RwInt32" = None
    l: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpPatchReInstanceAtomic"))

    vert = geom.morphTarget[0].verts
    nrm = geom.morphTarget[0].normals

    meshHeader = geom.mesh
    mesh = ((meshHeader + 1) + meshHeader.firstMeshOffset)
    numMesh = meshHeader.numMeshes

    meshFlags = instAtomic.meshFlags
    stride = instAtomic.stride
    pt = instAtomic.vertices

    # Calculate patch result info
    numQuadVerts = PATCHQUADNUMVERT((res + 1))
    numTriVerts = PATCHTRINUMVERT((res + 1))

    numTextureCoords = RpGeometryGetNumTexCoordSets(geom)

    while numMesh:
        numCtrlIndices = mesh.numIndices
        cptIdx = mesh.indices

        # Extract the quad control points from the mesh index.
        while numCtrlIndices > 0:
            vertex = pt

            # We use the fifth texCoords to flag if its a quad or tri
            # patch
            if numTextureCoords and geom.texCoords[0][cptIdx[5]].u != (RwReal)0.0:
                # Tri patch.

                # Set up the control point array.
                l = 0
                for j in range(0, 4):
                    for i in range(0, (4 - j)):
                        k = cptIdx[l]
                        cptPos[i][j].x = vert[k].x
                        cptPos[i][j].y = vert[k].y
                        cptPos[i][j].z = vert[k].z
                        l += 1

                    while True:  # was: for(; i < 4; i++)  TODO(snake): figure out what this loop does
                        cptPos[i][j].x = (RwReal) 0.0
                        cptPos[i][j].y = (RwReal) 0.0
                        cptPos[i][j].z = (RwReal) 0.0

                _rpPatchRefineTriVector( vertex, stride, cptPos, res)

                vertex += len(RwV3d)

                # Set up the normals
                if meshFlags & rpPATCHMESHNORMALS:
                    if nrm != None:
                        l = 0
                        for j in range(0, 4):
                            for i in range(0, (4 - j)):
                                k = cptIdx[l]
                                cptNrm[i][j].x = nrm[k].x
                                cptNrm[i][j].y = nrm[k].y
                                cptNrm[i][j].z = nrm[k].z
                                l += 1

                            while True:  # was: for(; i < 4; i++)  TODO(snake): figure out what this loop does
                                cptNrm[i][j].x = (RwReal) 0.0
                                cptNrm[i][j].y = (RwReal) 0.0
                                cptNrm[i][j].z = (RwReal) 0.0

                        _rpPatchRefineTriVector( vertex, stride, cptNrm, res )

                pt += numTriVerts * stride
            else:
                # Quad patch.

                # Set up the control point array.
                for i in range(0, 4):
                    for j in range(0, 4):
                        k = cptIdx[(j << 2) + i]
                        cptPos[i][j].x = vert[k].x
                        cptPos[i][j].y = vert[k].y
                        cptPos[i][j].z = vert[k].z

                _rpPatchRefineQuadVector( vertex, stride, cptPos, res )

                vertex += len(RwV3d)

                # Set up normals
                if meshFlags & rpPATCHMESHNORMALS:
                    if nrm != None:
                        for i in range(0, 4):
                            for j in range(0, 4):
                                k = cptIdx[(j << 2) + i]
                                cptNrm[i][j].x = nrm[k].x
                                cptNrm[i][j].y = nrm[k].y
                                cptNrm[i][j].z = nrm[k].z

                        _rpPatchRefineQuadVector( vertex, stride, cptNrm, res )

                pt += numQuadVerts * stride

            numCtrlIndices -= rpPATCHNUMCONTROLINDICES
            cptIdx += rpPATCHNUMCONTROLINDICES

        mesh += 1
        numMesh -= 1

    RWRETURN(True)

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================
