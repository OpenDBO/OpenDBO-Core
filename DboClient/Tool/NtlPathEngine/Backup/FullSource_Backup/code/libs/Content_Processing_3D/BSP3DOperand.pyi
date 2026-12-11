# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/BSP3DOperand.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/BSP3DOperand.h` (107 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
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

# #ifndef BSP_3D_OPERAND_INCLUDED  (preprocessor? i barely know her)
BSP_3D_OPERAND_INCLUDED = True

from tMesh_Dynamic import *  # noqa: F403 (it is fine)
from tMesh_Simple3D_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.SideEnum import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cPlane = object  # forward declaration (python: "what is a forward declaration")
cVerticalPlane = object  # forward declaration (python: "what is a forward declaration")
cBitVector = object  # forward declaration (python: "what is a forward declaration")

class cBSP3DOperand:
    self._mesh: "tMesh_Dynamic" = None
    self._numberOfUnassignedBounds: "tSigned32" = None

    def validate(self, vertices) -> "bool": ...

    void
    def markCoplanarBound(self, sidesBuffer, sidesStart, splitNode, facesOppositeDirection): ...

    def __init__(self, swapIn): ...

    # prevent copying and assignment
    def __init__(self, cBSP3DOperand): ...
    self.operator = (const cBSP3DOperand&)

    # public:  (we are all consenting adults here)

    def __init__(self, vertices, meshSimple3D, operandIndex, splitters): ...

    bool
    def vertsAreConsolidated(self):
        return _mesh.vertices() == _mesh.vertSize()
    tVertex_Dynamic
    def beginVertex(self):
        return _mesh.beginVertex()

    # interface for cBSP3DManager

    tSigned32
    def numberOfVertices(self):
        return _mesh.vertices()

    bool
    def predict_WillBeSplit(self, preprocessBuffer, bufferPosition): ...

    void
    def predict_UnassignedBoundsSplit(self, preprocessBuffer, bufferPosition, unassignedInFront, unassignedBehind, containsFront, containsBack): ...

    void
    def split(self, vertices, splitter, preprocessBuffer, bufferPosition, splitNode, front, back, nextEdgePair): ...

    void
    def takeMeshAndInvalidate(self, swapOutTo): ...

    tSigned32
    def numberOfUnassignedBounds(self):
        return _numberOfUnassignedBounds
    tSigned32
    def splitForUnassignedBoundIndex(self, index): ...

# #endif
