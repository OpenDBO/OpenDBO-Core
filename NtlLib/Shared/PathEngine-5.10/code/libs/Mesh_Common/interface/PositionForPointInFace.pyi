# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Mesh_Common/interface/PositionForPointInFace.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Mesh_Common/interface/PositionForPointInFace.h` (140 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

# #ifndef POSITION_FOR_POINT_IN_FACE_INCLUDED  (preprocessor? i barely know her)
POSITION_FOR_POINT_IN_FACE_INCLUDED = True

from libs.Mesh_Common.interface.Mesh import *  # noqa: F403 (it is fine)
from common.TemplateMesh.MeshElement import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.GeometryOverlay import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.iPointLike import *  # noqa: F403 (it is fine)

# template <class tMesh, class tPointLike> cMeshElement<tMesh>  (duck typing has entered the chat)
def ElementForPointInOverlappingFace(f, p):
    typename tMesh.edge onEdge
    onEdge.clear()
    typename tMesh.edge e = tMesh.beginEdge(f)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        side = SideOfLine(GetEdgeLine(e), p)
        if side == SIDE_LEFT:
            result: "cMeshElement<tMesh>" = None
            result.setInvalid()
            return result
        if side == SIDE_CENTRE:
            if onEdge.valid():
                # exactly on two edges now
                # i.e. on a vertex between these edges,
                # or at the intersection of the extensions of the edges (in which case outside the face)
                if onEdge == e.next():
                    return onEdge.vertex()
                if e == onEdge.next():
                    return e.vertex()
                result: "cMeshElement<tMesh>" = None
                result.setInvalid()
                return result
            onEdge = e
    while e += 1 != tMesh.beginEdge(f):

        if onEdge.valid():
            # exactly on just one edge
            return onEdge
    return f


# template <class tElement, class tPoint, class tOverlay> bool  (duck typing has entered the chat)
def ElementContainsPoint(element, point, overlay):
    match element.type():
        case _:
            invalid()
        case tElement::
            FACE:
                pass  # TODO(snake): port the rest of this
            typename tElement.tFace f = element.asFace()
            assertD(not f.isExternal())
            typename tElement.tEdge e = tElement.tMesh.beginEdge(f)
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                if SideOfLine(overlay.getEdgeLine(e), point) != SIDE_RIGHT:
                    return False
            while e.toNextInFace():
                return True
        case tElement::
            EDGE:
                pass  # TODO(snake): port the rest of this
            typename tElement.tEdge e = element.asEdge()
            if e.face().isExternal():
                e = e.twin()
            assertD(overlay.getEdgeAxis(e).side(overlay.getEdgeAxis(e.next())) == SIDE_RIGHT)
            assertD(overlay.getEdgeAxis(e.prev()).side(overlay.getEdgeAxis(e)) == SIDE_RIGHT)
            if SideOfLine(overlay.getEdgeLine(e), point) != SIDE_CENTRE:
                return False
            if SideOfLine(overlay.getEdgeLine(e.next()), point) != SIDE_RIGHT:
                return False
            if SideOfLine(overlay.getEdgeLine(e.prev()), point) != SIDE_RIGHT:
                return False
            return True
        case tElement::
            VERTEX:
                pass  # TODO(snake): port the rest of this
            typename tElement.tEdge e = tElement.tMesh.firstEdge(element.asVertex())
            if e.face().isExternal():
                e = e.prev().twin()
            assertD(overlay.getEdgeAxis(e.prev()).side(overlay.getEdgeAxis(e)) == SIDE_RIGHT)
            if SideOfLine(overlay.getEdgeLine(e), point) != SIDE_CENTRE:
                return False
            if SideOfLine(overlay.getEdgeLine(e.prev()), point) != SIDE_CENTRE:
                return False
            return True
# template <class tElement, class tPoint> bool  (duck typing has entered the chat)
def ElementContainsPoint(element, point):
    cNullGeometryOverlay<typename tElement.tMesh> overlay
    return ElementContainsPoint(element, point, overlay)

# #endif
