# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/ProcessVerticalFaces.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/ProcessVerticalFaces.cpp` (574 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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
from ProcessVerticalFaces import *  # noqa: F403 (it is fine)
from tMesh_Dynamic import *  # noqa: F403 (it is fine)
from Plane import *  # noqa: F403 (it is fine)
from ValidateFaceDynamic import *  # noqa: F403 (it is fine)
from TriangulateDynamic import *  # noqa: F403 (it is fine)
from common.TemplateMesh.Helper import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

bool
def IsVertical(f, splitters):
    return splitters[f._splitterIndex]._normal.z().isZero()

bool: "static" = None
def IsVertical(e, vertices):
    p1 = e.vertex().dynamicPoint(vertices)
    p2 = e.next().vertex().dynamicPoint(vertices)
    xComparison = p1.x().compare(p2.x())
    yComparison = p1.y().compare(p2.y())
    return xComparison == 0 and yComparison == 0

bool: "static" = None
def FaceNeedsToBeSplit_Component(vertices, e1, comparisonC1_C2, c1, c2, c3, toSplit, splitZ):
    comparisonC2_C3 = c2.compare(c3)
    if comparisonC2_C3 == 0:
        return False
    const cDynamicFraction *start, *mid, *end
    if comparisonC2_C3 == comparisonC1_C2:
        toSplit = e1.prev()
        start = c3
        mid = c2
        end = c1
    else:
        comparisonC1_C3 = c1.compare(c3)
        if comparisonC1_C3 == 0:
            return False
        if comparisonC1_C3 == comparisonC1_C2:
            toSplit = e1
            start = c1
            mid = c3
            end = c2
        else:
            toSplit = e1.next()
            start = c2
            mid = c1
            end = c3
    cDynamicFraction zRatio(*mid)
    zRatio -= *start
    cDynamicFraction divisor(*end)
    divisor -= *start
    zRatio /= divisor
    assertD(not zRatio.isNegative())
    assertD(not zRatio.isZero())
    splitZ = toSplit.next().vertex().dynamicPoint(vertices).z()
    splitZ -= toSplit.vertex().dynamicPoint(vertices).z()
    splitZ *= zRatio
    splitZ += toSplit.vertex().dynamicPoint(vertices).z()
    return True

bool: "static" = None
def FaceNeedsToBeSplit(vertices, f, toSplit, splitZ):
    e = tMesh_Dynamic.beginEdge(f)
    assertD(CountEdgesAround(e) == 3)
    p1 = e.vertex().dynamicPoint(vertices)
    p2 = e.next().vertex().dynamicPoint(vertices)
    xComparison = p1.x().compare(p2.x())
    yComparison = p1.y().compare(p2.y())
    if xComparison == 0 and yComparison == 0:
        return False
    p3 = e.prev().vertex().dynamicPoint(vertices)
    if xComparison == 0:
        return FaceNeedsToBeSplit_Component(vertices, e, yComparison, p1.y(), p2.y(), p3.y(), toSplit, splitZ)
    return FaceNeedsToBeSplit_Component(vertices, e, xComparison, p1.x(), p2.x(), p3.x(), toSplit, splitZ)

