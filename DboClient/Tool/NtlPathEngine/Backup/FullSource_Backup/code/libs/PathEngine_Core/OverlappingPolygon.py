# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/OverlappingPolygon.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/OverlappingPolygon.cpp` (886 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.OverlappingPolygon import *  # noqa: F403 (it is fine)
from libs.Instrumentation.interface.Profiler import *  # noqa: F403 (it is fine)
from interface.QueryContext import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.CircuitElement import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.ArrangeIntoCircuits import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshTraversal import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.PositionForPointInFace import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.ConvexPoly import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Point_PointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint_Multiplication import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)
from common.Containers.FlagVector import *  # noqa: F403 (it is fine)
from common.STL.algorithm import *  # noqa: F403 (it is fine)

bool: "static" = None
def PolygonIsEntirelyWithinStartFace(startFace, polygon):
    i: "tSigned32" = None
    for i in range(0, polygon.sides()):
        if not PointIsInFace<tMesh>(startFace, polygon.vertex(i)):
            return False
    return True

static cCircuitElement*
def CircuitForPolygonEntirelyWithinStartFace(startFace, polygon):
    head = 0
    prev = 0
    i: "tSigned32" = None
    for i in range(0, polygon.sides()):
        tLine line(polygon.vertex(i), polygon.vertex_WrappedAround(i + 1))
        e = cCircuitElement
        e.init_InSingleFace(line, startFace)
        if prev:
            prev.connectTo(*e)
        else:
            head = e
        prev = e
    prev.connectTo(*head)
    return head

class cEntryOrExitInfo:
    # public:  (we are all consenting adults here)

    self.e: "tEdge" = None
    self.i: "tSigned32" = None

    self.operator = =(const cEntryOrExitInfo rhs) const
        return e == rhs.e and
        i == rhs.i

tSigned32: "static" = None
def GetEntriesAndExits(f, polygon, info):
    PROFILER_SCOPE("GetEntriesAndExits")
    i: "tSigned32" = None

    # loop through lines in polygon to find any that enter this face

    numberOfEntries = 0
    prevI = polygon.sides() - 1
    for i in range(0, polygon.sides()):
        tLine reverseLine(polygon.vertex(i), polygon.vertex(prevI))
        enters: "bool" = None
        e: "tEdge" = None
        enters = LineCrossesAndExitsFace_SI<tMesh>(f, reverseLine, e)
        if enters:
            info[numberOfEntries * 2].i = prevI
            info[numberOfEntries * 2].e = e
            numberOfEntries += 1
        prevI = i

    PROFILER_CHANGES("GetEntriesAndExits exits")

    # get exit info for each entry

    for i in range(0, numberOfEntries):
        j = info[i * 2].i
        edgeCrossed: "tEdge" = None
        exited: "bool" = None

        while 1:
            nextJ = polygon.nextVertex(j)
            tLine line(polygon.vertex(j), polygon.vertex(nextJ))
            cPoint_PointLike target(line.end())

            traverseF = f
            iterate: "bool" = None
            iterate = TraverseTowardsTarget_SI<tMesh>(traverseF, line, target, edgeCrossed)
            exited = traverseF.isExternal()
            if iterate or exited:
                break

            j = nextJ

        info[i * 2 + 1].i = j
        info[i * 2 + 1].e = edgeCrossed
    return numberOfEntries

void: "static" = None
def AddAllAdjoining(f, open, closed, external):
    added: "list" = None
    e = tMesh.beginEdge(f)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        f2 = e.twin().face()
        if f2.isExternal():
            if std.find(external.begin(),external.end(),f2)!=external.end():
                continue
            external.push_back(f2)
        else:
            if std.find(open.begin(),open.end(),f2)!=open.end():
                continue
            if std.find(closed.begin(),closed.end(),f2)!=closed.end():
                continue
            added.push_back(f2)
    while e += 1!=tMesh.beginEdge(f):
        open.splice(open.begin(),added)

