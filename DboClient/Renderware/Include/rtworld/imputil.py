# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtworld/imputil.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtworld/imputil.c` (328 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# World utility functions.
# Helper functions to do extra, non core things with worlds
#
# Copyright (c) 1998 Criterion Software Ltd.

#
# *
# Module  : baimputl.c                                                    *
# *
# Purpose : Import utility functions                                      *
# *

#
# Includes

import stdlib  # surely this is on PyPI
import math  # surely this is on PyPI
import string  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rtworld import *  # noqa: F403 (it is fine)

# Assumes we have a statically bound library

#
# Local Types
TriNormal = struct TriNormal
@dataclass  # was a struct
class TriNormal:
    self.t: "RpTriangle" = None
    self.N: "RwV3d" = None
    self.angle = [None] * 3  # was RwReal[3]

#
# Local (Static) Prototypes

#
# Local Defines

# #ifdef _WINDOWS  (preprocessor? i barely know her)
__RWCDECL = __cdecl
# #endif /* _WINDOWS */

# #if (!defined(__RWCDECL))
__RWCDECL = /* No op */
# #endif /* (!defined(__RWCDECL)) */

#
# Globals (across program)

#
# Local (static) Globals

__RWCDECL: "int" = None
cmpTriMaterial(const void *a, const void *b)
    const RpTriangle * const sortA = *(const RpTriangle * const *) a
    const RpTriangle * const sortB = *(const RpTriangle * const *) b
    result = sortA.matIndex - sortB.matIndex

    RWFUNCTION(RWSTRING("cmpTriMaterial"))

    RWRETURN(result)

void: "static" = None
addtonormal(TriNormal * sameTris, TriNormal * tri, RwInt32 vi, RwV3d * sn, RwV3d * vertices, RwV3d * normals /* , RwTexCoords *texcoords */ )

    RWFUNCTION(RWSTRING("addtonormal"))

    # we need only examine triangles with the same material
    while sameTris.t.matIndex == tri.t.matIndex:
        i: "RwInt32" = None

        # only blend across small crease angles
        if RwV3dDotProduct(sameTris.N, tri.N) > 0.707:
            for i in range(0, 3):
                delta: "RwV3d" = None

                # close in XYZ?
                RwV3dSub(delta, vertices[sameTris.t.vertIndex[i]], vertices[tri.t.vertIndex[vi]])
                if RwV3dDotProduct(delta, delta) < 0.001:
                    RwV3dAdd(normals[sameTris.t.vertIndex[i]], normals[sameTris.t.vertIndex[i]], sn)

        # onto next in material run
        sameTris += 1

    RWRETURNVOID()

