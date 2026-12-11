# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/compress/zstd_ldm.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/compress/zstd_ldm.h` (121 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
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

# #ifndef ZSTD_LDM_H  (preprocessor? i barely know her)
ZSTD_LDM_H = True

from zstd_compress_internal.h___.__ldmParams_t__U32__. import *  # noqa: F403 (it is fine)
from ...zstd.h___.__ZSTD_CCtx__size_t__. import *  # noqa: F403 (it is fine)

# -
# Long distance matching

ZSTD_LDM_DEFAULT_WINDOW_LOG = ZSTD_WINDOWLOG_LIMIT_DEFAULT

# typedef struct  (no idea what this block is)
if True:
    rolling: "U64" = None
    stopMask: "U64" = None

def ZSTD_ldm_gear_reset(state, data, minMatchLength) -> None: ...
def ZSTD_ldm_gear_feed(state, data, size, splits, numSplits) -> "size_t": ...

def ZSTD_ldm_fillHashTable(state, ip, iend, params) -> None: ...

#
# ZSTD_ldm_generateSequences():
#
# Generates the sequences using the long distance match finder.
# Generates long range matching sequences in `sequences`, which parse a prefix
# of the source. `sequences` must be large enough to store every sequence,
# which can be checked with `ZSTD_ldm_getMaxNbSeq()`.
# @returns 0 or an error code.
#
# NOTE: The user must have called ZSTD_window_update() for all of the input
# they have, even if they pass it to ZSTD_ldm_generateSequences() in chunks.
# NOTE: This function returns an error if it runs out of space to store
# sequences.
def ZSTD_ldm_generateSequences(ldms, sequences, params, src, srcSize) -> "size_t": ...

#
# ZSTD_ldm_blockCompress():
#
# Compresses a block using the predefined sequences, along with a secondary
# block compressor. The literals section of every sequence is passed to the
# secondary block compressor, and those sequences are interspersed with the
# predefined sequences. Returns the length of the last literals.
# Updates `rawSeqStore.pos` to indicate how many sequences have been consumed.
# `rawSeqStore.seq` may also be updated to split the last sequence between two
# blocks.
# @return The length of the last literals.
#
# NOTE: The source must be at most the maximum block size, but the predefined
# sequences can be any size, and may be longer than the block. In the case that
# they are longer than the block, the last sequences may need to be split into
# two. We handle that case correctly, and update `rawSeqStore` appropriately.
# NOTE: This function does not return any errors.
def ZSTD_ldm_blockCompress(rawSeqStore, ms, seqStore, rep, useRowMatchFinder, src, srcSize) -> "size_t": ...

#
# ZSTD_ldm_skipSequences():
#
# Skip past `srcSize` bytes worth of sequences in `rawSeqStore`.
# Avoids emitting matches less than `minMatch` bytes.
# Must be called for data that is not passed to ZSTD_ldm_blockCompress().
def ZSTD_ldm_skipSequences(rawSeqStore, srcSize, minMatch) -> None: ...

# ZSTD_ldm_skipRawSeqStoreBytes():
# Moves forward in rawSeqStore by nbBytes, updating fields 'pos' and 'posInSequence'.
# Not to be used in conjunction with ZSTD_ldm_skipSequences().
# Must be called for data with is not passed to ZSTD_ldm_blockCompress().
def ZSTD_ldm_skipRawSeqStoreBytes(rawSeqStore, nbBytes) -> None: ...

# ZSTD_ldm_getTableSize() :
# Estimate the space needed for long distance matching tables or 0 if LDM is
# disabled.
def ZSTD_ldm_getTableSize(params) -> "size_t": ...

# ZSTD_ldm_getSeqSpace() :
# Return an upper bound on the number of sequences that can be produced by
# the long distance matcher, or 0 if LDM is disabled.
def ZSTD_ldm_getMaxNbSeq(params, maxChunkSize) -> "size_t": ...

# ZSTD_ldm_adjustParameters() :
# If the params->hashRateLog is not set, set it to its default value based on
# windowLog and params->hashLog.
#
# Ensures that params->bucketSizeLog is <= params->hashLog (setting it to
# params->hashLog if it is not).
#
# Ensures that the minMatchLength >= targetLength during optimal parsing.
def ZSTD_ldm_adjustParameters(params, cParams) -> None: ...

# #endif /* ZSTD_FAST_H */
