# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh2D/MeshTraversal.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh2D/MeshTraversal.cpp` (394 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshTraversal import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Point_PointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Intersection_PointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.InfinitessimallyOffset_PointLike import *  # noqa: F403 (it is fine)
from platform_common.PointMultiplication import *  # noqa: F403 (it is fine)

bool
def TraversalExitsThrough(line, target, exit):
    edgeLine = GetEdgeLine(exit)
    if line.side(edgeLine) != SIDE_RIGHT:
        return False
    if line.side(edgeLine.start()) != SIDE_LEFT:
        return False
    if line.side(edgeLine.end()) != SIDE_RIGHT:
        return False
    return SideOfLine(edgeLine, target) == SIDE_LEFT
bool
def LineExitsThrough(line, exit):
    edgeLine = GetEdgeLine(exit)
    if line.side(edgeLine) != SIDE_RIGHT:
        return False
    if line.side(edgeLine.start()) != SIDE_LEFT:
        return False
    if line.side(edgeLine.end()) != SIDE_RIGHT:
        return False
    return True

def FacingRange(line, entryedge, firstfacing, lastfacing) -> None:
    firstfacing=entryedge
    firstfacing += 1
    assertD(firstfacing!=entryedge)
    while line.side(GetEdgeLine(firstfacing))!=SIDE_RIGHT:
        firstfacing += 1
        assertD(firstfacing!=entryedge)
    lastfacing=firstfacing
    next: "tMesh.edge" = None
    next=lastfacing
    next += 1
    while next!=entryedge and line.side(GetEdgeLine(next))==SIDE_RIGHT:
        lastfacing=next
        next += 1


def FacingRange_Angle_EntryUnknown(angle, edge, firstfacing, lastfacing) -> None:
    if angle.side(GetEdgeAxis(edge))==SIDE_RIGHT:
        firstfacing=edge
        prev = edge.prev()
        while angle.side(GetEdgeAxis(prev))==SIDE_RIGHT:
            firstfacing=prev
            prev -= 1
        lastfacing=edge
    else:
        firstfacing=edge
        while angle.side(GetEdgeAxis(firstfacing))!=SIDE_RIGHT:
            firstfacing += 1
            assertD(firstfacing!=edge)
        lastfacing=firstfacing
    next: "tMesh.edge" = None
    next=lastfacing
    next += 1
    while next!=firstfacing.prev() and angle.side(GetEdgeAxis(next))==SIDE_RIGHT:
        lastfacing=next
        next += 1

def ExitEdge_WhicheverSide(line, firstfacing, lastfacing) -> "tMesh.edge":
    next: "tMesh.edge" = None
    side: "eSide" = None

    while firstfacing!=lastfacing:
        # check side of intersection

        next=firstfacing
        next += 1

        side=line.side(GetVertexPoint(next))
        if side!=SIDE_LEFT:
            return firstfacing
        firstfacing=next
    return lastfacing


def ExitEdge_IntersectionAndOffset_CrossesVertex(startpoint, offset, firstfacing, lastfacing, crossesvertex) -> "tMesh.edge":
    next: "tMesh.edge" = None
    side: "eSide" = None
    p: "tPoint" = None
    subtractedline: "tLine" = None

    # check side of start of first
    p=GetVertexPoint(firstfacing)
    subtractedline=tLine(p-offset,p)
    side=OtherSide(subtractedline.side(startpoint))
    assertD(side!=SIDE_RIGHT)
    if side==SIDE_CENTRE:
        crossesvertex=True
        return firstfacing

    while firstfacing!=lastfacing:
        # check side of intersection

        next=firstfacing
        next += 1

        p=GetVertexPoint(next)
        subtractedline=tLine(p-offset,p)
        side=OtherSide(subtractedline.side(startpoint))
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
    p=GetVertexPoint(next)
    subtractedline=tLine(p-offset,p)
    side=OtherSide(subtractedline.side(startpoint))
    assertD(side!=SIDE_LEFT)
    if side==SIDE_CENTRE:
        crossesvertex=True
        return lastfacing.next()

    crossesvertex=False
    return lastfacing

def ExitEdge_CrossesVertex_MightNotPassThroughFace(line, firstfacing, lastfacing, crossesvertex, passesthrough) -> "tMesh.edge":
    next: "tMesh.edge" = None
    side: "eSide" = None

    passesthrough=True

    # check side of start of first
    side=line.side(GetVertexPoint(firstfacing))
    if side==SIDE_RIGHT:
        passesthrough=False
        return tMesh.endEdge()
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
    if side==SIDE_LEFT:
        passesthrough=False
        return tMesh.endEdge()
    if side==SIDE_CENTRE:
        crossesvertex=True
        return lastfacing.next()

    crossesvertex=False
    return lastfacing


