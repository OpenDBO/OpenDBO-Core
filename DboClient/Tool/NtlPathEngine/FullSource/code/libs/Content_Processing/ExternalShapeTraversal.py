# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/ExternalShapeTraversal.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/ExternalShapeTraversal.cpp` (179 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# **********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
# **********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from ExternalShapeTraversal import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.Mesh import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.ElementsTraversal import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.PositionForPointInFace import *  # noqa: F403 (it is fine)

#.... put this somewhere more sensible
# template <class tElement, class tOverlay> bool  (duck typing has entered the chat)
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
                if overlay.getEdgeLine(e).side(point) != SIDE_RIGHT:
                    return False
            while e.toNextInFace():
                return True
        case tElement::
            EDGE:
                pass  # TODO(snake): port the rest of this
            typename tElement.tEdge e = element.asEdge()
            l = overlay.getEdgeLine(e)
            if l.direction(point) != DIRECTION_FORWARD:
                return False
            return l.reversed().right90().side(point) == SIDE_LEFT
        case tElement::
            VERTEX:
                pass  # TODO(snake): port the rest of this
        return overlay.getVertexPoint(tElement.tMesh.firstEdge(element.asVertex())) == point

void
def followExternalEdges(self):
    assertD(_currentEl.isFace() and _currentEl.asFace().isExternal())
    assertD(_previousEl.valid())

    cMeshElement<tMesh_3D_FaceTracked> prev, current, next
    if ElementContainsPoint(_previousEl, GetVertexPoint(_shapeEdge), _overlay):
        prev = cMeshElement<tMesh_3D_FaceTracked>(_shapeEdge.prev())
        current = cMeshElement<tMesh_3D_FaceTracked>(_shapeEdge.vertex())
    else:
        prev.clear()
        current = cMeshElement<tMesh_3D_FaceTracked>(_shapeEdge)

    externalEdge: "tEdge_3D_FaceTracked" = None
    if _previousEl.isEdge():
        externalEdge = _previousEl.asEdgeInFace(_currentEl.asFace())
    else:
        externalEdge = EdgeInFaceForVertex<tMesh_3D_FaceTracked>(_currentEl.asFace(), _previousEl.asVertex())

    loopCheck = externalEdge
    while 1:
        traverseLine = _overlay.getEdgeLine(externalEdge)
        while not ElementContainsPoint(current, traverseLine.end()):
            next = NextElementAlongLine_SpinThroughLeft(prev, current, traverseLine)
            assertD(not next.isFace() or not next.isExternalFace())
            if next.isExternalEdge() or next.isExternalVertex():
                _atVertex = next.isExternalVertex()

                # reentry

                assertD(not ElementContainsPoint(next, traverseLine.start()))
                if ElementContainsPoint(next, traverseLine.end()):
                    _previousEl = cMeshElement<tMesh_3D_FaceTracked>(externalEdge)
                    _currentEl = cMeshElement<tMesh_3D_FaceTracked>(externalEdge.next().vertex())
                else:
                    _previousEl.clear()
                    _currentEl = cMeshElement<tMesh_3D_FaceTracked>(externalEdge)

                if next.isEdge():
                    _shapeEdge = next.asEdge()
                    if not _shapeEdge.face().isExternal():
                        _shapeEdge = _shapeEdge.twin()
                    assertD(traverseLine.axis().side(GetEdgeAxis(_shapeEdge)) == SIDE_LEFT)
                else:
                    _shapeEdge = ExternalEdgeForVertex(tMesh_3D_FaceTracked.firstEdge(next.asVertex()))
                return
            prev = current
            current = next
        externalEdge += 1
        assertD(externalEdge != loopCheck)

void
def meshModified(self, newPreviousEl, newCurrentEl):
    _previousEl = newPreviousEl
    _currentEl = newCurrentEl

cMeshElement<tMesh_3D_FaceTracked>
def advance(self):
    if _currentEl.isExternalFace():
        assertD(not _atVertex)
        followExternalEdges()
    else:
        traverseLine = GetEdgeLine(_shapeEdge)
        nextEl = NextElementAlongLine_SpinThroughLeft(_previousEl, _currentEl, traverseLine, _overlay)
        _previousEl = _currentEl
        _currentEl = nextEl
        _atVertex = not _currentEl.isExternalFace() and ElementContainsPoint(_currentEl, traverseLine.end(), _overlay)
        if _atVertex:
            _shapeEdge += 1
    return _currentEl

bool
def atShapeVertex(self, vertex):
    if _atVertex:
        vertex = GetVertexPoint(_shapeEdge)
    return _atVertex

tLine
def getCurrentLine(self):
    return GetEdgeLine(_shapeEdge)
