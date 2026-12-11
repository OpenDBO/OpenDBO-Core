# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/SwitchResetterBehaviour.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/SwitchResetterBehaviour.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from iBehaviour import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
import vector  # surely this is on PyPI

cSimpleDOM = object  # forward declaration (python: "what is a forward declaration")
cGameObject = object  # forward declaration (python: "what is a forward declaration")
iAgent = object  # forward declaration (python: "what is a forward declaration")

class cSwitchResetterBehaviour(iBehaviour):
    long _radius1, _radius3
    self._frightenedSound: "long" = None
    list _targets
    self._runAwayArea: "iAgent" = None
    self._runAwayContext: "iCollisionContext" = None
    self._avoidArea: "iAgent" = None

    class eState(IntEnum):
        IDLE = auto()
        RUNNING_AWAY = auto()
        MOVING_TO_SWITCHES = auto()
    self._currentTarget: "cGameObject" = None
    self._currentPath: "iPath" = None
    self._timeSincePathQuery: "long" = None

    def chooseRandomTarget(self) -> "cGameObject": ...

    # public:  (we are all consenting adults here)

    def __init__(self, element, controlledObject): ...
    def __del__(self): ...

    # interface for iController

    def update(self, controlledObject) -> "bool": ...