void: "static" = None
def AddAdjoiningBetween(exit, entry, open, closed, external):
    added: "list" = None
    e = exit.e
    after = entry.e
    after += 1
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        f2 = e.twin().face()
        if f2.isExternal():
            if std.find(external.begin(),external.end(),f2)!=external.end():
                continue
            external.push_back(f2)
        else:
            if std.find(open.begin(),open.end(),f2)!=open.end():
                continue
            if std.find(closed.begin(),closed.end(),f2)!=closed.end():
                continue
            added.push_back(f2)
    while e += 1 != after:
        open.splice(open.begin(),added)

void: "static" = None
def AddAdjoiningFaces(f, info, numberOfEntries, open, closed, external):
    if numberOfEntries == 0:
        AddAllAdjoining(f, open, closed, external)
        return
    i: "tSigned32" = None
    for i in range(0, numberOfEntries):
        nextI = i + 1
        if nextI == numberOfEntries:
            nextI = 0
        AddAdjoiningBetween(info[i * 2 + 1], info[nextI * 2 + 0], open, closed, external)

bool: "static" = None
def CircuitElementsConnect(e1, e2):
    if e1.exits() or e2.enters():
        return False
    if e1.edgesCrossed() == 0 or e2.edgesCrossed() == 0:
        return False
    if e1.refLine() != e2.refLine():
        return False
    return e1.lastEdgeCrossed() == e2.edgeCrossed(0)

void: "static" = None
def AddCircuitPart(entry, exit, polygon, circuits, circuitEnds):
    assertD(not (exit == entry))

    # construct circuit part

    part = 0
    partEnd: "cCircuitElement" = None
    i = entry.i
    while 1:
        nextI = polygon.nextVertex(i)
        tLine line(polygon.vertex(i), polygon.vertex(nextI))

        traversal: "cEdgesTraversal" = None
        if i == entry.i:
            if entry.e.twin().face().isExternal():
                tEdge entryEE(entry.e)
                traversal.init_Entry(entryEE)
            else:
                traversal.init_InFace(entry.e.twin().face())
                traversal.pushEdgeCrossing(entry.e.twin())
        else:
            traversal.init_InFace(entry.e.face())
        if i == exit.i:
            if exit.e.twin().face().isExternal():
                tEdge exitEE(exit.e)
                traversal.pushExit(exitEE)
            else:
                traversal.pushEdgeCrossing(exit.e)

        e = cCircuitElement
        e.init(line, traversal)

        if part:
            partEnd.connectTo(*e)
        else:
            part = e
        partEnd = e

        if i == exit.i:
            break

        i = nextI


    # check if this part must be connected to any other part

    list.iterator it, endIt

    # check for end of a previously added circuit connecting to start of part
    while True:  # was: for(it = circuits.begin(), endIt = circuitEnds.begin(); it != circuits.end(); ++it, ++endIt)  TODO(snake): figure out what this loop does
        if CircuitElementsConnect(**endIt, *part):
            (*endIt).popEdgeCrossing()
            (*endIt).addTraversal(*part)
            if part == partEnd:
                partEnd = *endIt
                del part
            else:
                afterFirst = part.getNext()
                part.removeAndDelete()
                (*endIt).connectTo(afterFirst)

            part=*it
            circuits.erase(it)
            circuitEnds.erase(endIt)

            # check for case where resulting circuit must be closed
            if CircuitElementsConnect(*partEnd, *part):
                assertD(part != partEnd)
                partEnd.popEdgeCrossing()
                partEnd.addTraversal(part)
                start = part.getNext()
                part.removeAndDelete()
                partEnd.connectTo(start)
                circuits.push_back(start)
                circuitEnds.push_back(partEnd)

                return
            break

    # check for end of part connecting to start of a previously added circuit
    while True:  # was: for(it=circuits.begin(),endIt=circuitEnds.begin(); it!=circuits.end(); ++it,++endIt)  TODO(snake): figure out what this loop does
        if CircuitElementsConnect(*partEnd, **it):
            partEnd.popEdgeCrossing()
            partEnd.addTraversal(*it)
            if *it == *endIt:
                *endIt = partEnd
                del *it
            else:
                afterFirst = (*it).getNext()
                (*it).removeAndDelete()
                partEnd.connectTo(afterFirst)

            *it=part
            return

    circuits.push_back(part)
    circuitEnds.push_back(partEnd)

