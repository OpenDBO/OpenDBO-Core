# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/common/Containers/Array.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/common/Containers/Array.h` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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

# #ifndef ARRAY_INCLUDED  (preprocessor? i barely know her)
ARRAY_INCLUDED = True

# template <class T>  (duck typing has entered the chat)
class cArray:
    self._data: "T" = None
    self._size: "tSigned32" = None

    # public:  (we are all consenting adults here)

    def __init__(self, size):
        _data = T[size]
        _size = size
    def __init__(self, size, fillWith):
        _data = T[size]
        _size = size
        i: "tSigned32" = None
        for i in range(0, _size):
            _data[i] = fillWith
    def __del__(self):
        del _data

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

    def size(self) -> "tSigned32":
        return _size

# #endif
