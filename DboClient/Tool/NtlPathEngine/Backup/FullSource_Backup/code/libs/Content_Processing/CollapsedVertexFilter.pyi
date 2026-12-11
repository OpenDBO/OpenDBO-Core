# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/CollapsedVertexFilter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/CollapsedVertexFilter.h` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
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

from VerticalEdgeCollapses import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

class cCollapsedVertexFilter(iFaceVertexMesh):
    self._base: "iFaceVertexMesh" = None
    self._collapses: "cVerticalEdgeCollapses" = None

    # public:  (we are all consenting adults here)

    def __init__(self, base, collapses):
        _base(base),
    def _collapses(self, collapses):
        pass  # TODO(snake): port the rest of this

    def getCollapsedIndex(self, face, vertexInFace) -> "tSigned32":
        return _collapses.getCollapsedIndex(_base.vertexIndex(face, vertexInFace))
    def faceWasCollapsed(self, face) -> "bool":
        return _collapses.faceWasCollapsed(face)
    def vertexZRange(self, collapsedVertex, minZ, maxZ) -> None:
        _collapses.vertexZRange(collapsedVertex, minZ, maxZ)

    # iFaceVertexMesh

    def faces(self) -> "tSigned32":
        return _base.faces()
    def vertices(self) -> "tSigned32":
        return _base.vertices()
    def vertexIndex(self, face, vertexInFace) -> "tSigned32":
        assertD(not _collapses.faceWasCollapsed(face))
        return _collapses.getCollapsedIndex(_base.vertexIndex(face, vertexInFace))
    def vertexX(self, vertex) -> "tSigned32":
        return _base.vertexX(vertex)
    def vertexY(self, vertex) -> "tSigned32":
        return _base.vertexY(vertex)
    def vertexZ(self, vertex) -> "float":
        return _base.vertexZ(vertex)
    def faceAttribute(self, face, attributeIndex) -> "tSigned32":
        return _base.faceAttribute(face, attributeIndex)
