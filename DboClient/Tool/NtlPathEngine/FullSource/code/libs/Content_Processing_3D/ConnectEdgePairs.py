# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/ConnectEdgePairs.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/ConnectEdgePairs.cpp` (290 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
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
from ConnectEdgePairs import *  # noqa: F403 (it is fine)
from tMesh_Dynamic import *  # noqa: F403 (it is fine)
from common.Containers.CollapsedVectorVector import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from common.STL.algorithm import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.TemplateMesh.ValidateMeshConnections import *  # noqa: F403 (it is fine)


#static void
#SplitEdgeByVerts(
#        tMesh_Dynamic& mesh,
#        tEdge_Dynamic e,
#        tEdge_Dynamic* vertsPtr, tSigned32 verts
#        )
#{
#    cDynamicPoint3 base = e.vertex()->dynamicPoint(vertices);
#    cDynamicPoint3 axis = e.next().vertex()->dynamicPoint(vertices);
#    axis -= base;
#    tSigned32 j;
#    for(j = 0; j != verts; ++j)
#    {
#        tVertex_Dynamic v = vertsPtr[j].next().vertex();
#        cDynamicPoint3 offset = v->dynamicPoint(vertices);
#        offset -= base;
#        if(offset.isOnAxis_NotInclusive_KnownToBeInline(axis))
#        {
#            mesh.splitEdge(e, *v);
#            SplitEdgeByVerts(mesh, e.next(), vertsPtr + j + 1, verts - (j + 1));
#            SplitEdgeByVerts(mesh, e, vertsPtr + j + 1, verts - (j + 1));
#            return;
#        }
#    }
#}

class cDistanceAlongSharedAxisPredicate:
    self._vertices: "cBSPVertices" = None
    self._axis: "cDynamicPoint3" = None
    # public:  (we are all consenting adults here)
    def __init__(self, vertices, axis):
        _vertices(vertices),
    def _axis(self, axis):
        pass  # TODO(snake): port the rest of this
    def __operator___(self, lhs, rhs) -> "bool":
        #...... optimise - only need to compare one component
        if lhs == rhs:
            return False
        offset = rhs.vertex().dynamicPoint(*_vertices)
        offset -= lhs.vertex().dynamicPoint(*_vertices)
        if offset.isZero():
            return False
        direction = _axis.direction_KnownToBeInline(offset)
        return direction == DIRECTION_FORWARD

void: "static" = None
def Update_E1StartMatchesE2End(vertices, mesh, predicate, edgesPtr1, edges1, edgesPtr2, edges2):
    e1 = edgesPtr1[0]
    e2 = edgesPtr2[0]
    if e1.next().vertex().dynamicPoint(vertices) == e2.vertex().dynamicPoint(vertices):
        mesh.connectEdges(e1, e2)
        edgesPtr1 += 1
        edges1 -= 1
        edgesPtr2 += 1
        edges2 -= 1
        return
    if predicate(e1.next(), e2):
        mesh.splitEdge(e2, *e1.next().vertex())
        mesh.connectEdges(e1, e2.next())
        edgesPtr1 += 1
        edges1 -= 1
    else:
        mesh.splitEdge(e1, *e2.vertex())
        mesh.connectEdges(e1, e2)
        *edgesPtr1 = e1.next()
        edgesPtr2 += 1
        edges2 -= 1

void: "static" = None
def Update_E1StartBeforeE2End(vertices, mesh, predicate, edgesPtr1, edges1, edgesPtr2, edges2):
    e1 = edgesPtr1[0]
    e2 = edgesPtr2[0]
    if predicate(e2.next(), e1.next()):
        # e2 end vertex splits e1
        mesh.splitEdge(e1, *e2.next().vertex())
        *edgesPtr1 = e1.next()
        Update_E1StartMatchesE2End(vertices, mesh, predicate, edgesPtr1, edges1, edgesPtr2, edges2)
    else:
        # e1 is completely before, or ends exactly on e2 end vertex
        edgesPtr1 += 1
        edges1 -= 1

