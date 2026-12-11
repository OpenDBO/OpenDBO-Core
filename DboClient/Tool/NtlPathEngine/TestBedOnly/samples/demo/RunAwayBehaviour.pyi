# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/RunAwayBehaviour.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/RunAwayBehaviour.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from iBehaviour import *  # noqa: F403 (it is fine)

cSimpleDOM = object  # forward declaration (python: "what is a forward declaration")
cGameObject = object  # forward declaration (python: "what is a forward declaration")
iPath = object  # forward declaration (python: "what is a forward declaration")

class cRunAwayBehaviour(iBehaviour):
    self._distanceAway: "long" = None
    self._currentPath: "iPath" = None
    self._timeSincePathQuery: "long" = None

    # public:  (we are all consenting adults here)

    def __init__(self, element, controlledObject): ...
    def __del__(self): ...

    # interface for iController

    def update(self, controlledObject) -> "bool": ...
