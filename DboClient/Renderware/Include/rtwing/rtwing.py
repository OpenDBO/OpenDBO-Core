# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtwing/rtwing.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtwing/rtwing.c` (3469 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# \ingroup rtwing
# \page rtwingoverview RtWing Toolkit Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rtgcond.h, rtwing.h
# \li \b Libraries: rwcore, rtgcond, rtwing
#
# \subsection wingoverview Overview
#
# The functions in this toolkit implement, maintain and operate on polygons
# using a modified wing/half-edge data structure. The wing representation
# allows efficient querying (typically O(1)) and modification of geometry.
# (Internally, the geometry takes a \ref rtgcond form.)

#
# Includes

import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import math  # surely this is on PyPI
import string  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rtgcond import *  # noqa: F403 (it is fine)
from rtwing import *  # noqa: F403 (it is fine)

# NB: to maintainer, the 'value's of the edges, faces, and vertices can be
# used at will. However, the sign of the values is critical, and once a value
# drops below zero, that is a tag to say the element is no longer to be used!

#
# Defines
ALLOWCONCAVE = False /* Do not enable unless you want burnt fingers (False) */
WELDPOLYGONS = True /* Do the welding, of course (True) */
CHECKSANITY = False /* Enable for extra debugging (treat asserts as warnings) */
TESTSAFEGUARD = False /* Enable for extra debugging */
CHECKTOPOLOGY = False /* Enable for extra debugging */


INVALIDAREAFLAG = RwRealMAXVAL

WingVertexUsageList = struct WingVertexUsageList
@dataclass  # was a struct
class WingVertexUsageList:
    # This is a one-off useage - intermediate data structure for creating WEDS
    self.wingFaces: "RtWingFace" = None
    self.startLocalIndices: "RwInt32" = None
    /* i.e. 0, 1, ... */
    self.numPolygons: "RwInt32" = None

#
# Locals
wingRemoveColinearsOnTerminalEdge: "RwBool" = None
/*quo:elsewhere*/
wingRemoveColinearsOnCreasedEdge: "RwBool" = None
/*quo:elsewhere*/
wingRemoveColinearsOnContinuousEdge: "RwBool" = None
/*quo:elsewhere*/
wingInterationTag: "RwReal" = None
/* This is updated on each call to tag the operation with a unique id */

#
# Static function prototypes
def WingEdgeCandidateIdentification(wings, geometryList, id) -> "RtWingEdge": ...
def WingEdgeRemoval(theEdge) -> None: ...
def WingRemoveColinearVerticesFromWings(wings) -> None: ...
def WingAngleBetweenFaces(a, b) -> "RwReal": ...
def WingReflexTriVert(a, b, c, normal, linearSafe) -> "RwBool": ...
def WingIsAnEar(face, a, b, c, normal) -> "RwBool": ...
def WingEqualZero(val) -> "RwBool": ...
def WingRemainder(val) -> "RwReal": ...
def WingProjectUVMatch(e, wings, geometryList) -> "RwBool": ...
def WingVirtualUVMatch(geometryList, a, b) -> "RwBool": ...
def WingVirtualUVEdgeMatch(geometryList, a, b) -> "RwBool": ...
def WingFacePairAreaUVRatioMatch(geometryList, a, b) -> "RwBool": ...
def WingProliferateUVs(wingFace, offset, wings, geometryList, ammendUVs, success) -> None: ...

def WingEqualZeroTol(val, tol) -> "RwBool": ...
def WingAreaOfPolygonScaleproof(geometryList, face, spaceType, subSpaceType, useThisPerimeter, perimeter) -> "RwReal": ...
def WingSignedAreaOfTriangle(c0, c1, c2, normal) -> "RwReal": ...
def WingAngleBetweenPoints(a, b, c) -> "RwReal": ...
def WingAestheticVertexMatch(a, b) -> "RwBool": ...
def WingAestheticPolygonMatch(a, b) -> "RwBool": ...
def WingRemoveDegeneratedFace(face) -> "RwBool": ...
def WingRemoveColinearsFromEdgePair(refEdge) -> None: ...
def WingRemoveRemainingColinearsVerticesFromAll(refEdge, pass) -> None: ...
def WingRemoveSpikes(refEdge) -> None: ...

# #if(defined(WINGCHECK))  (preprocessor? i barely know her)
def WingConvex(face, linearSafe) -> "RwBool": ...
def WingContainsNoVertex(a, b, c, face) -> "RwBool": ...
def WingSanityCheck(wings) -> None: ...
def WingTopologyCheck(wings) -> None: ...
def WingAreaOfTriangle(c0, c1, c2) -> "RwReal": ...
# #endif /*(defined(WINGCHECK))*/

#
# Functions...
void: "static" = None
def WingProliferateUVs(wingFace, offset, wings, geometryList, ammendUVs, success):
    # Given a face, it traverses all faces attached to this one, and all
    # faces attached to those and so one, like the flood-fill algorithm.
    # It locally terminates when a <C2 edge is found, i.e. crease or null,
    # or when a polygon that's already been treated is found. Use of the faces
    # value field is used for this and the user should be aware that the values are
    # changed...

    # Note to self, faces' values only only used via their sign, free to use the absolute value
    edge: "RtWingEdge" = None
    RwInt32 i, j
    gcParams = RtGCondParametersGet()

    RWFUNCTION(RWSTRING("WingProliferateUVs"))

    RWASSERT(None != wingFace)
    RWASSERT(wingFace.value >= 0.0)

    # If we've not already done this face
    if wingFace.value != wingInterationTag:
        theVertex: "RtWingVertex" = None

        wingFace.value = wingInterationTag

        # Update vertices around all edges...
        edge = wingFace.edge
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            RWASSERT(edge.vertex.value >= 0.0)
            if (edge.vertex.value != wingInterationTag) and (edge.vertex.value >= 0.0):
                edge.vertex.value = wingInterationTag
                # Does so, unless it was done via a neighboring face
                if ammendUVs:
                    for i in range(0, geometryList.numUVs):
                        if (rwTEXTUREADDRESSWRAP == gcParams.textureMode[i]) and ((not geometryList.matList.materials[edge.face.polygonInfo.matIndex].texture) or (rwTEXTUREADDRESSWRAP == RwTextureGetAddressing(geometryList.matList.materials[edge.face.polygonInfo.matIndex].texture))):
                            edge.vertex.vertexInfo.texCoords[i].u += offset[i].u
                            edge.vertex.vertexInfo.texCoords[i].v += offset[i].v
                else:
                    for i in range(0, geometryList.numUVs):
                        if (rwTEXTUREADDRESSWRAP == gcParams.textureMode[i]) and ((not geometryList.matList.materials[edge.face.polygonInfo.matIndex].texture) or (rwTEXTUREADDRESSWRAP == RwTextureGetAddressing(geometryList.matList.materials[edge.face.polygonInfo.matIndex].texture))):
                            # Make sure texcoords do not breech limits!
                            if (edge.vertex.vertexInfo.texCoords[i].u + offset[i].u > gcParams.uvLimitMax) or (edge.vertex.vertexInfo.texCoords[i].u + offset[i].u < gcParams.uvLimitMin) or (edge.vertex.vertexInfo.texCoords[i].v + offset[i].v > gcParams.uvLimitMax) or (edge.vertex.vertexInfo.texCoords[i].v + offset[i].v < gcParams.uvLimitMin):
                                *success = False
            edge = edge.next
        if not (edge != wingFace.edge): break  # end of do-while

        # Do for all faces connected to vertices of polygon we've just processed
        edge = wingFace.edge
        if success:
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                theVertex = edge.vertex
                for j in range(0, geometryList.vertices[theVertex.vertexInfo.index].numBrauxIndices):
                    if geometryList.vertices[theVertex.vertexInfo.index].brauxIndices[j] != wingFace.polygonInfo.id:
                        WingProliferateUVs(wings.wingFaces[geometryList.vertices[theVertex.vertexInfo.index].brauxIndices[j]], offset, wings, geometryList, ammendUVs, success)
                edge = edge.next
            if not (edge != wingFace.edge): break  # end of do-while
    RWRETURNVOID()

#
# \ingroup rtwing
# \ref RtWingFaceForAllEdges iterates over all edges belonging to the
# given face. For each, it calls the given callback.
#
# \param wingFace a pointer to the face
# \param callBack the callback
# \param userData pointer to void for unknown-type userdata
#
# \return the face on success, otherwise NULL
#
# \see RtWingFaceForAllFaces
# \see RtWingVertexForAllEdges
# \see RtWingVertexForAllFaces
RtWingFace*
def RtWingFaceForAllEdges(wingFace, callBack, userData):
    # For all edges that define the face
    edge: "RtWingEdge" = None

    RWAPIFUNCTION(RWSTRING("RtWingFaceForAllEdges"))

    RWASSERT(None != wingFace)
    edge = wingFace.edge
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if not callBack(edge, userData):
            wingFace = None
            break
        edge = edge.next
    if not (edge != wingFace.edge): break  # end of do-while

    RWRETURN(wingFace)

#
# \ingroup rtwing
# \ref RtWingFaceForAllFaces iterates over all faces neighboring the
# given face. For each, it calls the given callback.
#
# \param wingFace a pointer to the face
# \param callBack the callback
# \param userData pointer to void for unknown-type userdata
#
# \return the face on success, otherwise NULL
#
# \see RtWingFaceForAllEdges
# \see RtWingVertexForAllEdges
# \see RtWingVertexForAllFaces
RtWingFace*
def RtWingFaceForAllFaces(wingFace, callBack, userData):
    # For all faces that are edge-touching the given face
    edge: "RtWingEdge" = None

    RWAPIFUNCTION(RWSTRING("RtWingFaceForAllFaces"))

    RWASSERT(None != wingFace)
    edge = wingFace.edge
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if (edge.neighbor) and (not callBack(edge.neighbor.face, userData)):
            wingFace = None
            break
        edge = edge.next
    if not (edge != wingFace.edge): break  # end of do-while

    RWRETURN(wingFace)

#
# \ingroup rtwing
# \ref RtWingVertexForAllEdges iterates over all edges belonging to the
# given vertex. For each, it calls the given callback.
#
# \param wingVertex a pointer to the vertex
# \param callBack the callback
# \param userData pointer to void for unknown-type userdata
#
# \return the vertex on success, otherwise NULL
#
# \see RtWingFaceForAllEdges
# \see RtWingFaceForAllFaces
# \see RtWingVertexForAllFaces
RtWingVertex*
def RtWingVertexForAllEdges(wingVertex, callBack, userData):
    # For all edges incidental to the vertex
    edge: "RtWingEdge" = None
    recycled = False
    RWAPIFUNCTION(RWSTRING("RtWingVertexForAllEdges"))

    RWASSERT(None != wingVertex)
    edge = wingVertex.edge
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if not callBack(edge, userData):
            wingVertex = None
            break
        if edge.neighborRelation != rtWINGEDGENULL:
            edge = edge.neighbor.next
        else:
            RWASSERT(not recycled)
            # We got the the end of the current cycle and met a terminal edge,
            # let's quickly sweep backwards to the start and continue
            while edge.prev.neighborRelation != rtWINGEDGENULL:
                edge = edge.prev.neighbor
            recycled = True
    if not (edge != wingVertex.edge): break  # end of do-while

    RWRETURN(wingVertex)

# #if(defined(WINGCHECK))
static RtWingEdge*
def WingChangeVertexReference(wingEdge, userData):
    pair = userData

    RWFUNCTION(RWSTRING("WingChangeVertexReference"))

    if wingEdge.prev.vertex == pair[0]:
        wingEdge.prev.vertex = pair[1]
    RWRETURN(wingEdge)
# #endif /*(defined(WINGCHECK))*/

#
# \ingroup rtwing
# \ref RtWingVertexForAllFaces iterates over all faces belonging to the
# given vertex. For each, it calls the given callback.
#
# \param wingVertex a pointer to the vertex
# \param callBack the callback
# \param userData pointer to void for unknown-type userdata
#
# \return the vertex on success, otherwise NULL
#
# \see RtWingFaceForAllEdges
# \see RtWingFaceForAllFaces
# \see RtWingVertexForAllEdges
RtWingVertex*
def RtWingVertexForAllFaces(wingVertex, callBack, userData):
    # For all faces incidental to the vertex
    edge: "RtWingEdge" = None

    RWAPIFUNCTION(RWSTRING("RtWingVertexForAllFaces"))

    RWASSERT(None != wingVertex)
    edge = wingVertex.edge
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if not callBack(edge.face, userData):
            wingVertex = None
            break
        if edge.neighborRelation != rtWINGEDGENULL:
            edge = edge.neighbor.next
        else:
            # We got the the end of the current cycle and met a terminal edge,
            # let's quickly sweep backwards to the start and continue
            while edge.prev.neighborRelation != rtWINGEDGENULL:
                edge = edge.prev.neighbor
            edge = edge.prev
    if not (edge != wingVertex.edge): break  # end of do-while

    RWRETURN(wingVertex)

