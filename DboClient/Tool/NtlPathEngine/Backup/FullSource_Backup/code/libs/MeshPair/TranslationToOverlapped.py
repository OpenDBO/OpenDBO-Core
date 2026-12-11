# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/MeshPair/TranslationToOverlapped.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/MeshPair/TranslationToOverlapped.cpp` (279 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Power level of this module: over 9000 lines per second (interpreted).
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.TranslationToOverlapped import *  # noqa: F403 (it is fine)
from Build2DFacePartition import *  # noqa: F403 (it is fine)
from FacesOverlapped import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.Mesh import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.ElementsTraversal import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from common.TemplateMesh.MeshElement import *  # noqa: F403 (it is fine)
from common.TemplateMesh.ElementIndexing import *  # noqa: F403 (it is fine)
from common.STL_Helpers import *  # noqa: F403 (it is fine)

# template <class tEdge, class tEdge2> bool  (duck typing has entered the chat)
def EdgeSeparates(e, e2):
    l = GetEdgeLine(e)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if l.side(GetVertexPoint(e2)) == SIDE_RIGHT:
            return False
    while e2.toNextInFace():
        return True

bool: "static" = None
def CheckFacesOverlap(f1, f2):
        e = tMesh.beginEdge(f1)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if EdgeSeparates(e, tMesh_3D.beginEdge(f2)):
                return False
        while e.toNextInFace():
            pass  # TODO(snake): port the rest of this
        e = tMesh_3D.beginEdge(f2)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if EdgeSeparates(e, tMesh.beginEdge(f1)):
                return False
        while e.toNextInFace():
            pass  # TODO(snake): port the rest of this
        return True

void
def processFace(self, f, facesOverlapped):
    # follow 2d edge lines through 3d mesh

    facesOverlapped.init()

    e = tMesh.beginEdge(f)
    el: "cMeshElement<tMesh_3D>" = None
        elementIndex = e.vertex().getElementOn3DIndex()
        el = ElementAtIndex(*_mesh3D, elementIndex)
        if el.isFace():
            # note that elementTraversed may be called also at end for this element,
            # but this doesn't matter for faces
            facesOverlapped.elementTraversed(el)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        traverseLine = GetEdgeLine(e)

        if VertexIsExternal(e):
            spinCount = SpinCountAroundVertex(e)
            el = TraverseFromVertex_Elements<tMesh_3D>(el.asVertex(), traverseLine.end(), spinCount)
            facesOverlapped.elementTraversed(el)

        while not ElementContainsPoint(el, traverseLine.end()):
            el = NextElementAlongLine(el, traverseLine)
            facesOverlapped.elementTraversed(el)
    while e.toNextInFace():

        facesOverlapped.closeAndTakeResult(_facesOverlappedBy2D[f.index()])
    assertD(not _facesOverlappedBy2D[f.index()].empty())

    # #ifdef ASSERTIONS_ON  (preprocessor? i barely know her)
    if True:  # scoped block (python does not have those, so here is an if)
        i: "tSigned32" = None
        for i in range(0, SizeL(_facesOverlappedBy2D[f.index()])):
            f3D = _mesh3D.faceAt(_facesOverlappedBy2D[f.index()][i])
            assertD(CheckFacesOverlap(f, f3D))
    # #endif

def __init__(self, mesh3D, mesh2D, useBSPs):
    _mesh3D(mesh3D),