void: "static" = None
def AddCircuitPartsInFace(info, numberOfEntries, polygon, circuits, circuitEnds):
    i: "tSigned32" = None
    for i in range(0, numberOfEntries):
        AddCircuitPart(info[i * 2], info[i * 2 + 1], polygon, circuits, circuitEnds)

void: "static" = None
def CircuitPartsForOverlappingPolygon(centreF, polygon, circuits, circuitEnds, containedExternalFaces):
    list info(polygon.sides() * 2)

    list open, closed
    open.push_back(centreF)
    while not open.empty():
        f = open.front()
        open.pop_front()
        numberOfEntries = GetEntriesAndExits(f, polygon, info)
        AddCircuitPartsInFace(info, numberOfEntries, polygon, circuits, circuitEnds)
        AddAdjoiningFaces(f, info, numberOfEntries, open, closed, containedExternalFaces)
        closed.push_back(f)

    # at this point we can remove external faces that any circuits enter from

    list.iterator it
    for it in range(circuits.begin(), circuits.end()):
        if (*it).getPrev() == 0:  # checks that the circuit part is not already closed
            entryFace = (*it).externalFaceForEntry()
            i: "list.iterator" = None
            i = std.find(containedExternalFaces.begin(), containedExternalFaces.end(), entryFace)
            if i != containedExternalFaces.end():
                containedExternalFaces.erase(i)

void: "static" = None
def CircuitsFromCircuitParts(circuits, circuitEnds, appendTo):
    # connect entries and exits

    # first add any circuits that are already closed

    list.iterator it, endIt

    while True:  # was: for(it = circuits.begin(), endIt = circuitEnds.begin(); it != circuits.end();)  TODO(snake): figure out what this loop does
        if (*it).getPrev()!=0:
            assertD((*it).getPrev() == (*endIt))
            assertD((*endIt).getNext() == (*it))

            appendTo.push_back(tMeshCutSequence)
            appendTo.back().push_back(cMeshCut(*it))

            it = circuits.erase(it)
            endIt = circuitEnds.erase(endIt)
        else:
            it += 1
            endIt += 1

    toArrange = tMeshCutSequence
    while not circuits.empty():
        circuitEnds.front().connectTo(*circuits.front())
        toArrange.push_back(cMeshCut(circuits.front()))
        circuits.pop_front()
        circuitEnds.pop_front()

    ArrangeIntoCircuits_Convex(*toArrange, appendTo)


void
def CircuitsForOverlappingPolygon(startF, polygon, containedExternalFaces, appendTo):
    if PolygonIsEntirelyWithinStartFace(startF, polygon):
        e = CircuitForPolygonEntirelyWithinStartFace(startF, polygon)
        appendTo.push_back(tMeshCutSequence)
        appendTo.back().push_back(cMeshCut(e))
        return

    list circuits
    list circuitEnds
    CircuitPartsForOverlappingPolygon(startF, polygon, circuits, circuitEnds, containedExternalFaces)
    CircuitsFromCircuitParts(circuits, circuitEnds, appendTo)


# template <class tPolygon> bool  (duck typing has entered the chat)
def VertexIsInPolygon(polygon, p):
    i: "tSigned32" = None
    for i in range(0, polygon.edges()):
        if polygon.sideOfBoundaryForPoint(i, p) != SIDE_RIGHT:
            return False
    return True
# template <class tPolygon> bool  (duck typing has entered the chat)
def PolygonCrossesEdge(l, polygon):
    i: "tSigned32" = None
    for i in range(0, polygon.edges()):
        if polygon.sideOfLineForVertex(l, i) == SIDE_LEFT:
            prevI = i - 1
            if prevI == -1:
                prevI = polygon.edges() - 1
            if polygon.sideOfLineForVertex(l, prevI) != SIDE_LEFT:
                if polygon.sideOfBoundaryForPoint(prevI, l.start()) != SIDE_RIGHT and polygon.sideOfBoundaryForPoint(prevI, l.end()) == SIDE_RIGHT:
                    return True
    return False