bool: "static" = None
def SplitFaceIfNecessary(vertices, mesh, splitters, f):
    toSplit: "tEdge_Dynamic" = None
    splitPoint: "cDynamicPoint3" = None
    if not FaceNeedsToBeSplit(vertices, f, toSplit, splitPoint.z()):
        return False

    midP = toSplit.prev().vertex().dynamicPoint(vertices)
    splitPoint.x() = midP.x()
    splitPoint.y() = midP.y()

    #    bool propogate = toSplit.twin().valid() && IsVertical(toSplit.twin().face(), splitters);

    # do the split

    # note that we don't care about pair indices here, because this is after edge pair connection
    mesh.splitEdge(toSplit)
    *toSplit.next() = *toSplit
    toSplit.next().vertex().initForSplitPoint(vertices, splitPoint)

    mesh.splitFace(toSplit.next(), toSplit.prev())
    assertF(ValidateFaceDynamic(vertices, splitters[toSplit.face()._splitterIndex], toSplit.face()))
    assertF(ValidateFaceDynamic(vertices, splitters[toSplit.next().twin().face()._splitterIndex], toSplit.next().twin().face()))

    # triangulate face on the other side of the split edge

    if toSplit.twin().valid():
        e = toSplit.twin()
        *e = *e.prev()  # ensure _originalIndex remains valid, for inline vert removal
        mayNeedToPropagate = IsVertical(e.face(), splitters)
        mesh.splitFace(e, e.next().next())
        assertF(ValidateFaceDynamic(vertices, splitters[e.face()._splitterIndex], e.face()))
        assertF(ValidateFaceDynamic(vertices, splitters[e.twin().face()._splitterIndex], e.twin().face()))
        return mayNeedToPropagate
    return False

void: "static" = None
def RemoveNonVerticalEdgesAndBreakVerticalEdges_Recursive(vertices, mesh, splitters, firstE, lastE):
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        e = firstE
        firstE += 1
        if e.twin().valid() and IsVertical(e.twin().face(), splitters):
            if IsVertical(e, vertices):
                mesh.breakEdge(e)
            else:
                eBefore = e
                eBefore -= 1
                fToBeKept = e.face()
                mesh.joinFaces(e)
                assertD(firstE.face() == fToBeKept)  # mesh operation guarantees this
                RemoveNonVerticalEdgesAndBreakVerticalEdges_Recursive(vertices, mesh, splitters, eBefore.next(), firstE.prev())
    while firstE != lastE.next():
        pass  # TODO(snake): port the rest of this
    void: "static" = None
def RemoveNonVerticalEdgesAndBreakVerticalEdges(vertices, mesh, splitters, f):
    e = tMesh_Dynamic.beginEdge(f)
    RemoveNonVerticalEdgesAndBreakVerticalEdges_Recursive(vertices, mesh, splitters, e, e.prev())

void: "static" = None
def RemoveInlineVerts(mesh, f):
    faceAffected: "bool" = None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        faceAffected = False
        e = tMesh_Dynamic.beginEdge(f)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if not e.twin().valid() and not e.next().twin().valid():
                mesh.unsplitEdge(e)
                faceAffected = True
                break
        while e.toNextInFace():
            pass  # TODO(snake): port the rest of this
        while faceAffected:
            pass  # TODO(snake): port the rest of this

        void
def GetVerticalFaceConnections(f, e1, e2):
    e1 = tMesh_Dynamic.beginEdge(f)
    while not e1.twin().valid():
        e1.toNextInFace()
        assertD(e1.valid())
    e2 = e1
    e2.toNextInFace()
    assertD(e2.valid())
    while not e2.twin().valid():
        e2.toNextInFace()
        assertD(e2.valid())

