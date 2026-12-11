# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/VerticalEdgeCollapses.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/VerticalEdgeCollapses.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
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

# #ifndef VERTICAL_EDGE_COLLAPSES_INCLUDED  (preprocessor? i barely know her)
VERTICAL_EDGE_COLLAPSES_INCLUDED = True

from common.Containers.BitVector import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

iFaceVertexMesh = object  # forward declaration (python: "what is a forward declaration")

class cVerticalEdgeCollapses:
    self._vertexCollapseTable: "list" = None
    self._faceWasCollapsed: "cBitVector" = None
    self._zRanges: "list" = None

    def collapseEdgeIfVertical(self, mesh, v0, v1) -> "bool": ...

    # public:  (we are all consenting adults here)

    def __init__(self, mesh, faceSkipFlags): ...

    def getCollapsedIndex(self, vertex) -> "tSigned32":
        return _vertexCollapseTable[vertex]
    def faceWasCollapsed(self, faceIndex) -> "bool":
        return _faceWasCollapsed[faceIndex]
    def vertexZRange(self, vertex, minZ, maxZ) -> None:
        minZ = _zRanges[vertex * 2]
        maxZ = _zRanges[vertex * 2 + 1]

# #endif
