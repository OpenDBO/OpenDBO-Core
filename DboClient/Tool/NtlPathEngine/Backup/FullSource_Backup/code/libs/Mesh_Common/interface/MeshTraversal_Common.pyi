# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh_Common/interface/MeshTraversal_Common.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh_Common/interface/MeshTraversal_Common.h` (336 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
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

# #ifndef MESH_TRAVERSAL_COMMON_DEFINED  (preprocessor? i barely know her)
MESH_TRAVERSAL_COMMON_DEFINED = True

from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.iPointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Point_PointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint_Multiplication import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.Mesh import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.Vertex import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.GeometryOverlay import *  # noqa: F403 (it is fine)
from common.TemplateMesh.MeshElement import *  # noqa: F403 (it is fine)

# template <class tEdge> void  (duck typing has entered the chat)
def FacingRange_EntryUnknown(line, edge, firstfacing, lastfacing):
    if line.side(GetEdgeLine(edge))==SIDE_RIGHT:
        firstfacing=edge
        prev = edge.prev()
        while line.side(GetEdgeLine(prev))==SIDE_RIGHT:
            firstfacing=prev
            prev -= 1
        lastfacing=edge
    else:
        firstfacing=edge
        while line.side(GetEdgeLine(firstfacing))!=SIDE_RIGHT:
            firstfacing += 1
            assertD(firstfacing!=edge)
        lastfacing=firstfacing
    next: "tEdge" = None
    next=lastfacing
    next += 1
    while next!=firstfacing.prev() and line.side(GetEdgeLine(next))==SIDE_RIGHT:
        lastfacing=next
        next += 1

# template <class tEdge, class tOverlay> void  (duck typing has entered the chat)
def FacingRange_EntryUnknown(line, edge, firstfacing, lastfacing, overlay):
    if line.side(overlay.getEdgeLine(edge))==SIDE_RIGHT:
        firstfacing=edge
        prev = edge.prev()
        while line.side(overlay.getEdgeLine(prev))==SIDE_RIGHT:
            firstfacing=prev
            prev -= 1
        lastfacing=edge
    else:
        firstfacing=edge
        while line.side(overlay.getEdgeLine(firstfacing))!=SIDE_RIGHT:
            firstfacing += 1
            assertD(firstfacing!=edge)
        lastfacing=firstfacing
    next: "tEdge" = None
    next=lastfacing
    next += 1
    while next!=firstfacing.prev() and line.side(overlay.getEdgeLine(next))==SIDE_RIGHT:
        lastfacing=next
        next += 1

# template <class tEdge> void  (duck typing has entered the chat)
def FacingRange_Direction_EntryUnknown(direction, edge, firstfacing, lastfacing):
    if direction.side(GetEdgeLine(edge).axis())==SIDE_RIGHT:
        firstfacing=edge
        prev = edge.prev()
        while direction.side(GetEdgeLine(prev).axis())==SIDE_RIGHT:
            firstfacing=prev
            prev -= 1
        lastfacing=edge
    else:
        firstfacing=edge
        while direction.side(GetEdgeLine(firstfacing).axis())!=SIDE_RIGHT:
            firstfacing += 1
            assertD(firstfacing!=edge)
        lastfacing=firstfacing
    next: "tEdge" = None
    next=lastfacing
    next += 1
    while next!=firstfacing.prev() and direction.side(GetEdgeLine(next).axis())==SIDE_RIGHT:
        lastfacing=next
        next += 1

