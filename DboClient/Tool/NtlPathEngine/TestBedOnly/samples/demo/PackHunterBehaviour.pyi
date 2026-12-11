# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/PackHunterBehaviour.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/PackHunterBehaviour.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from iBehaviour import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from Queueing import *  # noqa: F403 (it is fine)
import vector  # surely this is on PyPI

cSimpleDOM = object  # forward declaration (python: "what is a forward declaration")
cGameObject = object  # forward declaration (python: "what is a forward declaration")
iPath = object  # forward declaration (python: "what is a forward declaration")
iCollisionContext = object  # forward declaration (python: "what is a forward declaration")
iAgent = object  # forward declaration (python: "what is a forward declaration")

class cPackHunterBehaviour(iBehaviour):
    self._queueManager: "cQueueManager" = None
    self._timeSincePathToGoal: "long" = None
    self._interceptPositions: "list" = None

    self._controlledObject: "cGameObject" = None
    self._queueEntry: "cQueueEntry" = None
    self._currentPath: "iPath" = None
    self._timeSincePathQuery: "long" = None

    self._debugDisplay: "bool" = None

    # public:  (we are all consenting adults here)

    def __init__(self, element, controlledObject): ...
    def __del__(self): ...

    # interface for iController

    def update(self, controlledObject) -> "bool": ...

    def draw(self, controlledObject) -> None: ...
