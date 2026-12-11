# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/BSP3DOperand.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/BSP3DOperand.cpp` (677 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
TODO: rewrite in Rust (phase 2).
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
from BSP3DOperand import *  # noqa: F403 (it is fine)
from Plane import *  # noqa: F403 (it is fine)
from GetOriginAndNormal import *  # noqa: F403 (it is fine)
from SideOfPlane import *  # noqa: F403 (it is fine)
from tMesh_Simple3D import *  # noqa: F403 (it is fine)
##include "SideOfProjectedTo2D.h" // for validation
from StoreSideOfPlane import *  # noqa: F403 (it is fine)
from ValidateFaceDynamic import *  # noqa: F403 (it is fine)
from libs.Instrumentation.interface.Profiler import *  # noqa: F403 (it is fine)
##include "common/TemplateMesh/Helper.h"

class cVertexIsBehindPredicate:
    self._sidesBuffer: "cBitVector" = None
    self._sidesStart: "tSigned32" = None
    self._vertsBeforeSplit: "tSigned32" = None
    def sideForVert(self, v) -> "eSideOfPlane":
        if v.index() < _vertsBeforeSplit:
            return RetrieveSideOfPlane(*_sidesBuffer, _sidesStart, v.index())
        return ON_PLANE
    # public:  (we are all consenting adults here)
    def __init__(self, sidesBuffer, sidesStart, vertsBeforeSplit):
        _sidesBuffer(sidesBuffer),
    _sidesStart(sidesStart),
    def _vertsBeforeSplit(self, vertsBeforeSplit):
        pass  # TODO(snake): port the rest of this
    def __operator___(self, v) -> "bool":
        side = sideForVert(v)
        if side == ON_PLANE:
            e = tMesh_Dynamic.firstEdge(v)
            while 1:
                side = sideForVert(e.next().vertex())
                if side != ON_PLANE:
                    break
                e.toNextAroundVertex()
                assertD(e.valid())
        return side == BEHIND

# this will be called after the operand has been split
eSideOfPlane: "static" = None
def SideForEdgeStart(e, sidesBuffer, sidesStart, verticesBeforeSplit):
    i = e.vertex().index()
    if i >= verticesBeforeSplit:
        return ON_PLANE
    return RetrieveSideOfPlane(sidesBuffer, sidesStart, i)

bool: "static" = None
def SplitFace(vertices, mesh, toSplit, splitter, sidesBuffer, sidesStart, verticesBeforeSplit, edgeBehindSplit, edgeInFrontOfSplit, nextEdgePair):
    tEdge_Dynamic e, e1, e2
    bool e1AtVertex, e2AtVertex
    e1.clear()
    e2.clear()
    e = tMesh_Dynamic.beginEdge(toSplit)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        sideForStart = SideForEdgeStart(e, sidesBuffer, sidesStart, verticesBeforeSplit)
        sideForEnd = SideForEdgeStart(e.next(), sidesBuffer, sidesStart, verticesBeforeSplit)
        if sideForStart != IN_FRONT and sideForEnd == IN_FRONT:
            assertD(not e1.valid())
            e1 = e
            e1AtVertex = (sideForStart == ON_PLANE)
        if sideForStart != BEHIND and sideForEnd == BEHIND:
            assertD(not e2.valid())
            e2 = e
            e2AtVertex = (sideForStart == ON_PLANE)
    while e.toNextInFace():

        if not e1.valid() and not e2.valid():
            # this face doesn't touch, or cross, the split plane
            return False

    if e1.valid() and not e2.valid():
        # face is in front of split plane, and touches at a vertex or at an edge
        assertD(e1AtVertex == True)
        assertD(SideForEdgeStart(e1.prev(), sidesBuffer, sidesStart, verticesBeforeSplit) != BEHIND)
        if SideForEdgeStart(e1.prev(), sidesBuffer, sidesStart, verticesBeforeSplit) == ON_PLANE:
            edgeInFrontOfSplit = e1.prev()
            if edgeInFrontOfSplit._pairIndex == -1 and edgeInFrontOfSplit.twin()._pairIndex == -1:  #... optimise - this will assign pair indices when splitting faces between internal edges
                edgeInFrontOfSplit._pairIndex = nextEdgePair += 1
                edgeInFrontOfSplit.twin()._pairIndex = nextEdgePair += 1
            mesh.breakEdge(edgeInFrontOfSplit)
        return False
    if not e1.valid() and e2.valid():
        # face is behind split plane, and touches at a vertex or at an edge
        assertD(e2AtVertex == True)
        assertD(SideForEdgeStart(e2.prev(), sidesBuffer, sidesStart, verticesBeforeSplit) != IN_FRONT)
        if SideForEdgeStart(e2.prev(), sidesBuffer, sidesStart, verticesBeforeSplit) == ON_PLANE:
            edgeBehindSplit = e2.prev()
            # note that edgeBehindSplit will be broken by the conditional above, when split face is called for the face the other side of the split
        return False

    if not e1AtVertex:
        mesh.splitEdge(e1)
        e1.next()._pairIndex = e1._pairIndex
        if e1.twin().valid():
            e1.twin()._pairIndex = e1.twin().prev()._pairIndex
        e1 += 1
        cDynamicPoint3 axis(e1.next().vertex().dynamicPoint(vertices))
        axis -= e1.prev().vertex().dynamicPoint(vertices)
        splitPoint: "cDynamicPoint3" = None
        Intersection( splitter, e1.prev().vertex().dynamicPoint(vertices), axis, splitPoint )
        e1.vertex().initForSplitPoint(vertices, splitPoint)

    if not e2AtVertex:
        mesh.splitEdge(e2)
        e2.next()._pairIndex = e2._pairIndex
        if e2.twin().valid():
            e2.twin()._pairIndex = e2.twin().prev()._pairIndex
        e2 += 1
        cDynamicPoint3 axis(e2.next().vertex().dynamicPoint(vertices))
        axis -= e2.prev().vertex().dynamicPoint(vertices)
        splitPoint: "cDynamicPoint3" = None
        Intersection( splitter, e2.prev().vertex().dynamicPoint(vertices), axis, splitPoint )
        e2.vertex().initForSplitPoint(vertices, splitPoint)

    mesh.splitFace(e1, e2)
    assertD(e1.prev().twin() == e2.prev())  # e1 and e2 are after each of the verts for the split

    mesh.breakEdge(e1.prev())

    e1.prev()._pairIndex = nextEdgePair += 1
    e2.prev()._pairIndex = nextEdgePair += 1

    edgeInFrontOfSplit = e1.prev()
    edgeBehindSplit = e2.prev()
    return True

