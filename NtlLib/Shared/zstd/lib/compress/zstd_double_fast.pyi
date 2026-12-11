# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/compress/zstd_double_fast.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/compress/zstd_double_fast.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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

# #ifndef ZSTD_DOUBLE_FAST_H  (preprocessor? i barely know her)
ZSTD_DOUBLE_FAST_H = True

from ...common.mem.h______.__U32__. import *  # noqa: F403 (it is fine)
from zstd_compress_internal.h_____.__ZSTD_CCtx__size_t__. import *  # noqa: F403 (it is fine)

# #ifndef ZSTD_EXCLUDE_DFAST_BLOCK_COMPRESSOR

def ZSTD_fillDoubleHashTable(ms, end, dtlm, tfp) -> None: ...

def ZSTD_compressBlock_doubleFast(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_doubleFast_dictMatchState(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_doubleFast_extDict(ms, seqStore, rep, src, srcSize) -> "size_t": ...

ZSTD_COMPRESSBLOCK_DOUBLEFAST = ZSTD_compressBlock_doubleFast
ZSTD_COMPRESSBLOCK_DOUBLEFAST_DICTMATCHSTATE = ZSTD_compressBlock_doubleFast_dictMatchState
ZSTD_COMPRESSBLOCK_DOUBLEFAST_EXTDICT = ZSTD_compressBlock_doubleFast_extDict
# #else
ZSTD_COMPRESSBLOCK_DOUBLEFAST = None
ZSTD_COMPRESSBLOCK_DOUBLEFAST_DICTMATCHSTATE = None
ZSTD_COMPRESSBLOCK_DOUBLEFAST_EXTDICT = None
# #endif /* ZSTD_EXCLUDE_DFAST_BLOCK_COMPRESSOR */

# #endif /* ZSTD_DOUBLE_FAST_H */