RwBool: "static" = None
def WingAestheticVertexMatch(a, b):
    weldThreshold: "RwReal" = None
    normalThreshold: "RwReal" = None
    prelitThreshold: "RwReal" = None
    gcParams = RtGCondParametersGet()

    RWFUNCTION(RWSTRING("WingAestheticVertexMatch"))

    weldThreshold = gcParams.weldThreshold
    normalThreshold = gcParams.angularThreshold
    prelitThreshold = gcParams.preLitThreshold

    if not WingEqualZeroTol(a.position.x - b.position.x, weldThreshold) or not WingEqualZeroTol(a.position.y - b.position.y, weldThreshold) or not WingEqualZeroTol(a.position.z - b.position.z, weldThreshold):
        RWRETURN(False)

    if (normalThreshold >= 0.0 and (gcParams.flags & rtGCONDNORMALS)) and (not WingEqualZeroTol((RwACos(RwV3dDotProduct(a.normal, b.normal))) * 180.0/3.14159265535, normalThreshold)):
        RWRETURN(False)

    if (prelitThreshold >= 0.0 and (gcParams.flags & rtGCONDPRELIT)) and ((not WingEqualZeroTol(((a.preLitCol.red) - (b.preLitCol.red)) / 255.0, prelitThreshold)) or (not WingEqualZeroTol(((a.preLitCol.green) - (b.preLitCol.green)) / 255.0, prelitThreshold)) or (not WingEqualZeroTol(((a.preLitCol.blue) - (b.preLitCol.blue)) / 255.0, prelitThreshold)) or (not WingEqualZeroTol(((a.preLitCol.alpha) - (b.preLitCol.alpha)) / 255.0, prelitThreshold))):
        RWRETURN(False)


    RWRETURN(True)

RwBool: "static" = None
def WingAestheticPolygonMatch(a, b):
    RWFUNCTION(RWSTRING("WingAestheticPolygonMatch"))

    if a.matIndex != b.matIndex:
        RWRETURN(False)

    RWRETURN(True)

# #if(defined(WINGCHECK))
RwReal: "static" = None
def WingAreaOfTriangle(c0, c1, c2):
    area2: "RwReal" = None
    RwV3d e0, e1
    n: "RwV3d" = None

    RWFUNCTION(RWSTRING("WingAreaOfTriangle"))

    RwV3dSubMacro(e0, c1, c2)
    RwV3dSubMacro(e1, c2, c0)

    RwV3dCrossProductMacro(n, e0, e1)
    area2 = RwV3dDotProductMacro(n, n)

    RWRETURN(area2)
# #endif /*(defined(WINGCHECK))*/

RwReal: "static" = None
def WingSignedAreaOfTriangle(c0, c1, c2, normal):
    area2: "RwReal" = None
    RwV3d e0, e1, n

    RWFUNCTION(RWSTRING("WingSignedAreaOfTriangle"))

    RwV3dSubMacro(e0, c2, c0)
    RwV3dSubMacro(e1, c1, c0)

    RwV3dCrossProductMacro(n, e0, e1)
    area2 = RtGCondLength(n) / 2.0

    RtGCondNormalize(n)
    if RwV3dDotProduct(n, normal) < 0.0:
        area2 = -area2

    RWRETURN(area2)

RwReal: "static" = None
def WingAreaOfPolygonScaleproof(geometryList, face, spaceType, subSpaceType, useThisPerimeter, perimeter):
    area2 = 0.0
    j: "RwInt32" = None
    v = [None] * 3  # was RwV3d[3]
    cand = [None] * 3  # was RwReal[3]
    uv = [None] * 3  # was RwV3d[3]
    vec: "RwV3d" = None
    polygon = face.polygonInfo
    uvNormal = [0.0, 0.0, 1.0]
    idents: "RwInt32" = None

    RWFUNCTION(RWSTRING("WingAreaOfPolygonScaleproof"))


    if not useThisPerimeter and spaceType == 0:
        *perimeter = 0.0
        for j in range(1, polygon.numIndices):
            v[0] = geometryList.vertices[polygon.indices[j-1]].position
            v[1] = geometryList.vertices[polygon.indices[j]].position

            RwV3dSub(vec, v[0], v[1])
            *perimeter += RtGCondLength(vec)
    for j in range(2, polygon.numIndices):
        if spaceType == 0:
            /* 3-space */
            v[0] = geometryList.vertices[polygon.indices[0]].position
            v[1] = geometryList.vertices[polygon.indices[j-1]].position
            v[2] = geometryList.vertices[polygon.indices[j]].position

            v[0].x /= *perimeter
            v[0].y /= *perimeter
            v[0].z /= *perimeter
            v[1].x /= *perimeter
            v[1].y /= *perimeter
            v[1].z /= *perimeter
            v[2].x /= *perimeter
            v[2].y /= *perimeter
            v[2].z /= *perimeter

            area2 += WingSignedAreaOfTriangle(v[0], v[1], v[2], face.normal)
        elif spaceType == 1:
            /* uv-space */
            uv[0].x = geometryList.vertices[polygon.indices[0]].texCoords[subSpaceType].u
            uv[0].y = geometryList.vertices[polygon.indices[0]].texCoords[subSpaceType].v
            uv[0].z = 0.0
            uv[1].x = geometryList.vertices[polygon.indices[j-1]].texCoords[subSpaceType].u
            uv[1].y = geometryList.vertices[polygon.indices[j-1]].texCoords[subSpaceType].v
            uv[1].z = 0.0
            uv[2].x = geometryList.vertices[polygon.indices[j]].texCoords[subSpaceType].u
            uv[2].y = geometryList.vertices[polygon.indices[j]].texCoords[subSpaceType].v
            uv[2].z = 0.0


            # If one pair are the same and not the remainder, return invalid area; if all
            # three the same, return zero
            idents = 0
            idents += RtGCondVectorsEqual(uv[0], uv[1], GCONDZERO) ? 1 : 0
            idents += RtGCondVectorsEqual(uv[0], uv[2], GCONDZERO) ? 1 : 0
            idents += RtGCondVectorsEqual(uv[1], uv[2], GCONDZERO) ? 1 : 0
            if idents == 0:
                area2 += WingSignedAreaOfTriangle(uv[0], uv[1], uv[2], uvNormal)
            elif idents < 3:
                area2 = INVALIDAREAFLAG
        elif spaceType == 2:
            /* rgb-space */
            uv[0] = geometryList.vertices[polygon.indices[0]].position
            uv[1] = geometryList.vertices[polygon.indices[j-1]].position
            uv[2] = geometryList.vertices[polygon.indices[j]].position

            if subSpaceType == 1:
                cand[0] = geometryList.vertices[polygon.indices[0]].preLitCol.red
                cand[1] = geometryList.vertices[polygon.indices[j-1]].preLitCol.red
                cand[2] = geometryList.vertices[polygon.indices[j]].preLitCol.red
            elif subSpaceType == 2:
                cand[0] = geometryList.vertices[polygon.indices[0]].preLitCol.green
                cand[1] = geometryList.vertices[polygon.indices[j-1]].preLitCol.green
                cand[2] = geometryList.vertices[polygon.indices[j]].preLitCol.green
            elif subSpaceType == 3:
                cand[0] = geometryList.vertices[polygon.indices[0]].preLitCol.blue
                cand[1] = geometryList.vertices[polygon.indices[j-1]].preLitCol.blue
                cand[2] = geometryList.vertices[polygon.indices[j]].preLitCol.blue

            if not WingEqualZero(face.normal.x):
                uv[0].x = cand[0]
                uv[1].x = cand[1]
                uv[2].x = cand[2]
                uvNormal.x = 1.0
                uvNormal.y = 0.0
                uvNormal.z = 0.0
            elif not WingEqualZero(face.normal.y):
                uv[0].y = cand[0]
                uv[1].y = cand[1]
                uv[2].y = cand[2]
                uvNormal.x = 0.0
                uvNormal.y = 1.0
                uvNormal.z = 0.0
            else:
                uv[0].z = cand[0]
                uv[1].z = cand[1]
                uv[2].z = cand[2]
                uvNormal.x = 0.0
                uvNormal.y = 0.0
                uvNormal.z = 1.0

            area2 += WingSignedAreaOfTriangle(uv[0], uv[1], uv[2], uvNormal)
        elif spaceType == 3:
            /* normal-space */
            uv[0] = geometryList.vertices[polygon.indices[0]].position
            uv[1] = geometryList.vertices[polygon.indices[j-1]].position
            uv[2] = geometryList.vertices[polygon.indices[j]].position

            if subSpaceType == 1:
                cand[0] = geometryList.vertices[polygon.indices[0]].normal.x
                cand[1] = geometryList.vertices[polygon.indices[j-1]].normal.x
                cand[2] = geometryList.vertices[polygon.indices[j]].normal.x
            elif subSpaceType == 2:
                cand[0] = geometryList.vertices[polygon.indices[0]].normal.y
                cand[1] = geometryList.vertices[polygon.indices[j-1]].normal.y
                cand[2] = geometryList.vertices[polygon.indices[j]].normal.y
            elif subSpaceType == 3:
                cand[0] = geometryList.vertices[polygon.indices[0]].normal.z
                cand[1] = geometryList.vertices[polygon.indices[j-1]].normal.z
                cand[2] = geometryList.vertices[polygon.indices[j]].normal.z

            if not WingEqualZero(face.normal.x):
                uv[0].x = cand[0]
                uv[1].x = cand[1]
                uv[2].x = cand[2]
                uvNormal.x = 1.0
                uvNormal.y = 0.0
                uvNormal.z = 0.0
            elif not WingEqualZero(face.normal.y):
                uv[0].y = cand[0]
                uv[1].y = cand[1]
                uv[2].y = cand[2]
                uvNormal.x = 0.0
                uvNormal.y = 1.0
                uvNormal.z = 0.0
            else:
                uv[0].z = cand[0]
                uv[1].z = cand[1]
                uv[2].z = cand[2]
                uvNormal.x = 0.0
                uvNormal.y = 0.0
                uvNormal.z = 1.0

            area2 += WingSignedAreaOfTriangle(uv[0], uv[1], uv[2], uvNormal)

    RWRETURN(area2)

RwBool: "static" = None
def WingFacePairAreaUVRatioMatch(geometryList, a, b):
    aArea: "RwReal" = None
    bArea: "RwReal" = None
    perim: "RwReal" = None
    gcParams = RtGCondParametersGet()

    RWFUNCTION(RWSTRING("WingFacePairAreaUVRatioMatch"))

    # When we test values other than topological area, we must test the fields (e.g. Red)
    # individually, since we cannot garuntee that all elements will be used and
    # we might have an 'aesthetic sliver'

    # Find the area of a and the area of a in UV/prelit/normal coordinates, and present as ratio,
    # do same for b and compare

    aArea = WingAreaOfPolygonScaleproof(geometryList, a, 0, 0, False, perim)
    bArea = WingAreaOfPolygonScaleproof(geometryList, b, 0, 0, True, perim)

    if aArea == 0 or bArea == 0:
        # To small polygon to be able to calcuate right result. Z-code
        RWRETURN(False)

    if (gcParams.flags & rtGCONDTEXTURES) and gcParams.polyUVsThreshold >= 0.0:
        UVs: "RwInt32" = None
        # Assume we can use pair together
        for UVs in range(0, geometryList.numUVs):
            aUVA = WingAreaOfPolygonScaleproof(geometryList, a, 1, UVs, False, None)
            bUVA = WingAreaOfPolygonScaleproof(geometryList, b, 1, UVs, False, None)

            if (aUVA == INVALIDAREAFLAG or bUVA == INVALIDAREAFLAG) or (not ((WingEqualZero(aUVA) and WingEqualZero(bUVA)) or WingEqualZeroTol(((aArea / aUVA) / (bArea / bUVA)) - 1.0, gcParams.polyUVsThreshold))):
                RWRETURN(False)
    if (gcParams.flags & rtGCONDNORMALS) and gcParams.polyNormalsThreshold >= 0.0:
        aNormal = WingAreaOfPolygonScaleproof(geometryList, a, 3, 1, True, perim)
        bNormal = WingAreaOfPolygonScaleproof(geometryList, b, 3, 1, True, perim)
        if not ((WingEqualZero(aNormal) and WingEqualZero(bNormal)) or WingEqualZeroTol(((aArea / aNormal) / (bArea / bNormal)) - 1.0, gcParams.polyNormalsThreshold)):
            RWRETURN(False)

        aNormal = WingAreaOfPolygonScaleproof(geometryList, a, 3, 2, True, perim)
        bNormal = WingAreaOfPolygonScaleproof(geometryList, b, 3, 2, True, perim)
        if not ((WingEqualZero(aNormal) and WingEqualZero(bNormal)) or WingEqualZeroTol(((aArea / aNormal) / (bArea / bNormal)) - 1.0, gcParams.polyNormalsThreshold)):
            RWRETURN(False)

        aNormal = WingAreaOfPolygonScaleproof(geometryList, a, 3, 3, True, perim)
        bNormal = WingAreaOfPolygonScaleproof(geometryList, b, 3, 3, True, perim)
        if not ((WingEqualZero(aNormal) and WingEqualZero(bNormal)) or WingEqualZeroTol(((aArea / aNormal) / (bArea / bNormal)) - 1.0, gcParams.polyNormalsThreshold)):
            RWRETURN(False)
    if (gcParams.flags & rtGCONDPRELIT) and gcParams.polyPreLitsThreshold >= 0.0:
        aLight = WingAreaOfPolygonScaleproof(geometryList, a, 2, 1, True, perim)
        bLight = WingAreaOfPolygonScaleproof(geometryList, b, 2, 1, True, perim)
        if not ((WingEqualZero(aLight) and WingEqualZero(bLight)) or WingEqualZeroTol(((aArea / aLight) / (bArea / bLight)) - 1.0, gcParams.polyPreLitsThreshold)):
            RWRETURN(False)

        aLight = WingAreaOfPolygonScaleproof(geometryList, a, 2, 2, True, perim)
        bLight = WingAreaOfPolygonScaleproof(geometryList, b, 2, 2, True, perim)
        if not ((WingEqualZero(aLight) and WingEqualZero(bLight)) or WingEqualZeroTol(((aArea / aLight) / (bArea / bLight)) - 1.0, gcParams.polyPreLitsThreshold)):
            RWRETURN(False)

        aLight = WingAreaOfPolygonScaleproof(geometryList, a, 2, 3, True, perim)
        bLight = WingAreaOfPolygonScaleproof(geometryList, b, 2, 3, True, perim)
        if not ((WingEqualZero(aLight) and WingEqualZero(bLight)) or WingEqualZeroTol(((aArea / aLight) / (bArea / bLight)) - 1.0, gcParams.polyPreLitsThreshold)):
            RWRETURN(False)
    RWRETURN(True)

