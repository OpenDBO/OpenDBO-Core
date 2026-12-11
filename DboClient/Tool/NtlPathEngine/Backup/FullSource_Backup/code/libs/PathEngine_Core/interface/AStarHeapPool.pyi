# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/AStarHeapPool.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/AStarHeapPool.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Mutex import *  # noqa: F403 (it is fine)
from common.Containers.BitVector import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
cAStarHeap = object  # forward declaration (python: "what is a forward declaration")

class cAStarHeapPool:
    self._mutex: "cMutex" = None
    list _heap
    self._inUse: "cBitVector" = None

    # prevent copying and assignment
    def __init__(self, cAStarHeapPool): ...
    self.operator = (const cAStarHeapPool&)

    def lockHeap(self) -> "cAStarHeap": ...
    def releaseHeap(self, heao) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # friend class cAStarLock  (python has no friends)

class cAStarLock:
    # public:  (we are all consenting adults here)

    self._pool: "cAStarHeapPool" = None
    self._heap: "cAStarHeap" = None

    def __init__(self, pool):
        _pool(pool),
    def _heap(self, lockHeap):
        pass  # TODO(snake): port the rest of this
    def __del__(self):
        _pool.releaseHeap(_heap)
