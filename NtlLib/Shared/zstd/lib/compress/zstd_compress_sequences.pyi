# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/compress/zstd_compress_sequences.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/compress/zstd_compress_sequences.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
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

# #ifndef ZSTD_COMPRESS_SEQUENCES_H  (preprocessor? i barely know her)
ZSTD_COMPRESS_SEQUENCES_H = True

from zstd_compress_internal.h_.__SeqDef__. import *  # noqa: F403 (it is fine)
from ...common.fse.h_.__FSE_repeat__FSE_CTable__. import *  # noqa: F403 (it is fine)
from ...common.zstd_internal.h_.__SymbolEncodingType_e__ZSTD_strategy__. import *  # noqa: F403 (it is fine)

# typedef enum  (no idea what this block is)
if True:
    ZSTD_defaultDisallowed = 0,
    ZSTD_defaultAllowed = 1

SymbolEncodingType_e
def ZSTD_selectEncodingType(repeatMode, count, max, mostFrequent, nbSeq, FSELog, prevCTable, defaultNorm, defaultNormLog, isDefaultAllowed, strategy): ...

size_t
def ZSTD_buildCTable(dst, dstCapacity, nextCTable, FSELog, type, count, max, codeTable, nbSeq, defaultNorm, defaultNormLog, defaultMax, prevCTable, prevCTableSize, entropyWorkspace, entropyWorkspaceSize): ...

def ZSTD_encodeSequences(dst, dstCapacity, CTable_MatchLength, mlCodeTable, CTable_OffsetBits, ofCodeTable, CTable_LitLength, llCodeTable, sequences, nbSeq, longOffsets, bmi2) -> "size_t": ...

def ZSTD_fseBitCost(ctable, count, max) -> "size_t": ...

def ZSTD_crossEntropyCost(norm, accuracyLog, count, max) -> "size_t": ...
# #endif /* ZSTD_COMPRESS_SEQUENCES_H */
