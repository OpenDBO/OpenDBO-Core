# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/CutPortal.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/CutPortal.h` (377 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.ElementsTraversal import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.TriangulateFace import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.Triangulate import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.JoinFacesAtVertex import *  # noqa: F403 (it is fine)
from common.TemplateMesh.Helper import *  # noqa: F403 (it is fine)
from common.TemplateMesh.ValidateMeshConnections import *  # noqa: F403 (it is fine)
from common.Containers.BitVector import *  # noqa: F403 (it is fine)
from common.STL.list import *  # noqa: F403 (it is fine)

# template <class tElement> bool  (duck typing has entered the chat)
def ElementIsPermittedOnPortalCut(element, atEnd, edgeMustNotBeCut):
    tMesh = typename tElement.tMesh
    tEdge = typename tMesh.edge
    match element.type():
        case _:
            invalid()
        case tElement::
            FACE:
                pass  # TODO(snake): port the rest of this
        return not element.asFace().isExternal()
        case tElement::
            VERTEX:
                pass  # TODO(snake): port the rest of this
            e = tMesh.firstEdge(element.asVertex())
            if VertexIsExternal(e):
                return False
            if not atEnd:
                # an internal vertex at an end may connect to another portal
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    if e.index() < SizeL(edgeMustNotBeCut) and edgeMustNotBeCut[e.index()]:
                        return False
                while e.toNextAroundVertex():
                    pass  # TODO(snake): port the rest of this
                return True
        case tElement::
            EDGE:
                pass  # TODO(snake): port the rest of this
            e = element.asEdge()
            if e.face().isExternal():
                return False
            if e.twin().face().isExternal():
                return False
            if e.index() < SizeL(edgeMustNotBeCut) and edgeMustNotBeCut[e.index()]:
                return False
            return True

# template <class tMesh> typename tMesh::vertex  (duck typing has entered the chat)
def AddVertexBySplittingEdge(mesh, edge, vertexData, edgeData):
    tEdge = typename tMesh.edge
    mesh.splitEdge(edge, vertexData, edgeData)
    tEdge after1, after2
    after1 = edge.next()
    after2 = after1.next().next()
    mesh.splitFace(after1, after2)
    after1 = edge.twin()
    after2 = after1.next().next()
    mesh.splitFace(after1, after2)
    return edge.next().vertex()

# template <class tMesh> typename tMesh::vertex  (duck typing has entered the chat)
def AddVertexInsideFace(mesh, f, vertexData, outEdgeData):
    tEdge = typename tMesh.edge
    tEdgeData = typename tMesh.tEdgeData
    e = tMesh.beginEdge(f)
    numberOfSplits = CountEdgesAround(e)
    list edgeData(numberOfSplits * 2)
    list after(numberOfSplits)
    i = 0
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        edgeData[i * 2] = outEdgeData
        edgeData[i * 2 + 1] = *(e.next())
        after[i += 1] = e
    while e.toNextInFace():
        return mesh.splitFaceWithVertex( f, numberOfSplits, vertexData, edgeData.front(), after.front())

# template <class tEdge> bool  (duck typing has entered the chat)
def FlippedEdgeWontCrossLine(e, l):
    eSide side, side2
    side = l.side(GetVertexPoint(e.prev()))
    if side == SIDE_CENTRE:
        return True
    side2 = l.side(GetVertexPoint(e.twin().prev()))
    if side2 == SIDE_CENTRE:
        return True
    return side == side2

