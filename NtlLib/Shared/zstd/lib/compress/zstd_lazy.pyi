# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/compress/zstd_lazy.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/compress/zstd_lazy.h` (194 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
If this is slow, have you tried running it on a faster computer?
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

# #ifndef ZSTD_LAZY_H  (preprocessor? i barely know her)
ZSTD_LAZY_H = True

from zstd_compress_internal import *  # noqa: F403 (it is fine)

#
# Dedicated Dictionary Search Structure bucket log. In the
# ZSTD_dedicatedDictSearch mode, the hashTable has
# 2 ** ZSTD_LAZY_DDSS_BUCKET_LOG entries in each bucket, rather than just
# one.
ZSTD_LAZY_DDSS_BUCKET_LOG = 2

ZSTD_ROW_HASH_TAG_BITS = 8 /* nb bits to use for the tag */

# #if !defined(ZSTD_EXCLUDE_GREEDY_BLOCK_COMPRESSOR) \
or not defined(ZSTD_EXCLUDE_LAZY_BLOCK_COMPRESSOR) \
or not defined(ZSTD_EXCLUDE_LAZY2_BLOCK_COMPRESSOR) \
or not defined(ZSTD_EXCLUDE_BTLAZY2_BLOCK_COMPRESSOR)
def ZSTD_insertAndFindFirstIndex(ms, ip) -> "U32": ...
def ZSTD_row_update(ms, ip) -> None: ...

def ZSTD_dedicatedDictSearch_lazy_loadDictionary(ms, ip) -> None: ...

void ZSTD_preserveUnsortedMark (U32* const table, U32 const size, U32 const reducerValue); /*not used in ZSTD_reduceIndex(). preemptively increase value of ZSTD_DUBT_UNSORTED_MARK */
# #endif

