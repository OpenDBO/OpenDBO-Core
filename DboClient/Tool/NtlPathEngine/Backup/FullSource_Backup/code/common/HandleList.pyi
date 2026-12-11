# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/HandleList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/HandleList.h` (78 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Goku would have wanted this.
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

# #ifndef HANDLE_LIST_INCLUDED  (preprocessor? i barely know her)
HANDLE_LIST_INCLUDED = True

from common.Handle import *  # noqa: F403 (it is fine)
from common.HandleTarget import *  # noqa: F403 (it is fine)
from common.STL.list import *  # noqa: F403 (it is fine)

# template <class T>  (duck typing has entered the chat)
class cHandleList(bHandleTarget):
    # public:  (we are all consenting adults here)

    iterator = typename list >.iterator
    const_iterator = typename list >.const_iterator
    size_type = typename list >.size_type

    list > _list

    def __init__(self):
        pass  # TODO(snake): port the rest of this
    def __init__(self, list):
        _list.swap(list)
    def __init__(self, rhs):
        def _list(self, _list):
            pass  # TODO(snake): port the rest of this

    def initFromValueSequence(self, sequence) -> None:
        while not sequence.empty():
            _list.push_back(T)
            _list.back().swap(sequence.front())
            sequence.pop_front()

    self.operator = =(const cHandleList<T>& rhs) const
        return _list == rhs._list
    bool operator!=(const cHandleList<T>& rhs) const
        return not ((*self) == rhs)

    def size(self) -> "size_type":
        return _list.size()
    def clear(self) -> None:
        _list.clear()
    def begin(self) -> "iterator":
        return _list.begin()
    def begin(self) -> "const_iterator":
        return _list.begin()
    def end(self) -> "iterator":
        return _list.end()
    def end(self) -> "const_iterator":
        return _list.end()
    def push_front(self, value) -> None:
        _list.push_front(value)
    def push_back(self, value) -> None:
        _list.push_back(value)
    def pop_front(self) -> None:
        _list.pop_front()
    def pop_back(self) -> None:
        _list.pop_back()
    def front(self) -> "cHandle<T>":
        return _list.front()
    def front(self) -> "cHandle<T>":
        return _list.front()
    def back(self) -> "cHandle<T>":
        return _list.back()
    def back(self) -> "cHandle<T>":
        return _list.back()
    def empty(self) -> "bool":
        return _list.empty()

# #endif
