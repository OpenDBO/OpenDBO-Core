# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/BSPTree.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/BSPTree.h` (260 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
If this is slow, have you tried running it on a faster computer?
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

# #ifndef BSP_TREE_INCLUDED  (preprocessor? i barely know her)
BSP_TREE_INCLUDED = True

from libs.Geometry.interface.SideEnum import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

# template <class tOperandManager>  (duck typing has entered the chat)
class cBSPTree:
    tClippedOperand = typename tOperandManager.tClippedOperand
    tSplitter = typename tOperandManager.tSplitter

    # node data is only accessable through getters and setters to avoid repeat of
    #  a tricky sequence point bug involving the vector being reallocated during subtree creation
    class cNodes:
        self._data: "list" = None
        # public:  (we are all consenting adults here)

        def pushBack(self) -> "tSigned32":
            index = SizeL(_data) / 3
            _data.resize(_data.size() + 3)
            return index

        def setSplitter(self, node, value) -> None:
            _data[node * 3 + 0] = value
        def setFront(self, node, value) -> None:
            _data[node * 3 + 1] = value
        def setBack(self, node, value) -> None:
            _data[node * 3 + 2] = value

        def getSplitter(self, node) -> "tSigned32":
            assertD(node >= 0)
            return _data[node * 3 + 0]
        def getFront(self, node) -> "tSigned32":
            assertD(node >= 0)
            return _data[node * 3 + 1]
        def getBack(self, node) -> "tSigned32":
            assertD(node >= 0)
            return _data[node * 3 + 2]

        def size(self) -> "tSigned32":
            return SizeL(_data) / 3

    self._manager: "tOperandManager" = None
    self._nodes: "cNodes" = None
    self._maximumDepth: "tSigned32" = None
    self._numberOfObstructedLeaves: "tSigned32" = None

    bool
    def isLeaf(self, node):
        return node < 0
    self.tSigned32: "static" = None
    def unobstructedLeaf(self):
        return -1
    self.tSigned32: "static" = None
    def obstructedLeaf(self):
        return -2

    const tSplitter&
    def refSplitter(self, node):
        splitterIndex = _nodes.getSplitter(node)
        return _manager.refSplitter(splitterIndex)

    tSigned32
    def buildSubTreeForOperands(self, operands, depth):
        splitNode = _nodes.pushBack()
        depth += 1
        if depth > _maximumDepth:
            _maximumDepth = depth

        splitterSelected: "tSigned32" = None
        bool frontContained, backContained

            list backOperands
            _manager.splitOperands(operands, splitNode, backOperands, splitterSelected, frontContained, backContained)
            if backContained:
                assertD(backOperands.empty())  # manager takes all remaining clipped operands at end of split operation, in this case
                _nodes.setBack(splitNode, obstructedLeaf())
                _numberOfObstructedLeaves += 1
            else:
                if backOperands.empty():
                    _nodes.setBack(splitNode, unobstructedLeaf())
            else:
                _nodes.setBack(splitNode, buildSubTreeForOperands(backOperands, depth))
                assertD(backOperands.empty())

        list& frontOperands = operands

        if frontContained:
            assertD(frontOperands.empty())  # manager takes all remaining clipped operands at end of split operation, in this case
            _nodes.setFront(splitNode, obstructedLeaf())
            _numberOfObstructedLeaves += 1
        else:
            if frontOperands.empty():
                _nodes.setFront(splitNode, unobstructedLeaf())
        else:
            _nodes.setFront(splitNode, buildSubTreeForOperands(frontOperands, depth))
            assertD(frontOperands.empty())

        _nodes.setSplitter(splitNode, splitterSelected)

        #.. merge in case where both front and back are both contained?
        # (how often does this happen?)

        return splitNode

    # template <class tFragmentRef> void  (duck typing has entered the chat)
    def splitFragmentBySubTree(self, splitNode, fragment):
        if splitNode == unobstructedLeaf():
            return
        if splitNode == obstructedLeaf():
            _manager.fragmentIsInside(fragment)
            return
        bool extendsInFront, extendsBehind
        tFragmentRef inFront, behind
        _manager.splitFragment(fragment, _nodes.getSplitter(splitNode), extendsInFront, inFront, extendsBehind, behind)
        if extendsInFront:
            splitFragmentBySubTree(_nodes.getFront(splitNode), inFront)
        if extendsBehind:
            splitFragmentBySubTree(_nodes.getBack(splitNode), behind)

    # boundaries are inclusive
    # template <class tPoint> bool  (duck typing has entered the chat)
    def testObstructedBySubTree(self, subTree, p):
        if subTree == obstructedLeaf():
            return True
        if subTree == unobstructedLeaf():
            return False
        side = SideOfPlane(refSplitter(subTree), p)
        if side == BEHIND:
            return testObstructedBySubTree(_nodes.getBack(subTree), p)
        if side == IN_FRONT:
            return testObstructedBySubTree(_nodes.getFront(subTree), p)
        return
        testObstructedBySubTree(_nodes.getBack(subTree), p)
        or
        testObstructedBySubTree(_nodes.getFront(subTree), p)

    # public:  (we are all consenting adults here)

    # manager must remain valid for the lifetime of this object
    def __init__(self, manager, operands):
        def _manager(self, manager):
            _maximumDepth = 0
            _numberOfObstructedLeaves = 0
            assertD(not operands.empty())
            added = buildSubTreeForOperands(operands, 0)
            assertD(added == 0)

    def getDepth(self) -> "tSigned32":
        return _maximumDepth
    def getNumberOfSplitNodes(self) -> "tSigned32":
        return _nodes.size()
    def getNumberOfObstructedLeaves(self) -> "tSigned32":
        return _numberOfObstructedLeaves

    # template <class tFragmentRef> void  (duck typing has entered the chat)
    def splitFragmentByFrontSubTree(self, splitNode, fragment):
        splitFragmentBySubTree(_nodes.getFront(splitNode), fragment)
    # template <class tFragmentRef> void  (duck typing has entered the chat)
    def splitFragmentByBackSubTree(self, splitNode, fragment):
        splitFragmentBySubTree(_nodes.getBack(splitNode), fragment)

    # boundaries are inclusive
    # template <class tPoint> bool  (duck typing has entered the chat)
    def testObstructed(self, p):
        return testObstructedBySubTree(0, p)

# #endif