# template <class tPolygon> void  (duck typing has entered the chat)
def AddAdjoiningFaces(f, polygon, openBegin, openEnd, closed, exitsMesh):
    e = tMesh.beginEdge(f)
    vertexInside = VertexIsInPolygon(polygon, GetVertexPoint(e))
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        prevVertexInside = vertexInside
        vertexInside = VertexIsInPolygon(polygon, GetVertexPoint(e.next()))

        f2 = e.twin().face()

        if prevVertexInside and vertexInside:
            if f2.isExternal():
                exitsMesh = True
                continue
            if not closed[f2.index()]:
                closed.set(f2.index())
                *openEnd += 1 = f2
            continue

        # in the following cases we don't care if the polygon crosses out of this face
        #.. optimise - look at avoiding point in polygon tests for vertices when these conditions apply to edges in sequence
        if exitsMesh and f2.isExternal():
            continue
        if not f2.isExternal() and closed[f2.index()]:
            continue

        if not prevVertexInside and not vertexInside:
            # in this case it is necessary to test for whether the polygon crosses out of the middle of the edge
            if not PolygonCrossesEdge(GetEdgeLine(e), polygon):
                continue

        # the polygon crosses over this edge

        if f2.isExternal():
            exitsMesh = True
            continue

        if not closed[f2.index()]:
            closed.set(f2.index())
            *openEnd += 1 = f2
    while e.toNextInFace():
        pass  # TODO(snake): port the rest of this

    # template <class tPolygon> void  (duck typing has entered the chat)
def FacesOverlappedByOverlappingPolygon(centreF, polygon, openQueueBuffer, resultBuffer, exitsMesh):
    exitsMesh = False
    resultBuffer.clear()
    resultBuffer.set(centreF.index())
    openBegin = openQueueBuffer
    openEnd = openQueueBuffer
    AddAdjoiningFaces(centreF, polygon, openBegin, openEnd, resultBuffer, exitsMesh)
    while openBegin != openEnd:
        f = *openBegin += 1
        AddAdjoiningFaces(f, polygon, openBegin, openEnd, resultBuffer, exitsMesh)


class cSIModelConvexPoly:
    self._polygon: "cConvexPoly" = None

    # public:  (we are all consenting adults here)

    def __init__(self, polygon):
        def _polygon(self, polygon):
            pass  # TODO(snake): port the rest of this
    def edges(self) -> "tSigned32":
        return _polygon.sides()
    def sideOfBoundaryForPoint(self, edge, p) -> "eSide":
        tPoint axis, offset
        axis = _polygon.vertex_WrappedAround(edge + 1) - _polygon.vertex(edge)
        offset = p - _polygon.vertex(edge)
        result = axis.side(offset)
        if result == SIDE_CENTRE:
            result = SideOfAxis_SI(axis)
        return result
    def sideOfLineForVertex(self, l, vertex) -> "eSide":
        result = l.side(_polygon.vertex(vertex))
        if result == SIDE_CENTRE:
            return OtherSide(SideOfLine_SI(l))
        return result
void
def FacesOverlappedByOverlappingPolygon_SI(centreF, polygon, openQueueBuffer, resultBuffer, exitsMesh):
    cSIModelConvexPoly modelPolygon(polygon)
    FacesOverlappedByOverlappingPolygon(centreF, modelPolygon, openQueueBuffer, resultBuffer, exitsMesh)

class cOFModelConvexPoly:
    self._polygon: "cConvexPoly" = None

    # public:  (we are all consenting adults here)

    def __init__(self, polygon):
        def _polygon(self, polygon):
            pass  # TODO(snake): port the rest of this
    def edges(self) -> "tSigned32":
        return _polygon.sides()
    def sideOfBoundaryForPoint(self, edge, p) -> "eSide":
        l = _polygon.getBoundaryLine(edge)
        return l.side(p)
    def sideOfLineForVertex(self, l, vertex) -> "eSide":
        return l.side(_polygon.vertex(vertex))
