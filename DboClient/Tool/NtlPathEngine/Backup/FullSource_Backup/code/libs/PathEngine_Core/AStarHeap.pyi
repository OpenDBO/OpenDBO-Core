# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/AStarHeap.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/AStarHeap.h` (368 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2007
# Thomas Young, PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from SimpleHeap import *  # noqa: F403 (it is fine)
from PointsOfVisibilityState import *  # noqa: F403 (it is fine)
from platform_common.AddWithOverflow import *  # noqa: F403 (it is fine)
from common.Containers.PriorityQueue import *  # noqa: F403 (it is fine)
from common.Containers.BitVector import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.list import *  # noqa: F403 (it is fine)

class cPathNode:
    # friend class cAStarHeap  (python has no friends)

    self._prev: "cPathNode" = None
    self._endState: "cPointsOfVisibilityState" = None
    self._costSoFar: "tUnsigned32" = None
    self._estimatedTotalCost: "tUnsigned32" = None
    self._validated: "bool" = None

    void
    def initOrReinitAsStartNode(self, startState, minimumCostToGoal):
        _prev = 0
        _costSoFar = 0
        _endState = startState
        _estimatedTotalCost = minimumCostToGoal
        _validated = False

    void
    def initOrReinitAsExtensionNode(self, prev, targetState, connectionCost, minimumCostToGoal):
        assertD(prev)
        _prev = prev
        if AddWithOverflow(_prev._costSoFar, connectionCost, _costSoFar):
            _costSoFar = 0xffffffff
        _endState = targetState
        if AddWithOverflow(_costSoFar, minimumCostToGoal, _estimatedTotalCost):
            _estimatedTotalCost = 0xffffffff
        _validated = False

    bool
    def validated(self):
        return _validated

    void
    def validate(self, additionalCost):
        assertD(not _validated)
        _validated = True
        if AddWithOverflow(_costSoFar, additionalCost, _costSoFar):
            _costSoFar = 0xffffffff
        if AddWithOverflow(_estimatedTotalCost, additionalCost, _estimatedTotalCost):
            _estimatedTotalCost = 0xffffffff

    # public:  (we are all consenting adults here)

    bool
    def __operator__3c__(self, rhs):
        return _estimatedTotalCost < rhs._estimatedTotalCost

