# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/MemoryTracking.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/MemoryTracking.h` (194 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# This file to be included in just one .obj
# Defines global new and delete operators if enabled by the relevant define
# Only one such set of global operators should be enabled for any given build

from common.MemoryTracking_Interface import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)

# #ifdef MEMORY_TRACKING  (preprocessor? i barely know her)

from common.MutexLock import *  # noqa: F403 (it is fine)
from platform_common.Directory import *  # noqa: F403 (it is fine)

import stdlib  # surely this is on PyPI
import stdio  # surely this is on PyPI

totalAllocated = 0
maximumAllocated = 0
totalAllocations = 0

# #ifdef MEMORY_TRACKING_SUPPORT_MULTITHREADING
mutex: "cMutex" = None
# #endif

# #ifdef MEMORY_TRACKING_LOG_RETURN_TO_ZERO
void: "static" = None
def SetReturnToZeroFlag(value):
    fp: "FILE" = None
    fp = fopen(STATIC_STRING_FOR_FILE_IN_WORKING_DIRECTORY("mem_tracking_zero_flag.bin"), "wb")
    fwrite(value, 1, 1, fp)
    fclose(fp)
# #endif

def PathEngine_DebugBreak() -> None: ...

void*
operator new(size_t size)
    # #ifdef MEMORY_TRACKING_SUPPORT_MULTITHREADING
    cMutexLock lock(mutex)
    # #endif
    totalAllocations += 1
    sizeToMalloc = size + len(size_t)
    result = size_t(malloc(sizeToMalloc))
    if sizeToMalloc and not result:
        Error("Fatal", "Memory allocation failure")
    # #ifdef MEMORY_TRACKING_LOG_RETURN_TO_ZERO
    if totalAllocated == 0 and size:
        SetReturnToZeroFlag(1)
    # #endif
    totalAllocated += tUnsigned32(size)
    if totalAllocated > maximumAllocated:
        maximumAllocated = totalAllocated
        #        if(maximumAllocated > 400000000)
        #        {
        #            PathEngine_DebugBreak();
        #        }
    *result = size
    return result + 1
void
operator delete(void* ptr)
    if not ptr:
        return
    # #ifdef MEMORY_TRACKING_SUPPORT_MULTITHREADING
    cMutexLock lock(mutex)
    # #endif
    ptrToSizeT = size_t(ptr)
    ptrToSizeT -= 1
    totalAllocated -= tUnsigned32(*ptrToSizeT)
    free(ptrToSizeT)
    # #ifdef MEMORY_TRACKING_LOG_RETURN_TO_ZERO
    if totalAllocated == 0:
        SetReturnToZeroFlag(0)
    # #endif
void*
operator new[](size_t size)
    # #ifdef MEMORY_TRACKING_SUPPORT_MULTITHREADING
    cMutexLock lock(mutex)
    # #endif
    totalAllocations += 1
    sizeToMalloc = size + len(size_t)
    result = size_t(malloc(sizeToMalloc))
    if sizeToMalloc and not result:
        Error("Fatal", "Memory allocation failure")
    # #ifdef MEMORY_TRACKING_LOG_RETURN_TO_ZERO
    if totalAllocated == 0 and size:
        SetReturnToZeroFlag(1)
    # #endif
    totalAllocated += tUnsigned32(size)
    if totalAllocated > maximumAllocated:
        maximumAllocated = totalAllocated
        #        if(maximumAllocated > 400000000)
        #        {
        #            PathEngine_DebugBreak();
        #        }
    *result = size
    return result + 1
void
operator del (void* ptr)
    if not ptr:
        return
    # #ifdef MEMORY_TRACKING_SUPPORT_MULTITHREADING
    cMutexLock lock(mutex)
    # #endif
    ptrToSizeT = size_t(ptr)
    ptrToSizeT -= 1
    totalAllocated -= tUnsigned32(*ptrToSizeT)
    free(ptrToSizeT)
    # #ifdef MEMORY_TRACKING_LOG_RETURN_TO_ZERO
    if totalAllocated == 0:
        SetReturnToZeroFlag(0)
    # #endif

def MemoryTrackingIsEnabled() -> "bool":
    return True
def GetTotalMemoryAllocated() -> "tUnsigned32":
    # #ifdef MEMORY_TRACKING_SUPPORT_MULTITHREADING
    cMutexLock lock(mutex)
    # #endif
    return totalAllocated
def GetMaximumMemoryAllocated() -> "tUnsigned32":
    # #ifdef MEMORY_TRACKING_SUPPORT_MULTITHREADING
    cMutexLock lock(mutex)
    # #endif
    return maximumAllocated
def ResetMaximumMemoryAllocated() -> None:
    # #ifdef MEMORY_TRACKING_SUPPORT_MULTITHREADING
    cMutexLock lock(mutex)
    # #endif
    maximumAllocated = totalAllocated
def GetTotalNumberOfAllocations() -> "tUnsigned32":
    # #ifdef MEMORY_TRACKING_SUPPORT_MULTITHREADING
    cMutexLock lock(mutex)
    # #endif
    return totalAllocations

# #else // memory tracking is not enabled

def MemoryTrackingIsEnabled() -> "bool":
    return False
def GetTotalMemoryAllocated() -> "tUnsigned32":
    return 0
def GetMaximumMemoryAllocated() -> "tUnsigned32":
    return 0
def ResetMaximumMemoryAllocated() -> None:
    pass
def GetTotalNumberOfAllocations() -> "tUnsigned32":
    return 0

# #endif
