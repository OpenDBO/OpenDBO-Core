# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/ConnectBoundaries.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/ConnectBoundaries.cpp` (421 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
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
from ConnectBoundaries import *  # noqa: F403 (it is fine)
from tMesh_Dynamic import *  # noqa: F403 (it is fine)
from Plane import *  # noqa: F403 (it is fine)
from SideOfPlane import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)
from common.TemplateMesh.Helper import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from common.STL.map import *  # noqa: F403 (it is fine)

class cDynamicVertexLookup:
    self._vertices: "cBSPVertices" = None
    self._splitters: "list" = None
    tMap = dict
    self._map: "tMap" = None

    def sideOfAnotherFaceSharingEdgeGeometry(self, sharedEdge1, sharedEdge2) -> "eSideOfPlane": ...
    def connectingSurfaceIsBehind(self, eConnecting, e1, e2) -> "bool": ...

    def edgesMatch(self, v, testV, connectsToFirstEdge) -> "bool": ...
    def edgesMatch(self, matchStartOfE, e, testE) -> "bool": ...

    # public:  (we are all consenting adults here)

    def __init__(self, vertices, splitters):
        _vertices(vertices),
    def _splitters(self, splitters):
        pass  # TODO(snake): port the rest of this

    void
    def add(self, v):
        p = v.approximatedPoint3(_vertices, WORLD_RANGE)
        _map[p].push_back(v)

    def getMatch(self, v, connectsToFirstEdge) -> "tVertex_Dynamic": ...

    #    typedef typename tMap::iterator iterator;
    #    iterator begin()
    #    {
    #        return _map.begin();
    #    }
    #    iterator end()
    #    {
    #        return _map.end();
    #    }

eSideOfPlane
def sideOfAnotherFaceSharingEdgeGeometry(self, e1, e2):
    plane = _splitters[e1.face()._splitterIndex]
    assertD(CountEdgesAround(e2) >= 3)
    test = e2.next().next()
    side: "eSideOfPlane" = None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        side = SideOfPlane(plane, test.vertex().dynamicPoint(_vertices))
        if side != ON_PLANE:
            return side
        test += 1
    while test != e2:
        return ON_PLANE

bool
def connectingSurfaceIsBehind(self, eConnecting, e1, e2):
    side1 = sideOfAnotherFaceSharingEdgeGeometry(eConnecting, e1)
    side2 = sideOfAnotherFaceSharingEdgeGeometry(eConnecting, e2)
    if side1 != side2:
        match side1:
            case IN_FRONT:
                return True
            case BEHIND:
                return False
            case ON_PLANE:
                return side2 == BEHIND
    side = sideOfAnotherFaceSharingEdgeGeometry(e1, e2)
    assertR(side != ON_PLANE)
    return side == BEHIND

bool
def edgesMatch(self, v, testV, connectsToFirstEdge):
    if testV.entryIsDead() or testV.isInternalVertex():
        return False
    if v == testV:
        return False
    if v.dynamicPoint(_vertices) != testV.dynamicPoint(_vertices):
        return False
    cDynamicPoint3 axis, testAxis
    axis = GetEdgeAxis3(_vertices, tMesh_Dynamic.firstEdge(v))
    testAxis = GetEdgeAxis3(_vertices, tMesh_Dynamic.lastEdge(testV).prev())
    if axis.inLine(testAxis) and axis.direction_KnownToBeInline(testAxis) == DIRECTION_BACK:
        connectsToFirstEdge = True
        return True
    axis = GetEdgeAxis3(_vertices, tMesh_Dynamic.lastEdge(v).prev())
    testAxis = GetEdgeAxis3(_vertices, tMesh_Dynamic.firstEdge(testV))
    if axis.inLine(testAxis) and axis.direction_KnownToBeInline(testAxis) == DIRECTION_BACK:
        connectsToFirstEdge = False
        return True
    return False
