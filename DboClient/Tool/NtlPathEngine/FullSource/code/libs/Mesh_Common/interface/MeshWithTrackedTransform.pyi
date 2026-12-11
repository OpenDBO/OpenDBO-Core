# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh_Common/interface/MeshWithTrackedTransform.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh_Common/interface/MeshWithTrackedTransform.h` (438 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

# #ifndef MESH_WITH_TRACKED_TRANSFORM_INCLUDED  (preprocessor? i barely know her)
MESH_WITH_TRACKED_TRANSFORM_INCLUDED = True

from libs.Mesh_Common.interface.MeshWithTrackedTransform_Operations import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.iMeshTranslator import *  # noqa: F403 (it is fine)
from common.TemplateMesh.ElementIndexing import *  # noqa: F403 (it is fine)

# main class definition

# template <class tMesh>  (duck typing has entered the chat)
class cMeshWithTrackedTransform(iMeshTranslator<tMesh>):
    # public:  (we are all consenting adults here)

    tFaceData = typename tMesh.tFaceData
    tEdgeData = typename tMesh.tEdgeData
    tVertexData = typename tMesh.tVertexData

    face = typename tMesh.face
    edge = typename tMesh.edge
    vertex = typename tMesh.vertex

    # private:  (we are all consenting adults here)

    self._sources: "list" = None
    self._results: "list" = None

    self._originalMesh: "tMesh" = None
    self._transformedMesh: "tMesh" = None
    self._tree: "nTransformTree.cTree" = None

    def clearSourcesAndResults(self) -> None:
        _sources.resize(0)
        _results.resize(0)
    def addSource(self, f) -> None:
        _sources.push_back(IndexForElement<tMesh>(f))
    def addSource(self, e) -> None:
        _sources.push_back(IndexForElement<tMesh>(e))
    def addSource(self, v) -> None:
        _sources.push_back(IndexForElement<tMesh>(v))
    def addResult(self, f) -> None:
        _results.push_back(IndexForElement<tMesh>(f))
    def addResult(self, e) -> None:
        _results.push_back(IndexForElement<tMesh>(e))
    def addResult(self, v) -> None:
        _results.push_back(IndexForElement<tMesh>(v))

    # public:  (we are all consenting adults here)

    # a reference to the original mesh will be retained
    # this must remain valid and unchanged during the entire lifetime of the constructed object
    def __init__(self, originalMesh):
        _originalMesh(originalMesh),
    _transformedMesh(tMesh),
    def _tree(self, _originalMesh):
        _transformedMesh.copy(*_originalMesh)

    def __del__(self):
        del _transformedMesh

    # this object cannot be used afterwards, except for calling the destructor
    def extractMesh(self) -> "tMesh":
        result = _transformedMesh
        _transformedMesh = 0
        return result
    # this object cannot be used afterwards, except for calling the destructor
    def extractMesh(self, swapOutTo) -> None:
        assertD(swapOutTo.empty())
        _transformedMesh.swap(swapOutTo)

    cMeshElement<tMesh>
    def translate(self, el, p):
        startIndex = IndexForElement(el)
        endIndex = _tree.transformDown(startIndex, p)
        return ElementAtIndex(*_transformedMesh, endIndex)
    cMeshElement<tMesh>
    def translateBack(self, el, p):
        startIndex = IndexForElement(el)
        endIndex = _tree.transformUp(startIndex, p)
        return ElementAtIndex(*_originalMesh, endIndex)

    # access to underlying mesh for when stuff cant be wrapped

    def mesh(self) -> "tMesh":
        return *_transformedMesh
    def mesh(self) -> "tMesh":
        return *_transformedMesh

    # methods passed on to the mesh

    def faces(self) -> "tSigned32":
        return _transformedMesh.faces()
    def vertices(self) -> "tSigned32":
        return _transformedMesh.vertices()
    def edges(self) -> "tSigned32":
        return _transformedMesh.edges()
    def beginFace(self) -> "face":
        return _transformedMesh.beginFace()
    def beginEdge(self) -> "edge":
        return _transformedMesh.beginEdge()
    def beginVertex(self) -> "vertex":
        return _transformedMesh.beginVertex()
    def faceAt(self, index) -> "face":
        return _transformedMesh.faceAt(index)
    def edgeAt(self, index) -> "edge":
        return _transformedMesh.edgeAt(index)
    def vertAt(self, index) -> "vertex":
        return _transformedMesh.vertAt(index)
    def beginEdge(self, f) -> "edge":
        return tMesh.beginEdge(f)
    def firstEdge(self, v) -> "edge":
        return tMesh.firstEdge(v)
    def lastEdge(self, v) -> "edge":
        return tMesh.lastEdge(v)
    def endEdge(self) -> "edge":
        return tMesh.endEdge()

    # intercepted methods

    void
    def consolidate(self, faceRemaps, edgeRemaps, vertRemaps):
        topElementBeforeRemaps = TopElement(*_transformedMesh)
        _transformedMesh.consolidate(faceRemaps, edgeRemaps, vertRemaps)
        list elementRemaps(topElementBeforeRemaps + 1, -1)
        i: "tSigned32" = None
        for i in range(0, SizeL(faceRemaps)):
            if faceRemaps[i] != -1:
                beforeRemap = ElementIndexForTypeAndSubIndex(bMeshElement.FACE, i)
                afterRemap = ElementIndexForTypeAndSubIndex(bMeshElement.FACE, faceRemaps[i])
                elementRemaps[beforeRemap] = afterRemap
        for i in range(0, SizeL(edgeRemaps)):
            if edgeRemaps[i] != -1:
                beforeRemap = ElementIndexForTypeAndSubIndex(bMeshElement.EDGE, i)
                afterRemap = ElementIndexForTypeAndSubIndex(bMeshElement.EDGE, edgeRemaps[i])
                elementRemaps[beforeRemap] = afterRemap
        for i in range(0, SizeL(vertRemaps)):
            if vertRemaps[i] != -1:
                beforeRemap = ElementIndexForTypeAndSubIndex(bMeshElement.VERTEX, i)
                afterRemap = ElementIndexForTypeAndSubIndex(bMeshElement.VERTEX, vertRemaps[i])
                elementRemaps[beforeRemap] = afterRemap
        _tree.remap(elementRemaps, TopElement(*_transformedMesh) + 1)

    void
    def consolidate(self):
        faceRemaps: "list" = None
        edgeRemaps: "list" = None
        vertRemaps: "list" = None
        consolidate(faceRemaps, edgeRemaps, vertRemaps)

    def splitEdge(self, e, vertexData, edgeData) -> None: ...
    def splitFace(self, after1, after2, userdata12, userdata21) -> None: ...
    void
    def splitFace(self, after1, after2):
        userdata12 = *after1
        userdata21 = *after2
        splitFace(after1, after2, userdata12, userdata21)

    def splitFaceWithVertex(self, f, numberOfSplits, vertexData, edgeData, after) -> "vertex":
        clearSourcesAndResults()
        addSource(f)
        typename tMesh.vertex v = (*_transformedMesh).splitFaceWithVertex(f, numberOfSplits, vertexData, edgeData, after)
        addResult(v)
        i: "tSigned32" = None
        for i in range(0, numberOfSplits):
            addResult(after[i].prev())
            addResult(after[i].face())
        for i in range(0, numberOfSplits):
            addResult(after[i].prev().twin())

        list spokes(numberOfSplits)
        for i in range(0, numberOfSplits):
            spokes[i] = GetVertexPoint(after[i]) - GetVertexPoint(v)
        _tree.addOperation(cSplitRadial(GetVertexPoint(v), spokes), _sources, _results)

        return v

    def flipEdge(self, e) -> None: ...
    def joinFaces(self, v) -> "face":
        clearSourcesAndResults()

        spokes: "list" = None
        vertexP = GetVertexPoint(v)

        addSource(v)

        e = tMesh.firstEdge(v)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            spokes.push_back(GetVertexPoint(e.next()) - vertexP)
            addSource(e)
            addSource(e.face())
        while e.toNextAroundVertex():

            e = tMesh.firstEdge(v)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            addSource(e.twin())
        while e.toNextAroundVertex():

            f = (*_transformedMesh).joinFaces(v)

        addResult(f)

        _tree.addOperation(cJoinRadial(vertexP, spokes), _sources, _results)

        return f
    def joinFaces(self, e) -> "face":
        clearSourcesAndResults()

        l = GetEdgeLine(e)

        addSource(e.twin().face())
        addSource(e)
        addSource(e.face())

        addSource(e.twin())

        f = (*_transformedMesh).joinFaces(e)

        addResult(f)

        _tree.addOperation(cJoin3Way(l), _sources, _results)

        return f
    def unsplitEdge(self, e) -> None: ...

    # on position translation, both sides of the broken edge translate to e
    def breakEdge(self, e) -> None: ...

    # on reverse translation, both edges translate to e1
    def connectEdges(self, e1, e2) -> None:
        clearSourcesAndResults()
        addSource(e1)
        addSource(e2)
        (*_transformedMesh).connectEdges(e1, e2)
        addResult(e1)
        addResult(e2)
        _tree.addOperation(cFixedTwoToOne(), _sources, _results)

