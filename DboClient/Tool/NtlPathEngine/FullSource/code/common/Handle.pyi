# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/common/Handle.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/common/Handle.h` (163 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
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

# #ifndef COMMON_HANDLE_INCLUDED  (preprocessor? i barely know her)
COMMON_HANDLE_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.STL.algorithm import *  # noqa: F403 (it is fine)

# template <typename T>  (duck typing has entered the chat)
class cHandle:
    self._ptr: "T" = None

    # public:  (we are all consenting adults here)

    def __init__(self, p=0):
        _ptr = p
        if _ptr:
            _ptr.incRef()
    def __init__(self, rhs):
        _ptr = rhs._ptr
        if _ptr:
            _ptr.incRef()

    def __del__(self):
        if _ptr:
            _ptr.decRef()

    self.operator = (T* rhs)
        if _ptr != rhs:
            if rhs:
                rhs.incRef()

            toDecRef = _ptr
            _ptr = rhs
            if toDecRef:
                toDecRef.decRef()
        return *self
    self.operator = (const cHandle<T>& rhs)
        if _ptr != rhs._ptr:
            if rhs._ptr:
                rhs._ptr.incRef()

            toDecRef = _ptr
            _ptr = rhs._ptr
            if toDecRef:
                toDecRef.decRef()
        return *self

    def get(self) -> "T":
        return _ptr
    T* operator.() const
        assertD(_ptr)
        return _ptr
    def __operator__2a__(self) -> "T":
        assertD(_ptr)
        return *_ptr

    #... get rid of this
    operator bool() const
        return _ptr != 0

    def isSet(self) -> "bool":
        return _ptr != 0
    def swap(self, rhs) -> None:
        std.swap(_ptr, rhs._ptr)

# template <class T, class U>  (duck typing has entered the chat)
inline bool operator==(const cHandle<T>& lhs, const cHandle<U>& rhs)
    l = lhs.get()
    r = rhs.get()
    if l and r:
        return *l == *r
    else:
        return not l and not r

# template <class T, class U>  (duck typing has entered the chat)
inline bool operator!=(const cHandle<T>& lhs, const cHandle<U>& rhs)
    l = lhs.get()
    r = rhs.get()
    if l and r:
        return *l != *r
    else:
        return l or r

# template <class T, class U>  (duck typing has entered the chat)
def __operator__3c__(lhs, rhs) -> "bool":
    l = lhs.get()
    r = rhs.get()
    if l and r:
        return *l < *r
    else:
        return not l and r

# #endif
