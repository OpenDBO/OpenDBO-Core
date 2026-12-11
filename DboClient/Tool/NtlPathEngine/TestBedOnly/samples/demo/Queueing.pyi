# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/Queueing.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/Queueing.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #ifndef QUEUEING_INCLUDED  (preprocessor? i barely know her)
QUEUEING_INCLUDED = True

import vector  # surely this is on PyPI

iAgent = object  # forward declaration (python: "what is a forward declaration")
iCollisionContext = object  # forward declaration (python: "what is a forward declaration")

cQueueEntry = object  # forward declaration (python: "what is a forward declaration")
class cQueueManager:
    list _order

    # public:  (we are all consenting adults here)
    # friend class cQueueEntry  (python has no friends)

    def add(self, cQueueEntry) -> "size_t": ...
    def remove(self, long) -> None: ...


class cQueueEntry:
    self._manager: "cQueueManager" = None
    self._queueIndex: "size_t" = None
    self._distanceToTarget: "float" = None
    self._controlledObjectAgent: "iAgent" = None
    self._queueCollisionContext: "iCollisionContext" = None
    self._queueCollisionAgent: "iAgent" = None

    def updateQueueAgentPosition(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self, manager, shapeIndex, controlledObjectAgent): ...
    def __del__(self): ...

    def indexChangedTo(self, value) -> None:
        _queueIndex = value

    def isLeader(self) -> "bool":
        return _queueIndex == 0
    def getDistanceToTarget(self) -> "float":
        return _distanceToTarget
    def queueIndex(self) -> "size_t":
        return _queueIndex

    def updateDistanceToTarget(self, value) -> None: ...
    def testQueueCollision(self) -> "bool": ...

# #endif
