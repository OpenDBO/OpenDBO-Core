# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/BSP3DManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/BSP3DManager.h` (119 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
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

# #ifndef BSP_3D_OPERAND_MANAGER_INCLUDED  (preprocessor? i barely know her)
BSP_3D_OPERAND_MANAGER_INCLUDED = True

from libs.PathEngine_Interface.RandomSequence.h_......_move_to_a_lower_level_module import *  # noqa: F403 (it is fine)
from Plane import *  # noqa: F403 (it is fine)
from tMesh_Dynamic import *  # noqa: F403 (it is fine)
from tMesh_Simple3D_Header import *  # noqa: F403 (it is fine)
from BSPStats import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.Containers.BitVector import *  # noqa: F403 (it is fine)

cBSP3DOperand = object  # forward declaration (python: "what is a forward declaration")
iProgressCallBack = object  # forward declaration (python: "what is a forward declaration")
# template <class T> class cBSPTree  (duck typing has entered the chat)

class cBSP3DManager:
    self._sequence: "cRandomSequence" = None
    self._nextEdgePair: "tSigned32" = None
    self._bestSplit: "tSigned32" = None
    self._bestSplitCost: "tSigned32" = None
    self._bestSplitPreprocess: "cBitVector" = None
    self._candidateSplitPreprocess: "cBitVector" = None
    self._nextClippedOperand: "tSigned32" = None
    self._totalUnassignedBounds: "tSigned32" = None
    self._totalStartingUnassignedBounds: "tSigned32" = None
    self._bestUnassignedBounds: "tSigned32" = None
    self._progressCallBack: "iProgressCallBack" = None
    self._keepDiscardedFaces: "bool" = None
    self._keepTree: "bool" = None
    list _initialOperands
    self._tree: "cBSPTree<cBSP3DManager>" = None

    void
    def extractFacesFromContainingOperand(self, operand): ...
    void
    def extractFacesFromNonContainingOperand(self, operand): ...

    void
    def considerSplit(self, operands, splitterIndex): ...

    tSigned32
    def doBestSplit(self, operands, splitNode, backOperands, frontContained, backContained): ...

    # prevent copying and assignment
    def __init__(self, cBSP3DManager): ...
    self.operator = (const cBSP3DManager&)

    # public:  (we are all consenting adults here)

    self._splitters: "list" = None
    self._vertices: "cBSPVertices" = None
    self._result: "tMesh_Dynamic" = None
    self._stats: "cBSPStats" = None

    def __init__(self, progressCallBack, keepDiscardedFaces, keepTree=False): ...
    def __del__(self): ...

    def addOperand(self, primitive) -> None: ...
    def buildTreeAndSplitFragments(self) -> None: ...

    def refTree(self) -> "cBSPTree<cBSP3DManager>":
        assertD(_keepTree)
        assertD(_tree)
        return *_tree

    # ---- interface for cBSPTree

    tClippedOperand = cBSP3DOperand
    tSplitter = cPlane

    void
    def splitOperands(self, operands, splitNode, backOperands, splitterSelected, frontContained, backContained): ...

    const tSplitter&
    def refSplitter(self, index):
        return _splitters[index]

    void
    def splitFragment(self, toSplit, splitterIndex, extendsInFront, inFront, extendsBehind, behind): ...

    void
    def fragmentIsInside(self, fragment): ...

# #endif