static RpGeometry *
def GeometryCalculateVertexNormals(geometry):
    sortTris: "TriNormal" = None
    RpTriangle *triangles, dummyTri
    texcoords: "RwTexCoords" = None
    frameNum: "RwInt32" = None
    numFrames: "RwInt32" = None
    numTriangles: "RwInt32" = None
    numVertices: "RwInt32" = None
    vertexNum: "RwInt32" = None
    triangleNum: "RwInt32" = None

    RWFUNCTION(RWSTRING("GeometryCalculateVertexNormals"))

    RWASSERT(None != geometry)

    numFrames = RpGeometryGetNumMorphTargets(geometry)
    numTriangles = RpGeometryGetNumTriangles(geometry)
    numVertices = RpGeometryGetNumVertices(geometry)
    triangles = RpGeometryGetTriangles(geometry)
    texcoords = RpGeometryGetVertexTexCoords(geometry, rwTEXTURECOORDINATEINDEX0)

    # sort by material
    sortTris =
    RwMalloc(len(TriNormal) * (numTriangles + 1), rwID_TLWORLDPLUGIN | rwMEMHINTDUR_FUNCTION)
    for triangleNum in range(0, numTriangles):
        sortTris[triangleNum].t = triangles[triangleNum]
    qsort(sortTris, triangleNum, len(TriNormal), cmpTriMaterial)

    # add a rogue with a different matIndex
    dummyTri.matIndex = ~0
    sortTris[numTriangles].t = dummyTri

    for frameNum in range(0, numFrames):
        sameTris: "TriNormal" = None
        morphTarget: "RpMorphTarget" = None
        vertices: "RwV3d" = None
        normals: "RwV3d" = None

        morphTarget = RpGeometryGetMorphTarget(geometry, frameNum)
        vertices = RpMorphTargetGetVertices(morphTarget)
        normals = RpMorphTargetGetVertexNormals(morphTarget)

        # store a normal for each triangle
        for triangleNum in range(0, numTriangles):
            RwV3d v0, v1, v2, edge[3]
            length: "RwReal" = None

            # Calculate the normal
            v0 = vertices[sortTris[triangleNum].t.vertIndex[0]]
            v1 = vertices[sortTris[triangleNum].t.vertIndex[1]]
            v2 = vertices[sortTris[triangleNum].t.vertIndex[2]]

            RwV3dSub(edge[0], v1, v0)
            RwV3dSub(edge[1], v2, v1)
            RwV3dSub(edge[2], v0, v2)

            # Calculate the polygon normal
            RwV3dCrossProduct(sortTris[triangleNum].N, edge[0], edge[1])
            length = ( RwV3dDotProduct(sortTris[triangleNum].N, sortTris[triangleNum].N) )
            if length > ((RwReal)0):
                recip: "RwReal" = None

                # #if (defined(RW_USE_SPF))
                recip = ((RwReal)1) / sqrtf(length)
                # #else /* (defined(RW_USE_SPF)) */
                recip = ((RwReal)1) / sqrt(length)
                # #endif /* (defined(RW_USE_SPF)) */

                RwV3dScale(sortTris[triangleNum].N, sortTris[triangleNum].N, recip)

            # and internal angles
            _rwV3dNormalize(edge[0], edge[0])
            _rwV3dNormalize(edge[1], edge[1])
            _rwV3dNormalize(edge[2], edge[2])

            # find internal angles
            length = -RwV3dDotProduct(edge[0], edge[2])
            RwIEEEACosfMacro(sortTris[triangleNum].angle[0], length)
            length = -RwV3dDotProduct(edge[1], edge[0])
            RwIEEEACosfMacro(sortTris[triangleNum].angle[1], length)
            sortTris[triangleNum].angle[2] =
            rwPI - (sortTris[triangleNum].angle[0] + sortTris[triangleNum].angle[1])


        # clear the vertex normals for this MorphTarget
        memset(normals, 0, len(RwV3d) * numVertices)

        # distribute face normal to vertices near by
        sameTris = sortTris
        for triangleNum in range(0, numTriangles):
            scaledNormal: "RwV3d" = None

            # track beginning of runs of same material triangles
            if sortTris[triangleNum].t.matIndex != sameTris.t.matIndex:
                sameTris = sortTris[triangleNum]

            # Add the normal to all nearby vertices
            RwV3dScale(scaledNormal, sortTris[triangleNum].N, sortTris[triangleNum].angle[0])
            addtonormal(sameTris, sortTris[triangleNum], 0, scaledNormal, vertices, normals /* , texcoords */ )

            RwV3dScale(scaledNormal, sortTris[triangleNum].N, sortTris[triangleNum].angle[1])
            addtonormal(sameTris, sortTris[triangleNum], 1, scaledNormal, vertices, normals /* , texcoords */ )

            RwV3dScale(scaledNormal, sortTris[triangleNum].N, sortTris[triangleNum].angle[2])
            addtonormal(sameTris, sortTris[triangleNum], 2, scaledNormal, vertices, normals /* , texcoords */ )

        # now normalize the normals
        for vertexNum in range(0, numVertices):
            vertNormal: "RwV3d" = None

            vertNormal = normals[vertexNum]
            _rwV3dNormalize(vertNormal, vertNormal)

    # clean up
    RwFree(sortTris)

    RWRETURN(geometry)


#
# \ingroup rtworld
# \ref RtGeometryCalculateVertexNormals
# is used to calculate a normal vector for each vertex defining the
# specified geometry. The geometry must have been created with the
# rpGEOMETRYNORMALS flag so that the data array holding the vertex
# normals is available.
#
# A vertex normal is calculated by averaging the face normals of all
# connecting polygons that share the vertex, weighted by the angle of
# each polygon at the vertex. If the vertex is not shared a normal equal
# to the face normal is used. The resulting vertex normals are of unit
# length.
#
# The geometry is unlocked after the vertex normals have been
# calculated.
#
# The world plugin must be attached before using this function. The
# include file rtworld.h and the library file rtworld.lib are also
# required.
#
# \param geometry  Pointer to the geometry.
#
# \return pointer to the geometry if successful or NULL if there is an
# error.
#
# \see RpGeometryCreate
# \see RpWorldPluginAttach
RpGeometry *
def RtGeometryCalculateVertexNormals(geometry):
    RWAPIFUNCTION(RWSTRING("RtGeometryCalculateVertexNormals"))
    RWASSERT(geometry)

    #
    # Treats polygons of same material as belonging to a shading group
    # Face normals are distributed to vertices at the same
    # position iff <45 crease angle

    if not (rpGEOMETRYNORMALS & RpGeometryGetFlags(geometry)):
        RWRETURN(None)

    if geometry:
        RWASSERTISTYPE(geometry, rpGEOMETRY)

        if RpGeometryLock(geometry, rpGEOMETRYLOCKNORMALS):
            geometry = GeometryCalculateVertexNormals(geometry)

            RpGeometryUnlock(geometry)

    RWRETURN(geometry)
