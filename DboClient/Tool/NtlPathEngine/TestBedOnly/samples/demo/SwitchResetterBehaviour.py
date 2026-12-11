# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/SwitchResetterBehaviour.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/SwitchResetterBehaviour.cpp` (204 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #pragma warning(disable : 4786)

from SwitchResetterBehaviour import *  # noqa: F403 (it is fine)
from Error import *  # noqa: F403 (it is fine)
from Globals import *  # noqa: F403 (it is fine)
from GameState import *  # noqa: F403 (it is fine)
from GameObject import *  # noqa: F403 (it is fine)
from MoveAgent import *  # noqa: F403 (it is fine)
from SimpleDOM import *  # noqa: F403 (it is fine)
from PathFrequency import *  # noqa: F403 (it is fine)
from i_testbed import *  # noqa: F403 (it is fine)
import math  # surely this is on PyPI
import stdlib  # surely this is on PyPI

using str

cGameObject*
def chooseRandomTarget(self):
    numberToggled = 0
    i: "size_t" = None
    for i in range(0, _targets.size()):
        if _targets[i]._toggled:
            numberToggled += 1
    if numberToggled == 0:
        return 0
    selected = rand() % numberToggled
    for i in range(0, _targets.size()):
        if _targets[i]._toggled:
            if selected == 0:
                return _targets[i]
            selected -= 1
    invalid()
    return 0

def __init__(self, element, controlledObject):
    _radius1 = element.attributeAsLong("radius1")
    radius2 = element.attributeAsLong("radius2")
    _radius3 = element.attributeAsLong("radius3")
    assertD(_radius1 > 0)
    assertD(radius2 > _radius1)
    assertD(_radius3 > radius2)

    _frightenedSound = element.attributeAsLongWithDefault("frightenedSound", -1)

    i: "size_t" = None
    for i in range(0, element._children.size()):
        child = element._children[i]
        if child._name == "target":
            targetName = child.getAttribute("object")
            _targets.push_back(gGameState.findObject(targetName))

    runAwayAreaShape: "iShape" = None
        vertices = [None] * 8  # was long[8]
        vertices[0] = -_radius1
        vertices[1] = -_radius1
        vertices[2] = -_radius1
        vertices[3] = _radius1
        vertices[4] = _radius1
        vertices[5] = _radius1
        vertices[6] = _radius1
        vertices[7] = -_radius1
        runAwayAreaShape = gPathEngine.newShape(4, vertices)
    _runAwayArea = gGameState.getMesh().placeAgent(runAwayAreaShape, controlledObject.getPosition())

    _runAwayContext = gGameState.getMesh().newContext()
    _runAwayContext.addAgent(_runAwayArea)

    avoidAreaShape: "iShape" = None
        vertices = [None] * 8  # was long[8]
        vertices[0] = -radius2
        vertices[1] = -radius2
        vertices[2] = -radius2
        vertices[3] = radius2
        vertices[4] = radius2
        vertices[5] = radius2
        vertices[6] = radius2
        vertices[7] = -radius2
        avoidAreaShape = gPathEngine.newShape(4, vertices)
    _avoidArea = gGameState.getMesh().placeAgent(avoidAreaShape, controlledObject.getPosition())

    _currentPath = 0
    _timeSincePathQuery = 0
    _state = IDLE

def __del__(self):
    del _runAwayArea
    del _runAwayContext
    del _avoidArea
    del _currentPath

bool
def update(self, controlledObject):
    target = gGameState.findObject("player")
    assertR(target)

    distance = controlledObject.distanceTo(*target)
    if distance < _radius1 and _state != RUNNING_AWAY:
        _runAwayArea.moveTo(target.getPosition())
        if controlledObject.getAgent().testCollisionAt(_runAwayContext, controlledObject.getPosition()):
            if _currentPath:
                del _currentPath
                _currentPath = 0
            _state = RUNNING_AWAY
            if _frightenedSound != -1:
                gTestBed.playSound(_frightenedSound)
    else:
        if distance > _radius3 and _state != MOVING_TO_SWITCHES:
            if _currentPath:
                del _currentPath
                _currentPath = 0
            _state = MOVING_TO_SWITCHES

    if _state == IDLE:
        return False

    _timeSincePathQuery += 1
    if _timeSincePathQuery >= 10 and (_state == RUNNING_AWAY or _currentPath == 0):
        _timeSincePathQuery = 0
        if _currentPath:
            del _currentPath
            _currentPath = 0
        if _state == RUNNING_AWAY:
            _currentPath = controlledObject.findPathAway(target.getPosition(), _radius3 + 1)
        else:
            assertD(_state == MOVING_TO_SWITCHES)
            _currentTarget = chooseRandomTarget()
            if _currentTarget:
                _avoidArea.moveTo(target.getPosition())
                gGameState.getObstructionsContext().addAgent(_avoidArea)
                if not controlledObject.getAgent().testCollisionAt(gGameState.getObstructionsContext(), _currentTarget.getPosition()):
                    _currentPath = controlledObject.findShortestPathTo(_currentTarget.getPosition())
                gGameState.getObstructionsContext().removeAgent(_avoidArea)

    if _currentPath:
        blocked = controlledObject.advanceAlongPath(_currentPath)
        if blocked or _currentPath.size() == 1:
            del _currentPath
            _currentPath = 0
    else:
        controlledObject.faceTowards(target.getPosition())
    return False