class cAStarHeap:
    cSimpleHeap<cPathNode, 1500> _nodeHeap
    #    std::vector<bool> _pointIsClosed;
    self._pointIsClosed: "cBitVector" = None
    list _nodeToPoint
    cPriorityQueue<cPathNode*> _openQueue
    list _closed

    # used during search
    self._fromNode: "cPathNode" = None
    self._newState: "cPointsOfVisibilityState" = None
    self._previousState: "cPointsOfVisibilityState" = None
    self._minimumCostToGoalFromNewPoint: "tUnsigned32" = None

    void
    def enqueue(self, node):
        _openQueue.insert(node)

    # public:  (we are all consenting adults here)

    def __init__(self):
        _pointIsClosed(1000),
    _nodeToPoint(1000),
    _openQueue(500),
    def _closed(self):
        _closed.resize(0)
    def __del__(self):
        clear()

    void
    def clear(self):
        i: "tSigned32" = None
        for i in range(0, SizeL(_closed)):
            _nodeHeap.release(_closed[i])
        _closed.resize(0)

    cPointsOfVisibilityState
    def getParentState(self, state):
        assertD(connectionsHaveBeenGeneratedFromPoint(state.pointIndex()))
        if _nodeToPoint[state.pointIndex()]._prev:
            return _nodeToPoint[state.pointIndex()]._prev._endState
        result: "cPointsOfVisibilityState" = None
        result.setInvalid()
        return result

    tSigned32
    def getNumberOfPathPointsTo(self, state):
        assertD(state.valid())
        result = 0
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            result += 1
            state = getParentState(state)
        while state.valid():
            return result

    tUnsigned32
    def getPathLengthTo(self, state):
        assertD(state.valid())
        assertD(connectionsHaveBeenGeneratedFromPoint(state.pointIndex()))
        return _nodeToPoint[state.pointIndex()]._costSoFar

    # interface for graph connection generation callbacks

    bool
    def pointIsClosed(self, i):
        return _pointIsClosed[i]

    # template <class tGraph, class tGoalConditions> void  (duck typing has entered the chat)
    def directlyGeneratedPotentialConnection(self, graph, goalConditions, targetState):
        if _previousState.valid() and graph.pathCornerCanBeCollapsed(_previousState, _fromNode._endState, targetState):
            return
        connectionCost = graph.connectionCost(_fromNode._endState.pointIndex(), targetState.pointIndex())
        minimumCostToGoal = goalConditions.minimumCostToGoal(targetState.pointIndex())
        node = _nodeHeap.get()
        node.initOrReinitAsExtensionNode(_fromNode, targetState, connectionCost, minimumCostToGoal)
        enqueue(node)
    # template <class tGraph, class tGoalConditions> void  (duck typing has entered the chat)
    def directlyGeneratedPotentialConnection(self, graph, goalConditions, targetState, connectionCost):
        if _previousState.valid() and graph.pathCornerCanBeCollapsed(_previousState, _fromNode._endState, targetState):
            return
        minimumCostToGoal = goalConditions.minimumCostToGoal(targetState.pointIndex())
        node = _nodeHeap.get()
        node.initOrReinitAsExtensionNode(_fromNode, targetState, connectionCost, minimumCostToGoal)
        enqueue(node)

    bool
    def connectionsHaveBeenGeneratedFromPoint(self, i):
        return _nodeToPoint[i] != 0

    # template <class tGraph> void  (duck typing has entered the chat)
    def additionalPotentialConnection(self, graph, from, to, minimumCostToGoal):
        previousState = getParentState(from)
        if previousState.valid() and graph.pathCornerCanBeCollapsed(previousState, from, to):
            return
        prevNode = _nodeToPoint[from.pointIndex()]
        assertD(prevNode)
        connectionCost = graph.connectionCost(from.pointIndex(), to.pointIndex())
        node = _nodeHeap.get()
        node.initOrReinitAsExtensionNode(prevNode, to, connectionCost, minimumCostToGoal)
        enqueue(node)

    # body of search algorithm

    # template <class tGraph, class tGoalConditions> cPointsOfVisibilityState  (duck typing has entered the chat)
    def search(self, graph, goalConditions, startState):
        clear()

        #_pointIsClosed.resize(0);
        #_pointIsClosed.resize(graph.points(), false);
        _pointIsClosed.resize(graph.points())
        _pointIsClosed.fill(False)

        _nodeToPoint.resize(0)
        _nodeToPoint.resize(graph.points(), 0)

        _fromNode = _nodeHeap.get()
        _fromNode.initOrReinitAsStartNode(startState, goalConditions.minimumCostToGoal(startState.pointIndex()))
        _closed.push_back(_fromNode)

        #        _pointIsClosed[startState.pointIndex()] = true;
        _pointIsClosed.setBit(startState.pointIndex())
        _nodeToPoint[startState.pointIndex()] = _fromNode

        _previousState.setInvalid()

        result: "cPointsOfVisibilityState" = None

        while not goalConditions.isGoal(_fromNode._endState):
            graph.potentialConnectionsFrom(goalConditions, _fromNode._endState, *self)

            #            if(_open.empty())
            if _openQueue.empty():
                # failure
                result.setInvalid()
                return result

            #.. could prune dead branches here!

            candidate: "cPathNode" = None
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                candidate = _openQueue.popFront()
                _closed.push_back(candidate)
                # may be re-opened based on additional cost, below
                _fromNode = candidate._prev

                if _pointIsClosed[candidate._endState.pointIndex()]:
                    # try next candidate or fail
                    candidate = 0
                    continue

                if candidate.validated():
                    # accept candidate as next _fromNode
                    break

                additionalCost: "tUnsigned32" = None
                valid = graph.validateConnection( goalConditions, _fromNode._endState, candidate._endState, additionalCost, *self )
                if not valid:
                    # try next candidate or fail
                    candidate = 0
                    continue

                candidate.validate(additionalCost)

                # if there is any additional cost to add for this connection
                # then add this here
                # and then re-insert in open list
                if additionalCost:
                    _closed.pop_back()
                    enqueue(candidate)
                    continue

                # accept candidate as next _fromNode
                break
            while not _openQueue.empty():

                if candidate == 0:
                    # failure
                    result.setInvalid()
                    return result

            _fromNode = candidate
            #_pointIsClosed[_fromNode->_endState.pointIndex()] = true;
            _pointIsClosed.setBit(_fromNode._endState.pointIndex())
            _nodeToPoint[_fromNode._endState.pointIndex()] = _fromNode
            _previousState = _fromNode._prev._endState

        i: "tSigned32" = None
        for i in range(0, _openQueue.size()):
            _nodeHeap.release(_openQueue[i])
        _openQueue.clear()

        # success
        return _fromNode._endState
