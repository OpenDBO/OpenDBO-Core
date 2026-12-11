# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/FacesContainedByBoundary.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/FacesContainedByBoundary.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Performance: yes.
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

# #ifndef FACES_CONTAINED_BY_BOUNDARY_INCLUDED  (preprocessor? i barely know her)
FACES_CONTAINED_BY_BOUNDARY_INCLUDED = True

from libs.Mesh2D.interface.tMesh_Iterators import *  # noqa: F403 (it is fine)
from common.Containers.BitVector import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

# boundary shape is assumed to be convex

class cFacesContainedByBoundary:
    self._edgeEncountered: "cBitVector" = None
    self._topLevelBoundary: "list" = None
    self._result: "list" = None

    void
    def processInsideEdges(self, eBefore, eAfter, boundary): ...
    void
    def processInsideEdges(self, boundaryEdge1, boundaryEdge2, firstE, previousE, boundary): ...

    def processLoop(self, boundary, beginI) -> None: ...
    def edgeCrossed(self, boundary, e) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self, edgesInMesh): ...

    #    bool empty() const;
    #    void clear();

    def edgeCrossed(self, e) -> None: ...
    def closeAndTakeResult(self, swapOutTo) -> None: ...

# #endif
