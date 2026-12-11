# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/MeshPair/interface/TranslationToOverlapped.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/MeshPair/interface/TranslationToOverlapped.h` (140 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

# #ifndef TRANSLATETOOVERLAPPED_INCLUDED  (preprocessor? i barely know her)
TRANSLATETOOVERLAPPED_INCLUDED = True

from libs.MeshPair.interface.TranslationBSP import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.PositionForPointInFace import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine_Header import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.utility import *  # noqa: F403 (it is fine)

# template <class T> class cMeshElement  (duck typing has entered the chat)
iPointLike = object  # forward declaration (python: "what is a forward declaration")
cFacesOverlapped = object  # forward declaration (python: "what is a forward declaration")
cTranslationBSP = object  # forward declaration (python: "what is a forward declaration")

class cTranslationToOverlapped:
    self._mesh3D: "tMesh_3D" = None
    self._mesh2D: "tMesh" = None
    #..... optimise - look at replacing by cCollapsedVectorVector
    list > _facesOverlappedBy2D
    list > _facesOverlappedBy3D
    list _bsps

    def processFace(self, f, facesOverlapped) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __init__(self, mesh3D, mesh2D, useBSPs): ...
    def __del__(self): ...

    def swap(self, rhs) -> None:
        _facesOverlappedBy2D.swap(rhs._facesOverlappedBy2D)
        _facesOverlappedBy3D.swap(rhs._facesOverlappedBy3D)
        std.swap(_mesh3D, rhs._mesh3D)
        std.swap(_mesh2D, rhs._mesh2D)

    # template <class tPointLike>  (duck typing has entered the chat)
    def translate(self, f, p) -> "tFace":
        i: "tSigned32" = None
        for i in range(0, _facesOverlappedBy3D[f.index()].size()):
            result = _mesh2D.faceAt(_facesOverlappedBy3D[f.index()][i])
            if PointIsInFace<tMesh>(result, p):
                return result
        invalid()
        return tFace()
    # template <class tPointLike>  (duck typing has entered the chat)
    def translate(self, f, p) -> "tFace_3D":
        if not _bsps.empty():
            resultIndex = _bsps[f.index()].query(p)
            return _mesh3D.faceAt(resultIndex)
        i: "tSigned32" = None
        for i in range(0, _facesOverlappedBy2D[f.index()].size()):
            result = _mesh3D.faceAt(_facesOverlappedBy2D[f.index()][i])
            if PointIsInFace<tMesh_3D>(result, p):
                return result
        invalid()
        return tFace_3D()

    def translateEntry(self, entryEdge, entryLine) -> "tEdge": ...
    def translateEntry(self, entryEdge, entryLine) -> "tEdge_3D": ...

    # template <class tPointLike> cMeshElement<tMesh_3D>  (duck typing has entered the chat)
    def translateElement(self, el, p):
        f: "tFace" = None
        if el.isFace():
            f = el.asFace()
        elif el.isEdge():
            f = el.asEdge().face()
            if f.isExternal():
                f = el.asEdge().twin().face()
        else:
            f = tMesh.firstEdge(el.asVertex()).face()
            if f.isExternal():
                f = tMesh.firstEdge(el.asVertex()).twin().face()
        i: "tSigned32" = None
        for i in range(0, _facesOverlappedBy2D[f.index()].size()):
            f3D = _mesh3D.faceAt(_facesOverlappedBy2D[f.index()][i])
            result = ElementForPointInOverlappingFace<tMesh_3D>(f3D, p)
            if result.valid():
                return result
        invalid()
        return tFace_3D()

    def numberOfFacesOverlapped(self, f) -> "tSigned32": ...
    def numberOfFacesOverlapped(self, f2DIndex) -> "tSigned32": ...
    def iterateInSetOfFacesOverlapped(self, f2DIndex, i) -> "tSigned32": ...

# #endif
