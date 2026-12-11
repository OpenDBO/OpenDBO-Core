# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/compress/zstd_preSplit.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/compress/zstd_preSplit.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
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

# #ifndef ZSTD_PRESPLIT_H  (preprocessor? i barely know her)
ZSTD_PRESPLIT_H = True

import stddef.h__.__size_t__.  # surely this is on PyPI

ZSTD_SLIPBLOCK_WORKSPACESIZE = 8208

# ZSTD_splitBlock():
# @level must be a value between 0 and 4.
# higher levels spend more energy to detect block boundaries.
# @workspace must be aligned for size_t.
# @wkspSize must be at least >= ZSTD_SLIPBLOCK_WORKSPACESIZE
# note:
# For the time being, this function only accepts full 128 KB blocks.
# Therefore, @blockSize must be == 128 KB.
# While this could be extended to smaller sizes in the future,
# it is not yet clear if this would be useful. TBD.
def ZSTD_splitBlock(blockStart, blockSize, level, workspace, wkspSize) -> "size_t": ...

# #endif /* ZSTD_PRESPLIT_H */
