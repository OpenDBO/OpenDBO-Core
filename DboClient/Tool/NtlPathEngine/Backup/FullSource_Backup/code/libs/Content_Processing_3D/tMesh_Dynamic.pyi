# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/tMesh_Dynamic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/tMesh_Dynamic.h` (194 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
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

# #ifndef T_MESH_DYNAMIC_INCLUDED  (preprocessor? i barely know her)
T_MESH_DYNAMIC_INCLUDED = True

from DynamicPoint3 import *  # noqa: F403 (it is fine)
from tMesh_Dynamic_Header import *  # noqa: F403 (it is fine)
from BSPVertices import *  # noqa: F403 (it is fine)
from common.TemplateMesh.VectorMesh import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)

class cEDynamic:
    # public:  (we are all consenting adults here)

    union
        _pairIndex: "tSigned32" = None
        _originalIndex: "tSigned32" = None
        _approximateZ: "tSigned32" = None

    def __init__(self):
        pass  # TODO(snake): port the rest of this
    def __init__(self, rhs):
        _pairIndex = rhs._pairIndex
class cVDynamic:
    self._pointIndex: "tSigned32" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass  # TODO(snake): port the rest of this

    void
    def initForOriginalPoint(self, vertices, originalPoint):
        _pointIndex = vertices.addOriginal(originalPoint)
    void
    def initForSplitPoint(self, vertices, splitPoint):
        _pointIndex = vertices.addDynamic(splitPoint)

    bool
    def isOriginalVertex(self, vertices):
        assertD(_pointIndex >= 0)
        return vertices.isOriginal(_pointIndex)
    const tPoint3&
    def originalPoint(self, vertices):
        assertD(_pointIndex >= 0)
        return vertices.lookupOriginal(_pointIndex)
    const cDynamicPoint3&
    def dynamicPoint(self, vertices):
        assertD(_pointIndex >= 0)
        return vertices.lookupDynamic(_pointIndex)
    tPoint
    def approximatedPoint2D(self, vertices):
        assertD(_pointIndex >= 0)
        return vertices.lookupApproximated2D(_pointIndex)

    #    cVector3F getPoint3F(const cBSPVertices& vertices) const;
    def approximatedPoint3(self, vertices, range) -> "tPoint3": ...

class cFDynamic:
    # boolean specific
    self._splitNode: "tSigned32" = None
    #.. the following is here only for visualisation
    self._discarded: "bool" = None  # can be replaced by _splitNode == -1, but _splitNode is currently retained for visualisation

    # public:  (we are all consenting adults here)

    # boolean specific
    self._splitterIndex: "tSigned32" = None
    #.. the following is here only for visualisation
    self._operandIndex: "tSigned32" = None
    #    tSigned32 _clippedOperand; //.. lose this and look up from _splitterIndex instead

    def __init__(self):
        pass  # TODO(snake): port the rest of this
    def __init__(self, rhs):
        _splitNode = rhs._splitNode
        _discarded = rhs._discarded
        _splitterIndex = rhs._splitterIndex
        _operandIndex = rhs._operandIndex
        #        _clippedOperand = rhs._clippedOperand;

    void
    def initAsUnassigned(self, splitterIndex, operandIndex):
        _splitNode = -1
        _discarded = False
        _splitterIndex = splitterIndex
        _operandIndex = operandIndex

    void
    def initAsInternalFace(self, splitNode, facesOppositeDirection):
        assertD(splitNode >= 0)
        if facesOppositeDirection:
            _splitNode = -2 - splitNode
        else:
            _splitNode = splitNode
        _discarded = True
        _splitterIndex = -1
        _operandIndex = -1

    def assignSplitNode(self, splitNode, facesOppositeDirection) -> None:
        assertD(splitNode >= 0)
        assertD(_splitNode == -1)
        assertD(not _discarded)
        if facesOppositeDirection:
            _splitNode = -2 - splitNode
        else:
            _splitNode = splitNode

    def discard(self) -> None:
        assertD(not _discarded)
        assertD(_splitNode != -1)
        _discarded = True

    def isUnassigned(self) -> "bool":
        return _splitNode == -1
    def wasDiscarded(self) -> "bool":  # to be called after initial tree construction
        return isUnassigned() or _discarded

    def getSplitNode(self, facesOppositeDirection) -> "tSigned32":
        if _splitNode >= -1:
            facesOppositeDirection = False
            return _splitNode
        facesOppositeDirection = True
        return -2 - _splitNode

    def isExternal(self) -> "bool":
        return False

def GetVertexPoint3F(vertices, e) -> "cVector3F": ...
def GetEdgeAxis3(vertices, e) -> "cDynamicPoint3": ...

# #endif
