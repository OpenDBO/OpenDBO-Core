# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh_Common/interface/ElementsTraversal.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh_Common/interface/ElementsTraversal.h` (176 lines of C++)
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

# #ifndef MESH_COMMON_ELEMENTS_TRAVERSAL_DEFINED  (preprocessor? i barely know her)
MESH_COMMON_ELEMENTS_TRAVERSAL_DEFINED = True

from libs.Mesh_Common.interface.MeshTraversal_Common import *  # noqa: F403 (it is fine)

# template <class tElement, class tOverlay> tElement  (duck typing has entered the chat)
def NextElementAlongLine(el, line, overlay):
    tEdge = typename tElement.tMesh.edge
    tVertex = typename tElement.tMesh.vertex

    if el.type() == tElement.EDGE:
        e = el.asEdge()
        direction = overlay.getEdgeLine(e).direction(line)
        match direction:
            case _:
                invalid()
            case DIRECTION_FORWARD:
                return tElement(e.next().vertex())
            case DIRECTION_RIGHT:
                return tElement(e.face())
            case DIRECTION_BACK:
                return tElement(e.vertex())
            case DIRECTION_LEFT:
                return tElement(e.twin().face())

    if el.type() == tElement.VERTEX:
        e = tElement.tMesh.firstEdge(el.asVertex())
        assertD(e.valid())
        assertD(not VertexIsExternal(e) or ExternalVertexIsInLine(ExternalEdgeForVertex(e), overlay))
        while 1:
            direction = overlay.getEdgeLine(e).direction(line)
            if direction == DIRECTION_FORWARD:
                return tElement(e)
            if direction == DIRECTION_RIGHT and overlay.getEdgeLine(e.prev()).side(line) == SIDE_RIGHT:
                return tElement(e.face())
            iterate = e.toNextAroundVertex()
            assertD(iterate)

    e = tElement.tMesh.beginEdge(el.asFace())
    tEdge firstFacing, lastFacing
    FacingRange_EntryUnknown(line, e, firstFacing, lastFacing, overlay)
    crossesVertex: "bool" = None
    exitEdge = ExitEdge_CrossesVertex(line, firstFacing, lastFacing, crossesVertex, overlay)
    if crossesVertex:
        return tElement(exitEdge.vertex())
    return tElement(exitEdge)
# template <class tElement> tElement  (duck typing has entered the chat)
def NextElementAlongLine(el, line):
    cNullGeometryOverlay<typename tElement.tMesh> overlay
    return NextElementAlongLine(el, line, overlay)

# prev only needs to be set if el is an external and non-inline vertex
# template <class tElement, class tOverlay> tElement  (duck typing has entered the chat)
def NextElementAlongLine_SpinThroughLeft(prev, el, line, overlay):
    if not el.isVertex() or not prev.valid():
        return NextElementAlongLine(el, line, overlay)
    typename tElement.tVertex v = el.asVertex()
    typename tElement.tEdge e
    axis = line.axis()
    sidePrev: "eSide" = None
    if prev.type() == tElement.FACE:
        e = EdgeInFaceForVertex<typename tElement.tMesh>(prev.asFace(), el.asVertex())
        sidePrev = overlay.getEdgeAxis(e).side(axis)
        raise GotoError('startInFace')  # python does not do goto. we are sorry.
    e = prev.asEdge()
    if e.vertex() != v:
        e = e.twin()
        assertD(e.vertex() == v)
    sidePrev = overlay.getEdgeAxis(e).side(axis)
    while 1:
        # check edge
        if sidePrev == SIDE_CENTRE and overlay.getEdgeAxis(e).direction_KnownToBeInline(axis) == DIRECTION_FORWARD:
            return tElement(e)
        startInFace:
            pass  # TODO(snake): port the rest of this
        # check face
        typename tElement.tEdge eNext = e.prev().twin()
        sideNext = overlay.getEdgeAxis(eNext).side(axis)
        if e.face().isExternal():
            return tElement(e.face())
        else:
            if sidePrev == SIDE_RIGHT and sideNext == SIDE_LEFT:
                return tElement(e.face())
        e = eNext
        sidePrev = sideNext

# template <class tElement> tElement  (duck typing has entered the chat)
def NextElementAlongLine_SpinThroughLeft(prev, el, line):
    cNullGeometryOverlay<typename tElement.tMesh> overlay
    return NextElementAlongLine_SpinThroughLeft(prev, el, line, overlay)

# template <class tElement, class tOverlay> tElement  (duck typing has entered the chat)
def NextElementAlongLine_SpinDoesntMatter(el, line, overlay):
    if not el.isVertex() or not VertexIsExternal(tElement.tMesh.firstEdge(el.asVertex())):
        return NextElementAlongLine(el, line, overlay)
    typename tElement.tEdge e = tElement.tMesh.firstEdge(el.asVertex())
    e = ExternalEdgeForVertex(e).prev().twin()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        direction = overlay.getEdgeLine(e).direction(line)
        if direction == DIRECTION_FORWARD:
            return tElement(e)
        if direction == DIRECTION_RIGHT and overlay.getEdgeLine(e.prev()).side(line) == SIDE_RIGHT:
            return tElement(e.face())
        iterate = e.toNextAroundVertex()
        assertD(iterate)
    while not e.face().isExternal():
        return tElement(e.face())

# template <class tElement> tElement  (duck typing has entered the chat)
def NextElementAlongLine_SpinDoesntMatter(el, line):
    cNullGeometryOverlay<typename tElement.tMesh> overlay
    return NextElementAlongLine_SpinDoesntMatter(el, line, overlay)

# #endif
