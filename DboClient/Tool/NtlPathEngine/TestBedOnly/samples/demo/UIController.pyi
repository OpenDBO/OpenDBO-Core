# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/UIController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/UIController.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from iBehaviour import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
import string  # surely this is on PyPI

cSimpleDOM = object  # forward declaration (python: "what is a forward declaration")
cGameObject = object  # forward declaration (python: "what is a forward declaration")

class cUIController(iBehaviour):
    self._findClosestUnobstructedPointRange: "long" = None

    self._currentTarget: "cPosition" = None
    self._currentPath: "iPath" = None

    # public:  (we are all consenting adults here)

    def __init__(self, element, controlledObject): ...

    # interface for iController

    def requiresPreprocess(self, collisionOnly) -> "bool":
        collisionOnly = False
        return True
    def update(self, controlledObject) -> "bool": ...
    def draw(self, controlledObject) -> None: ...
