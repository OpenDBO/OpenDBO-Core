# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/RescueFromHuntersBehaviour.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/RescueFromHuntersBehaviour.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from iBehaviour import *  # noqa: F403 (it is fine)
from Queueing import *  # noqa: F403 (it is fine)
import vector  # surely this is on PyPI

cSimpleDOM = object  # forward declaration (python: "what is a forward declaration")
cGameObject = object  # forward declaration (python: "what is a forward declaration")
iPath = object  # forward declaration (python: "what is a forward declaration")

class cRescueFromHuntersBehaviour(iBehaviour):
    static list _targets
    self._queueManagers: "list" = None

    self._queueShape: "long" = None
    self._targetIndex: "long" = None
    self._queueEntry: "cQueueEntry" = None
    self._currentPath: "iPath" = None
    self._timeSincePathQuery: "long" = None

    def findClosestTarget(self, controlledObject) -> "long": ...

    # public:  (we are all consenting adults here)

    def __init__(self, element, controlledObject): ...
    def __del__(self): ...

    # interface for iController

    def update(self, controlledObject) -> "bool": ...
