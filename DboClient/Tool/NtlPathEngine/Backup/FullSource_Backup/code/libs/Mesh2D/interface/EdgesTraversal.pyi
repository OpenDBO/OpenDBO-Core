# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/interface/EdgesTraversal.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/interface/EdgesTraversal.h` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef EDGES_TRAVERSAL_INCLUDED  (preprocessor? i barely know her)
EDGES_TRAVERSAL_INCLUDED = True

from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

# template <class T> class cElementEdge  (duck typing has entered the chat)

class cEdgesTraversal:
    self._edges: "list" = None

    # prevent copying and assignment
    def __init__(self, cEdgesTraversal): ...
    self.operator = (const cEdgesTraversal&)

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __init__(self, startFace): ...
    def __init__(self, entryEdge): ...

    def init_InFace(self, startFace) -> None: ...
    def init_Entry(self, entryEdge) -> None: ...
    def init_AsClone(self, rhs) -> None:
        _edges = rhs._edges

    def swap(self, rhs) -> None:
        _edges.swap(rhs._edges)

    def reverse(self) -> None: ...
    def clear(self) -> None:
        _edges.clear()

    def isValid(self) -> "bool": ...
    def empty(self) -> "bool":
        return _edges.empty()

    def pushEdgeCrossing(self, crossed) -> None: ...
    def pushExit(self, exitEdge) -> None: ...
    def popEdgeCrossing(self) -> None: ...
    def popExit(self) -> None: ...

    def facesCrossed(self) -> "tSigned32":
        result = SizeL(_edges)
        if enters():
            result -= 1
        if exits():
            result -= 1
        return result
    def faceCrossed(self, index) -> "tFace": ...
    def lastFaceCrossed(self) -> "tFace":
        return faceCrossed(facesCrossed() - 1)

    def indexForFace(self, f) -> "tSigned32": ...

    def edgesCrossed(self) -> "tSigned32": ...
    def edgeCrossed(self, index) -> "tEdge": ...

    def edgeCrossed_DoesntEnter(self, index) -> "tEdge":
        assertD(not enters())
        return _edges[index + 1].twin()

    def lastEdgeCrossed(self) -> "tEdge": ...

    def enters(self) -> "bool": ...
    def exits(self) -> "bool": ...

    def externalFaceForEntry(self) -> "tFace": ...
    def externalFaceForExit(self) -> "tFace": ...

    def entryEdge(self) -> "tEdge":
        assertD(enters())
        return _edges[1]
    def exitEdge(self) -> "tEdge":
        assertD(exits())
        return _edges.back().twin()

# #endif