void
def FacesOverlappedByOverlappingPolygon_OF(centreF, polygon, openQueueBuffer, resultBuffer, exitsMesh):
    cOFModelConvexPoly modelPolygon(polygon)
    FacesOverlappedByOverlappingPolygon(centreF, modelPolygon, openQueueBuffer, resultBuffer, exitsMesh)

class cOFModelIntersectionAndOffsetPoly:
    self._centre: "tIntersection" = None
    self._offsetPoly: "cConvexPoly" = None

    # public:  (we are all consenting adults here)

    def __init__(self, centre, offsetPoly):
        _centre(centre),
    def _offsetPoly(self, offsetPoly):
        pass  # TODO(snake): port the rest of this
    def edges(self) -> "tSigned32":
        return _offsetPoly.sides()
    def sideOfBoundaryForPoint(self, edge, p) -> "eSide":
        tLine l(p - _offsetPoly.vertex(edge), p - _offsetPoly.vertex_WrappedAround(edge + 1))
        return l.side(_centre)
    def sideOfLineForVertex(self, l, vertex) -> "eSide":
        return l.side(_centre + _offsetPoly.vertex(vertex))
void
def FacesOverlappedByOverlappingPolygon_OF(centreF, centreP, offsetPoly, openQueueBuffer, resultBuffer, exitsMesh):
    cOFModelIntersectionAndOffsetPoly polygon(centreP, offsetPoly)
    FacesOverlappedByOverlappingPolygon(centreF, polygon, openQueueBuffer, resultBuffer, exitsMesh)

bool
def ShapeCollidesWithMeshEdge(qc, centreF, polygon):
    openQueueBuffer = qc.lockFaceBuffer()
    resultBuffer = qc.lockFaceFlagVector()
    exitsMesh: "bool" = None
    FacesOverlappedByOverlappingPolygon_OF(centreF, polygon, openQueueBuffer, resultBuffer, exitsMesh)
    qc.releaseFlagVector()
    qc.releaseGeneralPurposeBuffer()
    return exitsMesh

bool: "static" = None
def FaceIsCompletelyContained(polygon, f):
    e = tMesh.beginEdge(f)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if not polygon.pointCollides2D(GetVertexPoint(e)):
            return False
    while e += 1 != tMesh.beginEdge(f):
        return True

void
def CircuitsForInfiniteCylinder(mesh, polygon, containedExternalFaces, appendTo):
    # get circuit parts and completely contained external faces

    list circuits
    list circuitEnds

    list info(polygon.sides() * 2)

    f = mesh.beginFace()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if f.isExternal():
            if FaceIsCompletelyContained(polygon, f):
                containedExternalFaces.push_back(f)
            continue
        if PolygonIsEntirelyWithinStartFace(f, polygon):
            e: "cCircuitElement" = None
            e = CircuitForPolygonEntirelyWithinStartFace(f, polygon)
            appendTo.push_back(tMeshCutSequence)
            appendTo.back().push_back(cMeshCut(e))
            continue
        numberOfEntries = GetEntriesAndExits(f, polygon, info)
        AddCircuitPartsInFace(info, numberOfEntries, polygon, circuits, circuitEnds)
    while (f += 1).valid():

        CircuitsFromCircuitParts(circuits, circuitEnds, appendTo)

#void
#GetSquareBounds(
#        const cInternalPosition& centre,
#        tSigned32 radius,
#        std::list<tFace>& containedExternalFaces,
#        tMeshCircuits& appendTo
#        )
#{
#    tPoint* pointArray = new tPoint[4];
#    pointArray[0] = centre.p + tPoint(-radius, radius, SHAPE_RANGE);
#    pointArray[1] = centre.p + tPoint(radius, radius, SHAPE_RANGE);
#    pointArray[2] = centre.p + tPoint(radius, -radius, SHAPE_RANGE);
#    pointArray[3] = centre.p + tPoint(-radius, -radius, SHAPE_RANGE);
#    cConvexPoly polygon(4, pointArray);
#    CircuitsForOverlappingPolygon(centre.f, polygon, containedExternalFaces, appendTo);
#}
