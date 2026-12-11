# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/compress/zstd_compress_literals.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/compress/zstd_compress_literals.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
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

# #ifndef ZSTD_COMPRESS_LITERALS_H  (preprocessor? i barely know her)
ZSTD_COMPRESS_LITERALS_H = True

from zstd_compress_internal.h_.__ZSTD_hufCTables_t__ZSTD_minGain____. import *  # noqa: F403 (it is fine)


def ZSTD_noCompressLiterals(dst, dstCapacity, src, srcSize) -> "size_t": ...

# ZSTD_compressRleLiteralsBlock() :
# Conditions :
# - All bytes in @src are identical
# - dstCapacity >= 4
def ZSTD_compressRleLiteralsBlock(dst, dstCapacity, src, srcSize) -> "size_t": ...

# ZSTD_compressLiterals():
# @entropyWorkspace: must be aligned on 4-bytes boundaries
# @entropyWorkspaceSize : must be >= HUF_WORKSPACE_SIZE
# @suspectUncompressible: sampling checks, to potentially skip huffman coding
def ZSTD_compressLiterals(dst, dstCapacity, src, srcSize, entropyWorkspace, entropyWorkspaceSize, prevHuf, nextHuf, strategy, disableLiteralCompression, suspectUncompressible, bmi2) -> "size_t": ...

# #endif /* ZSTD_COMPRESS_LITERALS_H */
