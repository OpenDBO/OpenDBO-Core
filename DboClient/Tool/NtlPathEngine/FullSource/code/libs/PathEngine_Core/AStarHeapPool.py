# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/AStarHeapPool.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/AStarHeapPool.cpp` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.AStarHeapPool import *  # noqa: F403 (it is fine)
from AStarHeap import *  # noqa: F403 (it is fine)
from common.MutexLock import *  # noqa: F403 (it is fine)

def __init__(self):
    _heap(1),
_inUse(1, False)
    _heap[0] = cAStarHeap
def __del__(self):
    i: "tSigned32" = None
    for i in range(0, SizeL(_heap)):
        assertR(not _inUse[i])
        del _heap[i]

cAStarHeap&
def lockHeap(self):
    cMutexLock lock(_mutex)
    i: "tSigned32" = None
    for i in range(0, SizeL(_heap)):
        if not _inUse[i]:
            break
    if i == _heap.size():
        _heap.push_back(cAStarHeap)
        _inUse.push_back(False)
    _inUse.setBit(i, True)
    return *_heap[i]
void
def releaseHeap(self, heap):
    cMutexLock lock(_mutex)
    i: "tSigned32" = None
    for i in range(0, SizeL(_heap)):
        if &heap == _heap[i]:
            break
    assertD(i != _heap.size())
    assertD(_inUse[i])
    _inUse.setBit(i, False)