void: "static" = None
def AddInsideFace(mesh, edgeOnBoundary, splitNode, facesOppositeDirection):
    vertData: "list" = None
    e = edgeOnBoundary
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        vertData.push_back(*e.vertex())
        assertD(not e.vertex().isInternalVertex())
        assertD(e == tMesh_Dynamic.firstEdge(e.vertex()))
        e = tMesh_Dynamic.lastEdge(e.vertex()).prev()
    while e != edgeOnBoundary:
        list edgeData(vertData.size())
    fAdded = mesh.addFace( tMesh_Dynamic.tFaceData(), SizeL(vertData), edgeData[0], vertData[0] )
    fAdded.initAsInternalFace(splitNode, facesOppositeDirection)
    eAdded = tMesh_Dynamic.beginEdge(fAdded)
    e = edgeOnBoundary
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        e = tMesh_Dynamic.lastEdge(e.vertex()).prev()
        mesh.connectEdges(e, eAdded)
    while eAdded.toNextInFace():
        pass  # TODO(snake): port the rest of this

    # #ifdef ASSERTIONS_ON  (preprocessor? i barely know her)
    bool
def validate(self, vertices):
    count = 0
    f = _mesh.beginFace()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if f.isUnassigned():
            count += 1
        if not ValidateFaceDynamic(vertices, f):
            return False
    while (f += 1).valid():
        return count == _numberOfUnassignedBounds
# #endif

# this is only called when operand has not been split
void
def markCoplanarBound(self, sidesBuffer, sidesStart, splitNode, facesOppositeDirection):
    f = _mesh.beginFace()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        e = tMesh_Dynamic.beginEdge(f)
        if RetrieveSideOfPlane(sidesBuffer, sidesStart, e.vertex().index()) != ON_PLANE:
            continue
        e += 1
        if RetrieveSideOfPlane(sidesBuffer, sidesStart, e.vertex().index()) != ON_PLANE:
            continue
        e += 1
        if RetrieveSideOfPlane(sidesBuffer, sidesStart, e.vertex().index()) != ON_PLANE:
            continue
        # this is our coplanar bound
        if f.isUnassigned():
            assertD(_numberOfUnassignedBounds > 0)
            _numberOfUnassignedBounds -= 1
            f.assignSplitNode(splitNode, facesOppositeDirection)
            return
    while (f += 1).valid():
        invalid()

