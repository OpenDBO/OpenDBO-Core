# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/ChaseBehaviour.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/ChaseBehaviour.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from iBehaviour import *  # noqa: F403 (it is fine)

cSimpleDOM = object  # forward declaration (python: "what is a forward declaration")
cGameObject = object  # forward declaration (python: "what is a forward declaration")
iPath = object  # forward declaration (python: "what is a forward declaration")

class cChaseBehaviour(iBehaviour):
    self._activationSound: "long" = None
    self._currentPath: "iPath" = None
    self._timeSincePathQuery: "long" = None
    self._engageDistance: "long" = None
    self._findClosestUnobstructedPointRange: "long" = None

    # public:  (we are all consenting adults here)

    def __init__(self, element, controlledObject): ...
    def __del__(self): ...

    # interface for iController

    def update(self, controlledObject) -> "bool": ...
