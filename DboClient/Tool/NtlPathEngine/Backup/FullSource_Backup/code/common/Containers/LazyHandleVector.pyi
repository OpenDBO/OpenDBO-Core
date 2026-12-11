# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/Containers/LazyHandleVector.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/Containers/LazyHandleVector.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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

# #ifndef LAZY_HANDLE_VECTOR_INCLUDED  (preprocessor? i barely know her)
LAZY_HANDLE_VECTOR_INCLUDED = True

from common.Handle import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL_Helpers import *  # noqa: F403 (it is fine)

# template <class T>  (duck typing has entered the chat)
class cLazyHandleVector:
    list > _vector

    # public:  (we are all consenting adults here)

    void
    def completelyClear(self):
        CompletelyClear(_vector)

    def set(self, index, value) -> None:
        if index >= SizeL(_vector):
            if value == 0:
                return
            _vector.resize(index + 1, 0)
        _vector[index] = value
    def get(self, index) -> "cHandle<T>":
        if index >= SizeL(_vector):
            return 0
        return _vector[index]
    def size(self) -> "tSigned32":
        return SizeL(_vector)

# #endif