void: "static" = None
def WingVertexToPolygonCopy(geometryList, from, to):
    RwInt32 s, b
    newPolygons: "RwInt32" = None
    newNumPolygon: "RwInt32" = None

    # Copies the braux indices from one vertex to another 2> <2  becomes  0> <4

    RWFUNCTION(RWSTRING("WingVertexToPolygonCopy"))

    if from != to:
        newNumPolygon = geometryList.vertices[from].numBrauxIndices + geometryList.vertices[to].numBrauxIndices
        newPolygons = RwMalloc(len(RwInt32*) * newNumPolygon, rwID_WINGPLUGIN | rwMEMHINTDUR_EVENT)

        for s in range(0, geometryList.vertices[to].numBrauxIndices):
            newPolygons[s] = geometryList.vertices[to].brauxIndices[s]
        while True:  # was: for(b = 0; s < newNumPolygon; b++, s++)  TODO(snake): figure out what this loop does
            newPolygons[s] = geometryList.vertices[from].brauxIndices[b]
        RwFree(geometryList.vertices[to].brauxIndices)
        geometryList.vertices[to].brauxIndices = newPolygons
        geometryList.vertices[to].numBrauxIndices = newNumPolygon

        RwFree(geometryList.vertices[from].brauxIndices)
        geometryList.vertices[from].brauxIndices = None
        geometryList.vertices[from].numBrauxIndices = 0

    RWRETURNVOID()

#
# \ingroup rtwing
# \ref RtWingMatchUVsAndPromoteContinuity attempts to turn (aesthetically)
# creased edges into contiguous ones by UV-translation. It is called via
# RtWingEdgeDecimation to improve decimation.
#
# \param wings a pointer to the occupied winged edge data structure
# \param geometryList a pointer to the list of geometry
#
# \see RtWingEdgeDecimation
void
def RtWingMatchUVsAndPromoteContinuity(wings, geometryList):
    RwInt32 i, q, p, pairs
    e: "RtWingEdge" = None
    cand: "RtWingEdge" = None
    gcParams = RtGCondParametersGet()

    RWAPIFUNCTION(RWSTRING("RtWingMatchUVsAndPromoteContinuity"))

    # We need to use the braux part of the data structure for
    # the proliferation of UVs: For each vertex - store indices
    # of all polygons that use it.

    # Note, since edges are tested this will not shoot itself in
    # the foot by connecting a pair of faces and then determining
    # it cannot connect any more, because if one pair fails, the other
    # usually succeeds. It might fail however because a different order
    # imposed might lead to potential concavities and these are avoided.
    _rtGCondCreateVertexPolygonReference(geometryList, None)


    for i in range(0, wings.wingEdgesSize):
        for pairs in range(0, 2):
            if pairs == 0:
                e = &(wings.wingEdges[i])
            else:
                e = &(wings.wingEdges[i])
                if e.neighborRelation != 0:
                    e = e.neighbor
                else:
                    break
            if e.value < 0:
                pass  # TODO(snake): port the rest of this
                # Already tagged as deleted
            elif e.neighborRelation != rtWINGEDGECONTINUOUS:
                # Anything that IS rtWINGEDGECONTINUOUS already has matching UVs by definition, atm
                # we enter here and process things that should be rtWINGEDGECONTINUOUS but were
                # not classified such because of UV (not topological) discontinuity
                # First though, we need to add edge validation where neighbors are 'creased' according to virtual remapper
                # but are actually coplanar and didn't get matched because uv's mismatch - this
                # could be because of an integer offset (highly polygon dependent) that could not
                # be calculated at the time
                if e.neighborRelation == rtWINGEDGECREASE and WingAngleBetweenFaces(e.face, e.neighbor.face) < gcParams.polyNormalsThreshold:
                    if (WingAestheticVertexMatch(e.vertex.vertexInfo, e.neighbor.prev.vertex.vertexInfo)) and (WingAestheticVertexMatch(e.prev.vertex.vertexInfo, e.neighbor.vertex.vertexInfo)) and (WingAestheticPolygonMatch(e.face.polygonInfo, e.neighbor.face.polygonInfo)) and (WingVirtualUVMatch(geometryList, e.vertex.vertexInfo, e.neighbor.prev.vertex.vertexInfo)) and (WingVirtualUVMatch(geometryList, e.prev.vertex.vertexInfo, e.neighbor.vertex.vertexInfo)) and (WingVirtualUVEdgeMatch(geometryList, e, e.neighbor)) and (geometryList.numUVs == 0 or WingFacePairAreaUVRatioMatch(geometryList, e.face, e.neighbor.face)):
                        pair = [None] * 2  # was RtWingVertex[2]
                        cand = e

                        # Just merge the edges, do not decimate on this go...
                        RWASSERT(cand.neighborRelation == rtWINGEDGECREASE and cand.neighbor.neighborRelation == rtWINGEDGECREASE)
                        # CRITICAL: Project UVs on e->face to e->neighbor->face s.t. tilings are preserved
                        if WingProjectUVMatch(cand, wings, geometryList):

                            # make sure nothing references the now called duplicated vertices

                            pair[0] = cand.neighbor.vertex
                            /* from */
                            pair[1] = cand.prev.vertex
                            /* to */


                            if pair[0] != pair[1]:
                                pair[0].value = -22.1
                                /* Unreferenced dups */
                                # RtWingVertexForAllEdges(pair[0],
                                # WingChangeVertexReference, (void*)pair);
                                # Z-code...
                                for p in range(0, pair[0].vertexInfo.numBrauxIndices):
                                    theFace = &(wings.wingFaces[pair[0].vertexInfo.brauxIndices[p]])
                                    theEdge = theFace.edge
                                    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                                        if theEdge.vertex == pair[0]:
                                            theEdge.vertex = pair[1]
                                            RtWingUpdateInternalRepresentation( theFace, theEdge, theEdge.vertex)
                                        theEdge = theEdge.next
                                    if not (theEdge != theFace.edge): break  # end of do-while
                                if TESTSAFEGUARD:
                                    for q in range(0, wings.wingEdgesSize):
                                        if wings.wingEdges[q].vertex == pair[0]:
                                            RWASSERT(False)
                            # Need to copy list from pair[0] to pair[1] in wvp
                            WingVertexToPolygonCopy(geometryList, pair[0].vertexInfo.index, pair[1].vertexInfo.index)

                            pair[0] = cand.neighbor.prev.vertex
                            /* from */
                            pair[1] = cand.vertex
                            /* to */


                            if pair[0] != pair[1]:
                                pair[0].value = -22.2
                                /* Unreferenced dups */
                                # RtWingVertexForAllEdges(pair[0],
                                # WingChangeVertexReference, (void*)pair);
                                # Z-code...
                                for p in range(0, pair[0].vertexInfo.numBrauxIndices):
                                    theFace = &(wings.wingFaces[pair[0].vertexInfo.brauxIndices[p]])
                                    theEdge = theFace.edge
                                    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                                        if theEdge.vertex == pair[0]:
                                            theEdge.vertex = pair[1]
                                            RtWingUpdateInternalRepresentation( theFace, theEdge, theEdge.vertex)
                                        theEdge = theEdge.next
                                    if not (theEdge != theFace.edge): break  # end of do-while

                                if TESTSAFEGUARD:
                                    for q in range(0, wings.wingEdgesSize):
                                        if wings.wingEdges[q].vertex == pair[0]:
                                            RWASSERT(False)
                            # Need to copy list from pair[0] to pair[1] in wvp
                            WingVertexToPolygonCopy(geometryList, pair[0].vertexInfo.index, pair[1].vertexInfo.index)


                            # Z-code
                            #
                            # cand->vertex = cand->neighbor->prev->vertex;
                            # cand->prev->vertex = cand->neighbor->vertex;
                            if cand.vertex != cand.neighbor.prev.vertex or cand.prev.vertex != cand.neighbor.vertex:
                                RWASSERT(False)


                            cand.neighborRelation = rtWINGEDGECONTINUOUS
                            cand.neighbor.neighborRelation = rtWINGEDGECONTINUOUS

    _rtGCondDestroyVertexPolygonReference(geometryList)

    RWRETURNVOID()


#
# \ingroup rtwing
# \ref RtWingEdgeDecimation performs a sophisticated edge decimation algorithm
# to reduced triangles into fewer, larger polygons, removing colinears and coplanars.
#
# \note The geometry must have been fixed and filtered before this stage is
# called, as slivers and other special-case geometry can lead to improper
# decimation, and in worst-cases, non-terminating loops.
#
# \param wings a pointer to the occupied winged edge data structure
# \param geometryList a pointer to the list of geometry
#
# \see RtWingPartitionPolygon
# \see RtGCondRemoveCollapsedFacesAndUnusedVertices
# \see RtGCondCullZeroAreaPolygons
# \see RtGCondRemapVertices
# \see RtGCondLimitUVs
void
def RtWingEdgeDecimation(wings, geometryList):
    i = 0
    cand: "RtWingEdge" = None
    id = 0
    pass: "RwInt32" = None
    gcParams = RtGCondParametersGet()

    RWAPIFUNCTION(RWSTRING("RtWingEdgeDecimation"))


    RWASSERT(wings.wingEdgesSize > 0)
    # #if (CHECKTOPOLOGY)
    WingTopologyCheck(wings)
    # #endif
    # #if (CHECKSANITY)
    WingSanityCheck(wings)
    # #endif

    # This is equally, or even more important than WingEdgeRemoval itself,
    # poor welding will result if this does not happen!
    wingInterationTag = 1.0
    for pass in range(0, gcParams.decimationPasses):
        RtWingMatchUVsAndPromoteContinuity(wings, geometryList)

    # #if (CHECKSANITY)
    WingSanityCheck(wings)
    # #endif
    # #if (CHECKTOPOLOGY)
    WingTopologyCheck(wings)
    # #endif
    if WELDPOLYGONS:
        # Set-up colinear removal mode
        # wingRemoveColinearsOnCreasedEdge - can be done later,
        # doing it now limits our options for welding
        if gcParams.decimationMode == rtWINGEDGEDECIMATIONFEW:
            wingRemoveColinearsOnCreasedEdge = False
            wingRemoveColinearsOnTerminalEdge = True
            wingRemoveColinearsOnContinuousEdge = True
            # We fix colinears in creased edges later
        else:
            /* rtWINGEDGEDECIMATIONSMALL */
            wingRemoveColinearsOnCreasedEdge = False
            wingRemoveColinearsOnTerminalEdge = False
            wingRemoveColinearsOnContinuousEdge = True
            # We do non-continuous edges later
        # Edge decimation - NB All wings info preserved, but marked
        for pass in range(0, gcParams.decimationPasses):
            id = 0

            while 1:
                i += 1
                cand = WingEdgeCandidateIdentification(wings, geometryList, id)
                # To enhance: After first identification, just reidentify the edges that
                # have been affected, then use proper evaluation, not b&w
                if cand:
                    WingEdgeRemoval(cand)

                    # There are many special cases that can occur as a result
                    # of WingEdgeRemoval. We should be careful when removing
                    # those special case, so that functions that do that,
                    # don't affect each other. So order of these functions is
                    # very important

                    # Remove colinear points left behind the two edges removed.
                    WingRemoveColinearsFromEdgePair(cand)
                    WingRemoveColinearsFromEdgePair(cand.neighbor)

                    # Remove degenerated faces that can occure as a result of
                    # WingRemoveColinearsFromEdgePair. See function comments.
                    WingRemoveDegeneratedFace(cand.face)
                    WingRemoveDegeneratedFace(cand.neighbor.face)

                    # Remove spikes. This function is independant from
                    # WingRemoveColinearsFromEdgePair and WingRemoveDegeneratedFace
                    # and it will just exit if any of the points, left behind the
                    # two edges removed, was already removed.
                    WingRemoveSpikes(cand)
                    WingRemoveSpikes(cand.neighbor)

                else:
                    break
                # #if (CHECKSANITY)
                WingSanityCheck(wings)
                # #endif
    # #if (CHECKSANITY)
    WingSanityCheck(wings)
    # #endif
    # #if (CHECKTOPOLOGY)
    WingTopologyCheck(wings)
    # #endif

    # As a final post-process, remove any remaining colinears from creased edges
    if gcParams.decimationMode == rtWINGEDGEDECIMATIONFEW:
        wingRemoveColinearsOnCreasedEdge = True
        WingRemoveColinearVerticesFromWings(wings)
    else:
        /* rtWINGEDGEDECIMATIONSMALL */
        p: "RwInt32" = None
        for p in range(0, gcParams.decimationPasses):
            for i in range(0, wings.wingVerticesSize):
                if wings.wingVertices[i].value >= 0.0:
                    wings.wingVertices[i].value = 0.0
            for i in range(0, wings.wingEdgesSize):
                if wings.wingEdges[i].value >= 0.0:
                    WingRemoveRemainingColinearsVerticesFromAll(wings.wingEdges[i], 0)
            while True:  # was: for(i = 0; i < wings->wingEdgesSize; i += (p == 0 ? 2 : 1))  TODO(snake): figure out what this loop does
                if wings.wingEdges[i].value >= 0.0:
                    WingRemoveRemainingColinearsVerticesFromAll(wings.wingEdges[i], 1)


    # #if (CHECKSANITY)
    WingSanityCheck(wings)
    # #endif
    # #if (CHECKTOPOLOGY)
    WingTopologyCheck(wings)
    # #endif

    RWRETURNVOID()

