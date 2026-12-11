# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/RunAwayBehaviour.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/RunAwayBehaviour.cpp` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #pragma warning(disable : 4786)

from RunAwayBehaviour import *  # noqa: F403 (it is fine)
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

def __init__(self, element, controlledObject):
    _distanceAway = element.attributeAsLong("distanceAway")
    _currentPath = 0
    _timeSincePathQuery = 0

def __del__(self):
    del _currentPath

bool
def update(self, controlledObject):
    target = controlledObject.getTarget()
    if not target:
        return True  # failed

    #    long frequency = GetPathFrequency(controlledObject, *target);
    frequency = 10

    _timeSincePathQuery += 1
    if _timeSincePathQuery >= frequency:
        _timeSincePathQuery = 0
        del _currentPath
        _currentPath = controlledObject.findPathAway(target.getPosition(), _distanceAway)

    if _currentPath:
        speedMultiplier = 1.
        if frequency == 1:
            # add a speed boost when close in so the AI can really go for the throat
            speedMultiplier = 1.15
        blocked = controlledObject.advanceAlongPath(_currentPath, speedMultiplier)
        if blocked:
            del _currentPath
            _currentPath = 0
    return False
