# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/Queueing.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/Queueing.cpp` (85 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #pragma warning(disable : 4786)

from Queueing import *  # noqa: F403 (it is fine)
from Globals import *  # noqa: F403 (it is fine)
from Resources import *  # noqa: F403 (it is fine)
from GameState import *  # noqa: F403 (it is fine)

size_t
def add(self, entry):
    result = _order.size()
    _order.push_back(entry)
    return result

void
def remove(self, index):
    if index + 1 != _order.size():
        std.swap(_order[index], _order.back())
        _order[index].indexChangedTo(index)
    _order.pop_back()

void
def updateQueueAgentPosition(self):
    if _controlledObjectAgent.getPosition() != _queueCollisionAgent.getPosition():
        _queueCollisionAgent.moveTo(_controlledObjectAgent.getPosition())

def __init__(self, manager, shapeIndex, controlledObjectAgent):
    _manager(manager)
    _distanceToTarget = 0.
    shape = gResources.getShape(shapeIndex)
    if not gGameState.getMesh().shapeCanCollide(shape):
        gGameState.getMesh().generateCollisionPreprocessFor(shape, 0)
    _controlledObjectAgent = controlledObjectAgent
    _queueCollisionAgent = gGameState.getMesh().placeAgent(shape, _controlledObjectAgent.getPosition())
    _queueCollisionContext = gGameState.getMesh().newContext()
    _queueCollisionContext.addAgent(_queueCollisionAgent)
    _queueIndex = _manager.add(self)

def __del__(self):
    _manager.remove(_queueIndex)
    del _queueCollisionAgent
    del _queueCollisionContext

void
def updateDistanceToTarget(self, value):
    _distanceToTarget = value
    if _queueIndex > 0 and _distanceToTarget < _manager._order[_queueIndex - 1]._distanceToTarget:
        # advance
        std.swap(_manager._order[_queueIndex], _manager._order[_queueIndex - 1])
        _manager._order[_queueIndex]._queueIndex += 1
        _queueIndex -= 1

bool
def testQueueCollision(self):
    if _queueIndex == 0:
        return False
    testAgainst = _manager._order[_queueIndex - 1]
    testAgainst.updateQueueAgentPosition()
    return _controlledObjectAgent.testCollisionAt(testAgainst._queueCollisionContext, _controlledObjectAgent.getPosition())