#
# \ingroup rtwing
# \ref RtWingReallocateWingEdges allocate an extra number of edges to the wings.
# In doing so, it may shift the base pointer, since the list is contiguous.
#
# \param wings a pointer to the occupied winged edge data structure
# \param extraEdges the number of extra edges to be allocated
#
# \returns a pointer to the wingedEdges.
#
# \see RtWingReallocateWingFaces
# \see RtWingReallocateWingVertices
RtWingEdge*
def RtWingReallocateWingEdges(wings, extraEdges):
    RwInt32 gcondBaseOld, gcondBaseNew, gcondBaseShift
    i: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RtWingReallocateWingEdges"))

    gcondBaseOld = wings.wingEdges
    wings.wingEdges = RwRealloc(wings.wingEdges, len(RtWingEdge) * (wings.wingEdgesSize + extraEdges), rwID_WINGPLUGIN | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)
    gcondBaseNew = wings.wingEdges
    gcondBaseShift = gcondBaseNew - gcondBaseOld
    if gcondBaseShift != 0:
        for i in range(0, wings.wingEdgesSize):
            if wings.wingEdges[i].next:
                wings.wingEdges[i].next =
                ((wings.wingEdges[i].next) + gcondBaseShift)
            if wings.wingEdges[i].prev:
                wings.wingEdges[i].prev =
                ((wings.wingEdges[i].prev) + gcondBaseShift)
            if wings.wingEdges[i].neighbor:
                wings.wingEdges[i].neighbor =
                ((wings.wingEdges[i].neighbor) + gcondBaseShift)
        for i in range(0, wings.wingVerticesSize):
            if wings.wingVertices[i].edge:
                wings.wingVertices[i].edge =
                ((wings.wingVertices[i].edge) + gcondBaseShift)
        for i in range(0, wings.wingFacesSize):
            if wings.wingFaces[i].edge:
                wings.wingFaces[i].edge =
                ((wings.wingFaces[i].edge) + gcondBaseShift)
    # Initialize new ones
    for i in range(wings.wingEdgesSize, wings.wingEdgesSize + extraEdges):
        wings.wingEdges[i].value = -1.0
        wings.wingEdges[i].face = None
        wings.wingEdges[i].vertex = None
        wings.wingEdges[i].neighbor = None
        wings.wingEdges[i].prev = None
        wings.wingEdges[i].next = None
        wings.wingEdges[i].neighborRelation = 0
    wings.wingEdgesSize += extraEdges


    RWRETURN(wings.wingEdges)

#
# \ingroup rtwing
# \ref RtWingReallocateWingVertices allocate an extra number of vertices to the wings.
# It also allocates extra vertices in the geometryList.
# In doing so, it may shift the base pointer, since the list is contiguous.
#
# \param wings a pointer to the occupied winged edge data structure
# \param geometryList a pointer to the list of geometry
# \param extraVertices the number of extra vertices to be allocated
#
# \returns a pointer to the wingedEdges, NULL if it fails.
#
# \see RtWingReallocateWingFaces
# \see RtWingReallocateWingEdges
RtWingVertex*
def RtWingReallocateWingVertices(wings, geometryList, extraVertices):
    RwInt32 gcondBaseOld, gcondBaseNew, gcondBaseShift
    RwInt32 i, newNumber

    RWAPIFUNCTION(RWSTRING("RtWingReallocateWingVertices"))

    # Reallocate wing vertices and readdress them from wing edge
    gcondBaseOld = wings.wingVertices
    wings.wingVertices = RwRealloc(wings.wingVertices, len(RtWingVertex) * (wings.wingVerticesSize + extraVertices), rwID_WINGPLUGIN | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)
    if wings.wingVertices == None:
        # Out of memory.
        RWRETURN(None)

    gcondBaseNew = wings.wingVertices
    gcondBaseShift = gcondBaseNew - gcondBaseOld
    if gcondBaseShift != 0:
        for i in range(0, wings.wingEdgesSize):
            wings.wingEdges[i].vertex =
            ((wings.wingEdges[i].vertex) + gcondBaseShift)
    # Initialize new ones
    for i in range(wings.wingVerticesSize, wings.wingVerticesSize + extraVertices):
        wings.wingVertices[i].value = -1.0
    wings.wingVerticesSize += extraVertices


    # Reallocate internal vertices, and readdress them from the wings
    gcondBaseOld = geometryList.vertices
    newNumber = geometryList.numVertices + extraVertices

    if not RtGCondReallocateVertices(geometryList, newNumber):
        # Out of memory.
        RwFree(wings.wingVertices)
        RWRETURN(None)

    gcondBaseNew = geometryList.vertices
    gcondBaseShift = gcondBaseNew - gcondBaseOld

    if gcondBaseShift != 0:
        for i in range(0, wings.wingVerticesSize):
            wings.wingVertices[i].vertexInfo =
            (gcondBaseNew + len(RtGCondVertex) * i)

    RWRETURN(wings.wingVertices)

#
# \ingroup rtwing
# \ref RtWingReallocateWingFaces allocate an extra number of faces to the wings.
# It also allocates extra polygons in the geometryList.
# In doing so, it may shift the base pointer, since the list is contiguous.
#
# \param wings a pointer to the occupied winged edge data structure
# \param geometryList a pointer to the list of geometry
# \param extraFaces the number of extra faces to be allocated
#
# \returns a pointer to the wingedEdges
#
# \see RtWingReallocateWingVertices
# \see RtWingReallocateWingEdges
RtWingFace*
def RtWingReallocateWingFaces(wings, geometryList, extraFaces):
    RwInt32 gcondBaseOld, gcondBaseNew, gcondBaseShift
    RwInt32 wingBaseOld, wingBaseNew, wingBaseShift
    RwInt32 i, newNumber

    RWAPIFUNCTION(RWSTRING("RtWingReallocateWingFaces"))


    # Reallocate wing faces and readdress them from wing edge
    wingBaseOld = wings.wingFaces
    wings.wingFaces = RwRealloc(wings.wingFaces, len(RtWingFace) * (wings.wingFacesSize + extraFaces), rwID_WINGPLUGIN | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)
    wingBaseNew = wings.wingFaces
    wingBaseShift = wingBaseNew - wingBaseOld
    if wingBaseShift != 0:
        for i in range(0, wings.wingEdgesSize):
            if wings.wingEdges[i].face:
                wings.wingEdges[i].face =
                ((wings.wingEdges[i].face) + wingBaseShift)
    # Initialize new ones
    for i in range(wings.wingFacesSize, wings.wingFacesSize + extraFaces):
        wings.wingFaces[i].value = -1.0
        wings.wingFaces[i].edge = None
    wings.wingFacesSize += extraFaces



    # Reallocate internal polygons, and readdress them from the wings
    gcondBaseOld = geometryList.polygons
    newNumber = geometryList.numPolygons + extraFaces

    RtGCondReallocatePolygons(geometryList, newNumber)

    gcondBaseNew = geometryList.polygons
    gcondBaseShift = gcondBaseNew - gcondBaseOld

    if gcondBaseShift != 0:
        for i in range(0, wings.wingFacesSize):
            if wings.wingFaces[i].polygonInfo:
                wings.wingFaces[i].polygonInfo =
                (gcondBaseNew + len(RtGCondPolygon) * i)
    for i in range(geometryList.numPolygons - extraFaces, geometryList.numPolygons):
        wings.wingFaces[i].polygonInfo.numIndices = 0
        wings.wingFaces[i].polygonInfo.matIndex = 0xFFFF
        wings.wingFaces[i].polygonInfo.indices = None

    RWRETURN(wings.wingFaces)

#
# \ingroup rtwing
# \ref RtWingConvexPartitioning partitions every polygon into
# triangles.
#
# \note It is a critial assumption that the wings have enough unused edges
# and faces, identified by negative value fields, to store the addition
# geometry!
#
# \param wings a pointer to the occupied winged edge data structure
# \param geometryList a pointer to the list of geometry
# \param how one of \ref rtWINGEDGEPARTITIONFAN, \ref rtWINGEDGEPARTITIONTACK,
# \ref rtWINGEDGEPARTITIONEAR, specifying whether partitioning is done
# by fanning, tacking, or by progressive 'ear' partitioning. This is
# a platform-specific preference.
#
# \see RtWingPartitionPolygon
void
def RtWingConvexPartitioning(wings, geometryList, how):
    i: "RwInt32" = None
    inputSize = wings.wingFacesSize

    RWAPIFUNCTION(RWSTRING("RtWingConvexPartitioning"))
    # Approach:
    # For each polygon >3 vertices
    # For each edge, traverse until a reflex angle is met, t1
    # For each each, traverse backwards until a reflex angle is met, t2
    # Repeat with remanent
    #

    for i in range(0, inputSize):
        if wings.wingFaces[i].value >= 0.0:
            ctr = 0
            RtWingPartitionPolygon(wings, wings.wingFaces[i], geometryList, how, ctr)
    RWRETURNVOID()


#
# \ingroup rtwing
# \ref RtWingPartitionPolygon partitions a polygon into
# triangles.
#
# \note It is a critial assumption that the wings have enough unused edges
# and faces, identified by negative value fields, to store the addition
# geometry!
#
# \param wings a pointer to the occupied winged edge data structure
# \param face a pointer to the face to be partitioned
# \param geometryList a pointer to the list of geometry
# \param how one of \ref rtWINGEDGEPARTITIONFAN, \ref rtWINGEDGEPARTITIONTACK,
# \ref rtWINGEDGEPARTITIONEAR, specifying whether partitioning is done
# by fanning, tacking, or by progressive 'ear' partitioning. This is
# a platform-specific preference.
# \param ctr an iteration counter that can be used to alter the effects of the
# partitioning approaches. Default zero.
#
# \see RtWingConvexPartitioning
void
def RtWingPartitionPolygon(wings, face, geometryList, how, ctr):
    fwdEdge = None
    normal: "RwV3d" = None

    temp: "RtWingEdge" = None
    newEdge: "RtWingEdge" = None
    newEdgeNeighbor: "RtWingEdge" = None
    startEdge: "RtWingEdge" = None
    newFace: "RtWingFace" = None
    newWingEdgeIndex: "RwInt32" = None
    newWingFaceIndex: "RwInt32" = None
    newWingEdgeNeighborIndex: "RwInt32" = None
    earFound: "RwBool" = None
    bestAngle = 1000.0
    testAngle: "RwReal" = None
    bestEdge = None
    chunk = 100
    gcParams = RtGCondParametersGet()

    # Go around the polygon, cutting off (concave-linked) ears until centre is convex
    RWAPIFUNCTION(RWSTRING("RtWingPartitionPolygon"))

    if face.polygonInfo.numIndices > 3:
        # GET NEW SPACE READY...
        # Find slots tagged as empty for the new geometry...
        for newWingEdgeIndex in range(0, wings.wingEdgesSize):
            if wings.wingEdges[newWingEdgeIndex].value < 0:
                break

        if newWingEdgeIndex == wings.wingEdgesSize:
            # If we failed to find an empty slot, allocate more space - a 'chunk' for efficiency
            RtWingReallocateWingEdges(wings, chunk)
        RWASSERT (newWingEdgeIndex != wings.wingEdgesSize);/* Make sure we found an empty slot */
        wings.wingEdges[newWingEdgeIndex].value = 44.44



        for newWingEdgeNeighborIndex in range(newWingEdgeIndex, wings.wingEdgesSize):
            if wings.wingEdges[newWingEdgeNeighborIndex].value < 0:
                break

        if newWingEdgeNeighborIndex == wings.wingEdgesSize:
            # If we failed to find an empty slot, allocate more space - a 'chunk' for efficiency
            RtWingReallocateWingEdges(wings, chunk)
        RWASSERT (newWingEdgeNeighborIndex != wings.wingEdgesSize);/* Make sure we found an empty slot */
        wings.wingEdges[newWingEdgeNeighborIndex].value = 44.44

        for newWingFaceIndex in range(0, wings.wingFacesSize):
            if wings.wingFaces[newWingFaceIndex].value < 0:
                break

        if newWingFaceIndex == wings.wingFacesSize:
            # If we failed to find an empty slot, allocate more space - a 'chunk' for efficiency
            orig = (wings.wingFaces)
            shift = (RtWingReallocateWingFaces(wings, geometryList, chunk)) - orig

            face = ((face) + shift)
        RWASSERT (newWingFaceIndex != wings.wingFacesSize);/* Make sure we found an empty slot */
        wings.wingFaces[newWingFaceIndex].value = 44.44



        # FIND THE BEST NEW EDGES AND FACES...
        earFound = False

        normal = face.normal

        if how == rtWINGEDGEPARTITIONEAR:
            fwdEdge = face.edge
        elif how == rtWINGEDGEPARTITIONFAN:
            fwdEdge = face.edge.prev
        elif how == rtWINGEDGEPARTITIONTACK:
            if ctr % 2 == 0:
                fwdEdge = face.edge.prev
            else:
                fwdEdge = face.edge.prev.prev
        startEdge = fwdEdge
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if /*concave req WingReflexTriVert(fwdEdge.prev.vertex.vertexInfo.position, fwdEdge.vertex.vertexInfo.position, fwdEdge.next.vertex.vertexInfo.position, normal) and */ WingIsAnEar(face, fwdEdge.vertex, fwdEdge.next.vertex, fwdEdge.next.next.vertex, normal) and ( (not RtGCondColinearVertices(fwdEdge.prev.prev.vertex.vertexInfo.position, fwdEdge.prev.vertex.vertexInfo.position, fwdEdge.vertex.vertexInfo.position, False, gcParams.polyNormalsThreshold)) or (not RtGCondColinearVertices(fwdEdge.next.next.vertex.vertexInfo.position, fwdEdge.prev.vertex.vertexInfo.position, fwdEdge.vertex.vertexInfo.position, False, gcParams.polyNormalsThreshold)) ):
                earFound = True

                if ctr != 0:
                    bestEdge = fwdEdge
                    break
                else:
                    testAngle = WingAngleBetweenPoints(fwdEdge.vertex.vertexInfo.position, fwdEdge.next.vertex.vertexInfo.position, fwdEdge.next.next.vertex.vertexInfo.position)
                    if testAngle + 0.001 < bestAngle:
                        bestAngle = testAngle
                        bestEdge = fwdEdge

            fwdEdge = fwdEdge.next
        if not (fwdEdge != startEdge): break  # end of do-while



        # DO ALL THE RECALCULATIONS...
        if not earFound or bestEdge == None:
            # disable for concave req.
            earFound = True
            fwdEdge = startEdge
        else:
            fwdEdge = bestEdge
        if earFound:
            # We have at least one PAIR


            # Create new geometry into empty slots
            newEdge = &(wings.wingEdges[newWingEdgeIndex])
            newEdgeNeighbor = &(wings.wingEdges[newWingEdgeNeighborIndex])
            newFace = &(wings.wingFaces[newWingFaceIndex])
            newFace.value = 1.0
            newFace.polygonInfo.id = newWingFaceIndex
            newFace.polygonInfo.matIndex = face.polygonInfo.matIndex
            newFace.polygonInfo.pUserData = face.polygonInfo.pUserData
            newFace.normal = face.normal
            #
            # RtWingCopyElements(face, newFace);
            # RtWingCopyElements(RtWingFace* from, RtWingFace* to)
            # {
            #
            # }
            # Set up edge->vertex pointers
            newEdge.vertex = fwdEdge.vertex
            newEdgeNeighbor.vertex = fwdEdge.next.next.vertex

            # Direct new edges
            newEdgeNeighbor.next = fwdEdge.next.next.next
            newEdgeNeighbor.prev = fwdEdge
            newEdge.next = fwdEdge.next
            newEdge.prev = fwdEdge.next.next

            newEdgeNeighbor.prev.next = newEdgeNeighbor
            newEdgeNeighbor.next.prev = newEdgeNeighbor
            newEdge.prev.next = newEdge
            newEdge.next.prev = newEdge

            # Update the rest
            # !!
            newEdge.face = newFace
            newEdgeNeighbor.face = newEdgeNeighbor.next.face
            # edge->neighbor
            newEdge.neighbor = newEdgeNeighbor
            newEdgeNeighbor.neighbor = newEdge
            newEdge.neighborRelation = rtWINGEDGECONTINUOUS
            newEdgeNeighbor.neighborRelation = rtWINGEDGECONTINUOUS
            # face->edge
            newEdgeNeighbor.face.edge = newEdgeNeighbor
            newEdge.face.edge = newEdge

            # Now update it internally, so that there is one convex polygon and the rest
            #
            #
            #
            if GCUserDataCallBacks.splitPolygonUserdata:
                GCUserDataCallBacks.splitPolygonUserdata(newFace.polygonInfo.pUserData, face.polygonInfo.pUserData)
            temp = newEdge

            # If we free the indices, we can remove the polygon with a post filter
            if temp.face.polygonInfo.numIndices:
                RtGCondFreeIndices(temp.face.polygonInfo)
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                # redo internal
                temp.face = newEdge.face
                RWASSERT(temp.face == newFace)
                RtGCondReallocateIndices(temp.face.polygonInfo, temp.face.polygonInfo.numIndices + 1)
                temp.face.polygonInfo.indices[temp.face.polygonInfo.numIndices - 1] =
                temp.vertex.vertexInfo.index

                temp = temp.next
            if not (temp != newEdge): break  # end of do-while
            RWASSERT(temp.face.polygonInfo.numIndices >= 3)

            # If we free the indices, we can remove the polygon with a post filter
            if newEdgeNeighbor.face.polygonInfo:
                RtGCondFreeIndices(newEdgeNeighbor.face.polygonInfo)

            newEdgeNeighbor.face.polygonInfo.indices = None
            temp = newEdgeNeighbor
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                temp.face = newEdgeNeighbor.face
                # redo internal
                if temp.face.polygonInfo.numIndices != 0:
                    RtGCondReallocateIndices(temp.face.polygonInfo, temp.face.polygonInfo.numIndices + 1)
                else:
                    RtGCondAllocateIndices(temp.face.polygonInfo, temp.face.polygonInfo.numIndices + 1)
                temp.face.polygonInfo.indices[temp.face.polygonInfo.numIndices - 1] =
                temp.vertex.vertexInfo.index

                temp = temp.next
            if not (temp != newEdgeNeighbor): break  # end of do-while
            RWASSERT(temp.face.polygonInfo.numIndices >= 3)

            RWASSERT(newFace.edge.next.next.next == newFace.edge); /* check IsTriangle */

            # RWASSERT(WingConvex(face, TRUE));
            # RWASSERT(WingConvex(newFace, TRUE));

            # Call the function again with the remanent
            if newEdgeNeighbor.face.polygonInfo.numIndices > 3:
                RtWingPartitionPolygon(wings, newEdgeNeighbor.face, geometryList, how, ctr += 1)
    RWRETURNVOID()