bool
def edgesMatch(self, matchStartOfE, e, testE):
    if matchStartOfE:
        if e.vertex().dynamicPoint(_vertices) != testE.next().vertex().dynamicPoint(_vertices):
            return False
    else:
        if e.next().vertex().dynamicPoint(_vertices) != testE.vertex().dynamicPoint(_vertices):
            return False
    cDynamicPoint3 axis, testAxis
    axis = GetEdgeAxis3(_vertices, e)
    testAxis = GetEdgeAxis3(_vertices, testE)
    if axis.inLine(testAxis) and axis.direction_KnownToBeInline(testAxis) == DIRECTION_BACK:
        return True
    return False

tVertex_Dynamic
def getMatch(self, v, connectsToFirstEdge):
    p = v.approximatedPoint3(_vertices, WORLD_RANGE)
    i = _map.find(p)
    assertR(i != _map.end())
    vec = i.second
    j = 0
    while not edgesMatch(v, vec[j], connectsToFirstEdge):
        j += 1
        #        assertR(j != SizeL(vec));
        if j == SizeL(vec):
            return tMesh_Dynamic.endVertex()
    best = vec[j]
    tEdge_Dynamic connectingE, bestE
    j += 1
    if connectsToFirstEdge:
        connectingE = tMesh_Dynamic.firstEdge(v)
        bestE = tMesh_Dynamic.lastEdge(v).prev()
        while True:  # was: for(; j != SizeL(vec); ++j)  TODO(snake): figure out what this loop does
            if vec[j].entryIsDead() or vec[j].isInternalVertex():
                continue
            if v == vec[j]:
                continue
            candidateE = tMesh_Dynamic.lastEdge(vec[j]).prev()
            if not edgesMatch(connectsToFirstEdge, connectingE, candidateE):
                continue
            if connectingSurfaceIsBehind(connectingE, bestE, candidateE):
                best = vec[j]
                bestE = candidateE
    else:
        connectingE = tMesh_Dynamic.lastEdge(v).prev()
        bestE = tMesh_Dynamic.firstEdge(v)
        while True:  # was: for(; j != SizeL(vec); ++j)  TODO(snake): figure out what this loop does
            if vec[j].entryIsDead() or vec[j].isInternalVertex():
                continue
            if v == vec[j]:
                continue
            candidateE = tMesh_Dynamic.firstEdge(vec[j])
            if not edgesMatch(connectsToFirstEdge, connectingE, candidateE):
                continue
            if connectingSurfaceIsBehind(connectingE, bestE, candidateE):
                best = vec[j]
                bestE = candidateE
    return best

void: "static" = None
def SplitAndJoin(vertices, mesh, e, targetE):
    offset = e.next().vertex().dynamicPoint(vertices)
    offset -= targetE.vertex().dynamicPoint(vertices)
    dir = GetEdgeAxis3(vertices, e).direction_KnownToBeInline(offset)
    if dir == DIRECTION_FORWARD:
        mesh.splitEdge(e, *targetE.vertex())
        vAdded = e.next().vertex()
        mesh.connectEdges(targetE, e)
        assertD(vAdded.entryIsDead())  # ConnectFromVertex guarantees not to permanently create any verts
    else:
        mesh.splitEdge(targetE, *e.next().vertex())
        targetE += 1
        vAdded = targetE.vertex()
        mesh.connectEdges(e, targetE)
        assertD(vAdded.entryIsDead())  # ConnectFromVertex guarantees not to permanently create any verts

void: "static" = None
def FollowConnectionIfPossible(vertices, mesh, v):
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        tEdge_Dynamic e, targetE
        e = tMesh_Dynamic.firstEdge(v)
        targetE = tMesh_Dynamic.lastEdge(v).prev()
        if e.next().vertex().dynamicPoint(vertices) == targetE.vertex().dynamicPoint(vertices):
            mesh.connectEdges(e, targetE)
        else:
            axis = GetEdgeAxis3(vertices, e)
            targetAxis = GetEdgeAxis3(vertices, targetE)
            if not axis.inLine(targetAxis):
                return
            if axis.direction_KnownToBeInline(targetAxis) != DIRECTION_BACK:
                return
            SplitAndJoin(vertices, mesh, e, targetE)
        v = e.next().vertex()
    while not v.isInternalVertex():
        pass  # TODO(snake): port the rest of this

    void: "static" = None
