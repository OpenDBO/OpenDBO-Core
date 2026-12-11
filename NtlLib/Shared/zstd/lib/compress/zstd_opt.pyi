# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/compress/zstd_opt.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/compress/zstd_opt.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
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

# #ifndef ZSTD_OPT_H  (preprocessor? i barely know her)
ZSTD_OPT_H = True

from zstd_compress_internal import *  # noqa: F403 (it is fine)

# #if !defined(ZSTD_EXCLUDE_BTLAZY2_BLOCK_COMPRESSOR) \
or not defined(ZSTD_EXCLUDE_BTOPT_BLOCK_COMPRESSOR) \
or not defined(ZSTD_EXCLUDE_BTULTRA_BLOCK_COMPRESSOR)
# used in ZSTD_loadDictionaryContent()
def ZSTD_updateTree(ms, ip, iend) -> None: ...
# #endif

# #ifndef ZSTD_EXCLUDE_BTOPT_BLOCK_COMPRESSOR
def ZSTD_compressBlock_btopt(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_btopt_dictMatchState(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_btopt_extDict(ms, seqStore, rep, src, srcSize) -> "size_t": ...

ZSTD_COMPRESSBLOCK_BTOPT = ZSTD_compressBlock_btopt
ZSTD_COMPRESSBLOCK_BTOPT_DICTMATCHSTATE = ZSTD_compressBlock_btopt_dictMatchState
ZSTD_COMPRESSBLOCK_BTOPT_EXTDICT = ZSTD_compressBlock_btopt_extDict
# #else
ZSTD_COMPRESSBLOCK_BTOPT = None
ZSTD_COMPRESSBLOCK_BTOPT_DICTMATCHSTATE = None
ZSTD_COMPRESSBLOCK_BTOPT_EXTDICT = None
# #endif

# #ifndef ZSTD_EXCLUDE_BTULTRA_BLOCK_COMPRESSOR
def ZSTD_compressBlock_btultra(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_btultra_dictMatchState(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_btultra_extDict(ms, seqStore, rep, src, srcSize) -> "size_t": ...

# note : no btultra2 variant for extDict nor dictMatchState,
# because btultra2 is not meant to work with dictionaries
# and is only specific for the first block (no prefix)
def ZSTD_compressBlock_btultra2(ms, seqStore, rep, src, srcSize) -> "size_t": ...

ZSTD_COMPRESSBLOCK_BTULTRA = ZSTD_compressBlock_btultra
ZSTD_COMPRESSBLOCK_BTULTRA_DICTMATCHSTATE = ZSTD_compressBlock_btultra_dictMatchState
ZSTD_COMPRESSBLOCK_BTULTRA_EXTDICT = ZSTD_compressBlock_btultra_extDict
ZSTD_COMPRESSBLOCK_BTULTRA2 = ZSTD_compressBlock_btultra2
# #else
ZSTD_COMPRESSBLOCK_BTULTRA = None
ZSTD_COMPRESSBLOCK_BTULTRA_DICTMATCHSTATE = None
ZSTD_COMPRESSBLOCK_BTULTRA_EXTDICT = None
ZSTD_COMPRESSBLOCK_BTULTRA2 = None
# #endif

# #endif /* ZSTD_OPT_H */