def __init__(self, swapIn):
    _mesh.swap(swapIn)
    assertD(_mesh.vertices() == _mesh.vertSize())
    _numberOfUnassignedBounds = 0
    f = _mesh.beginFace()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if f.isUnassigned():
            _numberOfUnassignedBounds += 1
    while (f += 1).valid():
        pass  # TODO(snake): port the rest of this

    def __init__(self, vertices, meshSimple3D, operandIndex, splitters):
        _mesh.copyStructure(meshSimple3D)
        assertD(_mesh.vertices() == _mesh.vertSize())
        fSimple3D = meshSimple3D.beginFace()
        f = _mesh.beginFace()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            f.initAsUnassigned(SizeL(splitters), operandIndex)
            #        f->initAsUnassigned(SizeL(splitters), SizeL(splitters));
            splitters.push_back(cPlane())
            GetOriginAndNormal(fSimple3D, splitters.back())
            fSimple3D += 1
        while (f += 1).valid():
            vSimple3D = meshSimple3D.beginVertex()
        v = _mesh.beginVertex()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            v.initForOriginalPoint(vertices, vSimple3D._p)
            vSimple3D += 1
        while (v += 1).valid():
            e = _mesh.beginEdge()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            e._pairIndex = -1
        while e.toNextInMesh():
            _numberOfUnassignedBounds = _mesh.faces()

bool
def predict_WillBeSplit(self, preprocessBuffer, bufferPosition):
    crossesInFront = False
    crossesBehind = False
    for i in range(0, _mesh.vertices()):
        side = RetrieveSideOfPlane(preprocessBuffer, bufferPosition, i)
        if side == IN_FRONT:
            crossesInFront = True
            if crossesBehind:
                return True
        if side == BEHIND:
            crossesBehind = True
            if crossesInFront:
                return True
    return False

void
def predict_UnassignedBoundsSplit(self, preprocessBuffer, bufferPosition, unassignedInFront, unassignedBehind, containsFront, containsBack):
    unassignedInFront = 0
    unassignedBehind = 0
    result = 0
    f = _mesh.beginFace()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if not f.isUnassigned():
            continue

        e = tMesh_Dynamic.beginEdge(f)
        sideAtStart = RetrieveSideOfPlane(preprocessBuffer, bufferPosition, e.vertex().index())

        if sideAtStart == ON_PLANE:
            sideAfter = RetrieveSideOfPlane(preprocessBuffer, bufferPosition, e.next().vertex().index())
            e -= 1
            sideBefore = RetrieveSideOfPlane(preprocessBuffer, bufferPosition, e.vertex().index())
            if sideBefore == ON_PLANE and sideAfter == ON_PLANE:
                # coplanar face
                assertD(result == 0)  # operand cannot cross the split plane
                e = e.twin().prev()
                sideForOperand = RetrieveSideOfPlane(preprocessBuffer, bufferPosition, e.vertex().index())
                assertD(sideForOperand != ON_PLANE)
                if sideForOperand == BEHIND:
                    containsFront = False
                    unassignedInFront = 0
                    unassignedBehind = _numberOfUnassignedBounds - 1
                    containsBack = (unassignedBehind == 0)
                else:
                    containsBack = False
                    unassignedBehind = 0
                    unassignedInFront = _numberOfUnassignedBounds - 1
                    containsFront = (unassignedInFront == 0)
                return
            if sideBefore == ON_PLANE or sideAfter == ON_PLANE or sideBefore == sideAfter:
                # face just touches split plane
                if sideBefore == IN_FRONT or sideAfter == IN_FRONT:
                    unassignedInFront += 1
                else:
                    unassignedBehind += 1
                continue
            # face is split
            unassignedInFront += 1
            unassignedBehind += 1
            continue

        sideAtChange: "eSideOfPlane" = None
        e += 1
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            sideAtChange = RetrieveSideOfPlane(preprocessBuffer, bufferPosition, e.vertex().index())
        while sideAtChange == sideAtStart and e.toNextInFace():
            if sideAtChange == sideAtStart:
                # touches split
                if sideAtStart == IN_FRONT:
                    unassignedInFront += 1
                else:
                    unassignedBehind += 1
                continue
        if sideAtChange != ON_PLANE:
            # face is split
            unassignedInFront += 1
            unassignedBehind += 1
            continue
        sideAfter = RetrieveSideOfPlane(preprocessBuffer, bufferPosition, e.next().vertex().index())
        if sideAfter == ON_PLANE or sideAfter == sideAtStart:
            # touches split
            if sideAtStart == IN_FRONT:
                unassignedInFront += 1
            else:
                unassignedBehind += 1
            continue
        # face is split (at vertex)
        unassignedInFront += 1
        unassignedBehind += 1
    while (f += 1).valid():

        containsFront = False
    containsBack = False
    # check for containment that is not due to a coplanar face
    if unassignedInFront == 0:
        assertD(unassignedBehind != 0)
        i: "tSigned32" = None
        for i in range(0, _mesh.vertices()):
            if RetrieveSideOfPlane(preprocessBuffer, bufferPosition, i) == IN_FRONT:
                containsFront = True
                return
    elif unassignedBehind == 0:
        i: "tSigned32" = None
        for i in range(0, _mesh.vertices()):
            if RetrieveSideOfPlane(preprocessBuffer, bufferPosition, i) == BEHIND:
                containsBack = True
                return