void: "static" = None
def ApplyStepConstraint(vertices, mesh, f, maxStepHeight):
    assertD(not maxStepHeight.isNegative())

    # get top and bottom edges

    tEdge_Dynamic e1, e2
    GetVerticalFaceConnections(f, e1, e2)

    start1 = &e1.vertex().dynamicPoint(vertices)
    end1 = &e1.next().vertex().dynamicPoint(vertices)
    start2 = &e2.vertex().dynamicPoint(vertices)
    end2 = &e2.next().vertex().dynamicPoint(vertices)
    assertD(start1.x() == end2.x())
    assertD(start1.y() == end2.y())
    assertD(start2.x() == end1.x())
    assertD(start2.y() == end1.y())

    # get start and end heights of polygon

    cDynamicFraction startHeight(start1.z())
    startHeight -= end2.z()
    cDynamicFraction endHeight(end1.z())
    endHeight -= start2.z()
    if startHeight.isNegative() or endHeight.isNegative():
        startHeight.negate()
        endHeight.negate()
    assertD(not startHeight.isNegative())
    assertD(not endHeight.isNegative())

    # apply the constraint

    startComparison = maxStepHeight.compare(startHeight)
    endComparison = maxStepHeight.compare(endHeight)

    if startComparison != 1 and endComparison != 1:
        # already satisfies constraint
        return

    if startComparison != -1 and endComparison != -1:
        # discard whole face
        mesh.eraseFace(f)
        return

    if startComparison == 1:
        # normalise to situation where endHeight is larger
        startHeight.swap(endHeight)
        std.swap(e1, e2)
        std.swap(start1, start2)
        std.swap(end1, end2)

    # work out coords for split points

    cDynamicFraction splitRatio(maxStepHeight)
    splitRatio -= startHeight
        cDynamicFraction divisor(endHeight)
        divisor -= startHeight
        splitRatio /= divisor

    cDynamicFraction splitX(end1.x())
    splitX -= start1.x()
    splitX *= splitRatio
    splitX += start1.x()
    cDynamicFraction splitY(end1.y())
    splitY -= start1.y()
    splitY *= splitRatio
    splitY += start1.y()
    cDynamicFraction splitZ1(end1.z())
    splitZ1 -= start1.z()
    splitZ1 *= splitRatio
    splitZ1 += start1.z()
    cDynamicFraction splitZ2(start2.z())
    splitZ2 -= end2.z()
    splitZ2 *= splitRatio
    splitZ2 += end2.z()

    assertD(splitZ2 - splitZ1 == maxStepHeight or splitZ1 - splitZ2 == maxStepHeight)

    splitPoint1: "cDynamicPoint3" = None
    splitPoint1.x() = splitX
    splitPoint1.y() = splitY
    splitPoint1.z() = splitZ1
    splitPoint2: "cDynamicPoint3" = None
    splitPoint2.x() = splitX
    splitPoint2.y() = splitY
    splitPoint2.z() = splitZ2

    # split the face

    mesh.splitEdge(e1)
    *e1.next() = *e1
    *e1.twin() = *e1.next().twin()
    e1 += 1
    e1.vertex().initForSplitPoint(vertices, splitPoint1)
    mesh.splitEdge(e2)
    *e2.next() = *e2
    *e2.twin() = *e2.next().twin()
    e2 += 1
    e2.vertex().initForSplitPoint(vertices, splitPoint2)
    mesh.splitFace(e1, e2)

    # triangulate ground faces either side

    mesh.splitFace(e1.twin().next(), e1.twin().prev())
    mesh.splitFace(e2.twin().next(), e2.twin().prev())

    # delete the part that exceeds step constraint

    mesh.eraseFace(e1.face())

