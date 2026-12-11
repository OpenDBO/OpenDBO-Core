# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/MeshPair/FacesOverlapped.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/MeshPair/FacesOverlapped.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

# #ifndef FACES_OVERLAPPED_INCLUDED  (preprocessor? i barely know her)
FACES_OVERLAPPED_INCLUDED = True

from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from common.TemplateMesh.MeshElement import *  # noqa: F403 (it is fine)
from common.Containers.BitVector import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

# template <class T> class cMeshElement  (duck typing has entered the chat)

class cFacesOverlapped:
    self._processedFlagBuffer: "cBitVector" = None
    self._overlappedFlagBuffer: "cBitVector" = None
    self._openBuffer: "list" = None
    self._overlapped: "list" = None

    self._startElement: "cMeshElement<tMesh_3D>" = None
    self._currentFace: "tFace_3D" = None
    self._afterFirstBoundary: "tEdge_3D" = None
    self._beforeBoundary: "tEdge_3D" = None
    list > _buffer

    def addFace(self, f) -> None: ...
    def addFaceIfNotFlagged(self, f) -> None: ...
    def markFacesOutsideBoundary(self, before, after) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self, facesOnMesh): ...

    def init(self) -> None: ...
    def elementTraversed(self, element) -> None: ...
    def closeAndTakeResult(self, swapResultTo) -> None: ...

# #endif
