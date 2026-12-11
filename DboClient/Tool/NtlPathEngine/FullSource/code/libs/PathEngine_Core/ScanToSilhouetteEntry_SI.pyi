# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/ScanToSilhouetteEntry_SI.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/ScanToSilhouetteEntry_SI.h` (168 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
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
    nextEdgeCrossed = ExitEdge_CrossesVertex(line, firstFacing, lastFacing, atVertex)
    if atVertex:
        side = line.axis().side(tPoint(1, 0, 1))
        if side == SIDE_CENTRE:
            side = line.axis().side(tPoint(0, 1, 1))
        if side == SIDE_RIGHT:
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
    tEdge firstFacing, lastFacing
    FacingRange_EntryUnknown(line, tMesh.beginEdge(f), firstFacing, lastFacing)
    side: "eSide" = None
    side = SideOfLine_SI(line, firstFacing.vertex())
    if side == SIDE_RIGHT:
        return False
    side = SideOfLine_SI(line, lastFacing.next().vertex())
    if side == SIDE_LEFT:
        return False
    entryEdge = lastFacing.next()
    endE = firstFacing.prev()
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
