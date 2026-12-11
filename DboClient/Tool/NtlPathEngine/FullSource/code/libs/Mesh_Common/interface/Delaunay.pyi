# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh_Common/interface/Delaunay.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh_Common/interface/Delaunay.h` (248 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from libs.Geometry.interface.tPoint_Multiplication import *  # noqa: F403 (it is fine)
from common.TemplateMesh.Helper import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

class cAngleAsComponents:
    self.x: "tPoint.tDistance" = None
    self.y: "tPoint.tDistance" = None
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass  # TODO(snake): port the rest of this
    def __init__(self, base, test):
        x=base.right90().dotProduct(test)
        y=base.dotProduct(test)

    def __operator__3e__(self, rhs) -> "bool":
        x = self.x
        #... provide abs() in largeinteger
        if tPoint.tMultiplier.isNegative(x):
            x=-x

        rhs_x = rhs.x
        if tPoint.tMultiplier.isNegative(rhs_x):
            rhs_x=-rhs_x

        tPoint.tMultipliedDistance l,r

        tPoint.tMultiplier.multiply(x, rhs.y, l)
        tPoint.tMultiplier.multiply(y, rhs_x, r)

        return l>r

def MinimumAngleFor_Old(p0, p1, p2, p3) -> "cAngleAsComponents":
    best: "cAngleAsComponents" = None
    candidate: "cAngleAsComponents" = None

    best=cAngleAsComponents(p1-p0,p2-p0)
    candidate=cAngleAsComponents(p3-p0,p2-p0)
    if best>candidate:
        best=candidate
    candidate=cAngleAsComponents(p1-p2,p0-p2)
    if best>candidate:
        best=candidate
    candidate=cAngleAsComponents(p3-p2,p0-p2)
    if best>candidate:
        best=candidate
    candidate=cAngleAsComponents(p0-p1,p2-p1)
    if best>candidate:
        best=candidate
    candidate=cAngleAsComponents(p0-p3,p2-p3)
    if best>candidate:
        best=candidate

    return best

def MinimumAngleForTri(p0, p1, p2) -> "cAngleAsComponents":
    d0 = (p1 - p0).lengthSquared()
    d1 = (p2 - p1).lengthSquared()
    d2 = (p0 - p2).lengthSquared()
    if d0 < d1:
        if d2 < d0:
            return cAngleAsComponents(p0 - p1, p2 - p1)
        return cAngleAsComponents(p0 - p2, p1 - p2)
    if d2 < d1:
        return cAngleAsComponents(p0 - p1, p2 - p1)
    return cAngleAsComponents(p1 - p0, p2 - p0)

def MinimumAngleFor(p0, p1, p2, p3) -> "cAngleAsComponents":
    best: "cAngleAsComponents" = None
    candidate: "cAngleAsComponents" = None

    best = MinimumAngleForTri(p0, p1, p2)
    candidate = MinimumAngleForTri(p0, p2, p3)
    if best > candidate:
        best = candidate

    return best

# template <class tMesh>  (duck typing has entered the chat)
def EdgeIsIllegal(edge) -> "bool":
    p = [None] * 4  # was tPoint[4]

    if GetEdgeLine(edge.twin().prev()).side(GetEdgeLine(edge.next()))!=SIDE_RIGHT:
        return False
    if GetEdgeLine(edge.prev()).side(GetEdgeLine(edge.twin().next()))!=SIDE_RIGHT:
        return False

    p[0]=GetVertexPoint(edge).point()
    p[1]=GetVertexPoint(edge.twin().prev()).point()
    p[2]=GetVertexPoint(edge.next()).point()
    p[3]=GetVertexPoint(edge.prev()).point()

    candidate = MinimumAngleFor(p[1], p[2], p[3], p[0])
    current = MinimumAngleFor(p[0], p[1], p[2], p[3])

    #    assertD(!(candidate > MinimumAngleFor_Old(p[1], p[2], p[3], p[0])));
    #    assertD(!(MinimumAngleFor_Old(p[1], p[2], p[3], p[0]) > candidate));
    #    assertD(!(current > MinimumAngleFor_Old(p[0], p[1], p[2], p[3])));
    #    assertD(!(MinimumAngleFor_Old(p[0], p[1], p[2], p[3]) > current));

    return candidate > current


# template <class tMesh>  (duck typing has entered the chat)
def Delaunay_Legacy(mesh) -> None:
    restart:
        pass  # TODO(snake): port the rest of this
    typename tMesh.face f=mesh.beginFace()
    while f.valid():
        if not f.isExternal():
            typename tMesh.edge e=tMesh.beginEdge(f)
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                if e.twin().face().isExternal():
                    continue
                if EdgeIsIllegal<tMesh>(e):
                    mesh.flipEdge(e)
                    raise GotoError('restart')  # python does not do goto. we are sorry.
            while e += 1!=tMesh.beginEdge(f):
                pass  # TODO(snake): port the rest of this
            f += 1

# template <class tMesh>  (duck typing has entered the chat)
class cDelaunayFilter_NoEdgesOnExternalFaces:
    tEdge = typename tMesh.edge
    # public:  (we are all consenting adults here)
    def __operator___(self, e) -> "bool":
        return e.face().isExternal() or e.twin().face().isExternal()

# template <class tMesh>  (duck typing has entered the chat)
class cDelaunayFilter_NoExternalEdges:
    tEdge = typename tMesh.edge
    # public:  (we are all consenting adults here)
    def __operator___(self, e) -> "bool":
        return not e.twin().valid()

# template <class tMesh, class tEdgeFilter>  (duck typing has entered the chat)
def Delaunay(mesh, filter) -> None:
    tEdge = typename tMesh.edge

    topIndex = 0
    e = mesh.beginEdge()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if e.index() > topIndex:
            topIndex = e.index()
    while e.toNextInMesh():

        list checked(topIndex + 1, False)

    restart:
        pass  # TODO(snake): port the rest of this
    e = mesh.beginEdge()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if checked[e.index()]:
            continue
        checked[e.index()] = True
        if filter(e):
            continue
        checked[e.twin().index()] = True
        if EdgeIsIllegal<tMesh>(e):
            assertD(CountEdgesAround(e) == 3 and CountEdgesAround(e.twin()) == 3)
            mesh.flipEdge(e)

            checked[e.next().index()] = False
            checked[e.prev().index()] = False
            checked[e.twin().next().index()] = False
            checked[e.twin().prev().index()] = False

            raise GotoError('restart')  # python does not do goto. we are sorry.
    while e.toNextInMesh():
        pass  # TODO(snake): port the rest of this
