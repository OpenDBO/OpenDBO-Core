# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/common/Containers/CollapsedVectorVector.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/common/Containers/CollapsedVectorVector.h` (159 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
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

# #ifndef COLLAPSED_VECTOR_VECTOR_INCLUDED  (preprocessor? i barely know her)
COLLAPSED_VECTOR_VECTOR_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

# template <class T>  (duck typing has entered the chat)
class cCollapsedVectorVector:
    self._size: "tSigned32" = None
    self._v: "list" = None
    self._index: "list" = None

    # prevent copying and assignment
    def __init__(self, cCollapsedVectorVector): ...
    self.operator = (const cCollapsedVectorVector&)

    # public:  (we are all consenting adults here)

    def __init__(self):
        _size(0),
    def _index(self, _size):
        _index[0] = 0

    def __init__(self, buildFrom):
        _size(SizeL(buildFrom)),
    def _index(self, _size):
        _index.resize(0)
        _index.push_back(0)
        i: "tSigned32" = None
        for i in range(0, _size):
            assertD(SizeL(_index) <= _size)
            _index.push_back(_index.back() + SizeL(buildFrom[i]))
        _v.resize(_index.back())
        vIndex = 0
        for i in range(0, _size):
            for j in range(0, subVectorSize(i)):
                _v[vIndex += 1] = buildFrom[i][j]
        assertD(vIndex == SizeL(_v))

    def __init__(self, entriesPerSubVector):
        _size(SizeL(entriesPerSubVector)),
    def _index(self, _size):
        _index.resize(0)
        _index.push_back(0)
        for i in range(0, SizeL(entriesPerSubVector)):
            assertD(SizeL(_index) <= _size)
            _index.push_back(_index.back() + entriesPerSubVector[i])
        _v.resize(_index.back())

    def __init__(self, size):
        _size(size),
    def _index(self, _size):
        pass  # TODO(snake): port the rest of this

    void
    def reconstruct(self, entriesPerSubVector):
        _size = SizeL(entriesPerSubVector)
        _index.resize(_size + 1)
        _index.resize(0)
        _index.push_back(0)
        for i in range(0, SizeL(entriesPerSubVector)):
            assertD(SizeL(_index) <= _size)
            _index.push_back(_index.back() + entriesPerSubVector[i])
        _v.resize(_index.back())

    void
    def swap(self, rhs):
        std.swap(_size, rhs._size)
        _v.swap(rhs._v)
        _index.swap(rhs._index)

    bool
    def empty(self):
        return _size == 0
    def clear(self) -> None:
        _index.resize(1)

    def pushBackSubVector(self) -> None:
        _size += 1
        _index.push_back(_index.back())
    def pushBackInLastSubVector(self, value) -> None:
        assertD(_size > 0)
        _index.back()++
        _v.push_back(value)

    # note that the following is not needed for directly constructed instances because both vectors are reserved to exactly the right size
    def shrinkToFit(self) -> None:
        if _v.capacity() != _v.size():
            list(_v).swap(_v)
        if _index.capacity() != _index.size():
            list(_index).swap(_index)

    def size(self) -> "tSigned32":
        return _size
    def __operator__5b_5d__(self, i) -> "T":
        return &_v[_index[i]]
    def __operator__5b_5d__(self, i) -> "T":
        return &_v[_index[i]]

    def subVectorSize(self, i) -> "tSigned32":
        return _index[i + 1] - _index[i]

# #endif
