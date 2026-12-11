# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/LimitedDurationBehaviour.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/LimitedDurationBehaviour.cpp` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #pragma warning(disable : 4786)

from LimitedDurationBehaviour import *  # noqa: F403 (it is fine)
from SimpleDOM import *  # noqa: F403 (it is fine)
import stdlib  # surely this is on PyPI

def __init__(self, element, controlledObject):
    _base = iBehaviour.create_IgnoreDuration(element, controlledObject)
    _remainingDuration = element.attributeAsLong("duration")
    variance = element.attributeAsLongWithDefault("durationVariance", 0)
    if variance > 0:
        adjustment = rand() % (variance * 2)
        adjustment -= variance
        _remainingDuration += adjustment
    if _remainingDuration < 0:
        _remainingDuration = 0
bool
def update(self, controlledObject):
    if _remainingDuration == 0:
        return True
    _remainingDuration -= 1
    return _base.update(controlledObject)
