# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/platform_PC/platform_common/ThreadSafeHandleTarget.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/platform_PC/platform_common/ThreadSafeHandleTarget.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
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

# #ifndef PLATFORM_COMMON_THREAD_SAFE_HANDLE_TARGET_INCLUDED  (preprocessor? i barely know her)
PLATFORM_COMMON_THREAD_SAFE_HANDLE_TARGET_INCLUDED = True

##include <windows.h>

if True:  # extern "C" (python is written in C, so this is basically a no-op)
    __declspectSigned32 __stdcall InterlockedIncrement(tSigned32 volatile *)
    __declspectSigned32 __stdcall InterlockedDecrement(tSigned32 volatile *)
    __declspectSigned32 __stdcall InterlockedExchangeAdd(tSigned32 volatile *, tSigned32)

class bThreadSafeHandleTarget:
    self._ref: "tSigned32" = None

    # prevent copying and assignment
    def __init__(self, bThreadSafeHandleTarget): ...
    self.operator = (const bThreadSafeHandleTarget&)

    # public:  (we are all consenting adults here)

    tTargetBase = bThreadSafeHandleTarget

    def __init__(self):
        def _ref(self):
            pass  # TODO(snake): port the rest of this
    def __del__(self):
        pass  # TODO(snake): port the rest of this

    def incRef(self) -> None:
        InterlockedIncrement(_ref)
    def decRef(self) -> None:
        if InterlockedDecrement(_ref) == 0:
            del self
    def hasMoreThanOneRef(self) -> "bool":
        return InterlockedExchangeAdd(_ref, 0) > 1


# #endif
