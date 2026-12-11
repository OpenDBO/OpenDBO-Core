# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/Containers/PriorityQueue.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/Containers/PriorityQueue.h` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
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

# #ifndef PRIORITY_QUEUE_INCLUDED  (preprocessor? i barely know her)
PRIORITY_QUEUE_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.algorithm import *  # noqa: F403 (it is fine)

# template <class T>  (duck typing has entered the chat)
class cPriorityQueue:
    self._heap: "list" = None

    class cPredicate:
        # public:  (we are all consenting adults here)
        def __operator___(self, lhs, rhs) -> "bool":
            return *rhs < *lhs

    # public:  (we are all consenting adults here)

    def __init__(self, reservedSize):
        def _heap(self, reservedSize):
            _heap.resize(0)

    def clear(self) -> None:
        _heap.resize(0)
    def swap(self, rhs) -> None:
        _heap.swap(rhs._heap)

    def empty(self) -> "bool":
        return _heap.empty()
    def size(self) -> "tSigned32":
        return tSigned32(_heap.size())

    def front(self) -> "T":
        return _heap.front()

    def __operator__5b_5d__(self, index) -> "T":
        return _heap[index]

    def insert(self, value) -> None:
        _heap.push_back(value)
        std.push_heap(_heap.begin(), _heap.end(), cPredicate())
    def popFront(self) -> "T":
        assertD(not empty())
        result = _heap.front()
        std.pop_heap(_heap.begin(), _heap.end(), cPredicate())
        _heap.pop_back()
        return result
    def updateValueForwards(self, value) -> None:
        typename list.iterator it
        for it in range(_heap.begin(), _heap.end()):
            if (*it) == value:
                std.push_heap(_heap.begin(), it + 1, cPredicate())
                return
        invalid()

# #endif