void
def ProcessVerticalFaces(vertices, mesh, splitters, projectionTypes, maxStepHeight, progressCallBack):
    # store original edge indices - these will be used to remove spurious inline vertices,
    # after removal of faces for step height constraint

    if True:  # scoped block (python does not have those, so here is an if)
        e = mesh.beginEdge()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            e._originalIndex = e.index()
        while e.toNextInMesh():
            pass  # TODO(snake): port the rest of this

        # split up and down from vertices in vertical faces, wherever possible

    if True:  # scoped block (python does not have those, so here is an if)
        reloop: "bool" = None
        firstLoop = True
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            reloop = False
            mesh.consolidateFaces()
            i: "tSigned32" = None
            startingFaces = mesh.faces()
            for i in range(0, startingFaces):
                f = mesh.faceAt(i)
                if not IsVertical(f, splitters) or f.wasDiscarded():
                    continue
                mayNeedToPropagate = SplitFaceIfNecessary(vertices, mesh, splitters, f)
                if mayNeedToPropagate:
                    reloop = True
                if progressCallBack and firstLoop:
                    progressCallBack.updateProgressL("Splitting vertical faces", i, startingFaces)
            firstLoop = False
        while reloop:
            pass  # TODO(snake): port the rest of this

        # remove non-vertical edges and break vertical edges

    if True:  # scoped block (python does not have those, so here is an if)
        mesh.consolidateFaces()
        i: "tSigned32" = None
        startingFaces = mesh.faces()
        for i in range(0, startingFaces):
            f = mesh.faceAt(i)
            if f.entryIsDead():
                continue
            if not IsVertical(f, splitters) or f.wasDiscarded():
                continue
            RemoveNonVerticalEdgesAndBreakVerticalEdges(vertices, mesh, splitters, f)
            if progressCallBack:
                progressCallBack.updateProgressL("Removing non-vertical edges", i, startingFaces)

    # remove any faces that don't connect to two others
    # (i.e. faces that don't connect two ground pieces)
    if True:  # scoped block (python does not have those, so here is an if)
        f = mesh.beginFace()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            toProcess = f
            f += 1
            if not IsVertical(toProcess, splitters) or toProcess.wasDiscarded():
                continue
            connections = 0
            e = tMesh_Dynamic.beginEdge(toProcess)
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                if e.twin().valid():
                    connections += 1
            while e.toNextInFace():
                assertD(connections >= 0 and connections <= 2)
            if connections != 2:
                mesh.eraseFace(toProcess)
        while f.valid():
            pass  # TODO(snake): port the rest of this

        if mesh.empty():
            return

    # remove inline verts
    # note that we can assume that any two disconnected edges in sequence are inline
    # because faces not connecting to two ground pieces have been stripped, above

    if True:  # scoped block (python does not have those, so here is an if)
        f = mesh.beginFace()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if not IsVertical(f, splitters) or f.wasDiscarded():
                continue
            RemoveInlineVerts(mesh, f)
        while (f += 1).valid():
            pass  # TODO(snake): port the rest of this

        # apply step constraint

    if True:  # scoped block (python does not have those, so here is an if)
        i: "tSigned32" = None
        mesh.consolidateFaces()
        startingFaces = mesh.faces()
        for i in range(0, startingFaces):
            f = mesh.faceAt(i)
            if not IsVertical(f, splitters) or f.wasDiscarded():
                continue
            ApplyStepConstraint(vertices, mesh, f, maxStepHeight)

    # remove spurious inline edge verts on ground, resulting from the previous face removal step

    #    return;//...
    if True:  # scoped block (python does not have those, so here is an if)
        mesh.consolidateVertices()
        vertsAtStart = mesh.vertices()
        i: "tSigned32" = None
        for i in range(0, vertsAtStart):
            v = mesh.vertAt(i)
            assertD(not v.entryIsDead())
            if v.isInternalVertex():
                continue
            eAfter = tMesh_Dynamic.firstEdge(v)
            eBefore = tMesh_Dynamic.lastEdge(v).prev()
            if eAfter._originalIndex != eBefore._originalIndex:
                continue
            assertD(GetEdgeAxis3(vertices, eBefore).inLine(GetEdgeAxis3(vertices, eAfter)))
            assertD(GetEdgeAxis3(vertices, eBefore).direction_KnownToBeInline(GetEdgeAxis3(vertices, eAfter)) == DIRECTION_FORWARD)
            splitterIndex = eAfter.face()._splitterIndex
            assertD(splitterIndex >= 0)
            assertD(splitterIndex == eBefore.face()._splitterIndex)
            vertsBefore = mesh.vertices()
            RemoveInlineEdgeVertex_NoExternalFaces_Dynamic(mesh, v, vertices, projectionTypes[splitterIndex])
            assertD(mesh.vertices() == vertsBefore - 1)
            assertD(v.entryIsDead())

    # note that remaining vertical faces which are quads are left this way, because these will subsequently be collapsed during approximation