# ------------------------------------ transform operations

# template <class tMesh> void  (duck typing has entered the chat)
cMeshWithTrackedTransform<tMesh>.splitEdge(edge e, tVertexData vertexData, tEdgeData edgeData)
    clearSourcesAndResults()

    addSource(e)
    if e.twin().valid():
        addSource(e.twin())

    (*_transformedMesh).splitEdge(e, vertexData, edgeData)

    addResult(e)
    addResult(e.next().vertex())
    addResult(e.next())

    if e.twin().valid():
        addResult(e.twin().prev())
        addResult(e.twin())

    separatingLine = GetEdgeLine(e.next()).left90()
    _tree.addOperation(cSplit3Way(separatingLine), _sources, _results)

# template <class tMesh> void  (duck typing has entered the chat)
cMeshWithTrackedTransform<tMesh>.splitFace(edge after1, edge after2, const tEdgeData& userdata12, const tEdgeData& userdata21)
    #    assertD(FaceIsConvex(after1)); // not quite correct because it is ok for one of the corners to be inline
    # #ifdef ASSERTIONS_ON
    if True:  # scoped block (python does not have those, so here is an if)
        tLine l(GetVertexPoint(after1), GetVertexPoint(after2))
        typename tMesh.edge e
        e = after1.next()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            assertD(l.side(GetVertexPoint(e)) == SIDE_LEFT)
        while e += 1 != after2:
            e += 1
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            assertD(l.side(GetVertexPoint(e)) == SIDE_RIGHT)
        while e += 1 != after1:
            pass  # TODO(snake): port the rest of this
        # #endif
        clearSourcesAndResults()

    addSource(after1.face())

    (*_transformedMesh).splitFace(after1, after2, userdata12, userdata21)

    addResult(after1.face())
    addResult(after2.prev())
    addResult(after2.face())

    addResult(after1.prev())

    _tree.addOperation(cSplit3Way(GetEdgeLine(after2.prev())), _sources, _results)

