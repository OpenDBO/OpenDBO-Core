# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/PathFrequency.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/PathFrequency.cpp` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from PathFrequency import *  # noqa: F403 (it is fine)
from GameObject import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

long
def GetPathFrequency(controlledObject, targetObject):
    distance = long(controlledObject.distanceTo(targetObject))
    if distance <= 100:
        # pathfind every frame at close range
        return 1
    result = distance - 100
    result /= 8
    if result > 50:
        # maximum time between paths
        result = 50
    return result

long
def GetPathFrequency(currentPath):
    length = currentPath.getLength()
    if length <= 200:
        # pathfind every frame at close range
        return 1
    length -= 100
    if length > 4000:
        length = 4000
    return long(length) / 15
