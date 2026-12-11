# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh_Common/interface/MeshTraversal_SI.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh_Common/interface/MeshTraversal_SI.h` (287 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef MESH_TRAVERSAL_SI_INCLUDED  (preprocessor? i barely know her)
MESH_TRAVERSAL_SI_INCLUDED = True

from libs.Geometry.interface.StandardIotas import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_Common import *  # noqa: F403 (it is fine)

# template <class tEdge> eSide  (duck typing has entered the chat)
def SideOfEdge_SI(e):
    return OtherSide(SideOfLine_SI(GetEdgeLine(e)))

# template <class tEdge> tEdge  (duck typing has entered the chat)
def NextEdgeCrossed_SI(e, line):
    assertD(not e.face().isExternal())
    tEdge firstFacing, lastFacing
    FacingRange_EntryUnknown(line, e, firstFacing, lastFacing)
    atVertex: "bool" = None
    nextEdgeCrossed = ExitEdge_CrossesVertex(line, firstFacing, lastFacing, atVertex)
    if atVertex:
        side = line.axis().side(tPoint(1, 0, 1))
        if side == SIDE_CENTRE:
            side = line.axis().side(tPoint(0, 1, 1))
        if side == SIDE_RIGHT:
            assertD(nextEdgeCrossed != firstFacing)
            nextEdgeCrossed -= 1
    assertD(line.side(GetEdgeLine(nextEdgeCrossed)) == SIDE_RIGHT)
    return nextEdgeCrossed

# template <class tMesh, class tPointLike> bool  (duck typing has entered the chat)
def TraverseTowardsTarget_SI(f, line, target, edgeCrossed):
    typename tMesh.edge firstFacing, lastFacing
    FacingRange_EntryUnknown(line, tMesh.beginEdge(f), firstFacing, lastFacing)
    atVertex: "bool" = None
    typename tMesh.edge nextEdgeCrossed = ExitEdge_CrossesVertex(line, firstFacing, lastFacing, atVertex)
    if atVertex and SideOfLine_SI(line) == SIDE_RIGHT:
        assertD(nextEdgeCrossed != firstFacing)
        nextEdgeCrossed -= 1
    assertD(line.side(GetEdgeLine(nextEdgeCrossed)) == SIDE_RIGHT)
    if SideOfEdge_SI(nextEdgeCrossed, target) == SIDE_RIGHT:
        return False
    edgeCrossed = nextEdgeCrossed
    f = edgeCrossed.twin().face()
    return not f.isExternal()
# template <class tMesh, class tPointLike> bool  (duck typing has entered the chat)
def TraverseToTarget_SI(f, line, target, crossed):
    result = TraverseTowardsTarget_SI<tMesh, tPointLike>(f, line, target, crossed)
    assertD(not f.isExternal())
    return result

# template <class tMesh> bool  (duck typing has entered the chat)
def TraverseToExit_SI(f, line, crossed):
    typename tMesh.edge firstFacing, lastFacing
    FacingRange_EntryUnknown(line, tMesh.beginEdge(f), firstFacing, lastFacing)
    atVertex: "bool" = None
    crossed = ExitEdge_CrossesVertex(line, firstFacing, lastFacing, atVertex)
    if atVertex:
        side = line.axis().side(tPoint(1, 0, 1))
        if side == SIDE_CENTRE:
            side = line.axis().side(tPoint(0, 1, 1))
        if side == SIDE_RIGHT:
            crossed -= 1
    f = crossed.twin().face()
    return not f.isExternal()

# template <class tEdge, class tPointLike> eSide  (duck typing has entered the chat)
def SideOfEdge_SI(e, p):
    result = SideOfLine(GetEdgeLine(e), p)
    if result == SIDE_CENTRE:
        result = OtherSide(SideOfLine_SI(GetEdgeLine(e)))
    return result

# template <class tVertex> eSide  (duck typing has entered the chat)
def SideOfLine_SI(l, v):
    result = l.side(GetVertexPoint(v))
    if result == SIDE_CENTRE:
        result = SideOfLine_SI(l)
    return result

# template <class tMesh> bool  (duck typing has entered the chat)
def InfiniteLineEntersFace_SI(f, line, entryEdge):
    # first check whether the line actually crosses this face
    typename tMesh.edge firstFacing, lastFacing
    FacingRange_EntryUnknown(line, tMesh.beginEdge(f), firstFacing, lastFacing)
    side: "eSide" = None
    side = SideOfLine_SI(line, firstFacing.vertex())
    if side == SIDE_RIGHT:
        return False
    side = SideOfLine_SI(line, lastFacing.next().vertex())
    if side == SIDE_LEFT:
        return False
    entryEdge = lastFacing.next()
    typename tMesh.edge endE = firstFacing.prev()
    while entryEdge != endE and SideOfLine_SI(line, entryEdge.next().vertex()) == SIDE_RIGHT:
        entryEdge += 1
    return True