# template <class tMesh> void  (duck typing has entered the chat)
cMeshWithTrackedTransform<tMesh>.flipEdge(edge e)
    clearSourcesAndResults()

    addSource(e.twin().face())
    addSource(e)
    addSource(e.face())

    addSource(e.twin())

    lineBefore = GetEdgeLine(e)

    (*_transformedMesh).flipEdge(e)

    addResult(e.twin().face())
    addResult(e)
    addResult(e.face())

    addResult(e.twin())

    _tree.addOperation(cFlip3Way(lineBefore, GetEdgeLine(e)), _sources, _results)

# template <class tMesh> void  (duck typing has entered the chat)
cMeshWithTrackedTransform<tMesh>.unsplitEdge(edge e)
    clearSourcesAndResults()

    l = GetEdgeLine(e).reversed().right90()

    addSource(e)
    addSource(e.next().vertex())
    addSource(e.next())

    addSource(e.twin())
    addSource(e.twin().prev())

    (*_transformedMesh).unsplitEdge(e)

    addResult(e)

    addResult(e.twin())

    _tree.addOperation(cJoin3Way(l), _sources, _results)

# this operation is implemented this way
# so that translating across a cut portal always goes to the desired cut edge
# template <class tMesh> void  (duck typing has entered the chat)
cMeshWithTrackedTransform<tMesh>.breakEdge(edge e)
    clearSourcesAndResults()

    twin = e.twin()

    addSource(e)
    addSource(twin)

    (*_transformedMesh).breakEdge(e)

    addResult(e)
    addResult(twin)

    _tree.addOperation(cFixedTwoToOne(), _sources, _results)

# #endif
