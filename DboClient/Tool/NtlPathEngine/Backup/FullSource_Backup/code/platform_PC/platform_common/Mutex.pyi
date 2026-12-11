# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/platform_PC/platform_common/Mutex.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/platform_PC/platform_common/Mutex.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

# #ifndef PLATFORM_COMMON_MUTEX_INCLUDED  (preprocessor? i barely know her)
PLATFORM_COMMON_MUTEX_INCLUDED = True

##include <windows.h>

# the relevant headers have been ripped from windows.h, as follows, for fast linkage
# in case of any problems with this linkage on other platforms (or on new versions of windows, or whatever) simply replace with the standard header, above
@dataclass  # was a struct
class sCriticalSectionStandIn:
    self.a: "void" = None
    self.b: "tSigned32" = None
    self.c: "tSigned32" = None
    self.d: "void" = None
    self.e: "void" = None
    self.f: "tUnsigned32" = None
_RTL_CRITICAL_SECTION = object  # forward declaration (python: "what is a forward declaration")
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    __declspecvoid __stdcall InitializeCriticalSection(_RTL_CRITICAL_SECTION*)
    __declspecvoid __stdcall DeleteCriticalSection(_RTL_CRITICAL_SECTION*)
    __declspecvoid __stdcall EnterCriticalSection(_RTL_CRITICAL_SECTION*)
    __declspecvoid __stdcall LeaveCriticalSection(_RTL_CRITICAL_SECTION*)

class cMutex:
    self._cs: "sCriticalSectionStandIn" = None

    # prevent copying and assignment
    def __init__(self, cMutex): ...
    self.operator = (const cMutex&)

    # public:  (we are all consenting adults here)

    def __init__(self):
        InitializeCriticalSection((_RTL_CRITICAL_SECTION*)&_cs)
    def __del__(self):
        DeleteCriticalSection((_RTL_CRITICAL_SECTION*)&_cs)

    def lock(self) -> None:
        EnterCriticalSection((_RTL_CRITICAL_SECTION*)&_cs)
    def unlock(self) -> None:
        LeaveCriticalSection((_RTL_CRITICAL_SECTION*)&_cs)

# #endif