# template <class tMesh, class tPointLike> bool  (duck typing has entered the chat)
def PointIsInFace(f, p):
    typename tMesh.edge e = tMesh.beginEdge(f)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if SideOfEdge_SI(e, p) != SIDE_RIGHT:
            return False
    while e.toNextInFace():
        return True

# template <class tEdge> bool  (duck typing has entered the chat)
def EdgeHasPriority_SI(e):
    return SideOfEdge_SI(e) == SIDE_RIGHT

# template <class tMesh> bool  (duck typing has entered the chat)
def LineCrossesAndExitsFace_SI(f, line, exitEdge):
    typename tMesh.edge firstFacing, lastFacing
    FacingRange_EntryUnknown(line, tMesh.beginEdge(f), firstFacing, lastFacing)
    side: "eSide" = None
    side = SideOfLine_SI(line, firstFacing.vertex())
    if side == SIDE_RIGHT:
        return False
    side = SideOfLine_SI(line, lastFacing.next().vertex())
    if side == SIDE_LEFT:
        return False
    while firstFacing != lastFacing:
        side = SideOfLine_SI(line, firstFacing.next().vertex())
        if side == SIDE_RIGHT:
            exitEdge = firstFacing
            return SideOfEdge_SI(firstFacing, line.start()) == SIDE_RIGHT
            and SideOfEdge_SI(firstFacing, line.end()) == SIDE_LEFT
        firstFacing += 1
    exitEdge = firstFacing
    return SideOfEdge_SI(firstFacing, line.start()) == SIDE_RIGHT
    and SideOfEdge_SI(firstFacing, line.end()) == SIDE_LEFT

# Reversed standard iotas

# template <class tEdge, class tPointLike> eSide  (duck typing has entered the chat)
def SideOfEdge_ReverseSI(e, p):
    result = SideOfLine(GetEdgeLine(e), p)
    if result == SIDE_CENTRE:
        result = SideOfLine_SI(GetEdgeLine(e))
    return result

# template <class tMesh, class tPointLike> bool  (duck typing has entered the chat)
def TraverseTowardsTarget_ReverseSI(f, line, target, edgeCrossed):
    typename tMesh.edge firstFacing, lastFacing
    FacingRange_EntryUnknown(line, tMesh.beginEdge(f), firstFacing, lastFacing)
    atVertex: "bool" = None
    typename tMesh.edge nextEdgeCrossed = ExitEdge_CrossesVertex(line, firstFacing, lastFacing, atVertex)
    if atVertex and SideOfLine_SI(line) == SIDE_LEFT:
        assertD(nextEdgeCrossed != firstFacing)
        nextEdgeCrossed -= 1
    assertD(line.side(GetEdgeLine(nextEdgeCrossed)) == SIDE_RIGHT)
    if SideOfEdge_ReverseSI(nextEdgeCrossed, target) == SIDE_RIGHT:
        return False
    edgeCrossed = nextEdgeCrossed
    f = edgeCrossed.twin().face()
    return not f.isExternal()

# template <class tMesh, class tPointLike> typename tMesh::face  (duck typing has entered the chat)
def TranslateToOwned_SI(el, p):
    tEdge = typename tMesh.edge
    tVertex = typename tMesh.vertex
    match el.type():
        case _:
            invalid()
        case bMeshElement::
            FACE:
                pass  # TODO(snake): port the rest of this
        return el.asFace()
        case bMeshElement::
            EDGE:
                pass  # TODO(snake): port the rest of this
            e = el.asEdge()
            if EdgeHasPriority_SI(e):
                return e.face()
            return e.twin().face()
        case bMeshElement::
            VERTEX:
                pass  # TODO(snake): port the rest of this
            v = el.asVertex()
            e = tMesh.firstEdge(v)
            assertD(not VertexIsExternal(e))

            while 1:
                if SideOfEdge_SI(e) == SIDE_RIGHT and SideOfEdge_SI(e.prev()) == SIDE_RIGHT:
                    return e.face()
                iterate = e.toNextAroundVertex()
                assertD(iterate)

# template <class tMesh> typename tMesh::face  (duck typing has entered the chat)
def FaceAtEndOfLine(f, line):
    typename tMesh.edge crossed
    while TraverseTowardsTarget_SI<tMesh>(f, line, line.end(), crossed):
        pass  # TODO(snake): port the rest of this
    return f


# #endif