RwBool: "static" = None
def WingVirtualUVMatch(geometryList, a, b):
    i: "RwInt32" = None
    gcParams = RtGCondParametersGet()

    RWFUNCTION(RWSTRING("WingVirtualUVMatch"))


    for i in range(0, geometryList.numUVs):
        if gcParams.textureMode[i] == rwTEXTUREADDRESSWRAP:
            if not (WingEqualZero(WingRemainder(a.texCoords[i].u) - WingRemainder(b.texCoords[i].u))):
                RWRETURN(False)
            if not (WingEqualZero(WingRemainder(a.texCoords[i].v) - WingRemainder(b.texCoords[i].v))):
                RWRETURN(False)
        else:
            if not (WingEqualZero((a.texCoords[i].u) - (b.texCoords[i].u))):
                RWRETURN(False)
            if not (WingEqualZero((a.texCoords[i].v) - (b.texCoords[i].v))):
                RWRETURN(False)
    RWRETURN(True)

RwBool: "static" = None
def WingVirtualUVEdgeMatch(geometryList, a, b):
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("WingVirtualUVEdgeMatch"))

    for i in range(0, geometryList.numUVs):
        if not WingEqualZero((a.prev.vertex.vertexInfo.texCoords[i].u - a.vertex.vertexInfo.texCoords[i].u) - (b.vertex.vertexInfo.texCoords[i].u - b.prev.vertex.vertexInfo.texCoords[i].u)):
            RWRETURN(False)
        if not WingEqualZero((a.prev.vertex.vertexInfo.texCoords[i].v - a.vertex.vertexInfo.texCoords[i].v) - (b.vertex.vertexInfo.texCoords[i].v - b.prev.vertex.vertexInfo.texCoords[i].v)):
            RWRETURN(False)
    RWRETURN(True)

RwBool: "static" = None
def WingProjectUVMatch(e, wings, geometryList):
    # E.g...
    # ...___1,1 0,1/________1,1               ...___1,1 1,1/________2,1
    # /|S|            /|                      /|S|            /|
    # |A|             |                       |A|             |
    # e|M|e->n         |       ->             e|M|e->n         |
    # |E|             |                       |E|             |
    # |E|/            |                       |E|/            |
    # ...__\1,0 0,0________\1,0               ...__\1,0 1,0________\2,0
    #
    # assert that neighbor is topologically identical
    i: "RwInt32" = None
    offset = [None] * rwMAXTEXTURECOORDS  # was RwTexCoords[rwMAXTEXTURECOORDS]
    success = True
    silly = 2 << 15
    gcParams = RtGCondParametersGet()

    RWFUNCTION(RWSTRING("WingProjectUVMatch"))


    if (e.vertex.vertexInfo.texCoords[0].u > silly and e.neighbor.vertex.vertexInfo.texCoords[0].u > silly) or (e.vertex.vertexInfo.texCoords[0].u < -silly and e.neighbor.vertex.vertexInfo.texCoords[0].u < -silly):
        # UV's are already garbage!
        RWRETURN(True)

    for i in range(0, geometryList.numUVs):
        if (rwTEXTUREADDRESSWRAP == gcParams.textureMode[i]) and ((not geometryList.matList.materials[e.face.polygonInfo.matIndex].texture) or (rwTEXTUREADDRESSWRAP == RwTextureGetAddressing(geometryList.matList.materials[e.face.polygonInfo.matIndex].texture))):
            # Find the offset, in the example it is 1,0
            offset[i].u = e.prev.vertex.vertexInfo.texCoords[i].u -
            e.neighbor.vertex.vertexInfo.texCoords[i].u
            offset[i].v = e.prev.vertex.vertexInfo.texCoords[i].v -
            e.neighbor.vertex.vertexInfo.texCoords[i].v
        else:
            # Not used, but helps bug watching
            offset[i].u = 0.0
            offset[i].v = 0.0
    # Now proliferate changes (We need to increment next door poly, and then
    # all C2 polygons attached to it) - note, first call is dry run to see
    # if we can do it without UV's exceeding limits
    WingProliferateUVs(e.neighbor.face, offset, wings, geometryList, False, success)
    if success:
        wingInterationTag += 1.0
        WingProliferateUVs(e.neighbor.face, offset, wings, geometryList, True, success)
        RWASSERT(success)
    wingInterationTag += 1.0

    RWRETURN(success)

static RtWingEdge*
def WingEdgeCandidateIdentification(wings, geometryList, id):

    e: "RtWingEdge" = None
    i: "RwInt32" = None
    best = 0.0
    candidate = None
    gcParams = RtGCondParametersGet()

    RWFUNCTION(RWSTRING("WingEdgeCandidateIdentification"))

    for i in range(*id, wings.wingEdgesSize):
        e = &(wings.wingEdges[i])
        if e.value < 0:
            pass  # TODO(snake): port the rest of this
            # Already tagged as deleted
        elif e.neighborRelation != rtWINGEDGECONTINUOUS:
            # We remove creases and terminal edge colinears later, but these affect the
            # silhouette so are not candidates for removal.
            e.value = 0.0
        elif (e.neighbor == e.next) or (e.neighbor == e.prev):
            # An isolated edge, spike. We'll remove it.
            e.value = 1.0
        else:
            # Quick evaluation, all polygons must be in the same plane
            if (e.face != e.neighbor.face /* Z-code */) and WingAngleBetweenFaces(e.face, e.neighbor.face) < gcParams.polyNormalsThreshold:
                if (e.face == e.neighbor.face) and (e.next != e.neighbor) and (e.prev != e.neighbor):
                    # i.e. if either side of edge is the same face, but it's not a redandant inner edge
                    # Cannot remove this edge, because it is the split in a 2-d torus, if we connected
                    # it, the inner and outer circumferences would be disjoint leading to two opposite
                    # facing solid inner parts - and we don't want that now do we?
                    e.value = 0.0
                else:
                    enteringEdge: "RtWingEdge" = None
                    /* To make sure none of the two potential concavities are introduced */
                    leavingEdge: "RtWingEdge" = None

                    enteringEdge = e
                    while enteringEdge.prev == enteringEdge.neighbor.next.neighbor:
                        # Only gets here if the edge is part of a colinear edge
                        #
                        # |              |
                        # \--e--+-nxt--/
                        # /-nbr-+------\
                        # |              |
                        enteringEdge = enteringEdge.prev

                        # Check if we didn't get into a loop.
                        if enteringEdge == e:
                            break
                    leavingEdge = e
                    while leavingEdge.next == leavingEdge.neighbor.prev.neighbor:
                        # Only gets here if the edge is part of a colinear edge
                        leavingEdge = leavingEdge.next

                        # Check if we didn't get into a loop.
                        if leavingEdge == e:
                            break

                    # For now, we'll only remove edges that preserve convexity: to enhance
                    if (ALLOWCONCAVE) or ((not WingReflexTriVert(enteringEdge.prev.prev.vertex.vertexInfo.position, enteringEdge.prev.vertex.vertexInfo.position, enteringEdge.neighbor.next.vertex.vertexInfo.position, e.face.normal, True)) and (not WingReflexTriVert(leavingEdge.neighbor.prev.prev.vertex.vertexInfo.position, leavingEdge.neighbor.prev.vertex.vertexInfo.position, leavingEdge.next.vertex.vertexInfo.position, e.face.normal, True))):
                        if WingFacePairAreaUVRatioMatch(geometryList, e.face, e.neighbor.face):
                            RWASSERT(e.face.polygonInfo.matIndex == e.neighbor.face.polygonInfo.matIndex)
                            if (WingAestheticVertexMatch(e.vertex.vertexInfo, e.neighbor.prev.vertex.vertexInfo)) and (WingAestheticVertexMatch(e.prev.vertex.vertexInfo, e.neighbor.vertex.vertexInfo)) and (WingAestheticPolygonMatch(e.face.polygonInfo, e.neighbor.face.polygonInfo)):
                                e.value = 1.0
                            else:
                                e.value = 0.0
                        else:
                            e.value = 0.0
                    else:
                        e.value = 0.0
            else:
                e.value = 0.0
        if e.value > best:
            candidate = e
            best = e.value
            *id = i
            break
            /* Z-code: To enhance */

    RWRETURN(candidate)

