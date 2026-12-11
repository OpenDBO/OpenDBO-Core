# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/Pool.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/Pool.h` (144 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef POOL_INCLUDED  (preprocessor? i barely know her)
POOL_INCLUDED = True

from common.STL.vector import *  # noqa: F403 (it is fine)
from common.MutexLock import *  # noqa: F403 (it is fine)

# template <class T>  (duck typing has entered the chat)
class cPool:
    self._mutex: "cMutex" = None
    list _pool
    self._firstFree: "tSigned32" = None
    self._nextFree: "list" = None
    self._numberFree: "tSigned32" = None  #... just for checking

    # public:  (we are all consenting adults here)

    # for construction in Singletons.cpp
    #...... make these private again
    def __init__(self, size):
        _pool.resize(size)
        _nextFree.resize(size)
        ptr_to_index = &_firstFree
        i: "tSigned32" = None
        for i in range(0, size):
            _pool[i] = T
            _pool[i].setPoolIndex(i)
            *ptr_to_index = i
            ptr_to_index = _nextFree[i]
        *ptr_to_index = -1
        _numberFree = size
    def __del__(self):
        assertD(_numberFree == _pool.size())
        i: "tSigned32" = None
        for i in range(0, SizeL(_pool)):
            _pool[i].setPoolIndex(-1)
            del _pool[i]

    def resize(self, newSize) -> None:
        cMutexLock lock(_mutex)
        i: "tSigned32" = None
        oldSize = SizeL(_pool)
        if newSize >= oldSize:
            _pool.resize(newSize)
            _nextFree.resize(newSize)
            for i in range(oldSize, newSize):
                _pool[i] = T
                _pool[i].setPoolIndex(i)
                _nextFree[i] = _firstFree
                _firstFree = i
                _numberFree += 1
        else:
            # mark all above new size as no longer being managed by the pool
            for i in range(newSize, oldSize):
                assertD(_pool[i].getPoolIndex() == i)
                _pool[i].setPoolIndex(-1)

            # iterate through free list
            # all currently free above the new size get deleted and removed from free list
            ptr_to_index = &_firstFree
            index = *ptr_to_index
            while index != -1:
                if index >= newSize:
                    del _pool[index]
                    index = _nextFree[index]
                    *ptr_to_index = index
                    _numberFree -= 1
                else:
                    ptr_to_index = _nextFree[index]
                    index = *ptr_to_index

            _pool.resize(newSize)
            _nextFree.resize(newSize)

    def get(self) -> "T":
        cMutexLock lock(_mutex)
        result: "T" = None
        if _firstFree == -1:
            result = T()
            result.setPoolIndex(-1)
        else:
            result = _pool[_firstFree]
            _firstFree = _nextFree[_firstFree]
            _numberFree -= 1
        return result
    def release(self, ptr) -> None:
        cMutexLock lock(_mutex)
        index = ptr.getPoolIndex()
        if index == -1:
            del ptr
        else:
            _nextFree[index] = _firstFree
            _firstFree = index
            _numberFree += 1

# #endif
