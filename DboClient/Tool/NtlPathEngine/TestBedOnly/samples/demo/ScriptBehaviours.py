# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/ScriptBehaviours.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/ScriptBehaviours.cpp` (113 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #pragma warning(disable : 4786)

from ScriptBehaviours import *  # noqa: F403 (it is fine)
from Error import *  # noqa: F403 (it is fine)
from GameState import *  # noqa: F403 (it is fine)
from GameObject import *  # noqa: F403 (it is fine)
from SimpleDOM import *  # noqa: F403 (it is fine)
from Globals import *  # noqa: F403 (it is fine)

bool
def stepCurrentBehaviour(self, controlledObject):
    assertD(_currentBehaviour)
    completed = _currentBehaviour.update(controlledObject)
    if completed:
        del _currentBehaviour
        _currentBehaviour = 0
    return completed

bool
def processControlCommand(self, controlledObject, command, continuedFromLastFrame):
    if command._name == "behaviour":
        if not continuedFromLastFrame:
            if _currentBehaviour:
                del _currentBehaviour
            _currentBehaviour = iBehaviour.create(command, controlledObject)
        return stepCurrentBehaviour(controlledObject)
    if command._name == "waitUntil":
        assertD(command._children.size() == 1)
        return gGameState.evaluate(command._children.front())
    if command._name == "while":
        assertD(command._children.size() == 2)
        if gGameState.evaluate(command._children[0]):
            return processControlCommand(controlledObject, command._children[1], continuedFromLastFrame)
        else:
            return True
    gGameState.execute(command)
    return True
def __init__(self, element):
    _controlScript = element
    _currentLine = 0
    _commandIsInProgress = False
    _currentBehaviour = 0
def __del__(self):
    del _currentBehaviour

bool
def update(self, controlledObject):
    if not _controlScript or _currentLine == _controlScript._children.size():
        return True
    completed = processControlCommand(controlledObject, _controlScript._children[_currentLine], _commandIsInProgress)
    while completed:
        _currentLine += 1
        if _currentLine == _controlScript._children.size():
            return True
        completed = processControlCommand(controlledObject, _controlScript._children[_currentLine], False)
    _commandIsInProgress = True
    return False

bool
def update(self, controlledObject):
    if not _controlScript or _currentLine == _controlScript._children.size():
        return False
    completed = processControlCommand(controlledObject, _controlScript._children[_currentLine], _commandIsInProgress)
    while completed:
        _currentLine += 1
        if _currentLine == _controlScript._children.size():
            _currentLine = 0
        completed = processControlCommand(controlledObject, _controlScript._children[_currentLine], False)
    _commandIsInProgress = True
    return False
