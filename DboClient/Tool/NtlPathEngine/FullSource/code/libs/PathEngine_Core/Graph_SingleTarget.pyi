# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/Graph_SingleTarget.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/Graph_SingleTarget.h` (117 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2007
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from PointsOfVisibilityState import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)
from common.Containers.BitVector import *  # noqa: F403 (it is fine)

class cGraph_SingleTarget:
    tThis = cGraph_SingleTarget

    self._goal: "cInternalPosition" = None
    self._stateCanPotentiallyConnectToGoal: "cBitVector" = None

    # public:  (we are all consenting adults here)

    class cInitParams:
        # friend class cGraph_SingleTarget  (python has no friends)
        self._staticComponent: "cGraph_StaticComponent" = None
        self._goal: "cInternalPosition" = None
        # public:  (we are all consenting adults here)
        def __init__(self, staticComponent, goal):
            _staticComponent(staticComponent),
        def _goal(self, goal):
            pass  # TODO(snake): port the rest of this

    def __init__(self, params):
        _stateCanPotentiallyConnectToGoal(params._staticComponent.points() * 2, False),
    def _goal(self, _goal):
        params._staticComponent.potentialConnectionsFromDynamicPoint( *self, *self, _goal, *self )

    # graph callback interface

    bool
    def pointIsClosed(self, i):
        return False
    void
    def directlyGeneratedPotentialConnection(self, graph, goalConditions, targetState):
        reversedState = targetState.reversed()
        _stateCanPotentiallyConnectToGoal.setBit(reversedState.value(), True)

    # interface for graph targets

    tSigned32
    def getNumberOfTargets(self):
        return 1
    tPoint
    def getTargetPoint(self, index, parent):
        return _goal.p
    cInternalPosition
    def getTargetPosition(self, index, parent):
        return _goal
    tUnsigned32
    def minimumCostToGoal(self, p):
        return Length(_goal.p - p)
    bool
    def nonTargetStateIsDisabled(self, state, stateIsCorner, p):
        return False
    bool
    def nonTargetStateIsGoal(self, p):
        return False
    bool
    def stateCanPotentiallyConnectToTarget(self, state):
        if state.value() < tUnsigned32(_stateCanPotentiallyConnectToGoal.size()):
            return _stateCanPotentiallyConnectToGoal[state.value()]
        return True
    self.bool: "static" = None
    def hasDynamicTargets(self):
        return False