# Removes an edge pair. The way it removes an edge pair is by just welding
# the two vertices on the top and the bottom. So in case of a quad grid,
# +----++----+      +----+----+
# |    ||    |  ->  |         |    +/++ for C0/C1 edges
# +----++----+      +----+----+
# it'll all be nice, but in case the pair is just a part of a chain of pairs
# in other words if pairs of edges before or after these ones are neighbors,
# +----++----+      +----++----+
# |    ||    |      |          |
# +    ++    +  ->  +    ++    +
# |    ||    |      |    ||    |   +/++ for C0/C1 edges
# +----++----+      +----++----+
# then it will leave spikes.
#
# Note: WingEdgeRemoval just removes a given edge. It doesn't do any
# checking if the face will still be valid after the removal. For example,
# After removing this edge pair, the polygon will not be valid anymore.
# +----++----+
# |          |
# +    ++    +
# |    ||    |
# +    ++    +
# |  ->||    |     +/++ for C0/C1 edges
# +----++----+
# Garding against that is currenlty responsibility of the
# WingEdgeCandidateIdentification function.
void: "static" = None
def WingEdgeRemoval(theEdge):
    RtWingEdge *tempEdge, *theNeighbor

    RWFUNCTION(RWSTRING("WingEdgeRemoval"))

    RWASSERT(theEdge.neighbor)

    theNeighbor = theEdge.neighbor

    # It's an isolated spike. Removal of spikes is a bit different.
    if (theNeighbor == theEdge.next) or (theNeighbor == theEdge.prev):
        enteringEdge: "RtWingEdge" = None

        # Find the entering edge
        if theNeighbor == theEdge.next:
            enteringEdge = theEdge
        else:
            enteringEdge = theNeighbor

        # Update loop of edges.
        enteringEdge.prev.next = enteringEdge.next.next
        enteringEdge.next.next.prev = enteringEdge.prev

        # Update the face, in case it referenced that edge.
        enteringEdge.face.edge = enteringEdge.prev

        # Update the vertex.
        enteringEdge.prev.vertex.edge = enteringEdge.next.next

        # Tag things as deleted.
        enteringEdge.value = -12.0
        enteringEdge.next.value = -12.0
        enteringEdge.vertex.value = -12.0

        # Update the face and internal rep...
        RtWingUpdateInternalRepresentation(enteringEdge.face, enteringEdge.prev, enteringEdge.prev.vertex)

        RWRETURNVOID()

    # Update loop of edges, minus edge in middle
    theEdge.prev.next = theNeighbor.next
    theNeighbor.next.prev = theEdge.prev
    theEdge.next.prev = theNeighbor.prev
    theNeighbor.prev.next = theEdge.next

    # Update the faces. No need to update theNeighbor->face
    # since if different it'll be deleted.
    theEdge.face.edge = theEdge.next

    # Update the vertices. Assert if the ones we need were deleted.
    RWASSERT((theEdge.prev.vertex.value >= 0) and (theNeighbor.prev.vertex.value >= 0))
    theEdge.prev.vertex.edge = theNeighbor.next
    theNeighbor.prev.vertex.edge = theEdge.next

    # Tag things so we do not use them again
    theNeighbor.value = -13.1
    theEdge.value = -13.2

    # There are more vertices to delete in case this was a crease edge.
    if theEdge.neighborRelation == rtWINGEDGECREASE:
        theEdge.vertex.value = -13.3
        theNeighbor.vertex.value = -13.4

    # If the faces were different, delete the second one.
    if theNeighbor.face != theEdge.face:
        theNeighbor.face.value = -1.07
        RtGCondReallocateIndices(theNeighbor.face.polygonInfo, 0)

    # Update all the edges to point to the same face.
    tempEdge = theEdge.next
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        tempEdge.face = theEdge.face
        tempEdge = tempEdge.next
    if not (tempEdge != theEdge.next): break  # end of do-while

    # Update the face and internal rep...
    RtWingUpdateInternalRepresentation(theEdge.face, theEdge.next, theEdge.next.vertex)

    # Pedantic asserts
    # RWASSERT(edge->face->polygonInfo->numIndices >= 3);
    # RWASSERT(WingConvex(edge->face, TRUE));

    RWRETURNVOID()

RwReal: "static" = None
def WingAngleBetweenPoints(a, b, c):
    RwV3d e1, e2

    RWFUNCTION(RWSTRING("WingAngleBetweenPoints"))

    e1.x = a.x - b.x
    e1.y = a.y - b.y
    e1.z = a.z - b.z

    e2.x = b.x - c.x
    e2.y = b.y - c.y
    e2.z = b.z - c.z

    RtGCondNormalize(e1)
    RtGCondNormalize(e2)

    RWRETURN(RwV3dDotProduct(e1, e2))

RwV3d: "static" = None
def WingFindNormal(geometryList, poly):
    # Assumes convex, designed for triangles
    norm: "RwV3d" = None
    a = &geometryList.vertices[poly.indices[0]].position
    b = &geometryList.vertices[poly.indices[1]].position
    c = &geometryList.vertices[poly.indices[2]].position
    RwV3d e1, e2

    RWFUNCTION(RWSTRING("WingFindNormal"))

    RWASSERT((a != b) and (b != c) and (c != a))

    e1.x = a.x - b.x
    e1.y = a.y - b.y
    e1.z = a.z - b.z

    e2.x = b.x - c.x
    e2.y = b.y - c.y
    e2.z = b.z - c.z

    RtGCondNormalize(e1)
    RtGCondNormalize(e2)
    RwV3dCrossProduct(norm, e1, e2)
    RtGCondNormalize(norm)
    # norm.x = 0;norm.y = 1.0;norm.z = 0;
    RWRETURN(norm)

#
# \ingroup rtwing
# \ref RtWingDestroy destroy the winged edge representation.
#
# \param wings a pointer to the unoccupied winged edge data structure
void
def RtWingDestroy(wings):
    RWAPIFUNCTION(RWSTRING("RtWingDestroy"))

    RwFree(wings.wingEdges)
    wings.wingEdges = None
    wings.wingEdgesSize = 0

    RwFree(wings.wingFaces)
    wings.wingFaces = None
    wings.wingFacesSize = 0

    RwFree(wings.wingVertices)
    wings.wingVertices = None
    wings.wingVerticesSize = 0

    RWRETURNVOID()

#
# \ingroup rtwing
# \ref RtWingCreate takes a geometry list and turns it into a winged
# edge representation. The wings hold connectivity information as well
# as pointers to the original data in the geometry list.
#
# \note Any operation on the wing edge representation actions the
# original data to be concurrently updated to reflect modification in
# the wing relations!
#
# \param wings a pointer to the unoccupied winged edge data structure
# \param geometryList a pointer to the list of geometry
#
# \return TRUE is it successful, FALSE otherwise
RwBool
def RtWingCreate(wings, geometryList):
    RwInt32 i, j, w, fi, wingEdgeCount, *vRemapper
    p: "RtWingFace" = None
    gcParams = RtGCondParametersGet()
    vertexUsageList: "WingVertexUsageList" = None

    RWAPIFUNCTION(RWSTRING("RtWingCreate"))

    wings.wingFacesSize = geometryList.numPolygons
    wings.wingVerticesSize = geometryList.numVertices
    wings.wingEdgesSize = 0

    # PART 1: O(n) Assign references to polys and verts, and create edges for each poly.
    wings.wingFaces = RwMalloc(len(RtWingFace) * wings.wingFacesSize, rwID_WINGPLUGIN | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)
    if wings.wingFaces == None:
        RWRETURN(False)

    wingEdgeCount = 0
    for i in range(0, wings.wingFacesSize):
        wings.wingFaces[i].polygonInfo = geometryList.polygons[i]
        /* face.info */
        wings.wingFaces[i].normal = WingFindNormal(geometryList, wings.wingFaces[i].polygonInfo)
        wings.wingFaces[i].value = 0.0
        wings.wingFaces[i].edge = None
        /* These are assigned later */

        wingEdgeCount += geometryList.polygons[i].numIndices

    wings.wingVertices = RwMalloc(len(RtWingVertex) * wings.wingVerticesSize, rwID_WINGPLUGIN | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)
    if wings.wingVertices == None:
        RWRETURN(False)

    for i in range(0, wings.wingVerticesSize):
        wings.wingVertices[i].vertexInfo = geometryList.vertices[i]
        /* vertex.info */
        wings.wingVertices[i].value = 0.0
        wings.wingVertices[i].edge = None
        /* These are assigned later */

    # No edges will be shared per se with the half edge structure
    wings.wingEdges = RwMalloc(len(RtWingEdge) * wingEdgeCount, rwID_WINGPLUGIN | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)
    if wings.wingEdges == None:
        RWRETURN(False)

    # Initialize the edges
    for i in range(0, wings.wingEdgesSize):
        wings.wingEdges[i].neighbor = None
        wings.wingEdges[i].neighborRelation = 0
        wings.wingEdges[i].vertex = None
        wings.wingEdges[i].face = None
        wings.wingEdges[i].next = None
        wings.wingEdges[i].prev = None
        wings.wingEdges[i].value = -1

    w = 0
    fi = 0
    for i in range(0, wings.wingFacesSize):
        numIndices = wings.wingFaces[i].polygonInfo.numIndices

        # make face point to an edge
        wings.wingFaces[i].edge = &(wings.wingEdges[w])

        for j in range(0, numIndices):
            # CREATING EDGES
            wings.wingEdgesSize += 1

            wings.wingEdges[w].vertex = &(wings.wingVertices[wings.wingFaces[i].polygonInfo.indices[j]])
            wings.wingEdges[w].neighbor = None
            wings.wingEdges[w].neighborRelation = rtWINGEDGENULL
            wings.wingEdges[w].face = &(wings.wingFaces[i])
            wings.wingEdges[w].next = (j != numIndices - 1) ? &(wings.wingEdges[w + 1]) : &(wings.wingEdges[w - j])
            wings.wingEdges[w].prev = (j != 0) ? &(wings.wingEdges[w - 1]) : &(wings.wingEdges[w + (numIndices - 1)])
            wings.wingEdges[w].vertex.edge = wings.wingEdges[w].next
            /* guarantee the vertex.edge points away */

            wings.wingEdges[w].vertex.value = 0.0
            wings.wingEdges[w].value = fi += 1
            wings.wingEdges[w].face.value = 0.0
            w += 1

    # PART 2: O(n log n) Create lookups ready to check for relationships.
    # Cater for two neighbouring triangles with distinct edges. vRemapper
    # will just map verts 4 to vert 4 if it's not welded with anyone, or
    # to vertex 1, if it's welded with vertex 1. ref: virtual remapper
    vRemapper = RtGCondWeldVerticesPipelineNode(geometryList, gcParams.weldThreshold, -1, -1, -1, /* positional only */ True, True, True, False)

    vertexUsageList = (WingVertexUsageList*)
    RwMalloc(len(WingVertexUsageList) * wings.wingVerticesSize, rwID_WINGPLUGIN | rwMEMHINTDUR_FUNCTION)
    if vertexUsageList == None:
        RWRETURN(False)

    # For every vertex (v) of RtGCondGeometry store a list of polygons
    # that use it in element v. You may have cases when the
    # gcParams->weldThreshold is very high, that two verts of the same
    # face map to one vertex (degenerated triangle) But we'll put the
    # same face multiple times in the vertexUsageList[i].wingFaces
    # because both vertices have different local indices, and we need
    # then in the next part when we create edge-pair relationships.
    for i in range(0, wings.wingVerticesSize):
        # Initialize it
        vertexUsageList[i].wingFaces = None
        vertexUsageList[i].numPolygons = 0
        vertexUsageList[i].startLocalIndices = None

    # first figure how big each array will be
    p = wings.wingFaces
    for i in range(0, wings.wingFacesSize):
        for j in range(0, p.polygonInfo.numIndices):
            vulIndex = vRemapper[p.polygonInfo.indices[j]]
            vertexUsageList[vulIndex].numPolygons += 1
        p += 1

    # then allocate them
    for i in range(0, wings.wingVerticesSize):
        numPolygons = vertexUsageList[i].numPolygons

        vertexUsageList[i].wingFaces = RwMalloc(len(RtWingFace*) * numPolygons, rwID_WINGPLUGIN | rwMEMHINTDUR_FUNCTION)
        vertexUsageList[i].startLocalIndices = RwMalloc(len(RwInt32) * numPolygons, rwID_WINGPLUGIN | rwMEMHINTDUR_FUNCTION)

        vertexUsageList[i].numPolygons = 0

    # then populate each array (we're gauranteed not to overflow)
    p = wings.wingFaces
    for i in range(0, wings.wingFacesSize):
        for j in range(0, p.polygonInfo.numIndices):
            vulIndex = vRemapper[p.polygonInfo.indices[j]]
            numPolygons = vertexUsageList[vulIndex].numPolygons

            vertexUsageList[vulIndex].wingFaces[numPolygons] = p
            vertexUsageList[vulIndex].startLocalIndices[numPolygons] = j
            vertexUsageList[vulIndex].numPolygons += 1
        p += 1

    # PART 3: O(n) Create edge-pair relationships...
    for i in range(0, wings.wingVerticesSize):
        # For every polygon (P) in each list
        for j in range(0, vertexUsageList[i].numPolygons):
            jx: "RwInt32" = None
            polyP: "RtWingFace" = None
            polyQ: "RtWingFace" = None
            tempP: "RtWingEdge" = None
            tempQ: "RtWingEdge" = None

            # Compare P against the rest of the polygons, Q
            for jx in range(j+1, vertexUsageList[i].numPolygons):
                RwInt32 pIndexPO, qIndexPO, pIndexMO, qIndexMO
                pIndex = vertexUsageList[i].startLocalIndices[j]
                qIndex = vertexUsageList[i].startLocalIndices[jx]

                polyP = vertexUsageList[i].wingFaces[j]
                polyQ = vertexUsageList[i].wingFaces[jx]

                # See the comment in the previous big for loop. We'll have
                # this case when the gcParams->weldThreshold is high enough
                # so two or more vertices of the same face, end up
                # mapping to the same remapped vertex.
                if polyP == polyQ:
                    continue

                pIndexPO = pIndex + 1
                if pIndexPO >= polyP.polygonInfo.numIndices:
                    pIndexPO = 0
                pIndexMO = pIndex - 1
                if pIndexMO == -1:
                    pIndexMO = polyP.polygonInfo.numIndices-1
                qIndexPO = qIndex + 1
                if qIndexPO >= polyQ.polygonInfo.numIndices:
                    qIndexPO = 0
                qIndexMO = qIndex - 1
                if qIndexMO == -1:
                    qIndexMO = polyQ.polygonInfo.numIndices-1

                RWASSERT(vRemapper[polyP.polygonInfo.indices[pIndex]] == vRemapper[polyQ.polygonInfo.indices[qIndex]])

                # Ideally we should have 'or' this with the same clause but using
                # pIndexPO and qIndexMO. Here we test only prevP and nextQ verts
                # but not the nextP and prevQ. It will still work, because, for
                # two edges to be neighbors, it takes two vertices to be shared,
                # so in here we always go prevP, and for one of the verts it'll
                # get the right edge.
                if (vRemapper[polyP.polygonInfo.indices[pIndexMO]] == vRemapper[polyQ.polygonInfo.indices[qIndexPO]]):
                    RwInt32 ii, qTarget
                    # one edge from P matches one edge from vul[jx] and is directed opposite

                    # We need to find the correct edges on P and Q...
                    tempP = polyP.edge
                    for ii in range(0, pIndex):
                        tempP = tempP.next

                    tempQ = polyQ.edge
                    qTarget = qIndex + 1
                    while qTarget >= polyQ.polygonInfo.numIndices:
                        qTarget -= polyQ.polygonInfo.numIndices
                    for ii in range(0, qTarget):
                        tempQ = tempQ.next

                    # Edge pair: update the edge pair to reference each other. NB These
                    # might not be NULL and could have been assigned earlier
                    # this shows that the object is non-manifold+ where an edge
                    # has more than TWO faces attached.
                    if (tempP.neighbor == None) and (tempQ.neighbor == None):
                        tempP.neighbor = tempQ
                        tempQ.neighbor = tempP
                        # RWASSERT(polyP->polygonInfo->matIndex == polyQ->polygonInfo->matIndex);

                        tempP.neighborRelation = ((polyP.polygonInfo.indices[pIndex] == polyQ.polygonInfo.indices[qIndex]) and (polyP.polygonInfo.indices[pIndexMO] == polyQ.polygonInfo.indices[qIndexPO])) ? rtWINGEDGECONTINUOUS : rtWINGEDGECREASE
                        tempQ.neighborRelation = tempP.neighborRelation
    RwFree(vRemapper)
    vRemapper = None

    for i in range(0, wings.wingVerticesSize):
        if vertexUsageList[i].wingFaces:
            RwFree(vertexUsageList[i].wingFaces)
            vertexUsageList[i].wingFaces = None
        if vertexUsageList[i].startLocalIndices:
            RwFree(vertexUsageList[i].startLocalIndices)
            vertexUsageList[i].startLocalIndices = None
    RwFree(vertexUsageList)
    vertexUsageList = None

    RWRETURN(True)

