# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/LimitedDurationBehaviour.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/LimitedDurationBehaviour.h` (18 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from iBehaviour import *  # noqa: F403 (it is fine)

cSimpleDOM = object  # forward declaration (python: "what is a forward declaration")
cGameObject = object  # forward declaration (python: "what is a forward declaration")

class cLimitedDurationBehaviour(iBehaviour):
    self._base: "iBehaviour" = None
    self._remainingDuration: "long" = None

    # public:  (we are all consenting adults here)

    def __init__(self, element, controlledObject): ...
    def update(self, controlledObject) -> "bool": ...
