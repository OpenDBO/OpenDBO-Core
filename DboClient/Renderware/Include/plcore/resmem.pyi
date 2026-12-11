# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/resmem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/resmem.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : resmem.h                                                      *
# *
# Purpose : Resource memory heap allocator                                *
# *

# #ifndef RESMEM_H  (preprocessor? i barely know her)
RESMEM_H = True

#
# Includes

from batypes import *  # noqa: F403 (it is fine)

#
# Defines

#
# Global Types

#
# Function prototypes

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    # Init and de-init
    extern RwBool _rwResHeapInit(void *resHeap, RwUInt32 size)
    extern RwBool _rwResHeapClose(void *resHeap)

    # Allocating and freeing memory
    extern void * _rwResHeapAlloc(void *resHeap, RwUInt32 size)
    extern void * _rwResHeapCalloc(void *resHeap, RwUInt32 num, RwUInt32 size)
    extern void * _rwResHeapRealloc(void *memory, RwUInt32 size)
    extern void _rwResHeapFree(void *memory)

    # Usage statistics
    extern RwBool _rwResHeapGetStats(void *resHeap, RwUInt32 *totalAllocated, RwUInt32 *totalFree, RwUInt32 *largestAllocated, RwUInt32 *largestFree, RwUInt32 *smallestAllocated, RwUInt32 *smallestFree)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* RESMEM_H */
