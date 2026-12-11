# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/TemplateMesh/VectorMesh_Iterators.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/TemplateMesh/VectorMesh_Iterators.h` (626 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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

# #ifndef VECTOR_MESH_ITERATORS_INCLUDED  (preprocessor? i barely know her)
VECTOR_MESH_ITERATORS_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

# template <class F,class E,class V> class cVectorMesh  (duck typing has entered the chat)

class nVectorMesh_Internal:  # namespace (namespaces are just classes if you squint)
    # template <class F,class E,class V>  (duck typing has entered the chat)
    class cFace:
        # public:  (we are all consenting adults here)
        self._userData: "F" = None
        self.firstEdge: "tSigned32" = None
        def __init__(self):
            pass
        def __init__(self, _userData):
            def _userData(self, _userData):
                pass  # TODO(snake): port the rest of this
                # firstEdge must be initialised after construction
        def markAsDead(self, nextDead) -> None:
            assertD(nextDead >= -1)
            #.. decreases size limit slightly
            firstEdge = -2 - nextDead
        def isDead(self) -> "bool":
            return firstEdge < 0
        def nextDead(self) -> "tSigned32":
            return -2 - firstEdge
        # template <class F2,class E2,class V2> void  (duck typing has entered the chat)
        def initFrom(self, rhs):
            firstEdge = rhs.firstEdge
            if not rhs.isDead():
                _userData = rhs._userData
        void
        def remap(self, edgeRemaps):
            assertD(not isDead())
            firstEdge = edgeRemaps[firstEdge]
        void
        def offset(self, edgeOffset):
            assertD(not isDead())
            firstEdge += edgeOffset
    # template <class F,class E,class V>  (duck typing has entered the chat)
    class cEdge:
        # public:  (we are all consenting adults here)
        self._userData: "E" = None
        self.prev: "tSigned32" = None
        self.next: "tSigned32" = None
        self.twin: "tSigned32" = None
        self.face: "tSigned32" = None
        self.vert: "tSigned32" = None
        def __init__(self):
            pass
        def __init__(self, _userData):
            def _userData(self, _userData):
                pass  # TODO(snake): port the rest of this
        def markAsDead(self, nextDead) -> None:
            assertD(nextDead >= -1)
            #.. decreases size limit slightly
            prev = -2 - nextDead
        def isDead(self) -> "bool":
            return prev < 0
        def nextDead(self) -> "tSigned32":
            return -2 - prev
        # template <class F2,class E2,class V2> void  (duck typing has entered the chat)
        def initFrom(self, rhs):
            prev = rhs.prev
            if not rhs.isDead():
                next = rhs.next
                twin = rhs.twin
                face = rhs.face
                vert = rhs.vert
                _userData = rhs._userData
        void
        def remap(self, faceRemaps, edgeRemaps, vertRemaps):
            assertD(not isDead())
            prev = edgeRemaps[prev]
            next = edgeRemaps[next]
            if twin != -1:
                twin = edgeRemaps[twin]
            face = faceRemaps[face]
            vert = vertRemaps[vert]
        void
        def remapFace(self, faceRemaps):
            assertD(not isDead())
            face = faceRemaps[face]
        void
        def remapVert(self, vertRemaps):
            assertD(not isDead())
            vert = vertRemaps[vert]
        void
        def offset(self, faceOffset, edgeOffset, vertOffset):
            assertD(not isDead())
            prev += edgeOffset
            next += edgeOffset
            if twin != -1:
                twin += edgeOffset
            face += faceOffset
            vert += vertOffset
    # template <class F,class E,class V>  (duck typing has entered the chat)
    class cVert:
        # public:  (we are all consenting adults here)
        self._userData: "V" = None
        self.firstEdge: "tSigned32" = None
        self.lastEdge: "tSigned32" = None
        def __init__(self):
            pass
        def __init__(self, _userData):
            def _userData(self, _userData):
                pass  # TODO(snake): port the rest of this
                # firstEdge and lastEdge must be initialised after construction
        def markAsDead(self, nextDead) -> None:
            assertD(nextDead >= -1)
            #.. decreases size limit slightly
            firstEdge = -3 - nextDead
        def isDead(self) -> "bool":
            return firstEdge < -1
        def nextDead(self) -> "tSigned32":
            return -3 - firstEdge
        # template <class F2,class E2,class V2> void  (duck typing has entered the chat)
        def initFrom(self, rhs):
            firstEdge = rhs.firstEdge
            if not rhs.isDead():
                lastEdge = rhs.lastEdge
                _userData = rhs._userData
        void
        def remap(self, edgeRemaps):
            assertD(not isDead())
            if firstEdge != -1:  # support meshes with 'uninitialised verts', for fast construction
                firstEdge = edgeRemaps[firstEdge]
            if lastEdge != -1:
                lastEdge = edgeRemaps[lastEdge]
        void
        def offset(self, edgeOffset):
            assertD(not isDead())
            if firstEdge != -1:  # support meshes with 'uninitialised verts', for fast construction
                firstEdge += edgeOffset
            if lastEdge != -1:  # support meshes with 'uninitialised verts', for fast construction
                lastEdge += edgeOffset

    # template <class F,class E,class V>  (duck typing has entered the chat)
    class cIsDeadPredicate:
        # public:  (we are all consenting adults here)
        def __operator___(self, f) -> "bool":
            return f.isDead()
        def __operator___(self, v) -> "bool":
            return v.isDead()

    # template <class F,class E,class V>  (duck typing has entered the chat)
    class cBuffers:
        # public:  (we are all consenting adults here)
        list > _faces
        list > _edges
        list > _verts

    # template <class F,class E,class V> class edge  (duck typing has entered the chat)
    # template <class F,class E,class V>  (duck typing has entered the chat)
    class face:
        # friend class cVectorMesh<F,E,V>  (python has no friends)
        # friend class edge<F,E,V>  (python has no friends)
        self._buffers: "cBuffers<F,E,V>" = None
        self._i: "tSigned32" = None

        def buffer(self) -> "list >":
            return _buffers._faces
        def buffer(self) -> "list >":
            return _buffers._faces
        def entry(self) -> "cFace<F,E,V>":
            return buffer()[_i]
        def entry(self) -> "cFace<F,E,V>":
            return buffer()[_i]

        def incrementPastDeadEntriesAndInvalidateIfAtEnd(self) -> None:
            while _i < SizeL(buffer()) and buffer()[_i].isDead():
                _i += 1
            if _i == SizeL(buffer()):
                _i = -1

        # public:  (we are all consenting adults here)

        def entryIsDead(self) -> "bool":
            return entry().isDead()
        def index(self) -> "tSigned32":
            return _i
        def valid(self) -> "bool":
            return _i != -1
        self.operator = =(const face<F,E,V>& rhs) const
            assertD(_i == -1 or rhs._i == -1 or _buffers == rhs._buffers)
            return rhs._i == _i
        bool operator!=(const face<F,E,V>& rhs) const
            assertD(_i == -1 or rhs._i == -1 or _buffers == rhs._buffers)
            return rhs._i != _i
        def __operator__2b_2b__(self) -> "face<F,E,V>":  # prefix
            _i += 1
            incrementPastDeadEntriesAndInvalidateIfAtEnd()
            return *self
        def __operator__2b_2b__(self, int) -> "face<F,E,V>":  # postfix
            temporary = *self
            ++*self
            return temporary
        def __operator__2a__(self) -> "F":
            return F&(buffer()[_i]._userData)
        F* operator.() const
            return F(&(buffer()[_i]._userData))
        def clear(self) -> None:
            _i = -1
        void
        def remap(self, remaps):
            assertD(_i >= 0 and _i < SizeL(remaps))
            _i = remaps[_i]
            assertD(_i != -1)

    # template <class F,class E,class V>  (duck typing has entered the chat)
    class vertex:
        # friend class cVectorMesh<F,E,V>  (python has no friends)
        # friend class edge<F,E,V>  (python has no friends)
        self._buffers: "cBuffers<F,E,V>" = None
        self._i: "tSigned32" = None

        def buffer(self) -> "list >":
            return _buffers._verts
        def buffer(self) -> "list >":
            return _buffers._verts
        def entry(self) -> "cVert<F,E,V>":
            return buffer()[_i]
        def entry(self) -> "cVert<F,E,V>":
            return buffer()[_i]

        def incrementPastDeadEntriesAndInvalidateIfAtEnd(self) -> None:
            while _i < SizeL(buffer()) and buffer()[_i].isDead():
                _i += 1
            if _i == SizeL(buffer()):
                _i = -1

        # public:  (we are all consenting adults here)

        def entryIsDead(self) -> "bool":
            return entry().isDead()
        def index(self) -> "tSigned32":
            return _i
        def valid(self) -> "bool":
            return _i != -1
        self.operator = =(const vertex<F,E,V>& rhs) const
            assertD(_i == -1 or rhs._i == -1 or _buffers == rhs._buffers)
            return rhs._i == _i
        bool operator!=(const vertex& rhs) const
            assertD(_i == -1 or rhs._i == -1 or _buffers == rhs._buffers)
            return rhs._i != _i
        def __operator__2b_2b__(self) -> "vertex<F,E,V>":  # prefix
            _i += 1
            incrementPastDeadEntriesAndInvalidateIfAtEnd()
            return *self
        def __operator__2b_2b__(self, int) -> "vertex<F,E,V>":  # postfix
            temporary = *self
            ++*self
            return temporary
        def __operator__2a__(self) -> "V":
            return V&(buffer()[_i]._userData)
        V* operator.() const
            return V(&(buffer()[_i]._userData))
        def clear(self) -> None:
            _i = -1
        def isInternalVertex(self) -> "bool":
            return buffer()[_i].lastEdge == -1 and buffer()[_i].firstEdge != -1
        void
        def remap(self, remaps):
            assertD(_i >= 0 and _i < SizeL(remaps))
            _i = remaps[_i]
            assertD(_i != -1)

    # template <class F,class E,class V>  (duck typing has entered the chat)
    class edge:
        # friend class cVectorMesh<F,E,V>  (python has no friends)
        self._buffers: "cBuffers<F,E,V>" = None
        self._i: "tSigned32" = None

        def buffer(self) -> "list >":
            return _buffers._edges
        def buffer(self) -> "list >":
            return _buffers._edges
        def entry(self) -> "cEdge<F,E,V>":
            return buffer()[_i]
        def entry(self) -> "cEdge<F,E,V>":
            return buffer()[_i]

        # public:  (we are all consenting adults here)

        def entryIsDead(self) -> "bool":
            return entry().isDead()
        def index(self) -> "tSigned32":
            return _i
        def clear(self) -> None:
            _i = -1
        def valid(self) -> "bool":
            return _i != -1
        self.operator = =(const edge<F,E,V>& rhs) const
            assertD(_i == -1 or rhs._i == -1 or _buffers == rhs._buffers)
            return rhs._i == _i
        bool operator!=(const edge& rhs) const
            assertD(_i == -1 or rhs._i == -1 or _buffers == rhs._buffers)
            return rhs._i != _i
        def twin(self) -> "edge<F,E,V>":
            result: "edge<F,E,V>" = None
            result._buffers = _buffers
            result._i = buffer()[_i].twin
            return result
        def next(self) -> "edge<F,E,V>":
            result: "edge<F,E,V>" = None
            result._buffers = _buffers
            result._i = buffer()[_i].next
            return result
        def prev(self) -> "edge<F,E,V>":
            result: "edge<F,E,V>" = None
            result._buffers = _buffers
            result._i = buffer()[_i].prev
            return result
        def __operator__2b_2b__(self, int) -> "edge<F,E,V>":  # postfix
            temporary = *self
            ++*self
            return temporary
        def __operator__2b_2b__(self) -> "edge<F,E,V>":  # prefix
            _i = buffer()[_i].next
            return *self
        def __operator__2d_2d__(self, int) -> "edge<F,E,V>":  # postfix
            temporary = *self
            --*self
            return temporary
        def __operator__2d_2d__(self) -> "edge<F,E,V>":  # prefix
            _i = buffer()[_i].prev
            return *self

        def __operator__2a__(self) -> "E":
            return E&(buffer()[_i]._userData)
        E* operator.() const
            return E(&(buffer()[_i]._userData))
        def face(self) -> "face<F,E,V>":
            result: "nVectorMesh_Internal.face<F,E,V>" = None
            result._buffers = _buffers
            result._i = buffer()[_i].face
            return result
        def vertex(self) -> "vertex<F,E,V>":
            result: "nVectorMesh_Internal.vertex<F,E,V>" = None
            result._buffers = _buffers
            result._i = buffer()[_i].vert
            return result
        def nextExternal(self) -> "edge<F,E,V>":
            assertD(buffer()[_i].twin == -1)
            assertD(buffer()[_i].next == vertex().entry().lastEdge)
            result: "edge<F,E,V>" = None
            result._buffers = _buffers
            result._i = vertex().entry().firstEdge
            return result
        def prevExternal(self) -> "edge<F,E,V>":
            assertD(entry().twin == -1)
            assertD(_i == vertex().entry().firstEdge)
            assertD(vertex().entry().lastEdge != -1)
            result: "edge<F,E,V>" = None
            result._buffers = _buffers
            result._i = buffer()[vertex().entry().lastEdge].prev
            return result

        def toNextInMesh(self) -> "bool":
            f = face()  # Compiler bug? VC 7.1.3088 complains without the namespace
            ++(*self)
            if _i == f.entry().firstEdge:
                f += 1
                if f.valid():
                    _i = f.entry().firstEdge
                    return True
                _i = -1
                return False
            return True
        def toNextInFace(self) -> "bool":
            f = face()  # Compiler bug? VC 7.1.3088 complains without the namespace
            ++(*self)
            if _i == f.entry().firstEdge:
                _i = -1
                return False
            return True
        def toNextAroundVertex(self) -> "bool":
            --(*self)
            _i = entry().twin
            if _i != -1 and _i == vertex().entry().firstEdge:
                assertD(vertex().entry().lastEdge == -1)
                _i = -1
            return _i != -1
        void
        def remap(self, remaps):
            assertD(_i >= 0 and _i < SizeL(remaps))
            _i = remaps[_i]
            assertD(_i != -1)

# #endif