#
# \ingroup rtwing
# \ref RtWingUpdateInternalRepresentation recalculates the internal geometry
# (RtGCondPolygon) after edges have been reordered. It should be called after
# any modification to a face, to maintain a valid internal representation.
#
# \param face A pointer to the face.
# \param edge A pointer an edge of the face, this will be the first edge
# in the internal representation.
# \param vertex A pointer to a vertex of the face, usually face->vertex.
void
def RtWingUpdateInternalRepresentation(face, edge, vertex):
    num = 0, i
    temp: "RtWingEdge" = None

    RWAPIFUNCTION(RWSTRING("RtWingUpdateInternalRepresentation"))

    # Currently this function expects edge give to be an existing edge, not the one
    # that was just removed. Also a vertex given should be edge->vertex. These
    # limitation should probably be removed and the function should take just the
    # first two parameters Z-code
    temp = edge
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        num += 1
        temp = temp.next
    if not (temp.value >= 0 and temp.vertex != vertex): break  # end of do-while

    RtGCondReallocateIndices(face.polygonInfo, num)
    face.polygonInfo.numIndices = num

    temp = edge
    for i in range(0, num):
        face.polygonInfo.indices[i] = temp.vertex.vertexInfo.index
        temp = temp.next

    RWRETURNVOID()

void: "static" = None
def WingRemoveColinearVerticesFromWings(wings):
    vert: "RtWingVertex" = None
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("WingRemoveColinearVerticesFromWings"))

    for i in range(0, wings.wingVerticesSize):
        vert = &(wings.wingVertices[i]); /* the i'th vertex */

        WingRemoveColinearsFromEdgePair(vert.edge)
    RWRETURNVOID()

RwInt32: "static" = None
def WingCountColinearBackAndForthOfEdge(edge):
    forwardCount = 0
    backwardCount = 0
    cand: "RtWingEdge" = None
    gcParams = RtGCondParametersGet()

    RWFUNCTION(RWSTRING("WingCountColinearBackAndForthOfEdge"))

    cand = edge
    while RtGCondColinearVertices(cand.prev.vertex.vertexInfo.position, cand.vertex.vertexInfo.position, cand.next.vertex.vertexInfo.position, True, gcParams.polyNormalsThreshold):
        forwardCount += 1
        cand = cand.next

    cand = edge
    while RtGCondColinearVertices(cand.prev.prev.vertex.vertexInfo.position, cand.prev.vertex.vertexInfo.position, cand.vertex.vertexInfo.position, True, gcParams.polyNormalsThreshold):
        backwardCount += 1
        cand = cand.prev

    RWRETURN(forwardCount + backwardCount)

# Removes a degenerated face. A face is degenerated if it has two vertices. We'll
# cover just a clean case where face has two vertices and two edges, but not the
# cases with one vert or just one edge.
#
# One way a degenerated face can appear is when in this case:
# +
# /|\
# - -
# inner edge is removed and then the top vertex is removed as being colinear
# within the trashold provided.
RwBool: "static" = None
def WingRemoveDegeneratedFace(face):
    RtWingEdge *e1, *e2

    RWFUNCTION(RWSTRING("WingRemoveDegeneratedFace"))

    # Return if not a degenerated face, if a face has
    # only one edge or if it has more then two edges
    if (face.polygonInfo.numIndices != 2) or (face.edge == face.edge.next) or (face.edge != face.edge.next.next):
        RWRETURN(False)

    # Delete the polygon
    RtGCondReallocateIndices(face.polygonInfo, 0)

    # Tag inner edges as deleted.
    face.edge.value = -14.0
    face.edge.next.value = -14.0

    # These edges should survive and the inner ones should be removed.
    e1 = face.edge.neighbor
    e2 = face.edge.next.neighbor

    # Update the neighbors. We'll just remove the two inner ones
    if e1 != None:
        e1.neighbor = e2
        if e1.neighbor == None:
            e1.neighborRelation = rtWINGEDGENULL
    if e2 != None:
        e2.neighbor = e1
        if e2.neighbor == None:
            e2.neighborRelation = rtWINGEDGENULL

    # If both edges exist, update the neighbor relationship.
    # If both were smooth, we'll leave them that way, if one
    # was crease we'll make them both. There is possibility
    # that they've  both been crease but could become smooth
    # now, but it's probably extreme case and it's unclear
    # if we should really remove an edge from there.
    if e1 != None and e2 != None:
        if (e1.neighborRelation == rtWINGEDGECREASE) or (e2.neighborRelation == rtWINGEDGECREASE):
            e1.neighborRelation = rtWINGEDGECREASE
            e2.neighborRelation = rtWINGEDGECREASE

    RWRETURN(True)


void
def WingRemoveSpikes(refEdge):
    # The case we are considering here is:
    # +<---++<---------+
    # |     .<-refEdge |
    # +    ++          +
    # |    ||          |
    # +    ++          +
    # |    ||          |   +/++ for C0/C1 edges
    # +--->++--------->+
    edge: "RtWingEdge" = None

    RWFUNCTION(RWSTRING("WingRemoveSpikes"))

    # First spike candidate.
    edge = refEdge.next
    if edge == None:
        RWRETURNVOID()

    # Remove as many spikes as possible.
    while edge == edge.prev.neighbor:
        # If the vertex was already removed as a result of
        # previous functions that handle special cases, exit.
        # This shouldn't happen, but if it does, it'll be in
        # the first iteration.
        if edge.prev.vertex.value < 0.0:
            RWRETURNVOID()

        # Remove the edge pair.
        WingEdgeRemoval(edge)

        # Iterate to the next spike candidate.
        edge = edge.next

    # Update the face and internal rep, if we made any changes.
    if edge != refEdge.next:
        RtWingUpdateInternalRepresentation(edge.face, edge, edge.vertex)

    RWRETURNVOID()

void
def WingRemoveColinearsFromEdgePair(refEdge):
    # (The ref edge is not of the tripple) - it was removed
    # and is no longer part of the wing edge data structure
    # edge  prev
    # +<----+<----+
    # |     . <-  |
    # +---->+---->+   . is where refEdge stood
    vert = refEdge.prev.vertex
    startVertex: "RtWingVertex" = None
    RwV3d v1, v2, v3
    edge = vert.edge
    prev = vert.edge.prev
    face = vert.edge.face
    gcParams = RtGCondParametersGet()

    RWFUNCTION(RWSTRING("WingRemoveColinearsFromEdgePair"))

    # Exit if the edge was deleted or the face has only three verts.
    if (refEdge.value < 0) or (face.polygonInfo.numIndices <= 3):
        RWRETURNVOID()

    v1 = prev.prev.vertex.vertexInfo.position
    v2 = vert.vertexInfo.position
    v3 = edge.vertex.vertexInfo.position

    if not RtGCondColinearVertices(v1, v2, v3, True, gcParams.polyNormalsThreshold):
        RWRETURNVOID()

    # We'll enter her if both edges are not smooth and if
    # (the edge is terminal) or (neighbor->next is terminal) or
    # (they are circular +=+=+) Z-code
    if (prev.neighborRelation != rtWINGEDGECONTINUOUS) and (edge.neighborRelation != rtWINGEDGECONTINUOUS) and (edge.neighborRelation == rtWINGEDGENULL or edge.neighbor.next.neighborRelation == rtWINGEDGENULL or edge.neighbor.next.neighbor.next == edge):
        # Terminal or crease
        # Second line of if statement checks for one-edge emission
        creased = ((prev.neighborRelation == rtWINGEDGECREASE) and (edge.neighborRelation == rtWINGEDGECREASE))

        if not creased and wingRemoveColinearsOnTerminalEdge:
            # Tag
            vert.value = -2.1
            vert.edge.value = -3.1
            # Make the updates
            edge.prev.vertex = edge.vertex
            edge.next.prev = edge.prev
            edge.prev.next = edge.next

            if face.edge == edge:
                face.edge = edge.next

            startVertex = edge.vertex
            RtWingUpdateInternalRepresentation(face, edge, startVertex)
        elif creased and wingRemoveColinearsOnCreasedEdge:
            # So both edges have neighbors and they are creased.
            edge2 = vert.edge.neighbor.next
            prev2 = edge2.prev
            face2 = edge2.face
            pair: "RwInt32" = None

            RWASSERT(vert.edge.neighbor.neighbor == vert.edge)
            RWASSERT(vert.edge.next.prev == vert.edge)
            RWASSERT(vert.edge.prev.next == vert.edge)
            RWASSERT((prev.neighbor.neighborRelation == rtWINGEDGECREASE) and (edge.neighbor.neighborRelation == rtWINGEDGECREASE))

            v1 = edge2.prev.prev.vertex.vertexInfo.position
            v2 = edge2.prev.vertex.vertexInfo.position
            v3 = edge2.vertex.vertexInfo.position
            if RtGCondColinearVertices(v1, v2, v3, True, gcParams.polyNormalsThreshold):
                /* Z-code */
                # Tag
                vert.value = -2.1
                vert.edge.value = -3.1
                # Make the updates
                edge.prev.vertex = edge.vertex
                edge.next.prev = edge.prev
                edge.prev.next = edge.next

                edge2.prev.vertex.value = -2.1
                edge2.prev.vertex.edge.value = -3.1
                edge2.prev.vertex = edge2.vertex
                edge2.next.prev = edge2.prev
                edge2.prev.next = edge2.next

                if face.edge == edge:
                    face.edge = edge.next

                if face2.edge == edge2:
                    face2.edge = edge2.next

                for pair in range(0, 2):
                    if pair == 0:
                        startVertex = edge.vertex
                    else:
                        edge = edge2
                        prev = prev2
                        face = face2
                        startVertex = edge.vertex
                    RtWingUpdateInternalRepresentation(face, edge, startVertex)
    elif (wingRemoveColinearsOnContinuousEdge) and (prev.neighborRelation == rtWINGEDGECONTINUOUS) and (edge.neighborRelation == rtWINGEDGECONTINUOUS) and (edge.neighbor.next.neighbor != None) and (edge.neighbor.next.neighbor.next == edge):
        # This is the most common case +=+=+ Both edges
        # are smooth and neighbors are conected too.
        nedge: "RtWingEdge" = None
        pairs: "RwInt32" = None

        edge = vert.edge
        nedge = edge.neighbor.next

        # Tag
        vert.value = -2.15
        /* remove later */
        edge.value = -3.15
        edge.neighbor.next.value = -4.15

        # Make the updates
        edge.prev.vertex = edge.vertex
        edge.neighbor.vertex = nedge.vertex
        edge.next.prev = edge.prev
        edge.neighbor.next = nedge.next
        edge.prev.next = edge.next
        nedge.next.prev = edge.neighbor
        edge.prev.neighbor = edge.neighbor
        edge.neighbor.neighbor = edge.prev
        #
        # if (vert->edge->neighbor->neighbor->value <= 0)
        # {
        # vert->edge->neighbor->neighbor = vert->edge->next
        # }
        if face.edge == vert.edge:
            face.edge = edge.next
        if nedge.face.edge == nedge:
            nedge.face.edge = nedge.next
        for pairs in range(0, 2):
            if pairs == 0:
                edge = vert.edge
                face = edge.face
                startVertex = edge.vertex
            else:
                edge = vert.edge.neighbor
                face = edge.face
                startVertex = edge.vertex
            RtWingUpdateInternalRepresentation(face, edge, startVertex)
    RWRETURNVOID()

