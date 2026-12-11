# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/common/STL/string.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/common/STL/string.h` (278 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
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

# #ifndef REPLACE_STL  (preprocessor? i barely know her)
import string  # surely this is on PyPI
# #else
# #ifndef STRING_INCLUDED
STRING_INCLUDED = True

from common.STL.utility import *  # noqa: F403 (it is fine)
from common.CLib.string import *  # noqa: F403 (it is fine)

class std:  # namespace (namespaces are just classes if you squint)

    class string:
        tThis = string
        T = char

        self._size: "tUnsigned32" = None
        self._capacity: "tUnsigned32" = None
        self._data: "char" = None

        # reallocates if necessary, copying existing data
        # doesnt set the new null terminating character
        # if newSize > _size then the extra characters will be uninitialised
        def resize_DontNullTerminate(self, newSize) -> None:
            if newSize <= _capacity:
                _size = newSize
                return
            newCapacity = newSize
            if newCapacity < _size * 2:
                newCapacity = _size * 2
            newData = char[newCapacity + 1]
            strcpy(newData, _data)
            del _data
            _data = newData
            _size = newSize
            _capacity = newCapacity

        # public:  (we are all consenting adults here)

        def __init__(self):
            _size = 0
            _capacity = 0
            _data = char[_capacity + 1]
            _data[_size] = 0
        def __init__(self, ptr):
            _size = strlen(ptr)
            _capacity = _size
            _data = T[_capacity + 1]
            strcpy(_data, ptr)
        def __init__(self, rhs):
            _size = rhs._size
            _capacity = rhs._capacity
            _data = T[_capacity + 1]
            strcpy(_data, rhs._data)

        def __del__(self):
            del _data

        self.operator = (const tThis& rhs)
            if &rhs == self:
                return *self
            if rhs.size() <= _capacity:
                strcpy(_data, rhs._data)
                _size = rhs.size()
            else:
                del _data
                _size = rhs.size()
                _capacity = rhs.size()
                _data = T[_capacity + 1]
                strcpy(_data, rhs._data)
            return *self

        void operator+=(const tThis& rhs)
            if &rhs == self:
                temp = rhs
                (*self) += temp
                return
            oldSize = _size
            resize_DontNullTerminate(_size + rhs._size)
            strcpy(_data + oldSize, rhs._data)

        def __operator__2b__(self, rhs) -> "tThis":
            tThis result(*self)
            result += rhs
            return result

        def append(self, rhs) -> None:
            operator+=(rhs)

        def append(self, ptr) -> None:
            oldSize = _size
            resize_DontNullTerminate(_size + strlen(ptr))
            strcpy(_data + oldSize, ptr)

        def empty(self) -> "bool":
            return _size == 0
        def clear(self) -> None:
            _size = 0
            _data[0] = 0

        def swap(self, rhs) -> None:
            std.swap(_data, rhs._data)
            std.swap(_size, rhs._size)
            std.swap(_capacity, rhs._capacity)

        def c_str(self) -> "char":
            return _data

        def begin(self) -> "T":
            return _data
        def end(self) -> "T":
            return _data + _size

        def front(self) -> "T":
            return _data[0]
        def front(self) -> "T":
            return _data[0]
        def back(self) -> "T":
            return _data[_size - 1]
        def back(self) -> "T":
            return _data[_size - 1]

        def __operator__5b_5d__(self, index) -> "T":
            return _data[index]
        def __operator__5b_5d__(self, index) -> "T":
            return _data[index]

        def size(self) -> "tUnsigned32":
            return _size

        def resize(self, newSize) -> None:
            resize_DontNullTerminate(newSize)
            _data[_size] = 0

        #    void push_back(const char value)
        #    {
        #        resize(_size + 1);
        #        back() = value;
        #    }
        #    void pop_back()
        #    {
        #        _size--;
        #        _data[_size] = 0;
        #    }

    bool: "inline" = None
    operator==(const string& lhs, const string& rhs)
        if lhs.size() != rhs.size():
            return False
        i: "tUnsigned32" = None
        for i in range(0, lhs.size()):
            if lhs[i] != rhs[i]:
                return False
        return True

    bool: "inline" = None
    operator!=(const string& lhs, const string& rhs)
        return not (lhs == rhs)

    bool: "inline" = None
    operator<(const string& lhs, const string& rhs)
        i = 0
        while i < lhs.size() and i < rhs.size():
            if lhs[i] < rhs[i]:
                return True
            if lhs[i] > rhs[i]:
                return False
            i += 1
        return lhs.size() < rhs.size()

    bool: "inline" = None
    operator<=(const string& lhs, const string& rhs)
        return not (rhs < lhs)
    bool: "inline" = None
    operator>(const string& lhs, const string& rhs)
        return rhs < lhs
    bool: "inline" = None
    operator>=(const string& lhs, const string& rhs)
        return not (lhs < rhs)


# #endif
# #endif