def ConnectFromVertex(vertices, mesh, v, targetV, connectsToFirstEdge):
    tEdge_Dynamic e, targetE
    if connectsToFirstEdge:
        e = tMesh_Dynamic.firstEdge(v)
        targetE = tMesh_Dynamic.lastEdge(targetV).prev()
    else:
        e = tMesh_Dynamic.firstEdge(targetV)
        targetE = tMesh_Dynamic.lastEdge(v).prev()
    if e.next().vertex().dynamicPoint(vertices) != targetE.vertex().dynamicPoint(vertices):
        assertD(GetEdgeAxis3(vertices, e).inLine(GetEdgeAxis3(vertices, targetE)) and GetEdgeAxis3(vertices, e).direction_KnownToBeInline(GetEdgeAxis3(vertices, targetE)) == DIRECTION_BACK)
        # one of these edges needs to be split before the connect
        SplitAndJoin(vertices, mesh, e, targetE)
    else:
        mesh.connectEdges(e, targetE)
    assertD(not e.next().vertex().isInternalVertex())
    FollowConnectionIfPossible(vertices, mesh, e.next().vertex())
    if not e.vertex().isInternalVertex():
        FollowConnectionIfPossible(vertices, mesh, e.vertex())

bool
def ConnectBoundaries(vertices, mesh, splitters, progressCallBack):
    cDynamicVertexLookup lookup(vertices, splitters)
    toProcess: "list" = None

    # add all boundary vertices to the map
    # (and a toProcess vector, for simplicity - we could also iterate through the map, or again through the mesh itself)

    v = mesh.beginVertex()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if v.isInternalVertex():
            continue
        if tMesh_Dynamic.firstEdge(v).face().wasDiscarded():
            continue
        lookup.add(v)
        toProcess.push_back(v)
    while (v += 1).valid():

        # now loop through verts again, connecting as we go

        reportedMatchError = False

    toProcessAgain: "list" = None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        i: "tSigned32" = None
        for i in range(0, SizeL(toProcess)):
            v = toProcess[i]
            if v.entryIsDead() or v.isInternalVertex():
                continue  # already processed as the target of a previous connection
            if progressCallBack:
                progressCallBack.updateProgressL("Connecting boundaries", i, SizeL(toProcess) + SizeL(toProcessAgain))
            connectsToFirstEdge: "bool" = None
            targetV = lookup.getMatch(v, connectsToFirstEdge)
            #            assertR(targetV.valid());
            if not targetV.valid():
                # this can happen, for example, if v was at a T-junction
                # otherwise, this is an indication that boundaries do not match in the geometry passed in
                if not reportedMatchError:
                    axis1 = GetEdgeAxis3(vertices, tMesh_Dynamic.firstEdge(v))
                    axis2 = GetEdgeAxis3(vertices, tMesh_Dynamic.lastEdge(v).prev())
                    if not axis1.inLine(axis2) or axis1.direction_KnownToBeInline(axis2) != DIRECTION_FORWARD:
                        Error("NonFatal", "ConnectBoundaries(): failed to find a match at vertex. Looks like boundaries in the geometry passed in do not match.")
                        reportedMatchError = True
                continue
            ConnectFromVertex(vertices, mesh, v, targetV, connectsToFirstEdge)
            if not v.entryIsDead() and not v.isInternalVertex():
                toProcessAgain.push_back(v)
        toProcess.swap(toProcessAgain)
        toProcessAgain.resize(0)
    while not toProcess.empty():

        return reportedMatchError
