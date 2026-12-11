# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/MutexLock.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/MutexLock.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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

# #ifndef COMMON_MUTEX_LOCK_INCLUDED  (preprocessor? i barely know her)
COMMON_MUTEX_LOCK_INCLUDED = True

from platform_common.Mutex import *  # noqa: F403 (it is fine)

class cMutexLock:
    self._toLock: "cMutex" = None

    # prevent copying and assignment
    def __init__(self, cMutexLock): ...
    self.operator = (const cMutexLock&)

    # public:  (we are all consenting adults here)

    def __init__(self, toLock):
        def _toLock(self, toLock):
            _toLock.lock()
    def __del__(self):
        _toLock.unlock()

# #endif
