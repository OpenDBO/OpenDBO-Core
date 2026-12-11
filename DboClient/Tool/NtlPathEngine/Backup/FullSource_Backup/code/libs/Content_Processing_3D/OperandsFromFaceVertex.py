# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/OperandsFromFaceVertex.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/OperandsFromFaceVertex.cpp` (320 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from OperandsFromFaceVertex import *  # noqa: F403 (it is fine)
from tMesh_Simple3D import *  # noqa: F403 (it is fine)
from FacingDirection import *  # noqa: F403 (it is fine)
from AddVolumeToVerticalFace import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)
from common.TemplateMesh.Helper import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)

tMesh = tMesh_Simple3D
tFace = tFace_Simple3D
tEdge = tEdge_Simple3D
tVertex = tVertex_Simple3D

tFaceData = tMesh_Simple3D.tFaceData
tEdgeData = tMesh_Simple3D.tEdgeData
tVertexData = tMesh_Simple3D.tVertexData

bool: "static" = None
def IsAboveTest(e1, e2, eTest):
    p1 = GetVertexPoint(e1)
    p2 = GetVertexPoint(e2)
    pTest = GetVertexPoint(eTest)
    assertD((p2 - p1).side(p2 - p1) == SIDE_CENTRE)
    tSigned32 sExtents, sTest
    if p1.getX() == p2.getX():
        sExtents = p2.getY() - p1.getY()
        assertD(sExtents != 0)
        sTest = pTest.getY() - p1.getY()
    else:
        sExtents = p2.getX() - p1.getX()
        sTest = pTest.getX() - p1.getX()
    if sExtents < 0:
        sExtents = -sExtents
        sTest = -sTest
    zExtents = e2.vertex()._p.getZ() - e1.vertex()._p.getZ()
    zTest = eTest.vertex()._p.getZ() - e1.vertex()._p.getZ()
    tPoint.tDistance zExtents_MultipliedOut, zTest_MultipliedOut
    tMultiplier.multiply(zTest, sExtents, zTest_MultipliedOut)
    tMultiplier.multiply(zExtents, sTest, zExtents_MultipliedOut)
    comparison = tMultiplier.compare(zExtents_MultipliedOut, zTest_MultipliedOut)
    assertD(comparison != 0)  # not expecting inline vertices during vertical face extrusion
    return comparison == 1

void: "static" = None
def AdjustAndInsertIfNoExistingVerticalEdge(mesh, e):
    if GetVertexPoint(e) == GetVertexPoint(e.prev()):
        # already just after a vertical edge
        return
    if GetVertexPoint(e) == GetVertexPoint(e.next()):
        e += 1
        return
    # insert
    mesh.splitEdge(e.prev(), *e.vertex(), *e, *e)

void: "static" = None
def ExtrudeVerticalFace(toExtrude, extrudeOffset):
    # find the furthest apart pair of vertices in x and y
    # (this is the pair of vertices at which to split the face)

    tEdge_Simple3D e1, e2  # candidates
    tEdge_Simple3D bestE1, bestE2  # best so far

    bestE1 = toExtrude.beginEdge()
    bestE2 = bestE1.next()
    bestDistance = (GetVertexPoint(bestE2) - GetVertexPoint(bestE1)).lengthSquared()

    e1 = toExtrude.beginEdge()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        e2 = e1
        while e2.toNextInMesh():
            distance = (GetVertexPoint(e2) - GetVertexPoint(e1)).lengthSquared()
            if distance > bestDistance:
                bestE1 = e1
                bestE2 = e2
                bestDistance = distance
    while e1.toNextInMesh():

        e1 = bestE1
    e2 = bestE2

    # add extra verts where there are not already vertical edges
    # and adjust e1 and e2 to be exactly at start of upper and lower sequences respectively

    if e2 != e1.next():
        # test e1.next() to determine which sequence is upper and which is lower
        if not IsAboveTest(e1, e2, e1.next()):
            std.swap(e1, e2)
    else:
        # test e2.next() to determine which sequence is upper and which is lower
        if IsAboveTest(e1, e2, e2.next()):
            std.swap(e1, e2)

    AdjustAndInsertIfNoExistingVerticalEdge(toExtrude, e1)
    AdjustAndInsertIfNoExistingVerticalEdge(toExtrude, e2)

    # go ahead and do the extrude

    e = e2
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        e.vertex()._p += extrudeOffset
        e += 1
    while e != e1:
        pass  # TODO(snake): port the rest of this

    void: "static" = None
def FlipFace(face):
    e = tMesh_Simple3D.beginEdge(face)
    assertD(CountEdgesAround(e) == 3)
    v = *e.next().vertex()
    *e.next().vertex() = *e.vertex()
    *e.vertex() = v