void
def WingRemoveRemainingColinearsVerticesFromAll(refEdge, pass):
    # Here ref edge is +--R->--+------+
    RwV3d v1, v2, v3
    vert = refEdge.vertex
    startVertex: "RtWingVertex" = None
    face = refEdge.face
    gcParams = RtGCondParametersGet()

    RWFUNCTION(RWSTRING("WingRemoveRemainingColinearsVerticesFromAll"))

    v1 = refEdge.prev.vertex.vertexInfo.position
    v2 = vert.vertexInfo.position
    v3 = refEdge.next.vertex.vertexInfo.position

    if not RtGCondColinearVertices(v1, v2, v3, True, gcParams.polyNormalsThreshold):
        RWRETURNVOID()
    if (refEdge.neighborRelation != rtWINGEDGECONTINUOUS) and (refEdge.next.neighborRelation != rtWINGEDGECONTINUOUS) and (refEdge.neighborRelation == rtWINGEDGENULL or refEdge.neighbor.next.neighborRelation == rtWINGEDGENULL or refEdge.neighbor.next.neighbor.next == refEdge):
        creased = ((refEdge.neighborRelation == rtWINGEDGECREASE) and (refEdge.next.neighborRelation == rtWINGEDGECREASE))

        if pass == 0:
            if creased:
                vert.value = 7.0
            else:
                vert.value = 5.0
        else:
            # Special check for potential tri-fan of slivers, e.g. * - DNR
            # 0------5-------5*----0
            # |                    |
            # |                    |
            # |                    |
            # 0--7--7--0--0--0--0--0
            # |  |  |  | /   |   \ |
            temp: "RtWingEdge" = None
            terminalCount = 0, creaseCount = 0, ridgeCount = 0, thisCount, thatCount
            preserveThis = False, preserveThat = False

            terminalCount = 0
            creaseCount = 0
            ridgeCount = 0
            temp = refEdge
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                if temp.vertex.value == 5.0:
                    terminalCount += 1
                elif temp.vertex.value == 7.0:
                    creaseCount += 1
                else:
                    ridgeCount += 1
                temp = temp.next
            if not (temp != refEdge): break  # end of do-while
            thisCount = WingCountColinearBackAndForthOfEdge(refEdge)
            preserveThis = (thisCount/*terminalCount*/ < creaseCount + ridgeCount - 4 - thisCount)

            if creased:
                terminalCount = 0
                creaseCount = 0
                ridgeCount = 0

                temp = refEdge.neighbor
                if temp.value < 0.0:
                    RWRETURNVOID()

                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    if temp.vertex.value == 5.0:
                        terminalCount += 1
                    elif temp.vertex.value == 7.0:
                        creaseCount += 1
                    else:
                        ridgeCount += 1
                    temp = temp.next
                if not (temp != refEdge.neighbor): break  # end of do-while
                thatCount = WingCountColinearBackAndForthOfEdge(refEdge.neighbor)
                preserveThat = (thatCount/*terminalCount*/ < creaseCount + ridgeCount - 4 - thatCount)

            if preserveThis or preserveThat:
                # To do: Need better evaluation here!
                RWRETURNVOID()

            if not creased:
                # Tag
                vert.value = -5.0
                refEdge.value = -5.0
                # Make the updates
                refEdge.next.prev = refEdge.prev
                refEdge.prev.next = refEdge.next

                if face.edge == refEdge:
                    face.edge = refEdge.next

                startVertex = refEdge.next.vertex
                RtWingUpdateInternalRepresentation(face, refEdge.next, startVertex)
            elif creased:
                edge2 = refEdge.neighbor
                pair: "RwInt32" = None

                RWASSERT(refEdge.neighbor.neighbor == refEdge)
                RWASSERT(refEdge.next.prev == refEdge)
                RWASSERT(refEdge.prev.next == refEdge)

                v1 = edge2.prev.prev.vertex.vertexInfo.position
                v2 = edge2.prev.vertex.vertexInfo.position
                v3 = edge2.vertex.vertexInfo.position
                if RtGCondColinearVertices(v1, v2, v3, True, gcParams.polyNormalsThreshold):
                    /* Z-code */
                    # Tag
                    refEdge.vertex.value = -6.0
                    refEdge.value = -6.0
                    # Make the updates
                    refEdge.next.prev = refEdge.prev
                    refEdge.prev.next = refEdge.next

                    edge2.prev.vertex.value = -7.0
                    edge2.value = -7.0
                    edge2.next.prev = edge2.prev
                    edge2.prev.next = edge2.next
                    edge2.prev.vertex = edge2.vertex

                    if face.edge == refEdge:
                        face.edge = refEdge.next

                    if edge2.face.edge == edge2:
                        edge2.face.edge = edge2.next

                    for pair in range(0, 2):
                        if pair == 0:
                            startVertex = refEdge.next.vertex
                            RtWingUpdateInternalRepresentation(face, refEdge.next, startVertex)
                        else:
                            startVertex = edge2.next.vertex
                            RtWingUpdateInternalRepresentation(edge2.face, edge2.next, startVertex)
    RWRETURNVOID()

#
# Functions (tools)
# #if(defined(WINGCHECK))
RwBool: "static" = None
def WingConvex(face, linearSafe):
    edge: "RtWingEdge" = None
    loopCtr: "RwInt32" = None

    RWFUNCTION(RWSTRING("WingConvex"))

    if face.value >= 0 and face.polygonInfo.numIndices >= 3:
        edge = face.edge
        loopCtr = 0
        # Check wing
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            loopCtr += 1
            if WingReflexTriVert(edge.vertex.vertexInfo.position, edge.next.vertex.vertexInfo.position, edge.next.next.vertex.vertexInfo.position, face.normal, linearSafe):
                RWRETURN(False)
            edge = edge.next
        if not (edge != face.edge): break  # end of do-while
    RWRETURN(True)
# #endif /*(defined(WINGCHECK))*/

# #if(defined(WINGCHECK))
void: "static" = None
def WingTopologyCheck(wings):
    face: "RtWingFace" = None
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("WingTopologyCheck"))

    for i in range(0, wings.wingFacesSize):
        face = &(wings.wingFaces[i])
        RWASSERT(WingConvex(face, True))
    RWRETURNVOID()
# #endif /*(defined(WINGCHECK))*/

# #if(defined(WINGCHECK))
void: "static" = None
def WingSanityCheck(wings):
    edge: "RtWingEdge" = None
    face: "RtWingFace" = None
    vert: "RtWingVertex" = None
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("WingSanityCheck"))

    for i in range(0, wings.wingEdgesSize):
        edge = &(wings.wingEdges[i])

        if edge.value >= 0:
            RWASSERT(1 or edge.vertex.value >= 0); /* This might fail on an edge with many faces when
            colinear have been removed from one of the face.edges only */
            RWASSERT(edge.face.value >= 0)
            RWASSERT(edge.next != None and edge.next.value >= 0)
            RWASSERT(edge.prev != None and edge.prev.value >= 0)
            RWASSERT(edge.next.prev == edge)
            RWASSERT(edge.prev.next == edge)
            RWASSERT(edge.vertex.edge.value >= 0)
            RWASSERT(edge.vertex.edge.next.prev == edge.vertex.edge)
            RWASSERT(edge.vertex.edge.prev.next == edge.vertex.edge)
            # new
            RWASSERT(edge.prev.neighbor == None or edge.prev.neighbor.prev.prev != edge.prev)
            # RWASSERT(edge->vertex != edge->prev->vertex);

            if edge.neighborRelation != rtWINGEDGENULL:
                RWASSERT(edge.neighbor)
                RWASSERT(edge.prev.value >= 0)
                if edge.neighborRelation == rtWINGEDGECONTINUOUS:
                    # RWASSERT(edge->prev->vertex == edge->neighbor->vertex);
                    RWASSERT(edge.neighbor.value >= 0)
                    # RWASSERT(edge->neighbor->prev->vertex == edge->vertex);
                else:
                    pass  # TODO(snake): port the rest of this
                # RWASSERT(edge != edge->neighbor->next);
            #
            # if (edge->vertex->edge->neighborRelation != rtWINGEDGENULL)
            # {
            # RWASSERT(edge->vertex->edge->neighbor);
            # RWASSERT(edge->vertex->edge != edge->vertex->edge->neighbor->next);
            # }
    for i in range(0, wings.wingFacesSize):
        face = &(wings.wingFaces[i])

        if face.value >= 0:
            pass  # TODO(snake): port the rest of this
            # RWASSERT(face->edge != NULL && face->edge->value >= 0);
            # RWASSERT(face->polygonInfo->numIndices >= 0);
    for i in range(0, wings.wingVerticesSize):
        vert = &(wings.wingVertices[i])

        if vert.value >= 0:
            pass  # TODO(snake): port the rest of this
            # RWASSERT(vert->edge != NULL && vert->edge->value >= 0);
            # RWASSERT(vert->edge->prev->vertex == vert);
    RWRETURNVOID()
# #endif /*(defined(WINGCHECK))*/

# #if(defined(WINGCHECK))
void: "static" = None
def WingSanityReport(wings):
    face: "RtWingFace" = None
    edge: "RtWingEdge" = None

    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("WingSanityReport"))

    print("\nSANITY REPORT...\n")
    for i in range(0, wings.wingFacesSize):
        face = &(wings.wingFaces[i])
        edge = face.edge

        if face.value >= 0:
            print("\nFace: %d\n", i)
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                print("%4d", edge.vertex.vertexInfo.index)
                edge = edge.next
            if not (edge != face.edge): break  # end of do-while
    print("\n")

    RWRETURNVOID()
# #endif /*(defined(WINGCHECK))*/

RwReal: "static" = None
def WingAngleBetweenFaces(a, b):
    n: "RwV3d" = None

    RWFUNCTION(RWSTRING("WingAngleBetweenFaces"))

    RwV3dCrossProduct(n, a.normal, b.normal)

    RWRETURN(RtGCondLength(n))

RwBool: "static" = None
def WingReflexTriVert(a, b, c, normal, linearSafe):
    RwV3d e1, e2, n, m
    gcParams = RtGCondParametersGet()

    RWFUNCTION(RWSTRING("WingReflexTriVert"))

    if RtGCondVectorsEqual(a, b, GCONDR1TOL) or RtGCondVectorsEqual(b, c, GCONDR1TOL) or RtGCondVectorsEqual(c, a, GCONDR1TOL):
        RWRETURN(True); /* Z-code */

    if RtGCondColinearVertices(a, b, c, True, gcParams.polyNormalsThreshold):
        RWRETURN(not linearSafe); /* it's border-line...actually, it's 180 degrees */

    e1.x = b.x - a.x
    e1.y = b.y - a.y
    e1.z = b.z - a.z

    e2.x = c.x - b.x
    e2.y = c.y - b.y
    e2.z = c.z - b.z

    RtGCondNormalize(e1)
    RtGCondNormalize(e2)
    RwV3dCrossProduct(n, e1, e2)

    # Check if it's still close to zero lenght vector.
    if not RtGCondNormalize(n):
        RWRETURN(False)

    RwV3dAdd(m, n, normal)
    if RtGCondLength(m) < 1.0:
        /* length is either 0 or 2 */
        RWRETURN(True)
    RWRETURN(False)

RwReal: "static" = None
def WingRemainder(val):
    remain: "RwReal" = None

    RWFUNCTION(RWSTRING("WingRemainder"))

    if val < 0.0:
        val += RwFabs(RwInt32FromRealMacro(val)) + 1.0
    remain = (RwFabs( RwInt32FromRealMacro(val) - val ))
    if remain < 0.0:
        remain += 1.0
        /* snap to +ve space */
    if remain >= (1 - GCONDZERO):
        remain = 0.0
        /* snap to grid in effect */

    RWRETURN(remain)

RwBool: "static" = None
def WingEqualZero(val):
    RWFUNCTION(RWSTRING("WingEqualZero"))

    RWRETURN((val <= GCONDZERO) and (val >= -GCONDZERO))

RwBool: "static" = None
def WingEqualZeroTol(val, tol):
    RWFUNCTION(RWSTRING("WingEqualZeroTol"))

    RWRETURN((val <= tol) and (val >= -tol))

RwBool: "static" = None
def WingIsAnEar(__RWUNUSED__, a, b, c, normal):
    RWFUNCTION(RWSTRING("WingIsAnEar"))

    # NB: face will be used in WingContainsNoVertex, when concave polygons are allowed in the future

    if WingReflexTriVert(a.vertexInfo.position, b.vertexInfo.position, c.vertexInfo.position, normal, False):
        RWRETURN(False)

    RWRETURN(True)

# #if(defined(WINGCHECK))
RwBool: "static" = None
def WingContainsNoVertex(a, b, c, face):
    e = face.edge

    RWFUNCTION(RWSTRING("WingContainsNoVertex"))

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        v = e.vertex
        if not ((a == v) or (b == v) or (c == v)):
            if (not WingReflexTriVert(v.vertexInfo.position, b.vertexInfo.position, c.vertexInfo.position, face.normal, True)) and (not WingReflexTriVert(v.vertexInfo.position, c.vertexInfo.position, a.vertexInfo.position, face.normal, True)) and (not WingReflexTriVert(v.vertexInfo.position, a.vertexInfo.position, b.vertexInfo.position, face.normal, True)):
                RWRETURN(False)
        e = e.next
    if not (e != face.edge): break  # end of do-while
    RWRETURN(True)
# #endif /*(defined(WINGCHECK))*/
