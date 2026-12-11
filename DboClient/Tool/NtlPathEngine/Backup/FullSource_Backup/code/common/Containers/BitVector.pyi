# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/Containers/BitVector.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/Containers/BitVector.h` (141 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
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

# #ifndef BIT_VECTOR_INCLUDED  (preprocessor? i barely know her)
BIT_VECTOR_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL_Helpers import *  # noqa: F403 (it is fine)

class cBitVector:
    self._size: "tSigned32" = None
    list _v

    def byteSize(self, size) -> "tSigned32":
        return (size + 7) / 8
    def byteIndex(self, index) -> "tSigned32":
        return index / 8
    def maskFor(self, index) -> "char":
        return 1 << (index & 7)

    # public:  (we are all consenting adults here)

    def __init__(self):
        def _size(self):
            pass  # TODO(snake): port the rest of this

    def __init__(self, size):
        _size(size),
    def _v(self, size):
        pass  # TODO(snake): port the rest of this
    def __init__(self, size, initialiser):
        _size(size),
    def _v(self, size, xff):
        pass  # TODO(snake): port the rest of this

    void
    def clear(self):
        _v.resize(0)
        _size = 0
    void
    def completelyClear(self):
        CompletelyClear(_v)

    def swap(self, rhs) -> None:
        std.swap(_size, rhs._size)
        _v.swap(rhs._v)

    def empty(self) -> "bool":
        return _size == 0
    def size(self) -> "tSigned32":
        return _size

    def __operator__5b_5d__(self, i) -> "bool":
        return (_v[byteIndex(i)] & maskFor(i)) != 0

    def push_back(self, value) -> None:
        _v.resize(byteSize(_size + 1))
        _size += 1
        setBit(_size - 1, value)
    def pop_back(self) -> None:
        _size -= 1
        _v.resize(byteSize(_size))
    def resize(self, newSize) -> None:
        _v.resize(byteSize(newSize))
        _size = newSize
    def resize(self, newSize, initialiser) -> None:
        sizeBefore = _size
        _v.resize(byteSize(newSize), initialiser ? 0xff : 0)
        _size = newSize
        while (sizeBefore & 7) and sizeBefore < newSize:
            setBit(sizeBefore, initialiser)
            sizeBefore += 1

    def setBit(self, i, value) -> None:
        if value:
            _v[byteIndex(i)] |= maskFor(i)
        else:
            inverseMask = ~maskFor(i)
            _v[byteIndex(i)] &= inverseMask
    def setBit(self, i) -> None:
        _v[byteIndex(i)] |= maskFor(i)
    def setLastBit(self, value) -> None:
        setBit(_size - 1, value)
    def fill(self, value) -> None:
        #        tUnsigned32 i;
        #        unsigned char fillWith = value ? 0xff : 0;
        #        for(i = 0; i != _v.size(); ++i)
        #        {
        #            _v[i] = fillWith;
        #        }
        _v.assign(_v.size(),value ? 0xff : 0)

# #endif
