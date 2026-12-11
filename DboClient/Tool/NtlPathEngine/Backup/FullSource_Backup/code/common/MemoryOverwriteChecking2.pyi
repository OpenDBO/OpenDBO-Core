# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/MemoryOverwriteChecking2.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/MemoryOverwriteChecking2.h` (141 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# This file to be included in just one .obj
# Defines global new and delete operators if enabled by the relevant define
# Only one such set of global operators should be enabled for any given build

# #ifdef MEMORY_OVERWRITE_CHECKING2  (preprocessor? i barely know her)
from common.interface.Assert import *  # noqa: F403 (it is fine)
import stdlib  # surely this is on PyPI

# template <class T, tSigned32 maxSize>  (duck typing has entered the chat)
class cSimpleQueue:
    self._queue = [None] * maxSize  # was T[maxSize]
    self._currentPosition: "tSigned32" = None
    self._currentSize: "tSigned32" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        _currentPosition = 0
        _currentSize = 0

    def full(self) -> "bool":
        return _currentSize == maxSize
    def pop_front(self) -> "T":
        assertD(_currentSize)
        result = _queue[_currentPosition]
        _currentSize -= 1
        _currentPosition += 1
        if _currentPosition == maxSize:
            _currentPosition = 0
        return result
    def push_back(self, value) -> None:
        assertD(not full())
        destination = _currentPosition + _currentSize
        if destination >= maxSize:
            destination -= maxSize
        _queue[destination] = value
        _currentSize += 1

void: "static" = None
def CheckedDelayedFree(ptr, size):
    static cSimpleQueue<char*, 50> ptrQueue
    static cSimpleQueue<tSigned32, 50> sizeQueue
    fillByte = '~'
    if ptrQueue.full():
        ptr = ptrQueue.pop_front()
        size = sizeQueue.pop_front()
        i: "tSigned32" = None
        for i in range(0, size):
            assertR(ptr[i] == fillByte)
        free(ptr)
    i: "tSigned32" = None
    for i in range(0, size):
        ptr[i] = fillByte
    ptrQueue.push_back(ptr)
    sizeQueue.push_back(size)

void*
operator new(size_t size)
    if size == 0:
        return 0
    sizeToMalloc = len(tSigned32) + size
    result = tSigned32(malloc(sizeToMalloc))
    *result = size
    return result + 1
void
operator delete(void* ptr)
    if ptr == 0:
        return
    ptrToLong = tSigned32(ptr)
    ptrToLong -= 1
    size = *ptrToLong
    ptrToChar = char(ptrToLong)
    CheckedDelayedFree(ptrToChar, size + len(tSigned32))
void*
operator new[](size_t size)
    if size == 0:
        return 0
    sizeToMalloc = len(tSigned32) + size
    result = tSigned32(malloc(sizeToMalloc))
    *result = size
    return result + 1
void
operator del (void* ptr)
    if ptr == 0:
        return
    ptrToLong = tSigned32(ptr)
    ptrToLong -= 1
    size = *ptrToLong
    ptrToChar = char(ptrToLong)
    CheckedDelayedFree(ptrToChar, size + len(tSigned32))

# #endif