#bool LineCrossesAndExitsFace(
#        tFace f,
#        const tLine& line,
#        tEdge& exitEdge, bool &atVertex
#        )
#{
#    tEdge firstFacing, lastFacing;
#    FacingRange_EntryUnknown(line, tMesh::beginEdge(f), firstFacing, lastFacing);
#    eSide side;
#    side = line.side(GetVertexPoint(firstFacing));
#    if(side == SIDE_CENTRE)
#    {
#        if(VertexIsExternal(firstFacing))
#        {
#            if(line.axis().side(GetEdgeAxis(firstFacing.prev())) != SIDE_CENTRE ||
#                !EdgeHasPriority(firstFacing.prev()))
#            {
#                return false;
#            }
#            exitEdge = firstFacing;
#            atVertex = true;
#            return GetEdgeLine(firstFacing).side(line.start()) == SIDE_RIGHT
#                && GetEdgeLine(firstFacing).side(line.end()) != SIDE_RIGHT;
#        }
#        else
#        {
#            side = line.axis().side(tPoint(1, 0, 1));
#            if(side == SIDE_CENTRE)
#            {
#                side = line.axis().side(tPoint(0, 1, 1));
#            }
#            if(side == SIDE_RIGHT)
#            {
#                return false;
#            }
#            exitEdge = firstFacing;
#            atVertex = false;
#            return SideWithPriority(firstFacing, line.start()) == SIDE_RIGHT
#                && SideWithPriority(firstFacing, line.end()) != SIDE_RIGHT;
#        }
#    }
#    if(side == SIDE_RIGHT)
#    {
#        return false;
#    }
#
#    side = line.side(GetVertexPoint(lastFacing.next()));
#    if(side == SIDE_CENTRE)
#    {
#        if(VertexIsExternal(lastFacing.next()))
#        {
#            if(line.axis().side(GetEdgeAxis(lastFacing.next())) != SIDE_CENTRE ||
#                !EdgeHasPriority(lastFacing.next()))
#            {
#                return false;
#            }
#            exitEdge = lastFacing.next();
#            atVertex = true;
#            return GetEdgeLine(lastFacing).side(line.start()) == SIDE_RIGHT
#                && GetEdgeLine(lastFacing).side(line.end()) != SIDE_RIGHT;
#        }
#        else
#        {
#            side = line.axis().side(tPoint(1, 0, 1));
#            if(side == SIDE_CENTRE)
#            {
#                side = line.axis().side(tPoint(0, 1, 1));
#            }
#            exitEdge = lastFacing;
#            atVertex = false;
#            return SideWithPriority(lastFacing, line.start()) == SIDE_RIGHT
#                && SideWithPriority(lastFacing, line.end()) != SIDE_RIGHT;
#        }
#    }
#    if(side == SIDE_LEFT)
#    {
#        return false;
#    }
#
#    while(firstFacing != lastFacing)
#    {
#        side = line.side(GetVertexPoint(firstFacing.next()));
#        if(side == SIDE_RIGHT)
#        {
#            exitEdge = firstFacing;
#            atVertex = false;
#            return SideWithPriority(firstFacing, line.start()) == SIDE_RIGHT
#                && SideWithPriority(firstFacing, line.end()) != SIDE_RIGHT;
#        }
#        if(side == SIDE_CENTRE)
#        {
#            if(VertexIsExternal(firstFacing.next()))
#            {
#                exitEdge = firstFacing.next();
#                atVertex = true;
#                return GetEdgeLine(firstFacing).side(line.start()) == SIDE_RIGHT
#                    && GetEdgeLine(firstFacing).side(line.end()) != SIDE_RIGHT;
#            }
#            side = line.axis().side(tPoint(1, 0, 1));
#            if(side == SIDE_CENTRE)
#            {
#                side = line.axis().side(tPoint(0, 1, 1));
#            }
#            if(side == SIDE_RIGHT)
#            {
#                ++firstFacing;
#            }
#            exitEdge = firstFacing;
#            atVertex = false;
#            return SideWithPriority(firstFacing.next(), line.start()) == SIDE_RIGHT
#                && SideWithPriority(firstFacing.next(), line.end()) != SIDE_RIGHT;
#        }
#        ++firstFacing;
#    }
#    exitEdge = firstFacing;
#    atVertex = false;
#    return SideWithPriority(firstFacing, line.start()) == SIDE_RIGHT
#        && SideWithPriority(firstFacing, line.end()) != SIDE_RIGHT;
#}