void: "static" = None
def Update_E2EndBeforeE1Start(vertices, mesh, predicate, edgesPtr1, edges1, edgesPtr2, edges2):
    e1 = edgesPtr1[0]
    e2 = edgesPtr2[0]
    if predicate(e1, e2):
        # e1 start vertex splits e2
        mesh.splitEdge(e2, *e1.vertex())
        Update_E1StartMatchesE2End(vertices, mesh, predicate, edgesPtr1, edges1, edgesPtr2, edges2)
    else:
        # e2 is completely before, or starts exactly on e1 start vertex
        edgesPtr2 += 1
        edges2 -= 1

void: "static" = None
def ConnectEdgePairs(vertices, mesh, edgesPtr1, edges1, edgesPtr2, edges2):
    if edges1 == 0 or edges2 == 0:
        return

    # sort the edges in order of distances along the shared axis

    axis = GetEdgeAxis3(vertices, edgesPtr1[0])
    cDistanceAlongSharedAxisPredicate predicate(vertices, axis)

    std.sort(edgesPtr1, edgesPtr1 + edges1, predicate)
    std.sort(edgesPtr2, edgesPtr2 + edges2, predicate)

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        e1 = edgesPtr1[0]
        e2 = edgesPtr2[0]
        if e1.vertex().dynamicPoint(vertices) == e2.next().vertex().dynamicPoint(vertices):
            Update_E1StartMatchesE2End(vertices, mesh, predicate, edgesPtr1, edges1, edgesPtr2, edges2)
        else:
            if predicate(e1, e2.next()):
                Update_E1StartBeforeE2End(vertices, mesh, predicate, edgesPtr1, edges1, edgesPtr2, edges2)
        else:
            Update_E2EndBeforeE1Start(vertices, mesh, predicate, edgesPtr1, edges1, edgesPtr2, edges2)
    while edges1 and edges2:
        pass  # TODO(snake): port the rest of this

    void
def ConnectEdgePairs(vertices, mesh, progressCallBack):
    assertF(ValidateMeshConnections(mesh))

    # count entries first, so we can use cCollapsedVectorVector, and avoid lots of memory overhead

    edgesPerIndex: "list" = None
    f = mesh.beginFace()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if f.wasDiscarded():
            continue
        e = tMesh_Dynamic.beginEdge(f)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if e._pairIndex == -1:
                continue
            assertD(not e.twin().valid())
            assertD(e._pairIndex >= 0)
            if e._pairIndex >= SizeL(edgesPerIndex):
                edgesPerIndex.resize(e._pairIndex + 1, 0)
            edgesPerIndex[e._pairIndex]++
        while e.toNextInFace():
            pass  # TODO(snake): port the rest of this
        while (f += 1).valid():

            # now go ahead and build the lookup

            cCollapsedVectorVector<tEdge_Dynamic> lookup(edgesPerIndex)
    f = mesh.beginFace()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if f.wasDiscarded():
            continue
        e = tMesh_Dynamic.beginEdge(f)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if e._pairIndex == -1:
                continue
            assertD(not e.twin().valid())
            edgesPerIndex -= 1[e._pairIndex]
            lookup[e._pairIndex][edgesPerIndex[e._pairIndex]] = e
        while e.toNextInFace():
            pass  # TODO(snake): port the rest of this
        while (f += 1).valid():

            # note that this will be rounded down in the case where all pairs for the last entry encountered have been discarded

            pairs = SizeL(edgesPerIndex) / 2

    # process and connect per pair index

    i: "tSigned32" = None
    for i in range(0, pairs):
        if progressCallBack:
            progressCallBack.updateProgressL("Connecting edge pairs", i, pairs)
        ConnectEdgePairs( vertices, mesh, lookup[i * 2], lookup.subVectorSize(i * 2), lookup[i * 2 + 1], lookup.subVectorSize(i * 2 + 1) )