# template <class tMesh, class tInterpolator, class tElement> typename tMesh::edge  (duck typing has entered the chat)
def CutPortal(mesh, interpolator, edgeMustNotBeCut, startElement, cutLine):
    tEdge = typename tMesh.edge
    tFace = typename tMesh.face
    tVertex = typename tMesh.vertex
    tEdgeData = typename tMesh.tEdgeData
    tVertexData = typename tMesh.tVertexData

    endElement = startElement
    while not ElementContainsPoint(endElement, cutLine.end()):
        if not ElementIsPermittedOnPortalCut(endElement, endElement == startElement, edgeMustNotBeCut):
            result: "tEdge" = None
            result.clear()
            return result

        endElement = NextElementAlongLine_SpinDoesntMatter(endElement, cutLine)
    if not ElementIsPermittedOnPortalCut(endElement, True, edgeMustNotBeCut):
        result: "tEdge" = None
        result.clear()
        return result

    # portal can be added
    # go ahead and modify the mesh

    # insert vertices at start and end, as required

    if not startElement.isVertex():
        # insert vertex at start
        vertexData: "tVertexData" = None
        edgeData: "tEdgeData" = None
        interpolator.interpolate(startElement, cutLine.start(), vertexData, edgeData)
        newVertex: "tVertex" = None
        if startElement.isEdge():
            newVertex = AddVertexBySplittingEdge(mesh, startElement.asEdge(), vertexData, edgeData)
        else:
            newVertex = AddVertexInsideFace(mesh, startElement.asFace(), vertexData, edgeData)
        assertF(ValidateMeshConnections(mesh))
        if endElement == startElement:
            endElement = newVertex
            while not ElementContainsPoint(endElement, cutLine.end()):
                endElement = NextElementAlongLine(endElement, cutLine)
        startElement = newVertex
    if not endElement.isVertex():
        # insert vertex at end
        vertexData: "tVertexData" = None
        edgeData: "tEdgeData" = None
        interpolator.interpolate(endElement, cutLine.end(), vertexData, edgeData)
        newVertex: "tVertex" = None
        if endElement.isEdge():
            newVertex = AddVertexBySplittingEdge(mesh, endElement.asEdge(), vertexData, edgeData)
        else:
            newVertex = AddVertexInsideFace(mesh, endElement.asFace(), vertexData, edgeData)
        assertF(ValidateMeshConnections(mesh))
        endElement = newVertex

    # BUGFIX the elements were being invalidated because the representing edge is affected
    startVertex = startElement.asVertex()
    endVertex = endElement.asVertex()

    # remove any vertices crossed along the traversal

    if True:  # scoped block (python does not have those, so here is an if)
        el: "tElement" = None
        restart:
            pass  # TODO(snake): port the rest of this
        el = tElement(startVertex)
        el = NextElementAlongLine_SpinDoesntMatter(el, cutLine)
        while 1:
            el = NextElementAlongLine(el, cutLine)
            if el == tElement(endVertex):
                break
            if el.isVertex():
                JoinFacesAtVertex_KeepConvex(mesh, el.asVertex(), interpolator)
                assertF(ValidateMeshConnections(mesh))
                raise GotoError('restart')  # python does not do goto. we are sorry.

    # flip edges crossed to take them out of the line of traversal, wherever this is possible

    if True:  # scoped block (python does not have those, so here is an if)
        el: "tElement" = None
        restart2:
            pass  # TODO(snake): port the rest of this
        el = tElement(startVertex)
        el = NextElementAlongLine_SpinDoesntMatter(el, cutLine)
        while 1:
            el = NextElementAlongLine(el, cutLine)
            if el == tElement(endVertex):
                break
            if el.isEdge():
                e = el.asEdge()
                if EdgeCanBeFlipped(e) and FlippedEdgeWontCrossLine(e, cutLine):
                    mesh.flipEdge(e)
                    interpolator.interpolateEdge(e)
                    interpolator.interpolateEdge(e.twin())
                    assertF(ValidateMeshConnections(mesh))
                    raise GotoError('restart2')  # python does not do goto. we are sorry.

    # build the traversal

    traversal: "list" = None
        el = tElement(startVertex)
        traversal.push_back(el)
        el = NextElementAlongLine_SpinDoesntMatter(el, cutLine)
        traversal.push_back(el)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            el = NextElementAlongLine(el, cutLine)
            traversal.push_back(el)
        while el != tElement(endVertex):
            pass  # TODO(snake): port the rest of this

        assertD(traversal.size() >= 3)
    typename list.iterator i = traversal.begin()
    i += 1
    if traversal.size() == 3:
        if i.type() == tElement.EDGE:
            e = i.asEdge()
            direction = GetEdgeLine(e).direction(cutLine)
            if direction == DIRECTION_FORWARD:
                return e
            assertD(direction == DIRECTION_BACK)
            return e.twin()
        assertD(i.type() == tElement.FACE)
        f = i.asFace()
        after1 = tMesh.endEdge()
        after2 = tMesh.endEdge()
        e: "tEdge" = None
        e = tMesh.beginEdge(f)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if e.vertex() == traversal.front().asVertex():
                after1 = e
            if e.vertex() == traversal.back().asVertex():
                after2 = e
        while e.toNextInFace():
            assertD(after1.valid())
        assertD(after2.valid())
        mesh.splitFace(after1, after2)
        return after2.prev()

    after1: "tEdge" = None
    if i.type() == tElement.EDGE:
        after1 = i.asEdgeFromVertex(traversal.front().asVertex()).twin().next()
    else:
        after1 = EdgeInFaceForVertex<tMesh>(i.asFace(), traversal.front().asVertex())

    after2: "tEdge" = None
    typename list.iterator j = traversal.end()
    --j -= 1
    if j.type() == tElement.EDGE:
        after2 = j.asEdgeFromVertex(traversal.back().asVertex()).twin().next()
    else:
        after2 = EdgeInFaceForVertex<tMesh>(j.asFace(), traversal.back().asVertex())

    j += 1
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if i.type() == tElement.EDGE:
            mesh.joinFaces(i.asEdge())
        elif i.type() == tElement.VERTEX:
            mesh.joinFaces(i.asVertex())
        assertF(ValidateMeshConnections(mesh))
    while i += 1 != j:

        mesh.splitFace(after1, after2)
    assertF(ValidateMeshConnections(mesh))
    result = after2.prev()

    success: "bool" = None
    success = TriangulateFace_NonConvex(mesh, after1.face())
    assertD(success)
    success = TriangulateFace_NonConvex(mesh, after2.face())
    assertD(success)

    return result
