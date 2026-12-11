# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/AgitatedBehaviour.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/AgitatedBehaviour.cpp` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #pragma warning(disable : 4786)

from AgitatedBehaviour import *  # noqa: F403 (it is fine)
from SimpleDOM import *  # noqa: F403 (it is fine)
from GameState import *  # noqa: F403 (it is fine)
from GameObject import *  # noqa: F403 (it is fine)
from Error import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from Globals import *  # noqa: F403 (it is fine)
import math  # surely this is on PyPI

void
def randomiseHeading(self, controlledObject):
    # generate random value in the range -1.f to 1.f
    assertD(RAND_MAX >= 511)
    randomValue = float(rand() & 511)
    randomValue /= (511. / 2.)
    randomValue -= 1.

    # generate a heading in range around the central heading
    heading = _centralHeading + _angularRange * randomValue

    # precalculate sin and cos for current heading and speed
    speed = controlledObject.getSpeed()
    _dx = float(speed * sin(double(heading)))
    _dy = float(speed * cos(double(heading)))

    controlledObject._heading = heading

def __init__(self, element, controlledObject):
    _radius = element.attributeAsFloat("radius")
    _angularRange = element.attributeAsFloatWithDefault("angularRange", 0.8)
    _centralHeading = controlledObject._heading
    randomiseHeading(controlledObject)
    _distanceToMove = _radius
    _state = MOVING_FORWARDS1

bool
def update(self, controlledObject):
    controlledObject.moveInDirection(_dx, _dy)
    _distanceToMove -= controlledObject.getSpeed()
    if _distanceToMove <= 0.:
        match _state:
            case _:
                invalid()
            case MOVING_FORWARDS1:
                _dx = -_dx
            _dy = -_dy
            _distanceToMove = _radius * 2.
            _state = MOVING_BACK
            break
            case MOVING_BACK:
                _dx = -_dx
            _dy = -_dy
            _distanceToMove = _radius
            _state = MOVING_FORWARDS2
            break
            case MOVING_FORWARDS2:
                randomiseHeading(controlledObject)
            _distanceToMove = _radius
            _state = MOVING_FORWARDS1
            break
    return False
