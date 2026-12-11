# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/STL/vector.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/STL/vector.h` (313 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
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
import vector  # surely this is on PyPI
# #else
# #ifndef VECTOR_INCLUDED
VECTOR_INCLUDED = True

from common.STL.utility import *  # noqa: F403 (it is fine)
from common.STL.new import *  # noqa: F403 (it is fine)

class std:  # namespace (namespaces are just classes if you squint)

    # template <class T>  (duck typing has entered the chat)
    class vector:
        tThis = vector<T>

        self._size: "tUnsigned32" = None
        self._capacity: "tUnsigned32" = None
        self._data: "T" = None

        # public:  (we are all consenting adults here)

        iterator = T
        const_iterator = const T

        def __init__(self):
            _size = 0
            _capacity = 0
            _data = 0
        def __init__(self, size):
            _size = size
            _capacity = size
            _data = operator (_capacity * len(T))
            i: "tUnsigned32" = None
            for i in range(0, _size):
                ((_data + i)) T()
        def __init__(self, size, fillWith):
            _size = size
            _capacity = size
            _data = operator (_capacity * len(T))
            i: "tUnsigned32" = None
            for i in range(0, _size):
                ((_data + i)) T(fillWith)
        def __init__(self, rhs):
            _size = rhs._size
            _capacity = rhs._capacity
            _data = operator (_capacity * len(T))
            i: "tUnsigned32" = None
            for i in range(0, _size):
                ((_data + i)) T(rhs[i])

        def __del__(self):
            i: "tUnsigned32" = None
            for i in range(0, _size):
                _data[i].~T()
            operator delete(_data)

        self.operator = =(const tThis& rhs)
            if rhs.size() != size():
                return False
            i: "tUnsigned32" = None
            for i in range(0, size()):
                if (*self)[i] != rhs[i]:
                    return False
            return True

        self.operator = (const tThis& rhs)
            if &rhs == self:
                return *self

            if rhs.size() <= _size:
                i: "tUnsigned32" = None
                for i in range(0, rhs.size()):
                    _data[i] = rhs[i]
                while True:  # was: for(; i < _size; i++)  TODO(snake): figure out what this loop does
                    _data[i].~T()
                _size = rhs.size()
            else:
                if rhs.size() <= _capacity:
                    i: "tUnsigned32" = None
                    for i in range(0, _size):
                        _data[i] = rhs[i]
                    while True:  # was: for(; i < _capacity; i++)  TODO(snake): figure out what this loop does
                        ((_data + i)) T(rhs[i])
                    _size = rhs.size()
            else:
                i: "tUnsigned32" = None
                for i in range(0, _size):
                    _data[i].~T()
                operator delete(_data)
                _size = rhs.size()
                _capacity = rhs.size()
                _data = operator (_capacity * len(T))
                for i in range(0, _size):
                    ((_data + i)) T(rhs[i])

            return *self

        def empty(self) -> "bool":
            return _size == 0
        def clear(self) -> None:
            resize(0)

        def swap(self, rhs) -> None:
            std.swap(_data, rhs._data)
            std.swap(_size, rhs._size)
            std.swap(_capacity, rhs._capacity)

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

        def push_back(self, value) -> None:
            resize(_size + 1, value)
        def pop_back(self) -> None:
            _size -= 1
            _data[_size].~T()

        def resize(self, newSize) -> None:
            if newSize <= _size:
                i: "tUnsigned32" = None
                for i in range(newSize, _size):
                    _data[i].~T()
                _size = newSize
                return
            if newSize <= _capacity:
                i: "tUnsigned32" = None
                for i in range(_size, newSize):
                    ((_data + i)) T()
                _size = newSize
                return
            newCapacity = newSize
            if newCapacity < _size * 2:
                newCapacity = _size * 2
            newData = operator (newCapacity * len(T))
            i: "tUnsigned32" = None
            for i in range(0, _size):
                ((newData + i)) T(_data[i])
                _data[i].~T()
            while True:  # was: for(; i < newSize; i++)  TODO(snake): figure out what this loop does
                ((newData + i)) T()
            operator delete(_data)
            _data = newData
            _size = newSize
            _capacity = newCapacity
            return

        def resize(self, newSize, fillWith) -> None:
            if newSize <= _size:
                i: "tUnsigned32" = None
                for i in range(newSize, _size):
                    _data[i].~T()
                _size = newSize
                return
            if newSize <= _capacity:
                i: "tUnsigned32" = None
                for i in range(_size, newSize):
                    ((_data + i)) T(fillWith)
                _size = newSize
                return
            newCapacity = newSize
            if newCapacity < _size * 2:
                newCapacity = _size * 2
            newData = operator (newCapacity * len(T))
            i: "tUnsigned32" = None
            for i in range(0, _size):
                ((newData + i)) T(_data[i])
                _data[i].~T()
            while True:  # was: for(; i < newSize; i++)  TODO(snake): figure out what this loop does
                ((newData + i)) T(fillWith)
            operator delete(_data)
            _data = newData
            _size = newSize
            _capacity = newCapacity
            return


# #endif
# #endif
