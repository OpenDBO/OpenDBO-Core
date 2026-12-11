# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/common/Containers/FlagVector.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/common/Containers/FlagVector.h` (87 lines of C++)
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
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef FLAG_VECTOR_INCLUDED  (preprocessor? i barely know her)
FLAG_VECTOR_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.Containers.BitVector import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

class cFlagVector:
    self._flags: "cBitVector" = None
    self._list: "list" = None
    self._numberSet: "tSigned32" = None

    # public:  (we are all consenting adults here)

    def __init__(self, size):
        _flags(size, False),
    _list(size),
    def _numberSet(self):
        pass  # TODO(snake): port the rest of this

    def size(self) -> "tSigned32":
        return tSigned32(_flags.size())
    def resize(self, newSize) -> None:
        assertD(newSize > size())
        _flags.resize(newSize, False)
        _list.resize(newSize)

    def clear(self) -> None:
        i: "tSigned32" = None
        for i in range(0, _numberSet):
            _flags.setBit(_list[i], False)
        _numberSet = 0

    def set(self, index) -> None:
        assertD(index >= 0 and index < SizeL(_flags))
        assertD(not _flags[index])
        _flags.setBit(index, True)
        _list[_numberSet += 1] = index

    def setIfNotAlreadySet(self, index) -> None:
        assertD(index >= 0 and index < SizeL(_flags))
        if not _flags[index]:
            _flags.setBit(index, True)
            _list[_numberSet += 1] = index

    def __operator__5b_5d__(self, index) -> "bool":
        return _flags[index] != 0
    def numberSet(self) -> "tSigned32":
        return _numberSet
    def indexSet(self, i) -> "tSigned32":
        return _list[i]

# #endif
