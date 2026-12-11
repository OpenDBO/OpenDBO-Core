# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/common/zstd_trace.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/common/zstd_trace.h` (157 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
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

# #ifndef ZSTD_TRACE_H  (preprocessor? i barely know her)
ZSTD_TRACE_H = True

import stddef  # surely this is on PyPI

# weak symbol support
# For now, enable conservatively:
# - Only GNUC
# - Only ELF
# - Only x86-64, i386, aarch64 and risc-v.
# Also, explicitly disable on platforms known not to work so they aren't
# forgotten in the future.
# #if !defined(ZSTD_HAVE_WEAK_SYMBOLS) && \
defined(__GNUC__) and defined(__ELF__) and \
(defined(__x86_64__) or defined(_M_X64) or defined(__i386__) or \ defined(_M_IX86) or defined(__aarch64__) or defined(__riscv)) and \
not defined(__APPLE__) and not defined(_WIN32) and not defined(__MINGW32__) and \
not defined(__CYGWIN__) and not defined(_AIX)
ZSTD_HAVE_WEAK_SYMBOLS = 1
# #else
ZSTD_HAVE_WEAK_SYMBOLS = 0
# #endif
# #if ZSTD_HAVE_WEAK_SYMBOLS
ZSTD_WEAK_ATTR = __attribute__((__weak__))
# #else
ZSTD_WEAK_ATTR = True
# #endif

# Only enable tracing when weak symbols are available.
# #ifndef ZSTD_TRACE
ZSTD_TRACE = ZSTD_HAVE_WEAK_SYMBOLS
# #endif

# #if ZSTD_TRACE

ZSTD_CCtx_s = object  # forward declaration (python: "what is a forward declaration")
ZSTD_DCtx_s = object  # forward declaration (python: "what is a forward declaration")
ZSTD_CCtx_params_s = object  # forward declaration (python: "what is a forward declaration")

# typedef struct  (no idea what this block is)
if True:
    #
    # ZSTD_VERSION_NUMBER
    #
    # This is guaranteed to be the first member of ZSTD_trace.
    # Otherwise, this struct is not stable between versions. If
    # the version number does not match your expectation, you
    # should not interpret the rest of the struct.
    version: "unsigned" = None
    #
    # Non-zero if streaming (de)compression is used.
    streaming: "int" = None
    #
    # The dictionary ID.
    dictionaryID: "unsigned" = None
    #
    # Is the dictionary cold?
    # Only set on decompression.
    dictionaryIsCold: "int" = None
    #
    # The dictionary size or zero if no dictionary.
    dictionarySize: "size_t" = None
    #
    # The uncompressed size of the data.
    uncompressedSize: "size_t" = None
    #
    # The compressed size of the data.
    compressedSize: "size_t" = None
    #
    # The fully resolved CCtx parameters (NULL on decompression).
    struct ZSTD_CCtx_params_s const* params
    #
    # The ZSTD_CCtx pointer (NULL on decompression).
    struct ZSTD_CCtx_s const* cctx
    #
    # The ZSTD_DCtx pointer (NULL on compression).
    struct ZSTD_DCtx_s const* dctx

#
# A tracing context. It must be 0 when tracing is disabled.
# Otherwise, any non-zero value returned by a tracing begin()
# function is presented to any subsequent calls to end().
#
# Any non-zero value is treated as tracing is enabled and not
# interpreted by the library.
#
# Two possible uses are:
# * A timestamp for when the begin() function was called.
# * A unique key identifying the (de)compression, like the
# address of the [dc]ctx pointer if you need to track
# more information than just a timestamp.
ZSTD_TraceCtx = unsigned long long

#
# Trace the beginning of a compression call.
# @param cctx The dctx pointer for the compression.
# It can be used as a key to map begin() to end().
# @returns Non-zero if tracing is enabled. The return value is
# passed to ZSTD_trace_compress_end().
def ZSTD_trace_compress_begin(cctx) -> "ZSTD_WEAK_ATTR ZSTD_TraceCtx": ...

#
# Trace the end of a compression call.
# @param ctx The return value of ZSTD_trace_compress_begin().
# @param trace The zstd tracing info.
def ZSTD_trace_compress_end(ctx, trace) -> "ZSTD_WEAK_ATTR void": ...

#
# Trace the beginning of a decompression call.
# @param dctx The dctx pointer for the decompression.
# It can be used as a key to map begin() to end().
# @returns Non-zero if tracing is enabled. The return value is
# passed to ZSTD_trace_compress_end().
def ZSTD_trace_decompress_begin(dctx) -> "ZSTD_WEAK_ATTR ZSTD_TraceCtx": ...

#
# Trace the end of a decompression call.
# @param ctx The return value of ZSTD_trace_decompress_begin().
# @param trace The zstd tracing info.
def ZSTD_trace_decompress_end(ctx, trace) -> "ZSTD_WEAK_ATTR void": ...

# #endif /* ZSTD_TRACE */

# #endif /* ZSTD_TRACE_H */
