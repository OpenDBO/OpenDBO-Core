# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/Containers/VectorWithFreeList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/Containers/VectorWithFreeList.h` (98 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef VECTOR_WITH_FREE_LIST_INCLUDED  (preprocessor? i barely know her)
VECTOR_WITH_FREE_LIST_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL_Helpers import *  # noqa: F403 (it is fine)

# template <class T>  (duck typing has entered the chat)
class cVectorWithFreeList:
    self._v: "list" = None
    self._firstFree: "tSigned32" = None
    self._nextFree: "list" = None
    self._numberInUse: "tSigned32" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        _firstFree = -1
        _numberInUse = 0

    void
    def completelyClear(self):
        CompletelyClear(_v)
        CompletelyClear(_nextFree)
        _firstFree = -1
        _numberInUse = 0

    def size(self) -> "tSigned32":
        return SizeL(_v)
    def __operator__5b_5d__(self, index) -> "T":
        return _v[index]
    def __operator__5b_5d__(self, index) -> "T":
        return _v[index]

    def indexIsInUse(self, index) -> "bool":
        assertD(index >= 0)
        assertD(index < tSigned32(_v.size()))
        return _nextFree[index] == -2

    def numberInUse(self) -> "tSigned32":
        return _numberInUse

    def reuseOrPushBack(self, value) -> "tSigned32":
        result: "tSigned32" = None
        if _firstFree == -1:
            result = SizeL(_v)
            _v.push_back(value)
            _nextFree.push_back(-2)
        else:
            result = _firstFree
            assertD(_nextFree[result] >= -1)
            _firstFree = _nextFree[result]
            _nextFree[result] = -2
            _v[result] = value
        _numberInUse += 1
        return result
    def release(self, index) -> None:
        assertD(_nextFree[index] == -2)
        _nextFree[index] = _firstFree
        _firstFree = index
        _numberInUse -= 1

# #endif