_mesh2D(mesh2D),
#..... is anything actually using translation of external faces?
#    _facesOverlappedBy2D(index2D.internalFaces()),
#    _facesOverlappedBy3D(index3D.internalFaces())
_facesOverlappedBy2D(mesh2D.faces()),
_facesOverlappedBy3D(mesh3D.faces())
    internalFacesOn2D = CountInternalFaces(*_mesh2D)
    assertD(not mesh3D.hasDeadEntries())
    assertD(not mesh2D.hasDeadEntries())
    cFacesOverlapped facesOverlapped(mesh3D.faces())

    # generate table of faces overlapped by mesh

    f = mesh2D.beginFace()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if f.isExternal():
            vertex3D = tMesh.beginEdge(f).vertex().getTargetVertexIndex()
            e = tMesh_3D.firstEdge(_mesh3D.vertAt(vertex3D))
            e = ExternalEdgeForVertex(e)
            _facesOverlappedBy2D[f.index()].push_back(e.face().index())
        else:
            processFace(f, facesOverlapped)
    while (f += 1).valid():

        # reverse this table for mesh_3d

        i: "tSigned32" = None
    for i in range(0, SizeL(_facesOverlappedBy2D)):
        j: "tSigned32" = None
        for j in range(0, SizeL(_facesOverlappedBy2D[i])):
            overlapped = _facesOverlappedBy2D[i][j]
            assertD(overlapped >= 0 and overlapped < SizeL(_facesOverlappedBy3D))
            _facesOverlappedBy3D[overlapped].push_back(i)

    # build bsps if requested

    if not useBSPs:
        return

    _bsps.resize(internalFacesOn2D)
    list buffer(_mesh3D.edges(), 0)
    for i in range(0, internalFacesOn2D):
        tempMesh: "tMesh_3D" = None
        partition: "tMesh_TranslationBSP" = None
        Build2DFacePartition(_mesh2D.faceAt(i), *_mesh3D, buffer, tempMesh, partition)
        assertD(partition.faces() - 1 == numberOfFacesOverlapped(_mesh2D.faceAt(i)))
        _bsps[i] = cTranslationBSP(partition)

def __del__(self):
    i: "tSigned32" = None
    for i in range(0, SizeL(_bsps)):
        del _bsps[i]

# template <class tMesh> typename tMesh::edge  (duck typing has entered the chat)
def FindMatchingEdge(f, edgeLine, entryLine):
    typename tMesh.edge e = tMesh.beginEdge(f)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if edgeLine.side(GetVertexPoint(e)) != SIDE_CENTRE:
            continue
        if edgeLine.axis().direction(GetEdgeAxis(e)) != DIRECTION_FORWARD:
            continue
        if SideOfLine_SI(entryLine, e.vertex()) != SIDE_RIGHT or SideOfLine_SI(entryLine, e.next().vertex()) != SIDE_LEFT:
            continue
        return e
    while e.toNextInFace():
        return tMesh.endEdge()

tEdge
def translateEntry(self, entryEdge, entryLine):
    assertD(entryEdge.twin().face().isExternal())
    fIndex = entryEdge.face().index()
    i: "tSigned32" = None
    for i in range(0, _facesOverlappedBy3D[fIndex].size()):
        f2D = _mesh2D.faceAt(_facesOverlappedBy3D[fIndex][i])
        result = FindMatchingEdge<tMesh>(f2D, GetEdgeLine(entryEdge), entryLine)
        if result.valid():
            assertD(result.twin().face().isExternal())
            return result
    invalid()
    return tEdge()
tEdge_3D
def translateEntry(self, entryEdge, entryLine):
    assertD(entryEdge.twin().face().isExternal())
    fIndex = entryEdge.face().index()
    i: "tSigned32" = None
    for i in range(0, _facesOverlappedBy2D[fIndex].size()):
        f3D = _mesh3D.faceAt(_facesOverlappedBy2D[fIndex][i])
        result = FindMatchingEdge<tMesh_3D>(f3D, GetEdgeLine(entryEdge), entryLine)
        if result.valid():
            assertD(result.twin().face().isExternal())
            return result
    invalid()
    return tEdge_3D()

tSigned32
def numberOfFacesOverlapped(self, f):
    return SizeL(_facesOverlappedBy2D[f.index()])
tSigned32
def numberOfFacesOverlapped(self, f2DIndex):
    return SizeL(_facesOverlappedBy2D[f2DIndex])
tSigned32
def iterateInSetOfFacesOverlapped(self, f2DIndex, i):
    return _facesOverlappedBy2D[f2DIndex][i]
