# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/compress/zstd_compress_superblock.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/compress/zstd_compress_superblock.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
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

# #ifndef ZSTD_COMPRESS_ADVANCED_H  (preprocessor? i barely know her)
ZSTD_COMPRESS_ADVANCED_H = True

# -
# Dependencies

from ...zstd.h_.__ZSTD_CCtx__. import *  # noqa: F403 (it is fine)

# -
# Target Compressed Block Size

# ZSTD_compressSuperBlock() :
# Used to compress a super block when targetCBlockSize is being used.
# The given block will be compressed into multiple sub blocks that are around targetCBlockSize.
def ZSTD_compressSuperBlock(zc, dst, dstCapacity, src, srcSize, lastBlock) -> "size_t": ...

# #endif /* ZSTD_COMPRESS_ADVANCED_H */