static tMesh_Simple3D*
def ExtrudedOperandFromFace(faceVertex, faceIndex, extrudeOffset):
    result = tMesh_Simple3D
    edges = [None] * 4  # was tEdgeData[4]
    vertices = [None] * 4  # was tVertexData[4]
    i: "tSigned32" = None
    e: "tEdge" = None

    # build first face (which will be the top face of the result, if not vertical)

    for i in range(0, 3):
        v = faceVertex.vertexIndex(faceIndex, i)
        tPoint3 p(faceVertex.vertexX(v), faceVertex.vertexY(v), tSigned32(faceVertex.vertexZ(v)), WORLD_RANGE)
        vertices[i] = tVertexData(p)
    topFace = result.addFace(tFaceData(), 3, edges, vertices)

    facingDirection = FacingDirection(topFace)

    if facingDirection == SIDE_CENTRE:
        # vertical face
        ExtrudeVerticalFace(*result, extrudeOffset)
        AddVolumeToVerticalFace(*result)
        result.consolidate()
        return result

    if facingDirection == SIDE_LEFT:
        # top face is downward facing
        FlipFace(topFace)

    # build bottom face
    e = tMesh.beginEdge(topFace)
    for i in range(0, 3):
        vertices[i] = *e.vertex()
        vertices[i]._p += extrudeOffset
        e -= 1
    bottomFace = result.addFace(tFaceData(), 3, edges, vertices)

    # build side faces, connect to top and bottom
    e = tMesh.beginEdge(topFace)
    bottomE = tMesh.beginEdge(bottomFace).prev()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        vertices[0] = *e.next().vertex()
        vertices[1] = *e.vertex()
        vertices[2] = vertices[1]
        vertices[2]._p += extrudeOffset
        vertices[3] = vertices[0]
        vertices[3]._p += extrudeOffset
        sideFace = result.addFace(tFaceData(), 4, edges, vertices)
        result.connectEdges(e, tMesh.beginEdge(sideFace))
        result.connectEdges(bottomE, tMesh.beginEdge(sideFace).next().next())
        bottomE -= 1
    while e.toNextInFace():

        # connect side faces together
        e = tMesh.beginEdge(topFace)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        result.connectEdges(e.twin().next(), e.prev().twin().prev())
    while e.toNextInFace():

        result.consolidate()
    return result

bool: "static" = None
def VertsIdentical(faceVertex, v1, v2):
    return faceVertex.vertexX(v1) == faceVertex.vertexX(v2)
    and faceVertex.vertexY(v1) == faceVertex.vertexY(v2)
    and tSigned32(faceVertex.vertexZ(v1)) == tSigned32(faceVertex.vertexZ(v2))
bool: "static" = None
def VertIsOutsideRange(faceVertex, v):
    return faceVertex.vertexX(v) < -WORLD_RANGE
    or faceVertex.vertexX(v) > WORLD_RANGE
    or faceVertex.vertexY(v) < -WORLD_RANGE
    or faceVertex.vertexY(v) > WORLD_RANGE
    or tSigned32(faceVertex.vertexZ(v)) < -WORLD_RANGE
    or tSigned32(faceVertex.vertexY(v)) > WORLD_RANGE
bool: "static" = None
def FaceIsOutsideRange(faceVertex, f):
    return VertIsOutsideRange(faceVertex, faceVertex.vertexIndex(f, 0))
    or VertIsOutsideRange(faceVertex, faceVertex.vertexIndex(f, 1))
    or VertIsOutsideRange(faceVertex, faceVertex.vertexIndex(f, 2))
bool: "static" = None
def FaceHasArea(faceVertex, f):
    v0 = faceVertex.vertexIndex(f, 0)
    v1 = faceVertex.vertexIndex(f, 1)
    v2 = faceVertex.vertexIndex(f, 2)
    if VertsIdentical(faceVertex, v0, v1):
        return False
    if VertsIdentical(faceVertex, v0, v2):
        return False
    #    if(VertsIdentical(faceVertex, v1, v2))
    #    {
    #        return false;
    #    }
    tPoint3 p0(faceVertex.vertexX(v0), faceVertex.vertexY(v0), tSigned32(faceVertex.vertexZ(v0)), WORLD_RANGE)
    tPoint3 p1(faceVertex.vertexX(v1), faceVertex.vertexY(v1), tSigned32(faceVertex.vertexZ(v1)), WORLD_RANGE)
    tPoint3 p2(faceVertex.vertexX(v2), faceVertex.vertexY(v2), tSigned32(faceVertex.vertexZ(v2)), WORLD_RANGE)
    axis = p1 - p0
    if axis.inLine(p2 - p0):
        return False
    return True

void
def ExtrudedOperandsFromFaceVertex(faceVertex, extrudeOffset, sourceMeshIndex, appendTo, meshAndFaceLookup):
    reportedFaceOutsideRange = False
    i: "tSigned32" = None
    for i in range(0, faceVertex.faces()):
        if FaceIsOutsideRange(faceVertex, i):
            if not reportedFaceOutsideRange:
                Error("NonFatal", "OperandsFromFaceVertex() - Mesh contains one or more faces which are outside the supported coordinate range. These will be ignored.")
                reportedFaceOutsideRange = True
            continue
        if not FaceHasArea(faceVertex, i):
            continue
        appendTo.push_back(ExtrudedOperandFromFace(faceVertex, i, extrudeOffset))
        meshAndFaceLookup.push_back(sourceMeshIndex)
        meshAndFaceLookup.push_back(i)