# template <class tEdge> tEdge  (duck typing has entered the chat)
def ExitEdge_CrossesVertex(line, firstfacing, lastfacing, crossesvertex):
    next: "tEdge" = None
    side: "eSide" = None

    # check side of start of first
    side=line.side(GetVertexPoint(firstfacing))
    assertD(side!=SIDE_RIGHT)
    if side==SIDE_CENTRE:
        crossesvertex=True
        return firstfacing

    while firstfacing!=lastfacing:
        # check side of intersection

        next=firstfacing
        next += 1

        side=line.side(GetVertexPoint(next))
        if side==SIDE_CENTRE:
            crossesvertex=True
            return next
        if side==SIDE_RIGHT:
            crossesvertex=False
            return firstfacing
        firstfacing=next

    # check side of end of last
    next=lastfacing
    next += 1
    side=line.side(GetVertexPoint(next))
    assertD(side!=SIDE_LEFT)
    if side==SIDE_CENTRE:
        crossesvertex=True
        return lastfacing.next()

    crossesvertex=False
    return lastfacing

# template <class tEdge, class tOverlay> tEdge  (duck typing has entered the chat)
def ExitEdge_CrossesVertex(line, firstfacing, lastfacing, crossesvertex, overlay):
    next: "tEdge" = None
    side: "eSide" = None

    # check side of start of first
    side=line.side(overlay.getVertexPoint(firstfacing))
    assertD(side!=SIDE_RIGHT)
    if side==SIDE_CENTRE:
        crossesvertex=True
        return firstfacing

    while firstfacing!=lastfacing:
        # check side of intersection

        next=firstfacing
        next += 1

        side=line.side(overlay.getVertexPoint(next))
        if side==SIDE_CENTRE:
            crossesvertex=True
            return next
        if side==SIDE_RIGHT:
            crossesvertex=False
            return firstfacing
        firstfacing=next

    # check side of end of last
    next=lastfacing
    next += 1
    side=line.side(overlay.getVertexPoint(next))
    assertD(side!=SIDE_LEFT)
    if side==SIDE_CENTRE:
        crossesvertex=True
        return lastfacing.next()

    crossesvertex=False
    return lastfacing

# template <class tMesh> bool  (duck typing has entered the chat)
def TraverseTowardsTarget_OverlappingFaces(f, line, spinThroughSide, target, crossed, atVertex, exited):
    tEdge = typename tMesh.edge
    assertD(not f.isExternal())
    tEdge firstFacing, lastFacing
    FacingRange_EntryUnknown(line, tMesh.beginEdge(f), firstFacing, lastFacing)
    crossed = ExitEdge_CrossesVertex(line, firstFacing, lastFacing, atVertex)
    if atVertex:
        p = GetVertexPoint(crossed)
        tLine bound(p, p + line.axis().right90())
        if target.sideOfLine(bound) != SIDE_LEFT:
            exited = False
            return False  # completed at or before vertex
        if spinThroughSide == SIDE_RIGHT:
            e = crossed.twin().next()
            f = e.face()
            if f.isExternal():
                exited = True
                return False
            while line.axis().side(GetEdgeAxis(e)) == SIDE_RIGHT:
                e = e.twin().next()
                f = e.face()
        else:
            assertD(spinThroughSide == SIDE_LEFT)
            e = crossed.prev().twin().prev()
            f = e.face()
            if f.isExternal():
                exited = True
                return False
            while line.axis().side(GetEdgeAxis(e.twin())) == SIDE_LEFT:
                assertD(not f.isExternal())
                e = e.twin().prev()
                f = e.face()
    else:
        assertD(line.side(GetEdgeLine(crossed)) == SIDE_RIGHT)
        side = target.sideOfLine(GetEdgeLine(crossed))
        if side != SIDE_LEFT:
            exited = False
            return False  # traversal completed
        f = crossed.twin().face()
        if f.isExternal():
            exited = True
            return False
    return True

# template <class T, class tOverlay>  (duck typing has entered the chat)
def ExternalVertexIsInLine(last, overlay) -> "bool":
    assertD(last.face().isExternal())
    first = last.prev().twin()
    if overlay.getEdgeAxis(first).side(overlay.getEdgeAxis(last)) == SIDE_CENTRE:
        return SpinCountAroundVertex(last) == 1
    return False

# #endif