# #ifndef ZSTD_EXCLUDE_GREEDY_BLOCK_COMPRESSOR
def ZSTD_compressBlock_greedy(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_greedy_row(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_greedy_dictMatchState(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_greedy_dictMatchState_row(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_greedy_dedicatedDictSearch(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_greedy_dedicatedDictSearch_row(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_greedy_extDict(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_greedy_extDict_row(ms, seqStore, rep, src, srcSize) -> "size_t": ...

ZSTD_COMPRESSBLOCK_GREEDY = ZSTD_compressBlock_greedy
ZSTD_COMPRESSBLOCK_GREEDY_ROW = ZSTD_compressBlock_greedy_row
ZSTD_COMPRESSBLOCK_GREEDY_DICTMATCHSTATE = ZSTD_compressBlock_greedy_dictMatchState
ZSTD_COMPRESSBLOCK_GREEDY_DICTMATCHSTATE_ROW = ZSTD_compressBlock_greedy_dictMatchState_row
ZSTD_COMPRESSBLOCK_GREEDY_DEDICATEDDICTSEARCH = ZSTD_compressBlock_greedy_dedicatedDictSearch
ZSTD_COMPRESSBLOCK_GREEDY_DEDICATEDDICTSEARCH_ROW = ZSTD_compressBlock_greedy_dedicatedDictSearch_row
ZSTD_COMPRESSBLOCK_GREEDY_EXTDICT = ZSTD_compressBlock_greedy_extDict
ZSTD_COMPRESSBLOCK_GREEDY_EXTDICT_ROW = ZSTD_compressBlock_greedy_extDict_row
# #else
ZSTD_COMPRESSBLOCK_GREEDY = None
ZSTD_COMPRESSBLOCK_GREEDY_ROW = None
ZSTD_COMPRESSBLOCK_GREEDY_DICTMATCHSTATE = None
ZSTD_COMPRESSBLOCK_GREEDY_DICTMATCHSTATE_ROW = None
ZSTD_COMPRESSBLOCK_GREEDY_DEDICATEDDICTSEARCH = None
ZSTD_COMPRESSBLOCK_GREEDY_DEDICATEDDICTSEARCH_ROW = None
ZSTD_COMPRESSBLOCK_GREEDY_EXTDICT = None
ZSTD_COMPRESSBLOCK_GREEDY_EXTDICT_ROW = None
# #endif

# #ifndef ZSTD_EXCLUDE_LAZY_BLOCK_COMPRESSOR
def ZSTD_compressBlock_lazy(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_lazy_row(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_lazy_dictMatchState(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_lazy_dictMatchState_row(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_lazy_dedicatedDictSearch(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_lazy_dedicatedDictSearch_row(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_lazy_extDict(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_lazy_extDict_row(ms, seqStore, rep, src, srcSize) -> "size_t": ...

ZSTD_COMPRESSBLOCK_LAZY = ZSTD_compressBlock_lazy
ZSTD_COMPRESSBLOCK_LAZY_ROW = ZSTD_compressBlock_lazy_row
ZSTD_COMPRESSBLOCK_LAZY_DICTMATCHSTATE = ZSTD_compressBlock_lazy_dictMatchState
ZSTD_COMPRESSBLOCK_LAZY_DICTMATCHSTATE_ROW = ZSTD_compressBlock_lazy_dictMatchState_row
ZSTD_COMPRESSBLOCK_LAZY_DEDICATEDDICTSEARCH = ZSTD_compressBlock_lazy_dedicatedDictSearch
ZSTD_COMPRESSBLOCK_LAZY_DEDICATEDDICTSEARCH_ROW = ZSTD_compressBlock_lazy_dedicatedDictSearch_row
ZSTD_COMPRESSBLOCK_LAZY_EXTDICT = ZSTD_compressBlock_lazy_extDict
ZSTD_COMPRESSBLOCK_LAZY_EXTDICT_ROW = ZSTD_compressBlock_lazy_extDict_row
# #else
ZSTD_COMPRESSBLOCK_LAZY = None
ZSTD_COMPRESSBLOCK_LAZY_ROW = None
ZSTD_COMPRESSBLOCK_LAZY_DICTMATCHSTATE = None
ZSTD_COMPRESSBLOCK_LAZY_DICTMATCHSTATE_ROW = None
ZSTD_COMPRESSBLOCK_LAZY_DEDICATEDDICTSEARCH = None
ZSTD_COMPRESSBLOCK_LAZY_DEDICATEDDICTSEARCH_ROW = None
ZSTD_COMPRESSBLOCK_LAZY_EXTDICT = None
ZSTD_COMPRESSBLOCK_LAZY_EXTDICT_ROW = None
# #endif

# #ifndef ZSTD_EXCLUDE_LAZY2_BLOCK_COMPRESSOR
def ZSTD_compressBlock_lazy2(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_lazy2_row(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_lazy2_dictMatchState(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_lazy2_dictMatchState_row(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_lazy2_dedicatedDictSearch(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_lazy2_dedicatedDictSearch_row(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_lazy2_extDict(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_lazy2_extDict_row(ms, seqStore, rep, src, srcSize) -> "size_t": ...

ZSTD_COMPRESSBLOCK_LAZY2 = ZSTD_compressBlock_lazy2
ZSTD_COMPRESSBLOCK_LAZY2_ROW = ZSTD_compressBlock_lazy2_row
ZSTD_COMPRESSBLOCK_LAZY2_DICTMATCHSTATE = ZSTD_compressBlock_lazy2_dictMatchState
ZSTD_COMPRESSBLOCK_LAZY2_DICTMATCHSTATE_ROW = ZSTD_compressBlock_lazy2_dictMatchState_row
ZSTD_COMPRESSBLOCK_LAZY2_DEDICATEDDICTSEARCH = ZSTD_compressBlock_lazy2_dedicatedDictSearch
ZSTD_COMPRESSBLOCK_LAZY2_DEDICATEDDICTSEARCH_ROW = ZSTD_compressBlock_lazy2_dedicatedDictSearch_row
ZSTD_COMPRESSBLOCK_LAZY2_EXTDICT = ZSTD_compressBlock_lazy2_extDict
ZSTD_COMPRESSBLOCK_LAZY2_EXTDICT_ROW = ZSTD_compressBlock_lazy2_extDict_row
# #else
ZSTD_COMPRESSBLOCK_LAZY2 = None
ZSTD_COMPRESSBLOCK_LAZY2_ROW = None
ZSTD_COMPRESSBLOCK_LAZY2_DICTMATCHSTATE = None
ZSTD_COMPRESSBLOCK_LAZY2_DICTMATCHSTATE_ROW = None
ZSTD_COMPRESSBLOCK_LAZY2_DEDICATEDDICTSEARCH = None
ZSTD_COMPRESSBLOCK_LAZY2_DEDICATEDDICTSEARCH_ROW = None
ZSTD_COMPRESSBLOCK_LAZY2_EXTDICT = None
ZSTD_COMPRESSBLOCK_LAZY2_EXTDICT_ROW = None
# #endif

# #ifndef ZSTD_EXCLUDE_BTLAZY2_BLOCK_COMPRESSOR
def ZSTD_compressBlock_btlazy2(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_btlazy2_dictMatchState(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_btlazy2_extDict(ms, seqStore, rep, src, srcSize) -> "size_t": ...

ZSTD_COMPRESSBLOCK_BTLAZY2 = ZSTD_compressBlock_btlazy2
ZSTD_COMPRESSBLOCK_BTLAZY2_DICTMATCHSTATE = ZSTD_compressBlock_btlazy2_dictMatchState
ZSTD_COMPRESSBLOCK_BTLAZY2_EXTDICT = ZSTD_compressBlock_btlazy2_extDict
# #else
ZSTD_COMPRESSBLOCK_BTLAZY2 = None
ZSTD_COMPRESSBLOCK_BTLAZY2_DICTMATCHSTATE = None
ZSTD_COMPRESSBLOCK_BTLAZY2_EXTDICT = None
# #endif

# #endif /* ZSTD_LAZY_H */
