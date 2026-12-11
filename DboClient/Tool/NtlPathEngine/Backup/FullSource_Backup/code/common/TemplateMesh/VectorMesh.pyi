# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/TemplateMesh/VectorMesh.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/TemplateMesh/VectorMesh.h` (2069 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef VECTOR_MESH_INCLUDED  (preprocessor? i barely know her)
VECTOR_MESH_INCLUDED = True

from common.TemplateMesh.VectorMesh_Iterators import *  # noqa: F403 (it is fine)
from common.Containers.Array import *  # noqa: F403 (it is fine)
from common.STL_Helpers import *  # noqa: F403 (it is fine)
from common.STL.utility import *  # noqa: F403 (it is fine)
from common.STL.algorithm import *  # noqa: F403 (it is fine)

# template <class F,class E,class V>  (duck typing has entered the chat)
class cVectorMesh:
    # public:  (we are all consenting adults here)

    tFaceData = F
    tEdgeData = E
    tVertexData = V

    face = nVectorMesh_Internal.face<F,E,V>
    edge = nVectorMesh_Internal.edge<F,E,V>
    vertex = nVectorMesh_Internal.vertex<F,E,V>

    # private:  (we are all consenting adults here)

    tThis = cVectorMesh<F,E,V>

    cEdge = nVectorMesh_Internal.cEdge<F,E,V>
    cFace = nVectorMesh_Internal.cFace<F,E,V>
    cVert = nVectorMesh_Internal.cVert<F,E,V>

    self._faces: "tSigned32" = None
    self._edges: "tSigned32" = None
    self._verts: "tSigned32" = None
    self._buffers: "nVectorMesh_Internal.cBuffers<F,E,V>" = None
    self._firstDeadFace: "tSigned32" = None
    self._firstDeadEdge: "tSigned32" = None
    self._firstDeadVert: "tSigned32" = None

    def faceBuffer(self) -> "list":
        return _buffers._faces
    def faceBuffer(self) -> "list":
        return _buffers._faces
    def edgeBuffer(self) -> "list":
        return _buffers._edges
    def edgeBuffer(self) -> "list":
        return _buffers._edges
    def vertBuffer(self) -> "list":
        return _buffers._verts
    def vertBuffer(self) -> "list":
        return _buffers._verts

    def faceEntry(self, f) -> "cFace":
        return faceBuffer()[f._i]
    def faceEntry(self, f) -> "cFace":
        return faceBuffer()[f._i]
    def edgeEntry(self, e) -> "cEdge":
        return edgeBuffer()[e._i]
    def edgeEntry(self, e) -> "cEdge":
        return edgeBuffer()[e._i]
    def vertEntry(self, v) -> "cVert":
        return vertBuffer()[v._i]
    def vertEntry(self, v) -> "cVert":
        return vertBuffer()[v._i]

    #== add entry methods

    def addFaceAtEnd(self, value) -> "tSigned32":
        result: "tSigned32" = None
        result = SizeL(faceBuffer())
        faceBuffer().push_back(cFace(value))
        _faces += 1
        return result

    def addFace(self, value) -> "tSigned32":
        result: "tSigned32" = None
        if _firstDeadFace == -1:
            result = SizeL(faceBuffer())
            faceBuffer().push_back(cFace(value))
        else:
            result = _firstDeadFace
            faceBuffer()[result]._userData = value
            _firstDeadFace = faceBuffer()[result].nextDead()
        _faces += 1
        return result
    def addEdge(self, value) -> "tSigned32":
        result: "tSigned32" = None
        if _firstDeadEdge == -1:
            result = SizeL(edgeBuffer())
            edgeBuffer().push_back(cEdge(value))
        else:
            result = _firstDeadEdge
            edgeBuffer()[result]._userData = value
            _firstDeadEdge = edgeBuffer()[result].nextDead()
        _edges += 1
        return result
    def addVertAtEnd(self, value) -> "tSigned32":
        result: "tSigned32" = None
        result = SizeL(vertBuffer())
        vertBuffer().push_back(cVert(value))
        _verts += 1
        return result
    def addVert(self, value) -> "tSigned32":
        result: "tSigned32" = None
        if _firstDeadVert == -1:
            result = SizeL(vertBuffer())
            vertBuffer().push_back(cVert(value))
        else:
            result = _firstDeadVert
            vertBuffer()[result]._userData = value
            _firstDeadVert = vertBuffer()[result].nextDead()
        _verts += 1
        return result

    #== remove entry methods

    void
    def markFaceAsDead(self, i):
        faceEntry(i).markAsDead(_firstDeadFace)
        _firstDeadFace = i
        _faces -= 1
    void
    def markEdgeAsDead(self, i):
        edgeEntry(i).markAsDead(_firstDeadEdge)
        _firstDeadEdge = i
        _edges -= 1
    void
    def markVertAsDead(self, i):
        vertEntry(i).markAsDead(_firstDeadVert)
        _firstDeadVert = i
        _verts -= 1

    #== end of add and remove entry methods

    void
    def insertEdgeAfter(self, e):
        after = addEdge(edgeEntry(e)._userData)
        edgeEntry(after).next = edgeEntry(e).next
        edgeEntry(after).prev = e
        edgeEntry(after).face = edgeEntry(e).face
        edgeEntry(edgeEntry(e).next).prev = after
        edgeEntry(e).next = after
    void
    def removeEdgeAfter(self, e):
        after = edgeEntry(e).next
        edgeEntry(e).next = edgeEntry(after).next
        edgeEntry(edgeEntry(after).next).prev = e
        faceEntry(edgeEntry(e).face).firstEdge = e
        markEdgeAsDead(after)

    void
    def updateVertexAfterEdgeConnect(self, e1):
        e2 = edgeEntry(e1).twin
        if edgeEntry(e1).vert == edgeEntry(edgeEntry(e2).next).vert:
            assertD(vertEntry(edgeEntry(e1).vert).firstEdge == e1)
            assertD(vertEntry(edgeEntry(e1).vert).lastEdge == edgeEntry(e2).next)
            vertEntry(edgeEntry(e1).vert).lastEdge = -1
        else:
            vertEntry(edgeEntry(e1).vert).firstEdge = vertEntry(edgeEntry(edgeEntry(e2).next).vert).firstEdge

            vertToDelete = edgeEntry(edgeEntry(e2).next).vert

            # update vertex pointers for edges around from e2->next
            e = edgeEntry(e2).next
            while 1:
                edgeEntry(e).vert = edgeEntry(e1).vert
                if e == vertEntry(edgeEntry(e1).vert).firstEdge:
                    break
                assertD(edgeEntry(e).twin != -1)
                e = edgeEntry(edgeEntry(e).twin).next

            markVertAsDead(vertToDelete)

    def updateVertexAfterEdgeConnect_KeepVertexFromTwin(self, e1) -> None:
        e2 = edgeEntry(e1).twin
        if edgeEntry(e1).vert == edgeEntry(edgeEntry(e2).next).vert:
            assertD(vertEntry(edgeEntry(e1).vert).firstEdge == e1)
            assertD(vertEntry(edgeEntry(e1).vert).lastEdge == edgeEntry(e2).next)
            vertEntry(edgeEntry(e1).vert).lastEdge = -1
        else:
            vertEntry(edgeEntry(edgeEntry(e2).next).vert).lastEdge = vertEntry(edgeEntry(e1).vert).lastEdge

            vertToDelete = edgeEntry(e1).vert

            # update vertex pointers for edges around from e2->next
            e = e1
            while 1:
                assertD(edgeEntry(e).vert == vertToDelete)
                edgeEntry(e).vert = edgeEntry(edgeEntry(e2).next).vert
                if e == vertEntry(vertToDelete).lastEdge:
                    break
                e = edgeEntry(e).prev
                e = edgeEntry(e).twin
                assertD(e != -1)
                assertD(e != e1)

            markVertAsDead(vertToDelete)

    def updateVertexBeforeBreakEdge(self, e1, twinKeepsVertex) -> None:
        e2 = edgeEntry(e1).twin
        v1 = edgeEntry(e1).vert
        if vertEntry(v1).lastEdge == -1:
            # v1 was internal
            # so it gets changed to an external vertex
            vertEntry(v1).firstEdge = e1
            vertEntry(v1).lastEdge = edgeEntry(e2).next
        else:
            # v1 was external
            # so it is now broken into two vertices
            newVert = addVert(vertEntry(v1)._userData)

            if twinKeepsVertex:
                vertEntry(newVert).firstEdge = e1
                vertEntry(newVert).lastEdge = vertEntry(v1).lastEdge
                vertEntry(v1).lastEdge = edgeEntry(e2).next
            else:
                vertEntry(newVert).firstEdge = vertEntry(v1).firstEdge
                vertEntry(newVert).lastEdge = edgeEntry(e2).next
                vertEntry(v1).firstEdge = e1

            # tell edges now assigned to newVert about the change
            e = vertEntry(newVert).firstEdge
            while 1:
                edgeEntry(e).vert = newVert
                if e == vertEntry(newVert).lastEdge:
                    break
                e = edgeEntry(edgeEntry(e).prev).twin
                assertD(e != -1)

    def chainEdges(self, numberOfEdges, newEdges) -> None:
        i: "tSigned32" = None
        for i in range(1, numberOfEdges - 1):
            edgeEntry(newEdges[i]).prev = newEdges[i - 1]
            edgeEntry(newEdges[i]).next = newEdges[i + 1]
        edgeEntry(newEdges[0]).prev = newEdges[i]
        edgeEntry(newEdges[0]).next = newEdges[1]
        edgeEntry(newEdges[i]).prev = newEdges[i - 1]
        edgeEntry(newEdges[i]).next = newEdges[0]
    def deleteEdgeChain(self, first) -> None:
        e = first
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            toDelete = e
            e = edgeEntry(e).next
            markEdgeAsDead(toDelete)
        while e != first:
            pass  # TODO(snake): port the rest of this

        def addFace_Common(self, faceData, numberOfEdges, edgeData, vertexData, newFace) -> "face":
            assertD(numberOfEdges > 1)
            cArray<tSigned32> newVertices(numberOfEdges)
            cArray<tSigned32> newEdges(numberOfEdges)

            # create edges and vertices, and do most of the initialisation

            i: "tSigned32" = None
            for i in range(0, numberOfEdges):
                if vertexData:
                    newVertices[i] = addVert(vertexData[i])
                else:
                    newVertices[i] = addVert(V())

                newEdges[i] = addEdge(edgeData[i])

                vertEntry(newVertices[i]).firstEdge = newEdges[i]
                vertEntry(newVertices[i]).lastEdge = newEdges[i]
                edgeEntry(newEdges[i]).vert = newVertices[i]
                edgeEntry(newEdges[i]).face = newFace
                edgeEntry(newEdges[i]).twin = -1

            # set edge next and prev pointers

            chainEdges(numberOfEdges, newEdges.front())

            # point face to edges

            faceEntry(newFace).firstEdge = newEdges.front()

            result: "face" = None
            result._buffers = _buffers
            result._i = newFace
            return result

    void
    def normaliseInternalVertex(self, v):
        assertD(v.isInternalVertex())
        e = firstEdge(v)
        lowestIndexedEdge = e
        while e.toNextAroundVertex():
            if e.index() < lowestIndexedEdge.index():
                lowestIndexedEdge = e
        vertEntry(v).firstEdge = lowestIndexedEdge.index()

    # template <class F2,class E2,class V2>  (duck typing has entered the chat)
    def __init__(self, rhs):
        invalid()
    #.... for some reason the templated version doesnt catch copy with same types ?!
    def __init__(self, rhs):
        invalid()
    self.operator = (const cVectorMesh<F,E,V>& rhs)
        invalid()

    # public:  (we are all consenting adults here)

    #==== entry access methods made public to enable direct copy

    def faceEntry(self, i) -> "cFace":
        return faceBuffer()[i]
    def faceEntry(self, i) -> "cFace":
        return faceBuffer()[i]
    def edgeEntry(self, i) -> "cEdge":
        return edgeBuffer()[i]
    def edgeEntry(self, i) -> "cEdge":
        return edgeBuffer()[i]
    def vertEntry(self, i) -> "cVert":
        return vertBuffer()[i]
    def vertEntry(self, i) -> "cVert":
        return vertBuffer()[i]

    # also first dead entry indices
    def getFirstDeadFace_Internal_ForCopy(self) -> "tSigned32":
        return _firstDeadFace
    def getFirstDeadEdge_Internal_ForCopy(self) -> "tSigned32":
        return _firstDeadEdge
    def getFirstDeadVert_Internal_ForCopy(self) -> "tSigned32":
        return _firstDeadVert

    #====

    def __init__(self):
        _faces = 0
        _edges = 0
        _verts = 0
        _buffers = nVectorMesh_Internal.cBuffers<F,E,V>()
        _firstDeadFace = -1
        _firstDeadEdge = -1
        _firstDeadVert = -1
    def __del__(self):
        clear()
        del _buffers

    def faceSize(self) -> "tSigned32":
        return SizeL(faceBuffer())
    def edgeSize(self) -> "tSigned32":
        return SizeL(edgeBuffer())
    def vertSize(self) -> "tSigned32":
        return SizeL(vertBuffer())

    def clear(self) -> None:
        faceBuffer().clear()
        edgeBuffer().clear()
        vertBuffer().clear()
        _faces = 0
        _verts = 0
        _edges = 0
        _firstDeadFace = -1
        _firstDeadEdge = -1
        _firstDeadVert = -1

    # template<class F2, class E2, class V2> void  (duck typing has entered the chat)
    def copyStructure(self, rhs):
        _faces = rhs.faces()
        _edges = rhs.edges()
        _verts = rhs.vertices()
        _firstDeadFace = rhs.getFirstDeadFace_Internal_ForCopy()
        _firstDeadEdge = rhs.getFirstDeadEdge_Internal_ForCopy()
        _firstDeadVert = rhs.getFirstDeadVert_Internal_ForCopy()
        faceBuffer().resize(rhs.faceSize())
        edgeBuffer().resize(rhs.edgeSize())
        vertBuffer().resize(rhs.vertSize())
        i: "tSigned32" = None
        for i in range(0, rhs.faceSize()):
            faceEntry(i).firstEdge = rhs.faceEntry(i).firstEdge
        for i in range(0, rhs.edgeSize()):
            edgeEntry(i).prev = rhs.edgeEntry(i).prev
            edgeEntry(i).next = rhs.edgeEntry(i).next
            edgeEntry(i).twin = rhs.edgeEntry(i).twin
            edgeEntry(i).face = rhs.edgeEntry(i).face
            edgeEntry(i).vert = rhs.edgeEntry(i).vert
        for i in range(0, rhs.vertSize()):
            vertEntry(i).firstEdge = rhs.vertEntry(i).firstEdge
            vertEntry(i).lastEdge = rhs.vertEntry(i).lastEdge

    # template<class F2, class E2, class V2> void  (duck typing has entered the chat)
    def copy(self, rhs):
        copyStructure(rhs)
        f = beginFace()
        typename cVectorMesh<F2,E2,V2>.face rhsF = rhs.beginFace()
        while f.valid():
            *f = *rhsF
            f += 1
            rhsF += 1
        e = beginEdge()
        typename cVectorMesh<F2,E2,V2>.edge rhsE = rhs.beginEdge()
        while e.valid():
            *e = *rhsE
            e.toNextInMesh()
            rhsE.toNextInMesh()
        v = beginVertex()
        typename cVectorMesh<F2,E2,V2>.vertex rhsV = rhs.beginVertex()
        while v.valid():
            *v = *rhsV
            v += 1
            rhsV += 1

    # template<class F2, class E2, class V2> void  (duck typing has entered the chat)
    def append(self, rhs):
        _faces += rhs._faces
        _edges += rhs._edges
        _verts += rhs._verts
        faceStart = faceSize()
        edgeStart = edgeSize()
        vertStart = vertSize()
        faceBuffer().resize(faceStart + rhs.faceSize())
        edgeBuffer().resize(edgeStart + rhs.edgeSize())
        vertBuffer().resize(vertStart + rhs.vertSize())
        i: "tSigned32" = None
        for i in range(0, rhs.faceSize()):
            if rhs.faceEntry(i).isDead():
                faceEntry(faceStart + i).markAsDead(_firstDeadFace)
                _firstDeadFace = faceStart + i
            else:
                faceEntry(faceStart + i).initFrom(rhs.faceEntry(i))
                faceEntry(faceStart + i).offset(edgeStart)
        for i in range(0, rhs.edgeSize()):
            if rhs.edgeEntry(i).isDead():
                edgeEntry(edgeStart + i).markAsDead(_firstDeadEdge)
                _firstDeadEdge = edgeStart + i
            else:
                edgeEntry(edgeStart + i).initFrom(rhs.edgeEntry(i))
                edgeEntry(edgeStart + i).offset(faceStart, edgeStart, vertStart)
        for i in range(0, rhs.vertSize()):
            if rhs.vertEntry(i).isDead():
                vertEntry(vertStart + i).markAsDead(_firstDeadVert)
                _firstDeadVert = vertStart + i
            else:
                vertEntry(vertStart + i).initFrom(rhs.vertEntry(i))
                vertEntry(vertStart + i).offset(edgeStart)

    # template <class tVertexPredicate> void  (duck typing has entered the chat)
    def split(self, vertexPredicate, splitTo):
        assertD(splitTo.empty())
        assertD(not splitTo.hasDeadEntries())
        if empty():
            return
        list remaps(faceSize() + edgeSize() + vertSize(), -1)
        faceRemaps = &remaps[0]
        edgeRemaps = &remaps[faceSize()]
        vertRemaps = &remaps[faceSize() + edgeSize()]
        v = beginVertex()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if not vertexPredicate(v):
                continue
            vertRemaps[v.index()] = splitTo._verts += 1
            e = firstEdge(v)
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                edgeRemaps[e.index()] = splitTo._edges += 1
                fIndex = e.face().index()
                if faceRemaps[fIndex] == -1:
                    faceRemaps[fIndex] = splitTo._faces += 1
            while e.toNextAroundVertex():
                pass  # TODO(snake): port the rest of this
            while (v += 1).valid():
                splitTo.faceBuffer().resize(splitTo._faces)
        splitTo.edgeBuffer().resize(splitTo._edges)
        splitTo.vertBuffer().resize(splitTo._verts)
        i: "tSigned32" = None
        for i in range(0, faceSize()):
            if faceRemaps[i] != -1:
                splitTo.faceEntry(faceRemaps[i]).initFrom(faceEntry(i))
                splitTo.faceEntry(faceRemaps[i]).remap(edgeRemaps)
                markFaceAsDead(i)
        for i in range(0, edgeSize()):
            if edgeRemaps[i] != -1:
                assertD(vertRemaps[edgeAt(i).next().vertex().index()] != -1)  # the two sides of the split must not be interconnected
                splitTo.edgeEntry(edgeRemaps[i]).initFrom(edgeEntry(i))
                splitTo.edgeEntry(edgeRemaps[i]).remap(faceRemaps, edgeRemaps, vertRemaps)
                markEdgeAsDead(i)
        for i in range(0, vertSize()):
            if vertRemaps[i] != -1:
                splitTo.vertEntry(vertRemaps[i]).initFrom(vertEntry(i))
                splitTo.vertEntry(vertRemaps[i]).remap(edgeRemaps)
                markVertAsDead(i)

    def swap(self, rhs) -> None:
        std.swap(_faces, rhs._faces)
        std.swap(_edges, rhs._edges)
        std.swap(_verts, rhs._verts)
        std.swap(_buffers, rhs._buffers)
        std.swap(_firstDeadFace, rhs._firstDeadFace)
        std.swap(_firstDeadEdge, rhs._firstDeadEdge)
        std.swap(_firstDeadVert, rhs._firstDeadVert)

    void
    def shrinkToFit(self):
        ShrinkToFit(faceBuffer())
        ShrinkToFit(edgeBuffer())
        ShrinkToFit(vertBuffer())

    void
    def consolidate(self, faceRemaps, edgeRemaps, vertRemaps):
        # build remap vectors

        faceRemaps.resize(0)
        faceRemaps.resize(faceBuffer().size(), -1)
        edgeRemaps.resize(0)
        edgeRemaps.resize(edgeBuffer().size(), -1)
        vertRemaps.resize(0)
        vertRemaps.resize(vertBuffer().size(), -1)

        if empty():
            return

        f = beginFace()
        i: "tSigned32" = None
        while True:  # was: for(i = 0; i != _faces; ++i, ++f)  TODO(snake): figure out what this loop does
            faceRemaps[f._i] = i
        assertD(not f.valid())
        e = beginEdge()
        for i in range(0, _edges):
            edgeRemaps[e._i] = i
            e.toNextInMesh()
        assertD(not e.valid())
        v = beginVertex()
        while True:  # was: for(i = 0; i != _verts; ++i, ++v)  TODO(snake): figure out what this loop does
            vertRemaps[v._i] = i
        assertD(not v.valid())

        # face and vert buffers are consolidated in place

        std.remove_if(faceBuffer().begin(), faceBuffer().end(), nVectorMesh_Internal.cIsDeadPredicate<F,E,V>())
        faceBuffer().resize(_faces)
        std.remove_if(vertBuffer().begin(), vertBuffer().end(), nVectorMesh_Internal.cIsDeadPredicate<F,E,V>())
        vertBuffer().resize(_verts)

        # edges are copied to new position in a new buffer (because these are not remapped in order)

        if True:  # scoped block (python does not have those, so here is an if)
            list newEdges(_edges)
            for i in range(0, SizeL(edgeBuffer())):
                if edgeRemaps[i] == -1:
                    continue
                newEdges[edgeRemaps[i]] = edgeBuffer()[i]
            newEdges.swap(edgeBuffer())

        # reset first dead entry indices

        _firstDeadFace = -1
        _firstDeadEdge = -1
        _firstDeadVert = -1

        # apply remaps internally

        for i in range(0, _faces):
            faceBuffer()[i].remap(VectorBuffer(edgeRemaps))
        for i in range(0, _edges):
            edgeBuffer()[i].remap(VectorBuffer(faceRemaps), VectorBuffer(edgeRemaps), VectorBuffer(vertRemaps))
        for i in range(0, _verts):
            vertBuffer()[i].remap(VectorBuffer(edgeRemaps))
    void
    def consolidate(self):
        list faceRemaps(faceBuffer().size())
        list edgeRemaps(edgeBuffer().size())
        list vertRemaps(vertBuffer().size())
        consolidate(faceRemaps, edgeRemaps, vertRemaps)

    void
    def consolidateFaces(self, faceRemaps):
        # build remap vector
        faceRemaps.resize(0)
        faceRemaps.resize(faceBuffer().size(), -1)

        if empty():
            return

        f = beginFace()
        i: "tSigned32" = None
        while True:  # was: for(i = 0; i != _faces; ++i, ++f)  TODO(snake): figure out what this loop does
            faceRemaps[f._i] = i
        assertD(not f.valid())
        # face buffer is consolidated in place
        std.remove_if(faceBuffer().begin(), faceBuffer().end(), nVectorMesh_Internal.cIsDeadPredicate<F,E,V>())
        faceBuffer().resize(_faces)
        # reset first dead entry
        _firstDeadFace = -1
        # apply remaps internally
        e = beginEdge()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            e.entry().remapFace(VectorBuffer(faceRemaps))
        while e.toNextInMesh():
            pass  # TODO(snake): port the rest of this
        void
    def consolidateFaces(self):
        list faceRemaps(faceBuffer().size())
        consolidateFaces(faceRemaps)

    void
    def consolidateVertices(self, vertRemaps):
        # build remap vector
        vertRemaps.resize(0)
        vertRemaps.resize(vertBuffer().size(), -1)

        if empty():
            return

        v = beginVertex()
        i: "tSigned32" = None
        while True:  # was: for(i = 0; i != _verts; ++i, ++v)  TODO(snake): figure out what this loop does
            vertRemaps[v._i] = i
        assertD(not v.valid())
        # vert buffer is consolidated in place
        std.remove_if(vertBuffer().begin(), vertBuffer().end(), nVectorMesh_Internal.cIsDeadPredicate<F,E,V>())
        vertBuffer().resize(_verts)
        # reset first dead entry
        _firstDeadVert = -1
        # apply remaps internally
        e = beginEdge()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            e.entry().remapVert(VectorBuffer(vertRemaps))
        while e.toNextInMesh():
            pass  # TODO(snake): port the rest of this
        void
    def consolidateVertices(self):
        list vertRemaps(vertBuffer().size())
        consolidateVertices(vertRemaps)

    def faces(self) -> "tSigned32":
        return _faces
    def vertices(self) -> "tSigned32":
        return _verts
    def edges(self) -> "tSigned32":
        return _edges

    bool
    def hasDeadEntries(self):
        return _firstDeadFace != -1 or _firstDeadEdge != -1 or _firstDeadVert != -1

    def empty(self) -> "bool":
        return _faces == 0
    def beginFace(self) -> "face":
        result: "face" = None
        result._buffers = _buffers
        result._i = 0
        result.incrementPastDeadEntriesAndInvalidateIfAtEnd()
        return result
    def endFace(self) -> "face":
        result: "face" = None
        result._i = -1
        return result
    def beginVertex(self) -> "vertex":
        result: "vertex" = None
        result._buffers = _buffers
        result._i = 0
        result.incrementPastDeadEntriesAndInvalidateIfAtEnd()
        return result
    def endVertex(self) -> "vertex":
        result: "vertex" = None
        result._i = -1
        return result
    def beginEdge(self, f) -> "edge":
        e: "edge" = None
        e._buffers = f._buffers
        e._i = f.entry().firstEdge
        return e
    def firstEdge(self, v) -> "edge":
        e: "edge" = None
        e._buffers = v._buffers
        e._i = v.entry().firstEdge
        return e
    def lastEdge(self, v) -> "edge":
        e: "edge" = None
        e._buffers = v._buffers
        e._i = v.entry().lastEdge
        return e
    def beginEdge(self) -> "edge":
        f = beginFace()
        if f.valid():
            return beginEdge(f)
        result: "edge" = None
        result._i = -1
        return result
    def endEdge(self) -> "edge":
        result: "edge" = None
        result._i = -1
        return result

    def faceAt(self, i) -> "face":
        result: "face" = None
        result._buffers = _buffers
        result._i = i
        return result
    def edgeAt(self, i) -> "edge":
        result: "edge" = None
        result._buffers = _buffers
        result._i = i
        return result
    def vertAt(self, i) -> "vertex":
        result: "vertex" = None
        result._buffers = _buffers
        result._i = i
        return result

    def faceDataAt(self, i) -> "F":
        return F&(faceEntry(i)._userData)
    def edgeDataAt(self, i) -> "E":
        return E&(edgeEntry(i)._userData)
    def vertDataAt(self, i) -> "V":
        return V&(vertEntry(i)._userData)

    bool
    def ownsFace(self, f):
        return f._buffers == _buffers
    bool
    def ownsEdge(self, e):
        return e._buffers == _buffers
    bool
    def ownsVertex(self, v):
        return v._buffers == _buffers

    def eraseFace(self, toErase) -> None:
        assertD(_faces)

        # disconnect if connected to the rest of the mesh

        #... optimise - vertex updating can be made more efficient
        #... this way, vertices will be constructed in breakEdge and subsequently deleted
        e = beginEdge(toErase)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if e.twin().valid():
                breakEdge(e.twin())
        while e += 1 != beginEdge(toErase):

            e = beginEdge(toErase)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            assertD(e.vertex().entry().firstEdge == e._i)
            assertD(e.vertex().entry().lastEdge == e._i)
            markVertAsDead(e.entry().vert)
        while e += 1 != beginEdge(toErase):

            # delete edges

            deleteEdgeChain(toErase.entry().firstEdge)

        # delete face

        markFaceAsDead(toErase._i)

    void
    def setBeginEdge(self, f, e):
        assertD(e.face() == f)
        f.entry().firstEdge = e._i

    # if vertices must be deleted, then the vertices connected to edge2 will be deleted
    # the vertices connected to edge1 are therefore guaranteed not to be deleted by this call
    void
    def connectEdges(self, edge1, edge2):
        assertD(not edge1.twin().valid())
        assertD(not edge2.twin().valid())

        e1 = edge1._i
        e2 = edge2._i

        edgeEntry(e1).twin = e2
        edgeEntry(e2).twin = e1

        updateVertexAfterEdgeConnect(e1)
        updateVertexAfterEdgeConnect_KeepVertexFromTwin(e2)

    void
    def connectEdges_LeaveVertsUninitialised(self, edge1, edge2):
        assertD(edge1.vertex().entry().firstEdge == -1)
        assertD(edge2.vertex().entry().firstEdge == -1)
        assertD(not edge1.twin().valid())
        assertD(not edge2.twin().valid())

        e1 = edge1._i
        e2 = edge2._i

        edgeEntry(e1).twin = e2
        edgeEntry(e2).twin = e1

    # if new vertices must be created then they will be assigned to e.twin()
    # therefore edge e is guaranteed to keep it's vertices
    void
    def breakEdge(self, e):
        e1 = e._i
        e2 = edgeEntry(e1).twin
        assertD(e2 != -1)

        updateVertexBeforeBreakEdge(e1, False)
        updateVertexBeforeBreakEdge(e2, True)

        edgeEntry(e1).twin = -1
        edgeEntry(e2).twin = -1

    void
    def splitEdge(self, e, vertexData, edgeData1, edgeData2):
        newVert = addVert(vertexData)

        insertEdgeAfter(e._i)
        e.next().entry().twin = e.entry().twin

        e.next().entry().vert = newVert
        vertEntry(newVert).firstEdge = e.entry().next

        if e.twin().valid():
            insertEdgeAfter(e.entry().twin)
            e.twin().next().entry().twin = e._i

            e.twin().next().entry().vert = newVert

            e.twin().entry().twin = e.entry().next
            e.entry().twin = e.twin().entry().next

            vertEntry(newVert).lastEdge = -1
            *e.twin() = edgeData2
        else:
            vertEntry(newVert).lastEdge = e.entry().next
        *e.next() = edgeData1
    void
    def splitEdge(self, e, vertexData=V(), edgeData=E()):
        splitEdge(e, vertexData, edgeData, edgeData)
    def unsplitEdge(self, e) -> None:
        markVertAsDead(e.next().entry().vert)

        if e.twin().valid():
            assertD(e.next().twin().valid())
            assertD(e.next().twin() == e.twin().prev())
            eDiagonal = e.twin().prev()._i
            removeEdgeAfter(e._i)
            removeEdgeAfter(eDiagonal)
            e.entry().twin = eDiagonal
            edgeEntry(eDiagonal).twin = e._i
        else:
            assertD(not e.next().twin().valid())
            removeEdgeAfter(e._i)


    # _userData for created edges is default initialised
    # edge1 keeps the existing vertex, edge2 gets the new vertex
    def splitVertex(self, edge1, edge2) -> None:
        e1 = edge1._i
        v = edge1.entry().vert
        assertD(vertEntry(v).lastEdge == -1)  # only internal vertices are handled

        e2 = edge2._i
        assertD(edge2.entry().vert == v)

        newVert = addVert(vertEntry(v)._userData)

        beforeE1 = addEdge(tEdgeData())
        edgeEntry(beforeE1).face = edgeEntry(e1).face
        edgeEntry(beforeE1).vert = newVert
        edgeEntry(edgeEntry(e1).prev).next = beforeE1
        edgeEntry(beforeE1).prev = edgeEntry(e1).prev
        edgeEntry(beforeE1).next = e1
        edgeEntry(e1).prev = beforeE1

        beforeE2 = addEdge(tEdgeData())
        edgeEntry(beforeE2).face = edgeEntry(e2).face
        edgeEntry(beforeE2).vert = v
        edgeEntry(edgeEntry(e2).prev).next = beforeE2
        edgeEntry(beforeE2).prev = edgeEntry(e2).prev
        edgeEntry(beforeE2).next = e2
        edgeEntry(e2).prev = beforeE2

        edgeEntry(beforeE1).twin = beforeE2
        edgeEntry(beforeE2).twin = beforeE1

        vertEntry(v).firstEdge = e1
        vertEntry(newVert).firstEdge = e2
        vertEntry(newVert).lastEdge = -1

        # update vertex pointer for edges now belonging to newVert
        e = edgeEntry(edgeEntry(beforeE1).prev).twin
        edgeEntry(e).vert = newVert
        while e != e2:
            e = edgeEntry(edgeEntry(e).prev).twin
            edgeEntry(e).vert = newVert

    def addUnconnectedVertex(self, userData) -> "vertex":
        result: "vertex" = None
        result._buffers = _buffers
        result._i = addVert(userData)
        result.entry().firstEdge = -1
        result.entry().lastEdge = -1
        return result

    def addUnconnectedVertexAtEnd(self, userData) -> "vertex":
        result: "vertex" = None
        result._buffers = _buffers
        result._i = addVertAtEnd(userData)
        result.entry().firstEdge = -1
        result.entry().lastEdge = -1
        return result

    void
    def initialiseEdgeVertexIfUninitialised(self, e):
        if e.vertex().entry().firstEdge != -1:
            # already initialised
            return
        firstE = e
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            e -= 1
            e = e.twin()
        while e.valid() and e != firstE:
            if e == firstE:
                # internal vertex
                e.vertex().entry().firstEdge = e._i
                e.vertex().entry().lastEdge = -1
                return
        e = firstE
        while e.twin().valid():
            e = e.twin().next()
        assertD(e.vertex() == firstE.vertex())
        e.vertex().entry().firstEdge = e._i
        e = firstE
        while e.prev().twin().valid():
            e = e.prev().twin()
        assertD(e.vertex() == firstE.vertex())
        e.vertex().entry().lastEdge = e._i
    void
    def eraseUninitialisedVertices(self):
        v = beginVertex()
        while v.valid():
            toProcess = v
            v += 1
            if toProcess.entry().firstEdge == -1:
                # uninitialised
                markVertAsDead(toProcess._i)
    void
    def fixEdgesForAnyMultiplyAssignedVerts(self):
        e: "edge" = None
        edgeInFaceCount = 0
        e = beginEdge()
        while e.valid():
            edgeInFaceCount += 1
            e.toNextInMesh()
        edgeAroundVertexCount = 0
        v = beginVertex()
        while v.valid():
            e = firstEdge(v)
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                edgeAroundVertexCount += 1
            while e.toNextAroundVertex():
                v += 1
        if edgeInFaceCount == edgeAroundVertexCount:
            return
        assertD(edgeInFaceCount > edgeAroundVertexCount)
        # some edges must have bad vertex assignments
        e = beginEdge()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            v = e.vertex()
            e2 = firstEdge(v)
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                if e2 == e:
                    break
            while e2.toNextAroundVertex():
                if e2.valid():
                    # this edge is ok
                    continue

            # this edge needs a new vertex

            addedIndex = addVert(*v)

            # figure out whether this is an internal vertex, and if external find first and last edges
            firstAround = e
            while firstAround.twin().valid():
                firstAround = firstAround.twin().next()
                if firstAround == e:
                    break
            vertEntry(addedIndex).firstEdge = firstAround._i
            if firstAround.twin().valid():
                # internal vertex
                vertEntry(addedIndex).lastEdge = -1
            else:
                # external vertex
                lastAround = e
                while lastAround.prev().twin().valid():
                    lastAround = lastAround.prev().twin()
                vertEntry(addedIndex).lastEdge = lastAround._i

            # update vertex indices for edges around the new vertex to point back to this vertex

            newV: "vertex" = None
            newV._buffers = _buffers
            newV._i = addedIndex

            eToUpdate = firstEdge(newV)
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                eToUpdate.entry().vert = addedIndex
            while eToUpdate.toNextAroundVertex():
                pass  # TODO(snake): port the rest of this
            while e.toNextInMesh():
                pass  # TODO(snake): port the rest of this

            face
    def addFaceAtEnd(self, faceData, numberOfEdges, edgeData, vertexData):
        newFace: "tSigned32" = None
        newFace = addFaceAtEnd(faceData)
        return addFace_Common(faceData, numberOfEdges, edgeData, vertexData, newFace)

    # the face's firstEdge will be constructed from the first entries in the data arrays
    def addFace(self, faceData, numberOfEdges, edgeData, vertexData) -> "face":
        newFace: "tSigned32" = None
        newFace = addFace(faceData)
        return addFace_Common(faceData, numberOfEdges, edgeData, vertexData, newFace)


    face
    def addFaceAtEnd_LeaveVertsUninitialised(self, faceData, numberOfEdges, edgeData, vertices):
        assertD(numberOfEdges > 1)

        newFace: "tSigned32" = None
        newFace = addFaceAtEnd(faceData)

        cArray<tSigned32> newEdges(numberOfEdges)

        # create edges and do most of the initialisation

        i: "tSigned32" = None
        for i in range(0, numberOfEdges):
            assertD(vertices[i].entry().firstEdge == -1)
            newEdges[i] = addEdge(edgeData[i])
            edgeEntry(newEdges[i]).vert = vertices[i]._i
            edgeEntry(newEdges[i]).face = newFace
            edgeEntry(newEdges[i]).twin = -1

        # set edge next and prev pointers

        chainEdges(numberOfEdges, newEdges.front())

        # point face to edges

        faceEntry(newFace).firstEdge = newEdges.front()

        result: "face" = None
        result._buffers = _buffers
        result._i = newFace
        return result


    # the 'after' array enables splits to be performed with numberOfSplits not equal to edges around the face
    vertex
    def splitFaceWithVertex(self, f, numberOfSplits, vertexData, edgeData, after):
        newVert = addVert(vertexData)

        cArray<tSigned32> leftEdge(numberOfSplits)
        cArray<tSigned32> rightEdge(numberOfSplits)

        i: "tSigned32" = None

        # create 'spoke' edges first

        for i in range(0, numberOfSplits):
            leftEdge[i] = addEdge(E())
            rightEdge[i] = addEdge(E())

        # connect together

        edgeEntry(leftEdge[0]).twin = rightEdge[numberOfSplits - 1]
        edgeEntry(rightEdge[numberOfSplits - 1]).twin = leftEdge[0]

        for i in range(1, numberOfSplits):
            edgeEntry(leftEdge[i]).twin = rightEdge[i - 1]
            edgeEntry(rightEdge[i - 1]).twin = leftEdge[i]

        # create the new faces, also performing the bulk of initialisation

        for i in range(0, numberOfSplits):
            nextI = i + 1
            if nextI == numberOfSplits:
                nextI = 0

            edgesAround = 1
                e = after[i].next()
                while e != after[nextI]:
                    edgesAround += 1
                    e += 1

            cArray<tSigned32> newEdges(edgesAround + 2)

            newFace = addFace(*f)

            newEdges[0] = leftEdge[i]
            edgeEntry(newEdges[0]).face = newFace
            edgeEntry(newEdges[0]).vert = newVert
            edgeEntry(newEdges[0])._userData = edgeData[i * 2 + 0]

                e = after[i]._i
                j: "tSigned32" = None
                for j in range(1, edgesAround + 1):
                    newEdges[j] = e
                    edgeEntry(newEdges[j]).face = newFace
                    e = edgeEntry(e).next
                newEdges[j] = rightEdge[i]
                edgeEntry(newEdges[j]).face = newFace
                edgeEntry(newEdges[j]).vert = edgeEntry(e).vert
                edgeEntry(newEdges[j])._userData = edgeData[i * 2 + 1]

            # update lastEdge for the vertex at the spoke as appropriate
            if vertEntry(edgeEntry(newEdges[1]).vert).lastEdge == newEdges[1]:
                vertEntry(edgeEntry(newEdges[1]).vert).lastEdge = edgeEntry(leftEdge[i]).twin

            chainEdges(edgesAround + 2, newEdges.front())
            faceEntry(newFace).firstEdge = newEdges[0]

        # set up vertex as an internal vertex

        vertEntry(newVert).firstEdge = leftEdge[0]
        vertEntry(newVert).lastEdge = -1

        markFaceAsDead(f._i)

        result: "vertex" = None
        result._buffers = _buffers
        result._i = newVert
        return result

    void
    def splitFace(self, after1, after2, userdata12, userdata21):
        assertD(after1.face() == after2.face())
        edge edge12, edge21
        edge before1, before2
        i = beginEdge(after1.face())
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            i += 1
        while i != after1 and i != after2:

            before1 = after1.prev()
        insertEdgeAfter(before1._i)
        edge12 = before1.next()
        before2 = after2.prev()
        insertEdgeAfter(before2._i)
        edge21 = before2.next()

        *edge12 = userdata12
        *edge21 = userdata21

        edge12.entry().next = after2._i
        after2.entry().prev = edge12._i

        edge21.entry().next = after1._i
        after1.entry().prev = edge21._i

        edge12.entry().twin = edge21._i
        edge21.entry().twin = edge12._i

        edge12.entry().vert = after1.entry().vert
        edge21.entry().vert = after2.entry().vert

        if edge12.vertex().entry().lastEdge == after1._i:
            edge12.vertex().entry().lastEdge = edge12._i
        if edge21.vertex().entry().lastEdge == after2._i:
            edge21.vertex().entry().lastEdge = edge21._i

        newFace = addFace(*(i.face()))
        faceEntry(newFace).firstEdge = i._i
            e = faceEntry(newFace).firstEdge
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                edgeEntry(e).face = newFace
                e = edgeEntry(e).next
            while e != faceEntry(newFace).firstEdge:
                pass  # TODO(snake): port the rest of this

        void
    def splitFace(self, after1, after2):
        # bugfix: added these local variables because references passed in directly could be invalidated by vector reallocation
        userdata12 = *after1
        userdata21 = *after2
        splitFace(after1, after2, userdata12, userdata21)

    # the face for the edge passed in will be reused,
    # so the resulting joined face attributes will come from that face
    face
    def joinFaces(self, e):
        faceReused = e.face()

        assertD(faceReused != e.twin().face())
        # ** following code commented out to save code bloat, since it is not required
        # ** (simplifying meshes just by removing edges in the order they come is not as simple as it looks, because, for example, this can result in the creation of 'islands')
        #        if(faceReused == e.twin().face())
        #        {
        #        // degenerate case where this is the last edge left after removing edges around a vertex
        #
        #            if(e.twin() != e.next())
        #            {
        #                --e;
        #                assertD(e.twin() == e.next());
        #            }
        #            edge e2 = e.twin();
        #            assertD(e.prev() != e2);
        #            assertD(e.vertex() == e2.next().vertex()); // could construct situations where this is not true
        #
        #            // ensure face first edge is not one of the two that will be removed
        #            faceEntry(faceReused).firstEdge = e.prev()._i;
        #
        #            vertex vCorner = e.vertex();
        #            vertex vToDelete = e.next().vertex();
        #
        #            // in case of internal vertex ensure vertex first edge is not one of the two that will be removed
        #            if(vertEntry(vCorner).firstEdge == e._i)
        #            {
        #                assertD(vertEntry(vCorner).lastEdge == -1);
        #                vertEntry(vCorner).firstEdge = e.next().next()._i;
        #            }
        #
        #            edge eBefore = e.prev();
        #            edge eAfter = e.next().next();
        #            edgeEntry(eBefore).next = eAfter._i;
        #            edgeEntry(eAfter).prev = eBefore._i;
        #
        #            markEdgeAsDead(e._i);
        #            markEdgeAsDead(e2._i);
        #            markVertAsDead(vToDelete._i);
        #
        #            return faceReused;
        #        }

        e1 = e._i
        assertD(e.twin().valid())
        e2 = e.twin()._i

        beforeLeft = edgeEntry(e1).prev
        afterLeft = edgeEntry(e2).next
        beforeRight = edgeEntry(e2).prev
        afterRight = edgeEntry(e1).next

        v1 = edgeEntry(e1).vert
        assertD(vertEntry(v1).lastEdge == -1 or vertEntry(v1).firstEdge != e1)
        if vertEntry(v1).lastEdge == e1:
            vertEntry(v1).lastEdge = afterLeft
        if vertEntry(v1).firstEdge == e1:
            vertEntry(v1).firstEdge = afterLeft
        v2 = edgeEntry(e2).vert
        assertD(vertEntry(v2).lastEdge == -1 or vertEntry(v2).firstEdge != e2)
        if vertEntry(v2).lastEdge == e2:
            vertEntry(v2).lastEdge = afterRight
        if vertEntry(v2).firstEdge == e2:
            vertEntry(v2).firstEdge = afterRight

        edgeEntry(beforeLeft).next = afterLeft
        edgeEntry(afterLeft).prev = beforeLeft
        edgeEntry(beforeRight).next = afterRight
        edgeEntry(afterRight).prev = beforeRight
        while 1:
            edgeEntry(afterLeft).face = edgeEntry(beforeLeft).face
            if afterLeft == beforeRight:
                break
            afterLeft = edgeEntry(afterLeft).next
        if faceEntry(edgeEntry(e1).face).firstEdge == e1:
            faceEntry(edgeEntry(e1).face).firstEdge = beforeLeft

        markFaceAsDead(edgeEntry(e2).face)
        markEdgeAsDead(e1)
        markEdgeAsDead(e2)

        return faceReused

    def collapseEdge(self, toCollapse) -> None:
        e1 = toCollapse._i

        # unlink e1 from chain

        after1 = edgeEntry(e1).next
        edgeEntry(edgeEntry(e1).prev).next = after1
        edgeEntry(after1).prev = edgeEntry(e1).prev
        if faceEntry(edgeEntry(e1).face).firstEdge == e1:
            faceEntry(edgeEntry(e1).face).firstEdge = after1

        e2 = edgeEntry(e1).twin

        v1 = edgeEntry(e1).vert
        v2 = edgeEntry(edgeEntry(e1).next).vert

        if e2 == -1:
            vertEntry(v1).firstEdge = vertEntry(v2).firstEdge
            if vertEntry(v1).lastEdge == e1:
                vertEntry(v1).lastEdge = after1

            # update vertex pointers for edges now owned by v1
            e = vertEntry(v1).firstEdge
            edgeEntry(e).vert = v1
            while e != after1:
                e = edgeEntry(edgeEntry(e).prev).twin
                edgeEntry(e).vert = v1

            markEdgeAsDead(e1)
            markVertAsDead(v2)
            return

        # unlink e2 from chain

        after2 = edgeEntry(e2).next
        edgeEntry(edgeEntry(e2).prev).next = after2
        edgeEntry(after2).prev = edgeEntry(e2).prev
        if faceEntry(edgeEntry(e2).face).firstEdge == e2:
            faceEntry(edgeEntry(e2).face).firstEdge = after2

        if vertEntry(v1).lastEdge != -1 and vertEntry(v2).lastEdge != -1:
            # case where the collapse results in a break in the mesh
            # both vertices get reused

            std.swap(vertEntry(v1).firstEdge, vertEntry(v2).firstEdge)
            e: "tSigned32" = None

            if vertEntry(v1).lastEdge == e1:
                vertEntry(v1).lastEdge = after1
            if vertEntry(v2).lastEdge == e2:
                vertEntry(v2).lastEdge = after2

            # update vertex pointers for edges now owned by v1

            e = vertEntry(v1).firstEdge
            edgeEntry(e).vert = v1
            while e != after1:
                e = edgeEntry(edgeEntry(e).prev).twin
                edgeEntry(e).vert = v1

            # update vertex pointers for edges now owned by v2

            e = vertEntry(v2).firstEdge
            edgeEntry(e).vert = v2
            while e != after2:
                e = edgeEntry(edgeEntry(e).prev).twin
                assertD(e != -1)
                assertD(e != vertEntry(v2).firstEdge)
                edgeEntry(e).vert = v2
        else:
            # join vertices

            if vertEntry(v2).lastEdge == -1:
                # v1 may or may not be internal, and is used for new vertex
                # v2 is internal

                if vertEntry(v1).lastEdge == e1:
                    vertEntry(v1).lastEdge = after1

                # update pointers for edges now owned by v1
                e: "tSigned32" = None
                e = after1
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    edgeEntry(e).vert = v1
                    e = edgeEntry(edgeEntry(e).twin).next
                while e != after2:

                    markVertAsDead(v2)
            else:
                # v2 may or may not be internal, and is used for new vertex
                # v1 is internal

                if vertEntry(v2).lastEdge == e2:
                    vertEntry(v2).lastEdge = after2

                # update pointers for edges now owned by v2
                e: "tSigned32" = None
                e = after2
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    edgeEntry(e).vert = v2
                    e = edgeEntry(edgeEntry(e).twin).next
                while e != after1:

                    markVertAsDead(v1)
        markEdgeAsDead(e1)
        markEdgeAsDead(e2)

    void
    def flipEdge(self, toFlip):
        assertD(toFlip.twin().valid())
        assertD(toFlip.next().twin() != toFlip.twin().prev())
        assertD(toFlip.prev().twin() != toFlip.twin().next())

        # the pair of edges is rotated clockwise
        e1 = toFlip._i
        e2 = edgeEntry(e1).twin

        before1 = edgeEntry(e1).prev
        after1 = edgeEntry(e1).next
        before2 = edgeEntry(e2).prev
        after2 = edgeEntry(e2).next

        # update faces for the edges that get rotated past

        edgeEntry(edgeEntry(e1).next).face = edgeEntry(e2).face
        edgeEntry(edgeEntry(e2).next).face = edgeEntry(e1).face

        # redirect edge sequences

        edgeEntry(before2).next = after1
        edgeEntry(after1).prev = before2
        edgeEntry(before1).next = after2
        edgeEntry(after2).prev = before1

        edgeEntry(e1).prev = after2
        edgeEntry(after2).next = e1
        edgeEntry(e1).next = before1
        edgeEntry(before1).prev = e1

        edgeEntry(e2).prev = after1
        edgeEntry(after1).next = e2
        edgeEntry(e2).next = before2
        edgeEntry(before2).prev = e2

        # ensure each face still has a valid first edge

        faceEntry(edgeEntry(e1).face).firstEdge = e1
        faceEntry(edgeEntry(e2).face).firstEdge = e2

        # vertices for e1 and e2 before and after the change

        v1 = edgeEntry(e1).vert
        vAfter1 = edgeEntry(before2).vert
        v2 = edgeEntry(e2).vert
        vAfter2 = edgeEntry(before1).vert

        # update original vertices for removal of the edges

        if vertEntry(v1).firstEdge == e1:
            assertD(vertEntry(v1).lastEdge == -1)
            vertEntry(v1).firstEdge = after2
        else:
            if vertEntry(v1).lastEdge == e1:
                vertEntry(v1).lastEdge = after2
        if vertEntry(v2).firstEdge == e2:
            assertD(vertEntry(v2).lastEdge == -1)
            vertEntry(v2).firstEdge = after1
        else:
            if vertEntry(v2).lastEdge == e2:
                vertEntry(v2).lastEdge = after1

        # update new vertices for addition of the edges

        if vertEntry(vAfter1).lastEdge == before2:
            vertEntry(vAfter1).lastEdge = e1
        if vertEntry(vAfter2).lastEdge == before1:
            vertEntry(vAfter2).lastEdge = e2

        # update the rotated edges to point to their new vertices

        edgeEntry(e1).vert = vAfter1
        edgeEntry(e2).vert = vAfter2

    face
    def joinFaces(self, vert):
        assertD(vert.isInternalVertex())
        v = vert._i

        firstSpoke = vertEntry(v).firstEdge
        firstE = edgeEntry(firstSpoke).next
        firstFace = edgeEntry(firstE).face  # this is the face that will be reused

        # ensure that firstEdge ptr from firstFace will remain valid
        faceEntry(firstFace).firstEdge = firstE

        spoke = edgeEntry(edgeEntry(firstSpoke).prev).twin
        while 1:  # note that this supports internal vertices with just one edge
            before = edgeEntry(edgeEntry(spoke).twin).prev
            after = edgeEntry(spoke).next

            # doesnt support a pathological situation where the same face connects to this vertex twice
            assertD(after != edgeEntry(before).twin)

            # connect edges before and after the spoke
            edgeEntry(before).next = after
            edgeEntry(after).prev = before

            spokeV = edgeEntry(after).vert

            # update spokeV for the removal of the spoke edge

            if vertEntry(spokeV).firstEdge == edgeEntry(spoke).twin:
                assertD(vertEntry(spokeV).lastEdge == -1)
                vertEntry(spokeV).firstEdge = after
            else:
                if vertEntry(spokeV).lastEdge == edgeEntry(spoke).twin:
                    vertEntry(spokeV).lastEdge = after

            if spoke == firstSpoke:
                markEdgeAsDead(edgeEntry(spoke).twin)
                markEdgeAsDead(spoke)
                break

            # doesnt support a pathological situation where the same face connects to this vertex twice
            assertD(edgeEntry(spoke).face != firstFace)

            # assign edges around with the new face
            e = after
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                edgeEntry(e).face = firstFace
                e = edgeEntry(e).next
            while e != edgeEntry(spoke).prev:

                f = edgeEntry(spoke).face

            markEdgeAsDead(edgeEntry(spoke).twin)
            markEdgeAsDead(spoke)
            spoke = edgeEntry(e).twin

            markFaceAsDead(f)

        markVertAsDead(v)

        result: "face" = None
        result._buffers = _buffers
        result._i = firstFace
        return result

    void
    def normaliseInternalVertices(self):
        v = beginVertex()
        while v.valid():
            if v.isInternalVertex():
                normaliseInternalVertex(v)
            v += 1

# #endif
