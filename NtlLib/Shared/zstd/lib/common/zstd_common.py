# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/common/zstd_common.py

Python module, lovingly hand-ported from `NtlLib/Shared/zstd/lib/common/zstd_common.c` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Goku would have wanted this.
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



# -
# Dependencies
ZSTD_DEPS_NEED_MALLOC = True
from error_private import *  # noqa: F403 (it is fine)
from zstd_internal import *  # noqa: F403 (it is fine)


# -
# Version
def ZSTD_versionNumber():
    return ZSTD_VERSION_NUMBER

def ZSTD_versionString() -> "char":
    return ZSTD_VERSION_STRING


# -
# ZSTD Error Management
# #undef ZSTD_isError   /* defined within zstd_internal.h */
# ! ZSTD_isError() :
# tells if a return value is an error code
# symbol is required for external callers
def ZSTD_isError(code):
    return ERR_isError(code)

# ! ZSTD_getErrorName() :
# provides error code string from function result (useful for debugging)
def ZSTD_getErrorName(code) -> "char":
    return ERR_getErrorName(code)

# ! ZSTD_getError() :
# convert a `size_t` function result into a proper ZSTD_errorCode enum
def ZSTD_getErrorCode(code) -> "ZSTD_ErrorCode":
    return ERR_getErrorCode(code)

# ! ZSTD_getErrorString() :
# provides error code string from enum
def ZSTD_getErrorString(code) -> "char":
    return ERR_getErrorString(code)

def ZSTD_isDeterministicBuild() -> "int":
    # #if ZSTD_IS_DETERMINISTIC_BUILD  (preprocessor? i barely know her)
    return 1
    # #else
    return 0
    # #endif
