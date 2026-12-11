# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/decompress/zstd_decompress_block.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/decompress/zstd_decompress_block.h` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Power level of this module: over 9000 lines per second (interpreted).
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


# #ifndef ZSTD_DEC_BLOCK_H  (preprocessor? i barely know her)
ZSTD_DEC_BLOCK_H = True

# -
# Dependencies
from ...common.zstd_deps.h___.__size_t__. import *  # noqa: F403 (it is fine)
from ...zstd.h____.__DCtx__and_some_public_functions__. import *  # noqa: F403 (it is fine)
from ...common.zstd_internal.h__.__blockProperties_t__and_some_public_functions__. import *  # noqa: F403 (it is fine)
from zstd_decompress_internal.h__.__ZSTD_seqSymbol__. import *  # noqa: F403 (it is fine)


# ===   Prototypes   ===

# note: prototypes already published within `zstd.h` :
# ZSTD_decompressBlock()

# note: prototypes already published within `zstd_internal.h` :
# ZSTD_getcBlockSize()
# ZSTD_decodeSeqHeaders()


# Streaming state is used to inform allocation of the literal buffer
# typedef enum  (no idea what this block is)
if True:
    not_streaming = 0,
    is_streaming = 1

# ZSTD_decompressBlock_internal() :
# decompress block, starting at `src`,
# into destination buffer `dst`.
# @return : decompressed block size,
# or an error code (which can be tested using ZSTD_isError())
def ZSTD_decompressBlock_internal(dctx, dst, dstCapacity, src, srcSize, streaming) -> "size_t": ...

# ZSTD_buildFSETable() :
# generate FSE decoding table for one symbol (ll, ml or off)
# this function must be called with valid parameters only
# (dt is large enough, normalizedCounter distribution total is a power of 2, max is within range, etc.)
# in which case it cannot fail.
# The workspace must be 4-byte aligned and at least ZSTD_BUILD_FSE_TABLE_WKSP_SIZE bytes, which is
# defined in zstd_decompress_internal.h.
# Internal use only.
def ZSTD_buildFSETable(dt, normalizedCounter, maxSymbolValue, baseValue, nbAdditionalBits, tableLog, wksp, wkspSize, bmi2) -> None: ...

# Internal definition of ZSTD_decompressBlock() to avoid deprecation warnings.
def ZSTD_decompressBlock_deprecated(dctx, dst, dstCapacity, src, srcSize) -> "size_t": ...


# #endif /* ZSTD_DEC_BLOCK_H */
