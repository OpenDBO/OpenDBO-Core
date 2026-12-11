# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/Mutex.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/Mutex.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# Thomas Young, PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef PLATFORM_COMMON_MUTEX_INCLUDED  (preprocessor? i barely know her)
PLATFORM_COMMON_MUTEX_INCLUDED = True

import windows  # surely this is on PyPI

class cMutex:
    self._cs: "CRITICAL_SECTION" = None

    # prevent copying and assignment
    def __init__(self, cMutex): ...
    self.operator = (const cMutex&)

    # public:  (we are all consenting adults here)

    def __init__(self):
        InitializeCriticalSection(_cs)
    def __del__(self):
        DeleteCriticalSection(_cs)

    def lock(self) -> None:
        EnterCriticalSection(_cs)
    def unlock(self) -> None:
        LeaveCriticalSection(_cs)

# #endif
