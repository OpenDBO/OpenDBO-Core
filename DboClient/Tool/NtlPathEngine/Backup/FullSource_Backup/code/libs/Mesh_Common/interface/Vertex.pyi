# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh_Common/interface/Vertex.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh_Common/interface/Vertex.h` (202 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

# #ifndef VERTEX_INCLUDED  (preprocessor? i barely know her)
VERTEX_INCLUDED = True

from libs.Geometry.interface.SideEnum import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.SpinCount import *  # noqa: F403 (it is fine)
from common.TemplateMesh.MeshElement import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.Mesh import *  # noqa: F403 (it is fine)

#template <class T, class P>
#T TraverseFromVertex_AntiClockwise(const T first_left, const P& target)
#{
#    T left = first_left;
#    assertD(!left.face()->isExternal());
#    assertD(target != GetVertexPoint(left));
#    while(SideWithPriority(left, target) != SIDE_RIGHT
#        || SideWithPriority(left.prev().twin(), target) != SIDE_LEFT)
#    {
#        left = left.twin().next();
#        if(left.face()->isExternal())
#        {
#            return left;
#        }
#    }
#    return left;
#}
#
#template <class T, class P>
#T TraverseFromVertex_Clockwise(const T first_left, const P& target)
#{
#    T left = first_left;
#    assertD(!left.face()->isExternal());
#    assertD(target != GetVertexPoint(left));
#    while(SideWithPriority(left, target) != SIDE_RIGHT
#        || SideWithPriority(left.prev().twin(), target) != SIDE_LEFT)
#    {
#        left = left.prev().twin();
#        if(left.face()->isExternal())
#        {
#            return left;
#        }
#    }
#    return left;
#}

# template <class tEdge> tSigned32  (duck typing has entered the chat)
def SpinCountAroundVertex(edge):
    firstE = ExternalEdgeForVertex(edge)
    firstE = firstE.prev().twin()

    firstAxis = GetEdgeAxis(firstE)

    spinCount = 0
    currentSide = SIDE_RIGHT
    e = firstE
    while e != edge:
        assertD(not e.face().isExternal())
        e = e.prev().twin()

        side = firstAxis.side(GetEdgeAxis(e))
        if side != currentSide:
            currentSide = OtherSide(currentSide)
            spinCount += 1
    return spinCount

#template <class T, class P>
#T TraverseFromVertex(const T vertex, const P& target, tSigned32 target_spin_count)
#{
#    T first_e = ExternalEdgeForVertex(vertex);
#    first_e = first_e.prev().twin();
#
#    tPoint first_axis = GetEdgeAxis(first_e);
#
#    tSigned32 spin_count = 0;
#    eSide current_side = SIDE_RIGHT;
#    T e = first_e;
#    while(1)
#    {
#        if(SideWithPriority(e, target) == SIDE_RIGHT
#           && SideWithPriority(e.prev().twin(), target) == SIDE_LEFT)
#        {
#            tSigned32 actual_spin_count = spin_count;
#            if(GetEdgeLine(e).side(target) != SIDE_CENTRE)
#            {
#                eSide side = GetEdgeLine(first_e).side(target);
#                if(side != current_side)
#                {
#                    actual_spin_count++;
#                }
#            }
#            if(actual_spin_count == target_spin_count)
#            {
#                return e;
#            }
#        }
#
#        e = e.prev().twin();
#        assertD(!e.face()->isExternal()); // could return an invalid edge instead if desired
#
#        eSide side = first_axis.side(GetEdgeAxis(e));
#        if(side != current_side)
#        {
#            current_side = OtherSide(current_side);
#            spin_count++;
#        }
#    }
#}

# template <class tMesh, class tPointLike> cMeshElement<tMesh>  (duck typing has entered the chat)
def TraverseFromVertex_Elements(v, target, targetSpinCount):
    assertD(not target.isEquivalentTo(GetVertexPoint(v)))
    typename tMesh.edge e = ExternalEdgeForVertex(tMesh.firstEdge(v)).prev().twin()
    baseAxis = GetEdgeAxis(e)
    spinCount = 0
    while spinCount != targetSpinCount:
        e = e.prev().twin()
        UpdateSpinCount(baseAxis, spinCount, GetEdgeAxis(e))
    while target.sideOfLine(GetEdgeLine(e)) == SIDE_RIGHT:
        e = e.prev().twin()
    if target.sideOfLine(GetEdgeLine(e)) == SIDE_CENTRE:
        return cMeshElement<tMesh>(e)
    return cMeshElement<tMesh>(e.twin().face())

# template <class T>  (duck typing has entered the chat)
def ExternalVertexIsInLine(last) -> "bool":
    #    T last = ExternalEdgeForVertex(vertex);
    assertD(last.face().isExternal())
    first = last.prev().twin()
    if GetEdgeAxis(first).side(GetEdgeAxis(last)) == SIDE_CENTRE:
        return SpinCountAroundVertex(last) == 1
    return False

# template <class T>  (duck typing has entered the chat)
def ExternalVertexIsConcave(last) -> "bool":
    return SpinCountAroundVertex(last) == 0

#template <class T>
#T TraverseFromVertex_Angle(
#    T vertex,
#    const tPoint &direction
#    )
#{
#    // this version has no way to disambiguate at a spinning vertex
#    assertD(!VertexIsExternal(vertex) || ExternalVertexIsInLine(ExternalEdgeForVertex(vertex)));
#
#    T e=vertex;
#
#    // check faces clockwise
#    while(1)
#    {
#        if(e.face()->isExternal() && GetEdgeLine(e.prev()).side(GetEdgeLine(e))!=SIDE_RIGHT)
#        {
#            if(
#                SideWithPriority_Angle(e,direction)==SIDE_RIGHT
#                ||
#                SideWithPriority_Angle(e.prev().twin(),direction)==SIDE_LEFT
#                )
#                return e;
#        }
#        else
#        if(
#            SideWithPriority_Angle(e,direction)==SIDE_RIGHT
#            &&
#            SideWithPriority_Angle(e.prev().twin(),direction)==SIDE_LEFT
#            )
#            return e;
#        e=e.prev().twin();
#        assertD(e!=vertex);
#    }
#}
#
# #endif