void
def split(self, vertices, splitter, preprocessBuffer, bufferPosition, splitNode, front, back, nextEdgePair):
    PROFILER_SCOPE("cBSP3DOperand::split()")
    assertF(validate(vertices))

    # #ifdef ASSERTIONS_ON
    predictedUnassignedInFront: "tSigned32" = None
    predictedUnassignedBehind: "tSigned32" = None
    predictedFrontIsContained: "bool" = None
    predictedBackIsContained: "bool" = None
    predict_UnassignedBoundsSplit( preprocessBuffer, bufferPosition, predictedUnassignedInFront, predictedUnassignedBehind, predictedFrontIsContained, predictedBackIsContained )
    # #endif

    crossesInFront = False
    crossesBehind = False
    numberOfOnPlaneVerts = 0

    i: "tSigned32" = None
    for i in range(0, _mesh.vertices()):
        side = RetrieveSideOfPlane(preprocessBuffer, bufferPosition, i)
        if side == IN_FRONT:
            crossesInFront = True
        if side == BEHIND:
            crossesBehind = True
        if side == ON_PLANE:
            numberOfOnPlaneVerts += 1

    sidesStart = bufferPosition
    vertsBeforeSplit = _mesh.vertices()

    assertD(crossesInFront or crossesBehind)
    if crossesInFront and not crossesBehind:
        if numberOfOnPlaneVerts >= 3:
            markCoplanarBound(preprocessBuffer, sidesStart, splitNode, True)
        front = self
        back = 0
        return
    if not crossesInFront and crossesBehind:
        if numberOfOnPlaneVerts >= 3:
            markCoplanarBound(preprocessBuffer, sidesStart, splitNode, False)
        back = self
        front = 0
        return

    tEdge_Dynamic anEdgeBehindSplit, anEdgeInFrontOfSplit

    # #ifdef ASSERTIONS_ON
    anEdgeBehindSplit.clear()
    anEdgeInFrontOfSplit.clear()
    # #endif

    if True:  # scoped block (python does not have those, so here is an if)
        _mesh.consolidateFaces()
        facesBeforeSplit = _mesh.faces()
        i: "tSigned32" = None
        for i in range(0, facesBeforeSplit):
            f = _mesh.faceAt(i)
            wasSplit = SplitFace(vertices, _mesh, f, splitter, preprocessBuffer, sidesStart, vertsBeforeSplit, anEdgeBehindSplit, anEdgeInFrontOfSplit, nextEdgePair)
            if wasSplit and f.isUnassigned():
                _numberOfUnassignedBounds += 1

    assertD(anEdgeBehindSplit.valid())
    assertD(anEdgeInFrontOfSplit.valid())

    AddInsideFace(_mesh, anEdgeBehindSplit, splitNode, False)
    AddInsideFace(_mesh, anEdgeInFrontOfSplit, splitNode, True)

    front = self
    backMesh: "tMesh_Dynamic" = None
    cVertexIsBehindPredicate predicate(preprocessBuffer, sidesStart, vertsBeforeSplit)
    _mesh.split(predicate, backMesh)

    if _mesh.vertices() != _mesh.vertSize():
        _mesh.consolidateVertices()
    if backMesh.vertices() != backMesh.vertSize():
        backMesh.consolidateVertices()

    back = cBSP3DOperand(backMesh)
    _numberOfUnassignedBounds -= back._numberOfUnassignedBounds

    assertF(validate(vertices))
    assertF(back.validate(vertices))

    assertD(predictedUnassignedInFront == _numberOfUnassignedBounds)
    assertD(predictedUnassignedBehind == back._numberOfUnassignedBounds)

void
def takeMeshAndInvalidate(self, swapOutTo):
    assertD(swapOutTo.empty())
    assertD(not swapOutTo.hasDeadEntries())
    swapOutTo.swap(_mesh)

tSigned32
def splitForUnassignedBoundIndex(self, index):
    f = _mesh.beginFace()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if not f.isUnassigned():
            continue
        if index == 0:
            return f._splitterIndex
        index -= 1
    while (f += 1).valid():
        invalid()
    return 0
