# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/common/allocations.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/common/allocations.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Copyright (c) Meta Platforms, Inc. and affiliates.
# All rights reserved.
#
# This source code is licensed under both the BSD-style license (found in the
# LICENSE file in the root directory of this source tree) and the GPLv2 (found
# in the COPYING file in the root directory of this source tree).
# You may select, at your option, one of the above-listed licenses.

# This file provides custom allocation primitives

ZSTD_DEPS_NEED_MALLOC = True
from zstd_deps.h___.__ZSTD_malloc__ZSTD_calloc__ZSTD_free__ZSTD_memset__. import *  # noqa: F403 (it is fine)

from compiler.h_.__MEM_STATIC__. import *  # noqa: F403 (it is fine)
ZSTD_STATIC_LINKING_ONLY = True
from ...zstd.h_.__ZSTD_customMem__. import *  # noqa: F403 (it is fine)

# #ifndef ZSTD_ALLOCATIONS_H  (preprocessor? i barely know her)
ZSTD_ALLOCATIONS_H = True

# custom memory allocation functions

def ZSTD_customMalloc(size, customMem) -> "MEM_STATIC void":
    if customMem.customAlloc:
        return customMem.customAlloc(customMem.opaque, size)
    return ZSTD_malloc(size)

def ZSTD_customCalloc(size, customMem) -> "MEM_STATIC void":
    if customMem.customAlloc:
        # calloc implemented as malloc+memset
        void* const ptr = customMem.customAlloc(customMem.opaque, size)

        if ptr == None:
            return None

        ZSTD_memset(ptr, 0, size)
        return ptr
    return ZSTD_calloc(1, size)

def ZSTD_customFree(ptr, customMem) -> "MEM_STATIC void":
    if ptr!=None:
        if customMem.customFree:
            customMem.customFree(customMem.opaque, ptr)
        else:
            ZSTD_free(ptr)

# #endif /* ZSTD_ALLOCATIONS_H */
