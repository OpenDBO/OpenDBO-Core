# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/compress/zstd_fast.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/compress/zstd_fast.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

# #ifndef ZSTD_FAST_H  (preprocessor? i barely know her)
ZSTD_FAST_H = True

from ...common.mem.h______.__U32__. import *  # noqa: F403 (it is fine)
from zstd_compress_internal import *  # noqa: F403 (it is fine)

def ZSTD_fillHashTable(ms, end, dtlm, tfp) -> None: ...
def ZSTD_compressBlock_fast(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_fast_dictMatchState(ms, seqStore, rep, src, srcSize) -> "size_t": ...
def ZSTD_compressBlock_fast_extDict(ms, seqStore, rep, src, srcSize) -> "size_t": ...

# #endif /* ZSTD_FAST_H */
