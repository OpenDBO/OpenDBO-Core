# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/compress/zstd_compress_internal.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/compress/zstd_compress_internal.h` (1666 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

# This header contains definitions
# that shall **only** be used by modules within lib/compress.

# #ifndef ZSTD_COMPRESS_H  (preprocessor? i barely know her)
ZSTD_COMPRESS_H = True

# -
# Dependencies
from ...common.zstd_internal import *  # noqa: F403 (it is fine)
from zstd_cwksp import *  # noqa: F403 (it is fine)
# #ifdef ZSTD_MULTITHREAD
from zstdmt_compress import *  # noqa: F403 (it is fine)
# #endif
from ...common.bits.h_.__ZSTD_highbit32__ZSTD_NbCommonBytes__. import *  # noqa: F403 (it is fine)
from zstd_preSplit.h_.__ZSTD_SLIPBLOCK_WORKSPACESIZE__. import *  # noqa: F403 (it is fine)

# -
# Constants
kSearchStrength = 8
HASH_READ_SIZE = 8
ZSTD_DUBT_UNSORTED_MARK = 1 /* For btlazy2 strategy, index ZSTD_DUBT_UNSORTED_MARK==1 means "unsorted".
It could be confused for a real successor at index "1", if sorted as larger than its predecessor.
It's not a big deal though : candidate will just be sorted again.
Additionally, candidate position 1 will be lost.
But candidate 1 cannot hide a large tree of candidates, so it's a minimal loss.
The benefit is that ZSTD_DUBT_UNSORTED_MARK cannot be mishandled after table reuse with a different strategy.
This constant is required by ZSTD_compressBlock_btlazy2() and ZSTD_reduceTable_internal() */


# -
# Context memory management
# typedef enum
# typedef enum

@dataclass  # was a struct
class ZSTD_prefixDict_s:
    self.dict: "void" = None
    self.dictSize: "size_t" = None
    self.dictContentType: "ZSTD_dictContentType_e" = None

# typedef struct  (no idea what this block is)
if True:
    dictBuffer: "void" = None
    void const* dict
    dictSize: "size_t" = None
    dictContentType: "ZSTD_dictContentType_e" = None
    cdict: "ZSTD_CDict" = None

# typedef struct  (no idea what this block is)
if True:
    CTable = [None] * HUF_CTABLE_SIZE_ST(255)  # was HUF_CElt[HUF_CTABLE_SIZE_ST(255)]
    repeatMode: "HUF_repeat" = None

# typedef struct  (no idea what this block is)
if True:
    offcodeCTable = [None] * FSE_CTABLE_SIZE_U32(OffFSELog, MaxOff)  # was FSE_CTable[FSE_CTABLE_SIZE_U32(OffFSELog, MaxOff)]
    matchlengthCTable = [None] * FSE_CTABLE_SIZE_U32(MLFSELog, MaxML)  # was FSE_CTable[FSE_CTABLE_SIZE_U32(MLFSELog, MaxML)]
    litlengthCTable = [None] * FSE_CTABLE_SIZE_U32(LLFSELog, MaxLL)  # was FSE_CTable[FSE_CTABLE_SIZE_U32(LLFSELog, MaxLL)]
    offcode_repeatMode: "FSE_repeat" = None
    matchlength_repeatMode: "FSE_repeat" = None
    litlength_repeatMode: "FSE_repeat" = None

# typedef struct  (no idea what this block is)
if True:
    huf: "ZSTD_hufCTables_t" = None
    fse: "ZSTD_fseCTables_t" = None

#
# Sequences *
@dataclass  # was a struct
class SeqDef_s:
    self.offBase: "U32" = None
    /* offBase == Offset + ZSTD_REP_NUM, or repcode 1,2,3 */
    self.litLength: "U16" = None
    self.mlBase: "U16" = None
    /* mlBase == matchLength - MINMATCH */

# Controls whether seqStore has a single "long" litLength or matchLength. See SeqStore_t.
# typedef enum  (no idea what this block is)
if True:
    ZSTD_llt_none = 0, /* no longLengthType */
    ZSTD_llt_literalLength = 1, /* represents a long literal */
    ZSTD_llt_matchLength = 2 /* represents a long match */

# typedef struct  (no idea what this block is)
if True:
    sequencesStart: "SeqDef" = None
    sequences: "SeqDef" = None
    /* ptr to end of sequences */
    litStart: "BYTE" = None
    lit: "BYTE" = None
    /* ptr to end of literals */
    llCode: "BYTE" = None
    mlCode: "BYTE" = None
    ofCode: "BYTE" = None
    maxNbSeq: "size_t" = None
    maxNbLit: "size_t" = None

    # longLengthPos and longLengthType to allow us to represent either a single litLength or matchLength
    # in the seqStore that has a value larger than U16 (if it exists). To do so, we increment
    # the existing value of the litLength or matchLength by 0x10000.
    longLengthType: "ZSTD_longLengthType_e" = None
    longLengthPos: "U32" = None
    /* Index of the sequence to apply long length modification to */

# typedef struct  (no idea what this block is)
if True:
    litLength: "U32" = None
    matchLength: "U32" = None

#
# Returns the ZSTD_SequenceLength for the given sequences. It handles the decoding of long sequences
# indicated by longLengthPos and longLengthType, and adds MINMATCH back to matchLength.
def ZSTD_getSequenceLength(seqStore, seq) -> "MEM_STATIC ZSTD_SequenceLength":
    seqLen: "ZSTD_SequenceLength" = None
    seqLen.litLength = seq.litLength
    seqLen.matchLength = seq.mlBase + MINMATCH
    if seqStore.longLengthPos == (seq - seqStore.sequencesStart):
        if seqStore.longLengthType == ZSTD_llt_literalLength:
            seqLen.litLength += 0x10000
        if seqStore.longLengthType == ZSTD_llt_matchLength:
            seqLen.matchLength += 0x10000
    return seqLen

const SeqStore_t* ZSTD_getSeqStore(const ZSTD_CCtx* ctx); /* compress & dictBuilder */
int ZSTD_seqToCodes(const SeqStore_t* seqStorePtr); /* compress, dictBuilder, decodeCorpus (shouldn't get its definition from here) */
# Derives the half-open sequence range [startIdx, endIdx).
def ZSTD_deriveSeqStoreChunk(resultSeqStore, originalSeqStore, startIdx, endIdx) -> None: ...


#
# Entropy buffer statistics structs and funcs *
# ZSTD_hufCTablesMetadata_t :
# Stores Literals Block Type for a super-block in hType, and
# huffman tree description in hufDesBuffer.
# hufDesSize refers to the size of huffman tree description in bytes.
# This metadata is populated in ZSTD_buildBlockEntropyStats_literals()
# typedef struct  (no idea what this block is)
if True:
    hType: "SymbolEncodingType_e" = None
    hufDesBuffer = [None] * ZSTD_MAX_HUF_HEADER_SIZE  # was BYTE[ZSTD_MAX_HUF_HEADER_SIZE]
    hufDesSize: "size_t" = None

# ZSTD_fseCTablesMetadata_t :
# Stores symbol compression modes for a super-block in {ll, ol, ml}Type, and
# fse tables in fseTablesBuffer.
# fseTablesSize refers to the size of fse tables in bytes.
# This metadata is populated in ZSTD_buildBlockEntropyStats_sequences()
# typedef struct  (no idea what this block is)
if True:
    llType: "SymbolEncodingType_e" = None
    ofType: "SymbolEncodingType_e" = None
    mlType: "SymbolEncodingType_e" = None
    fseTablesBuffer = [None] * ZSTD_MAX_FSE_HEADERS_SIZE  # was BYTE[ZSTD_MAX_FSE_HEADERS_SIZE]
    fseTablesSize: "size_t" = None
    size_t lastCountSize; /* This is to account for bug in 1.3.4. More detail in ZSTD_entropyCompressSeqStore_internal() */

# typedef struct  (no idea what this block is)
if True:
    hufMetadata: "ZSTD_hufCTablesMetadata_t" = None
    fseMetadata: "ZSTD_fseCTablesMetadata_t" = None

# ZSTD_buildBlockEntropyStats() :
# Builds entropy for the block.
# @return : 0 on success or error code
def ZSTD_buildBlockEntropyStats(seqStorePtr, prevEntropy, nextEntropy, cctxParams, entropyMetadata, workspace, wkspSize) -> "size_t": ...

#
# Compression internals structs *

# typedef struct  (no idea what this block is)
if True:
    U32 off; /* Offset sumtype code for the match, using ZSTD_storeSeq() format */
    len: "U32" = None
    /* Raw length of match */

# typedef struct  (no idea what this block is)
if True:
    offset: "U32" = None
    /* Offset of sequence */
    litLength: "U32" = None
    /* Length of literals prior to match */
    matchLength: "U32" = None
    /* Raw length of match */

# typedef struct  (no idea what this block is)
if True:
    seq: "rawSeq" = None
    /* The start of the sequences */
    pos: "size_t" = None
    /* The index in seq where reading stopped. pos <= size. */
    posInSequence: "size_t" = None
    /* The position within the sequence at seq[pos] where reading
    stopped. posInSequence <= seq[pos].litLength + seq[pos].matchLength */
    size: "size_t" = None
    /* The number of sequences. <= capacity. */
    capacity: "size_t" = None
    /* The capacity starting from `seq` pointer */

UNUSED_ATTR static const RawSeqStore_t kNullRawSeqStore = [None, 0, 0, 0, 0]

# typedef struct  (no idea what this block is)
if True:
    price: "int" = None
    /* price from beginning of segment to self position */
    off: "U32" = None
    /* offset of previous match */
    mlen: "U32" = None
    /* length of previous match */
    litlen: "U32" = None
    /* nb of literals since previous match */
    rep = [None] * ZSTD_REP_NUM  # was U32[ZSTD_REP_NUM]
    /* offset history after previous match */

# typedef enum

ZSTD_OPT_SIZE = (ZSTD_OPT_NUM+3)
# typedef struct  (no idea what this block is)
if True:
    # All tables are allocated inside cctx->workspace by ZSTD_resetCCtx_internal()
    litFreq: "unsigned" = None
    /* table of literals statistics, of size 256 */
    unsigned* litLengthFreq; /* table of litLength statistics, of size (MaxLL+1) */
    unsigned* matchLengthFreq; /* table of matchLength statistics, of size (MaxML+1) */
    unsigned* offCodeFreq; /* table of offCode statistics, of size (MaxOff+1) */
    matchTable: "ZSTD_match_t" = None
    /* list of found matches, of size ZSTD_OPT_SIZE */
    priceTable: "ZSTD_optimal_t" = None
    /* All positions tracked by optimal parser, of size ZSTD_OPT_SIZE */

    litSum: "U32" = None
    /* nb of literals */
    litLengthSum: "U32" = None
    /* nb of litLength codes */
    matchLengthSum: "U32" = None
    /* nb of matchLength codes */
    offCodeSum: "U32" = None
    /* nb of offset codes */
    U32 litSumBasePrice; /* to compare to log2(litfreq) */
    U32 litLengthSumBasePrice; /* to compare to log2(llfreq) */
    U32 matchLengthSumBasePrice;/* to compare to log2(mlfreq) */
    U32 offCodeSumBasePrice; /* to compare to log2(offreq) */
    priceType: "ZSTD_OptPrice_e" = None
    /* prices can be determined dynamically, or follow a pre-defined cost structure */
    symbolCosts: "ZSTD_entropyCTables_t" = None
    /* pre-calculated dictionary statistics */
    literalCompressionMode: "ZSTD_ParamSwitch_e" = None

# typedef struct  (no idea what this block is)
if True:
    entropy: "ZSTD_entropyCTables_t" = None
    rep = [None] * ZSTD_REP_NUM  # was U32[ZSTD_REP_NUM]

# typedef struct  (no idea what this block is)
if True:
    BYTE const* nextSrc
    /* next block here to continue on current prefix */
    BYTE const* base
    /* All regular indexes relative to self position */
    BYTE const* dictBase
    /* extDict indexes relative to self position */
    dictLimit: "U32" = None
    /* below that point, need extDict */
    lowLimit: "U32" = None
    /* below that point, no more valid data */
    nbOverflowCorrections: "U32" = None
    /* Number of times overflow correction has run since
    * ZSTD_window_init(). Useful for debugging coredumps
    * and for ZSTD_WINDOW_OVERFLOW_CORRECT_FREQUENTLY.
    */

ZSTD_WINDOW_START_INDEX = 2

ZSTD_MatchState_t = struct ZSTD_MatchState_t

ZSTD_ROW_HASH_CACHE_SIZE = 8 /* Size of prefetching hash cache for row-based matchfinder */

@dataclass  # was a struct
class ZSTD_MatchState_t:
    self.window: "ZSTD_window_t" = None
    /* State for window round buffer management */
    self.loadedDictEnd: "U32" = None
    /* index of end of dictionary, within context's referential.
    * When loadedDictEnd != 0, a dictionary is in use, and still valid.
    * This relies on a mechanism to set loadedDictEnd=0 when dictionary is no longer within distance.
    * Such mechanism is provided within ZSTD_window_enforceMaxDist() and ZSTD_checkDictValidity().
    * When dict referential is copied into active context (i.e. not attached),
    * loadedDictEnd == dictSize, since referential starts from zero.
    */
    self.nextToUpdate: "U32" = None
    /* index from which to continue table update */
    self.hashLog3: "U32" = None
    /* dispatch table for matches of len==3 : larger == faster, more memory */

    self.rowHashLog: "U32" = None
    /* For row-based matchfinder: Hashlog based on nb of rows in the hashTable.*/
    self.tagTable: "BYTE" = None
    /* For row-based matchFinder: A row-based table containing the hashes and head index. */
    self.hashCache = [None] * ZSTD_ROW_HASH_CACHE_SIZE  # was U32[ZSTD_ROW_HASH_CACHE_SIZE]
    /* For row-based matchFinder: a cache of hashes to improve speed */
    self.hashSalt: "U64" = None
    /* For row-based matchFinder: salts the hash for reuse of tag table */
    self.hashSaltEntropy: "U32" = None
    /* For row-based matchFinder: collects entropy for salt generation */

    self.hashTable: "U32" = None
    self.hashTable3: "U32" = None
    self.chainTable: "U32" = None

    self.forceNonContiguous: "int" = None
    /* Non-zero if we should force non-contiguous load for the next window update. */

    self.dedicatedDictSearch: "int" = None
    /* Indicates whether self matchState is using the
    * dedicated dictionary search structure.
    */
    self.opt: "optState_t" = None
    /* optimal parser state */
    self.dictMatchState: "ZSTD_MatchState_t" = None
    self.cParams: "ZSTD_compressionParameters" = None
    self.ldmSeqStore: "RawSeqStore_t" = None

    # Controls prefetching in some dictMatchState matchfinders.
    # This behavior is controlled from the cctx ms.
    # This parameter has no effect in the cdict ms.
    self.prefetchCDictTables: "int" = None

    # When == 0, lazy match finders insert every position.
    # When != 0, lazy match finders only insert positions they search.
    # This allows them to skip much faster over incompressible data,
    # at a small cost to compression ratio.
    self.lazySkipping: "int" = None

# typedef struct  (no idea what this block is)
if True:
    prevCBlock: "ZSTD_compressedBlockState_t" = None
    nextCBlock: "ZSTD_compressedBlockState_t" = None
    matchState: "ZSTD_MatchState_t" = None

# typedef struct  (no idea what this block is)
if True:
    offset: "U32" = None
    checksum: "U32" = None

# typedef struct  (no idea what this block is)
if True:
    BYTE const* split
    hash: "U32" = None
    checksum: "U32" = None
    bucket: "ldmEntry_t" = None

LDM_BATCH_SIZE = 64

# typedef struct  (no idea what this block is)
if True:
    window: "ZSTD_window_t" = None
    /* State for the window round buffer management */
    hashTable: "ldmEntry_t" = None
    loadedDictEnd: "U32" = None
    bucketOffsets: "BYTE" = None
    /* Next position in bucket to insert entry */
    splitIndices = [None] * LDM_BATCH_SIZE  # was size_t[LDM_BATCH_SIZE]
    matchCandidates = [None] * LDM_BATCH_SIZE  # was ldmMatchCandidate_t[LDM_BATCH_SIZE]

# typedef struct  (no idea what this block is)
if True:
    enableLdm: "ZSTD_ParamSwitch_e" = None
    /* ZSTD_ps_enable to enable LDM. ZSTD_ps_auto by default */
    hashLog: "U32" = None
    /* Log size of hashTable */
    bucketSizeLog: "U32" = None
    /* Log bucket size for collision resolution, at most 8 */
    minMatchLength: "U32" = None
    /* Minimum match length */
    hashRateLog: "U32" = None
    /* Log number of entries to skip */
    windowLog: "U32" = None
    /* Window log for the LDM */

# typedef struct  (no idea what this block is)
if True:
    collectSequences: "int" = None
    seqStart: "ZSTD_Sequence" = None
    seqIndex: "size_t" = None
    maxSequences: "size_t" = None

@dataclass  # was a struct
class ZSTD_CCtx_params_s:
    self.format: "ZSTD_format_e" = None
    self.cParams: "ZSTD_compressionParameters" = None
    self.fParams: "ZSTD_frameParameters" = None

    self.compressionLevel: "int" = None
    self.forceWindow: "int" = None
    /* force back-references to respect limit of
    * 1<<wLog, even for dictionary */
    self.targetCBlockSize: "size_t" = None
    /* Tries to fit compressed block size to be around targetCBlockSize.
    * No target when targetCBlockSize == 0.
    * There is no guarantee on compressed block size */
    self.srcSizeHint: "int" = None
    /* User's best guess of source size.
    * Hint is not valid when srcSizeHint == 0.
    * There is no guarantee that hint is close to actual source size */

    self.attachDictPref: "ZSTD_dictAttachPref_e" = None
    self.literalCompressionMode: "ZSTD_ParamSwitch_e" = None

    # Multithreading: used to pass parameters to mtctx
    self.nbWorkers: "int" = None
    self.jobSize: "size_t" = None
    self.overlapLog: "int" = None
    self.rsyncable: "int" = None

    # Long distance matching parameters
    self.ldmParams: "ldmParams_t" = None

    # Dedicated dict search algorithm trigger
    self.enableDedicatedDictSearch: "int" = None

    # Input/output buffer modes
    self.inBufferMode: "ZSTD_bufferMode_e" = None
    self.outBufferMode: "ZSTD_bufferMode_e" = None

    # Sequence compression API
    self.blockDelimiters: "ZSTD_SequenceFormat_e" = None
    self.validateSequences: "int" = None

    # Block splitting
    # @postBlockSplitter executes split analysis after sequences are produced,
    # it's more accurate but consumes more resources.
    # @preBlockSplitter_level splits before knowing sequences,
    # it's more approximative but also cheaper.
    # Valid @preBlockSplitter_level values range from 0 to 6 (included).
    # 0 means auto, 1 means do not split,
    # then levels are sorted in increasing cpu budget, from 2 (fastest) to 6 (slowest).
    # Highest @preBlockSplitter_level combines well with @postBlockSplitter.
    self.postBlockSplitter: "ZSTD_ParamSwitch_e" = None
    self.preBlockSplitter_level: "int" = None

    # Adjust the max block size
    self.maxBlockSize: "size_t" = None

    # Param for deciding whether to use row-based matchfinder
    self.useRowMatchFinder: "ZSTD_ParamSwitch_e" = None

    # Always load a dictionary in ext-dict mode (not prefix mode)?
    self.deterministicRefPrefix: "int" = None

    # Internal use, for createCCtxParams() and freeCCtxParams() only
    self.customMem: "ZSTD_customMem" = None

    # Controls prefetching in some dictMatchState matchfinders
    self.prefetchCDictTables: "ZSTD_ParamSwitch_e" = None

    # Controls whether zstd will fall back to an internal matchfinder
    # if the external matchfinder returns an error code.
    self.enableMatchFinderFallback: "int" = None

    # Parameters for the external sequence producer API.
    # Users set these parameters through ZSTD_registerSequenceProducer().
    # It is not possible to set these parameters individually through the public API.
    self.extSeqProdState: "void" = None
    self.extSeqProdFunc: "ZSTD_sequenceProducer_F" = None

    # Controls repcode search in external sequence parsing
    self.searchForExternalRepcodes: "ZSTD_ParamSwitch_e" = None
/* typedef'd to ZSTD_CCtx_params within "zstd.h" */

COMPRESS_SEQUENCES_WORKSPACE_SIZE = (len(unsigned) * (MaxSeq + 2))
ENTROPY_WORKSPACE_SIZE = (HUF_WORKSPACE_SIZE + COMPRESS_SEQUENCES_WORKSPACE_SIZE)
TMP_WORKSPACE_SIZE = (MAX(ENTROPY_WORKSPACE_SIZE, ZSTD_SLIPBLOCK_WORKSPACESIZE))

#
# Indicates whether this compression proceeds directly from user-provided
# source buffer to user-provided destination buffer (ZSTDb_not_buffered), or
# whether the context needs to buffer the input/output (ZSTDb_buffered).
# typedef enum  (no idea what this block is)
if True:
    ZSTDb_not_buffered,
    ZSTDb_buffered

#
# Struct that contains all elements of block splitter that should be allocated
# in a wksp.
ZSTD_MAX_NB_BLOCK_SPLITS = 196
# typedef struct  (no idea what this block is)
if True:
    fullSeqStoreChunk: "SeqStore_t" = None
    firstHalfSeqStore: "SeqStore_t" = None
    secondHalfSeqStore: "SeqStore_t" = None
    currSeqStore: "SeqStore_t" = None
    nextSeqStore: "SeqStore_t" = None

    partitions = [None] * ZSTD_MAX_NB_BLOCK_SPLITS + 1  # was U32[ZSTD_MAX_NB_BLOCK_SPLITS + 1]
    /* splits, followed by the end of the block */
    entropyMetadata: "ZSTD_entropyCTablesMetadata_t" = None

@dataclass  # was a struct
class ZSTD_CCtx_s:
    self.stage: "ZSTD_compressionStage_e" = None
    int cParamsChanged; /* == 1 if cParams(except wlog) or compression level are changed in requestedParams. Triggers transmission of params to ZSTDMT (if available) then reset to 0. */
    # #if DYNAMIC_BMI2
    self.bmi2: "int" = None
    /* == 1 if the CPU supports BMI2 and 0 otherwise when CPU state
    * is cached per context. Never read self directly: use ZSTD_CCtx_get_bmi2(),
    * which also handles builds
    * where cached CPU state is not used. */
    # #endif
    self.requestedParams: "ZSTD_CCtx_params" = None
    self.appliedParams: "ZSTD_CCtx_params" = None
    self.simpleApiParams: "ZSTD_CCtx_params" = None
    /* Param storage used by the simple API - not sticky. Must only be used in top-level simple API functions for storage. */
    self.dictID: "U32" = None
    self.dictContentSize: "size_t" = None

    self.workspace: "ZSTD_cwksp" = None
    /* manages buffer for dynamic allocations */
    self.blockSizeMax: "size_t" = None
    unsigned long long pledgedSrcSizePlusOne; /* self way, 0 (default) == unknown */
    unsigned long long consumedSrcSize
    unsigned long long producedCSize
    self.xxhState: "XXH64_state_t" = None
    self.customMem: "ZSTD_customMem" = None
    self.pool: "ZSTD_threadPool" = None
    self.staticSize: "size_t" = None
    self.seqCollector: "SeqCollector" = None
    self.isFirstBlock: "int" = None
    self.initialized: "int" = None

    self.seqStore: "SeqStore_t" = None
    /* sequences storage ptrs */
    self.ldmState: "ldmState_t" = None
    /* long distance matching state */
    self.ldmSequences: "rawSeq" = None
    /* Storage for the ldm output sequences */
    self.maxNbLdmSequences: "size_t" = None
    self.externSeqStore: "RawSeqStore_t" = None
    /* Mutable reference to external sequences */
    self.blockState: "ZSTD_blockState_t" = None
    self.tmpWorkspace: "void" = None
    /* used as substitute of stack space - must be aligned for S64 type */
    self.tmpWkspSize: "size_t" = None

    # Whether we are streaming or not
    self.bufferedPolicy: "ZSTD_buffered_policy_e" = None

    # streaming
    self.inBuff: "char" = None
    self.inBuffSize: "size_t" = None
    self.inToCompress: "size_t" = None
    self.inBuffPos: "size_t" = None
    self.inBuffTarget: "size_t" = None
    self.outBuff: "char" = None
    self.outBuffSize: "size_t" = None
    self.outBuffContentSize: "size_t" = None
    self.outBuffFlushedSize: "size_t" = None
    self.streamStage: "ZSTD_cStreamStage" = None
    self.frameEnded: "U32" = None

    # Stable in/out buffer verification
    self.expectedInBuffer: "ZSTD_inBuffer" = None
    self.stableIn_notConsumed: "size_t" = None
    /* nb bytes within stable input buffer that are said to be consumed but are not */
    self.expectedOutBufferSize: "size_t" = None

    # Dictionary
    self.localDict: "ZSTD_localDict" = None
    self.cdict: "ZSTD_CDict" = None
    self.prefixDict: "ZSTD_prefixDict" = None
    /* single-usage dictionary */

    # Multi-threading
    # #ifdef ZSTD_MULTITHREAD
    self.mtctx: "ZSTDMT_CCtx" = None
    # #endif

    # Tracing
    # #if ZSTD_TRACE
    self.traceCtx: "ZSTD_TraceCtx" = None
    # #endif

    # Workspace for block splitter
    self.blockSplitCtx: "ZSTD_blockSplitCtx" = None

    # Buffer for output from external sequence producer
    self.extSeqBuf: "ZSTD_Sequence" = None
    self.extSeqBufCapacity: "size_t" = None

#
# @returns the cached per-context BMI2 dispatch hint, or 0 when the build does
# not use cached CPU state.
#
# Beware: this is *not* a "does the CPU support BMI2" test. When BMI2 is enabled
# at compile time, DYNAMIC_BMI2 is 0: the whole library is already compiled with
# BMI2, no separate variant exists, and this returns 0 even though the CPU does
# support BMI2. Only use the result as a dispatch hint passed to a lower-level
# BMI2/default selector. Integrations may ignore the cached hint and consult
# their own CPU-feature policy at that selector.
def ZSTD_CCtx_get_bmi2(cctx) -> "MEM_STATIC int":
    # #if DYNAMIC_BMI2
    return cctx.bmi2
    # #else
    cctx
    return 0
    # #endif

# typedef enum
# typedef enum

# typedef enum  (no idea what this block is)
if True:
    ZSTD_noDict = 0,
    ZSTD_extDict = 1,
    ZSTD_dictMatchState = 2,
    ZSTD_dedicatedDictSearch = 3

# typedef enum  (no idea what this block is)
if True:
    ZSTD_cpm_noAttachDict = 0, /* Compression with ZSTD_noDict or ZSTD_extDict.
    * In self mode we use both the srcSize and the dictSize
    * when selecting and adjusting parameters.
    */
    ZSTD_cpm_attachDict = 1, /* Compression with ZSTD_dictMatchState or ZSTD_dedicatedDictSearch.
    * In self mode we only take the srcSize into account when selecting
    * and adjusting parameters.
    */
    ZSTD_cpm_createCDict = 2, /* Creating a CDict.
    * In self mode we take both the source size and the dictionary size
    * into account when selecting and adjusting the parameters.
    */
    ZSTD_cpm_unknown = 3 /* ZSTD_getCParams, ZSTD_getParams, ZSTD_adjustParams.
    * We don't know what these parameters are for. We default to the legacy
    * behavior of taking both the source size and the dict size into account
    * when selecting and adjusting parameters.
    */

# typedef size_t (*ZSTD_BlockCompressor_f) ( ZSTD_MatchState_t* bs, SeqStore_t* seqStore, U32 rep[ZSTD_REP_NUM], void const* src, size_t srcSize)
def ZSTD_selectBlockCompressor(strat, rowMatchfinderMode, dictMode) -> "ZSTD_BlockCompressor_f": ...


def ZSTD_LLcode(litLength) -> "MEM_STATIC U32":
    LL_Code = [ 0, 1, 2, 3, 4, 5, 6, 7,
    8, 9, 10, 11, 12, 13, 14, 15,
    16, 16, 17, 17, 18, 18, 19, 19,
    20, 20, 20, 20, 21, 21, 21, 21,
    22, 22, 22, 22, 22, 22, 22, 22,
    23, 23, 23, 23, 23, 23, 23, 23,
    24, 24, 24, 24, 24, 24, 24, 24,
    24, 24, 24, 24, 24, 24, 24, 24 }
    LL_deltaCode = 19
    return (litLength > 63) ? ZSTD_highbit32(litLength) + LL_deltaCode : LL_Code[litLength]

# ZSTD_MLcode() :
# note : mlBase = matchLength - MINMATCH;
# because it's the format it's stored in seqStore->sequences
def ZSTD_MLcode(mlBase) -> "MEM_STATIC U32":
    ML_Code = [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15,
    16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31,
    32, 32, 33, 33, 34, 34, 35, 35, 36, 36, 36, 36, 37, 37, 37, 37,
    38, 38, 38, 38, 38, 38, 38, 38, 39, 39, 39, 39, 39, 39, 39, 39,
    40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40,
    41, 41, 41, 41, 41, 41, 41, 41, 41, 41, 41, 41, 41, 41, 41, 41,
    42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42,
    42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42 }
    ML_deltaCode = 36
    return (mlBase > 127) ? ZSTD_highbit32(mlBase) + ML_deltaCode : ML_Code[mlBase]

# ZSTD_cParam_withinBounds:
# @return 1 if value is within cParam bounds,
# 0 otherwise
def ZSTD_cParam_withinBounds(cParam, value) -> "MEM_STATIC int":
    ZSTD_bounds const bounds = ZSTD_cParam_getBounds(cParam)
    if ZSTD_isError(bounds.error):
        return 0
    if value < bounds.lowerBound:
        return 0
    if value > bounds.upperBound:
        return 0
    return 1

# ZSTD_selectAddr:
# @return index >= lowLimit ? candidate : backup,
# tries to force branchless codegen.
MEM_STATIC const BYTE*
def ZSTD_selectAddr(index, lowLimit, candidate, backup):
    # #if defined(__GNUC__) && defined(__x86_64__)
    __asm__ ( "cmp %1, %2\n" "cmova %3, %0\n" : "+r"(candidate) : "r"(index), "r"(lowLimit), "r"(backup) )
    return candidate
    # #else
    return index >= lowLimit ? candidate : backup
    # #endif

# ZSTD_noCompressBlock() :
# Writes uncompressed block to dst buffer from given src.
# Returns the size of the block
size_t: "MEM_STATIC" = None
def ZSTD_noCompressBlock(dst, dstCapacity, src, srcSize, lastBlock):
    U32 const cBlockHeader24 = lastBlock + ((bt_raw)<<1) + (srcSize << 3)
    DEBUGLOG(5, "ZSTD_noCompressBlock (srcSize=%zu, dstCapacity=%zu)", srcSize, dstCapacity)
    RETURN_ERROR_IF(srcSize + ZSTD_blockHeaderSize > dstCapacity, dstSize_tooSmall, "dst buf too small for uncompressed block")
    MEM_writeLE24(dst, cBlockHeader24)
    ZSTD_memcpy(dst + ZSTD_blockHeaderSize, src, srcSize)
    return ZSTD_blockHeaderSize + srcSize

size_t: "MEM_STATIC" = None
def ZSTD_rleCompressBlock(dst, dstCapacity, src, srcSize, lastBlock):
    BYTE* const op = dst
    U32 const cBlockHeader = lastBlock + ((bt_rle)<<1) + (srcSize << 3)
    RETURN_ERROR_IF(dstCapacity < 4, dstSize_tooSmall, "")
    MEM_writeLE24(op, cBlockHeader)
    op[3] = src
    return 4


# ZSTD_minGain() :
# minimum compression required
# to generate a compress block or a compressed literals section.
# note : use same formula for both situations
def ZSTD_minGain(srcSize, strat) -> "MEM_STATIC size_t":
    U32 const minlog = (strat>=ZSTD_btultra) ? (strat) - 1 : 6
    ZSTD_STATIC_ASSERT(ZSTD_btultra == 8)
    assert(ZSTD_cParam_withinBounds(ZSTD_c_strategy, strat))
    return (srcSize >> minlog) + 2

def ZSTD_literalsCompressionIsDisabled(cctxParams) -> "MEM_STATIC int":
    match cctxParams.literalCompressionMode:
        case ZSTD_ps_enable:
            return 0
        case ZSTD_ps_disable:
            return 1
        case _:
            assert(0 /* impossible: pre-validated */)
        ZSTD_FALLTHROUGH
        case ZSTD_ps_auto:
            return (cctxParams.cParams.strategy == ZSTD_fast) and (cctxParams.cParams.targetLength > 0)

# ! ZSTD_safecopyLiterals() :
# memcpy() function that won't read beyond more than WILDCOPY_OVERLENGTH bytes past ilimit_w.
# Only called when the sequence ends past ilimit_w, so it only needs to be optimized for single
# large copies.
void: "static" = None
def ZSTD_safecopyLiterals(op, ip, iend, ilimit_w):
    assert(iend > ilimit_w)
    if ip <= ilimit_w:
        ZSTD_wildcopy(op, ip, (ilimit_w - ip), ZSTD_no_overlap)
        op += ilimit_w - ip
        ip = ilimit_w
    while ip < iend:
        *op += 1 = *ip += 1


REPCODE1_TO_OFFBASE = REPCODE_TO_OFFBASE(1)
REPCODE2_TO_OFFBASE = REPCODE_TO_OFFBASE(2)
REPCODE3_TO_OFFBASE = REPCODE_TO_OFFBASE(3)
REPCODE_TO_OFFBASE = lambda r: (assert((r)>=1), assert((r)<=ZSTD_REP_NUM), (r)) /* accepts IDs 1,2,3 */
OFFSET_TO_OFFBASE = lambda o: (assert((o)>0), o + ZSTD_REP_NUM)
OFFBASE_IS_OFFSET = lambda o: ((o) > ZSTD_REP_NUM)
OFFBASE_IS_REPCODE = lambda o: ( 1 <= (o) and (o) <= ZSTD_REP_NUM)
OFFBASE_TO_OFFSET = lambda o: (assert(OFFBASE_IS_OFFSET(o)), (o) - ZSTD_REP_NUM)
OFFBASE_TO_REPCODE = lambda o: (assert(OFFBASE_IS_REPCODE(o)), (o)) /* returns ID 1,2,3 */

# ! ZSTD_storeSeqOnly() :
# Store a sequence (litlen, litPtr, offBase and matchLength) into SeqStore_t.
# Literals themselves are not copied, but @litPtr is updated.
# @offBase : Users should employ macros REPCODE_TO_OFFBASE() and OFFSET_TO_OFFBASE().
# @matchLength : must be >= MINMATCH
HINT_INLINE UNUSED_ATTR void
def ZSTD_storeSeqOnly(seqStorePtr, litLength, offBase, matchLength):
    assert((seqStorePtr.sequences - seqStorePtr.sequencesStart) < seqStorePtr.maxNbSeq)

    # literal Length
    assert(litLength <= ZSTD_BLOCKSIZE_MAX)
    if UNLIKELY(litLength>0xFFFF):
        assert(seqStorePtr.longLengthType == ZSTD_llt_none); /* there can only be a single long length */
        seqStorePtr.longLengthType = ZSTD_llt_literalLength
        seqStorePtr.longLengthPos = (seqStorePtr.sequences - seqStorePtr.sequencesStart)
    seqStorePtr.sequences[0].litLength = litLength

    # match offset
    seqStorePtr.sequences[0].offBase = offBase

    # match Length
    assert(matchLength <= ZSTD_BLOCKSIZE_MAX)
    assert(matchLength >= MINMATCH)
    { size_t const mlBase = matchLength - MINMATCH
    if UNLIKELY(mlBase>0xFFFF):
        assert(seqStorePtr.longLengthType == ZSTD_llt_none); /* there can only be a single long length */
        seqStorePtr.longLengthType = ZSTD_llt_matchLength
        seqStorePtr.longLengthPos = (seqStorePtr.sequences - seqStorePtr.sequencesStart)
    seqStorePtr.sequences[0].mlBase = mlBase

seqStorePtr.sequences += 1

# ! ZSTD_storeSeq() :
# Store a sequence (litlen, litPtr, offBase and matchLength) into SeqStore_t.
# @offBase : Users should employ macros REPCODE_TO_OFFBASE() and OFFSET_TO_OFFBASE().
# @matchLength : must be >= MINMATCH
# Allowed to over-read literals up to litLimit.
HINT_INLINE UNUSED_ATTR void
def ZSTD_storeSeq(seqStorePtr, litLength, literals, litLimit, offBase, matchLength):
    BYTE const* const litLimit_w = litLimit - WILDCOPY_OVERLENGTH
    BYTE const* const litEnd = literals + litLength
    # #if defined(DEBUGLEVEL) && (DEBUGLEVEL >= 6)
    g_start = None
    if g_start==None:
        g_start = literals
        /* note : index only works for compression within a single segment */
    { U32 const pos = (literals - g_start)
    DEBUGLOG(6, "Cpos%7u :%3u literals, match%4u bytes at offBase%7u", pos, litLength, matchLength, offBase)
# #endif
assert((seqStorePtr.sequences - seqStorePtr.sequencesStart) < seqStorePtr.maxNbSeq)
# copy Literals
assert(seqStorePtr.maxNbLit <= 128 KB)
assert(seqStorePtr.lit + litLength <= seqStorePtr.litStart + seqStorePtr.maxNbLit)
assert(literals + litLength <= litLimit)
if litEnd <= litLimit_w:
    # Common case we can use wildcopy.
    # First copy 16 bytes, because literals are likely short.
    ZSTD_STATIC_ASSERT(WILDCOPY_OVERLENGTH >= 16)
    ZSTD_copy16(seqStorePtr.lit, literals)
    if litLength > 16:
        ZSTD_wildcopy(seqStorePtr.lit+16, literals+16, litLength-16, ZSTD_no_overlap)
else:
    ZSTD_safecopyLiterals(seqStorePtr.lit, literals, litEnd, litLimit_w)
seqStorePtr.lit += litLength

def ZSTD_storeSeqOnly(seqStorePtr, litLength, offBase, matchLength): ...

# ZSTD_updateRep() :
# updates in-place @rep (array of repeat offsets)
# @offBase : sum-type, using numeric representation of ZSTD_storeSeq()
void: "MEM_STATIC" = None
def ZSTD_updateRep(rep, offBase, ll0):
    if OFFBASE_IS_OFFSET(offBase):
        { /* full offset */
    rep[2] = rep[1]
    rep[1] = rep[0]
    rep[0] = OFFBASE_TO_OFFSET(offBase)
else:
    { /* repcode */
U32 const repCode = OFFBASE_TO_REPCODE(offBase) - 1 + ll0
if repCode > 0:
    { /* note : if repCode==0, no change */
U32 const currentOffset = (repCode==ZSTD_REP_NUM) ? (rep[0] - 1) : rep[repCode]
rep[2] = (repCode >= 2) ? rep[1] : rep[2]
rep[1] = rep[0]
rep[0] = currentOffset
else:
    { /* repCode == 0 */
# nothing to do

@dataclass  # was a struct
class repcodes_s:
    self.rep = [None] * 3  # was U32[3]

Repcodes_t: "MEM_STATIC" = None
def ZSTD_newRep(rep, offBase, ll0):
    newReps: "Repcodes_t" = None
    ZSTD_memcpy(newReps, rep, len(newReps))
    ZSTD_updateRep(newReps.rep, offBase, ll0)
    return newReps


# -
# Match length counter
def ZSTD_count(pIn, pMatch, pInLimit) -> "MEM_STATIC size_t":
    const BYTE* const pStart = pIn
    const BYTE* const pInLoopLimit = pInLimit - (len(size_t)-1)

    if pIn < pInLoopLimit:
        { size_t const diff = MEM_readST(pMatch) ^ MEM_readST(pIn)
        if diff:
            return ZSTD_NbCommonBytes(diff)
            }
        pIn+=len(size_t); pMatch+=len(size_t)
        while pIn < pInLoopLimit:
            size_t const diff = MEM_readST(pMatch) ^ MEM_readST(pIn)
            if not diff:
                pIn+=len(size_t)
                pMatch+=len(size_t)
                continue
            pIn += ZSTD_NbCommonBytes(diff)
            return (pIn - pStart)
    if MEM_64bits() and (pIn<(pInLimit-3)) and (MEM_read32(pMatch) == MEM_read32(pIn)):
        pIn+=4
        pMatch+=4
    if (pIn<(pInLimit-1)) and (MEM_read16(pMatch) == MEM_read16(pIn)):
        pIn+=2
        pMatch+=2
    if (pIn<pInLimit) and (*pMatch == *pIn):
        pIn += 1
    return (pIn - pStart)

# ZSTD_count_2segments() :
# can count match length with `ip` & `match` in 2 different segments.
# convention : on reaching mEnd, match count continue starting from iStart
size_t: "MEM_STATIC" = None
def ZSTD_count_2segments(ip, match, iEnd, mEnd, iStart):
    const BYTE* const vEnd = MIN( ip + (mEnd - match), iEnd)
    size_t const matchLength = ZSTD_count(ip, match, vEnd)
    if match + matchLength != mEnd:
        return matchLength
    DEBUGLOG(7, "ZSTD_count_2segments: found a 2-parts match (current length==%zu)", matchLength)
    DEBUGLOG(7, "distance from match beginning to end dictionary = %i", (mEnd - match))
    DEBUGLOG(7, "distance from current pos to end buffer = %i", (iEnd - ip))
    DEBUGLOG(7, "next byte : ip==%02X, istart==%02X", ip[matchLength], *iStart)
    DEBUGLOG(7, "final match length = %zu", matchLength + ZSTD_count(ip+matchLength, iStart, iEnd))
    return matchLength + ZSTD_count(ip+matchLength, iStart, iEnd)


# -
# Hashes
prime3bytes = 506832829
def ZSTD_hash3(u, h, s) -> "U32":
    assert(h <= 32)
    return (((u << (32-24)) * prime3bytes) ^ s) >> (32-h)
def ZSTD_hash3Ptr(ptr, h) -> "MEM_STATIC size_t":
    return ZSTD_hash3(MEM_readLE32(ptr), h, 0)
def ZSTD_hash3PtrS(ptr, h, s) -> "MEM_STATIC size_t":
    return ZSTD_hash3(MEM_readLE32(ptr), h, s)

prime4bytes = 2654435761
def ZSTD_hash4(u, h, s) -> "U32":
    assert(h <= 32)
    return ((u * prime4bytes) ^ s) >> (32-h)
def ZSTD_hash4Ptr(ptr, h) -> "size_t":
    return ZSTD_hash4(MEM_readLE32(ptr), h, 0)
def ZSTD_hash4PtrS(ptr, h, s) -> "size_t":
    return ZSTD_hash4(MEM_readLE32(ptr), h, s)

prime5bytes = 889523592379
def ZSTD_hash5(u, h, s) -> "size_t":
    assert(h <= 64)
    return ((((u << (64-40)) * prime5bytes) ^ s) >> (64-h))
def ZSTD_hash5Ptr(p, h) -> "size_t":
    return ZSTD_hash5(MEM_readLE64(p), h, 0)
def ZSTD_hash5PtrS(p, h, s) -> "size_t":
    return ZSTD_hash5(MEM_readLE64(p), h, s)

prime6bytes = 227718039650203
def ZSTD_hash6(u, h, s) -> "size_t":
    assert(h <= 64)
    return ((((u << (64-48)) * prime6bytes) ^ s) >> (64-h))
def ZSTD_hash6Ptr(p, h) -> "size_t":
    return ZSTD_hash6(MEM_readLE64(p), h, 0)
def ZSTD_hash6PtrS(p, h, s) -> "size_t":
    return ZSTD_hash6(MEM_readLE64(p), h, s)

prime7bytes = 58295818150454627
def ZSTD_hash7(u, h, s) -> "size_t":
    assert(h <= 64)
    return ((((u << (64-56)) * prime7bytes) ^ s) >> (64-h))
def ZSTD_hash7Ptr(p, h) -> "size_t":
    return ZSTD_hash7(MEM_readLE64(p), h, 0)
def ZSTD_hash7PtrS(p, h, s) -> "size_t":
    return ZSTD_hash7(MEM_readLE64(p), h, s)

prime8bytes = 0xCF1BBCDCB7A56463
def ZSTD_hash8(u, h, s) -> "size_t":
    assert(h <= 64)
    return ((((u) * prime8bytes) ^ s) >> (64-h))
def ZSTD_hash8Ptr(p, h) -> "size_t":
    return ZSTD_hash8(MEM_readLE64(p), h, 0)
def ZSTD_hash8PtrS(p, h, s) -> "size_t":
    return ZSTD_hash8(MEM_readLE64(p), h, s)


FORCE_INLINE_ATTR: "MEM_STATIC" = None
def ZSTD_hashPtr(p, hBits, mls) -> "size_t":
    # Although some of these hashes do support hBits up to 64, some do not.
    # To be on the safe side, always avoid hBits > 32.
    assert(hBits <= 32)

    match mls:
        case _:
            case 4:
                return ZSTD_hash4Ptr(p, hBits)
        case 5:
            return ZSTD_hash5Ptr(p, hBits)
        case 6:
            return ZSTD_hash6Ptr(p, hBits)
        case 7:
            return ZSTD_hash7Ptr(p, hBits)
        case 8:
            return ZSTD_hash8Ptr(p, hBits)

FORCE_INLINE_ATTR: "MEM_STATIC" = None
def ZSTD_hashPtrSalted(p, hBits, mls, hashSalt) -> "size_t":
    # Although some of these hashes do support hBits up to 64, some do not.
    # To be on the safe side, always avoid hBits > 32.
    assert(hBits <= 32)

    match mls:
        case _:
            case 4:
                return ZSTD_hash4PtrS(p, hBits, hashSalt)
        case 5:
            return ZSTD_hash5PtrS(p, hBits, hashSalt)
        case 6:
            return ZSTD_hash6PtrS(p, hBits, hashSalt)
        case 7:
            return ZSTD_hash7PtrS(p, hBits, hashSalt)
        case 8:
            return ZSTD_hash8PtrS(p, hBits, hashSalt)


# ZSTD_ipow() :
# Return base^exponent.
def ZSTD_ipow(base, exponent) -> "U64":
    power = 1
    while exponent:
        if exponent & 1:
            power *= base
        exponent >>= 1
        base *= base
    return power

ZSTD_ROLL_HASH_CHAR_OFFSET = 10

# ZSTD_rollingHash_append() :
# Add the buffer to the hash value.
def ZSTD_rollingHash_append(hash, buf, size) -> "U64":
    BYTE const* istart = (BYTE const*)buf
    pos: "size_t" = None
    for pos in range(0, size):
        hash *= prime8bytes
        hash += istart[pos] + ZSTD_ROLL_HASH_CHAR_OFFSET
    return hash

# ZSTD_rollingHash_compute() :
# Compute the rolling hash value of the buffer.
def ZSTD_rollingHash_compute(buf, size) -> "MEM_STATIC U64":
    return ZSTD_rollingHash_append(0, buf, size)

# ZSTD_rollingHash_primePower() :
# Compute the primePower to be passed to ZSTD_rollingHash_rotate() for a hash
# over a window of length bytes.
def ZSTD_rollingHash_primePower(length) -> "MEM_STATIC U64":
    return ZSTD_ipow(prime8bytes, length - 1)

# ZSTD_rollingHash_rotate() :
# Rotate the rolling hash by one byte.
def ZSTD_rollingHash_rotate(hash, toRemove, toAdd, primePower) -> "MEM_STATIC U64":
    hash -= (toRemove + ZSTD_ROLL_HASH_CHAR_OFFSET) * primePower
    hash *= prime8bytes
    hash += toAdd + ZSTD_ROLL_HASH_CHAR_OFFSET
    return hash

# -
# Round buffer management
# Max @current value allowed:
# In 32-bit mode: we want to avoid crossing the 2 GB limit,
# reducing risks of side effects in case of signed operations on indexes.
# In 64-bit mode: we want to ensure that adding the maximum job size (512 MB)
# doesn't overflow U32 index capacity (4 GB)
ZSTD_CURRENT_MAX = (MEM_64bits() ? 3500 MB : 2000 MB)
# Maximum chunk size before overflow correction needs to be called again
ZSTD_CHUNKSIZE_MAX = True
( ((U32)-1) /* Maximum ending current index */ \ - ZSTD_CURRENT_MAX) /* Maximum beginning lowLimit */

#
# ZSTD_window_clear():
# Clears the window containing the history by simply setting it to empty.
def ZSTD_window_clear(window) -> "MEM_STATIC void":
    size_t const endT = (window.nextSrc - window.base)
    U32 const end = endT

    window.lowLimit = end
    window.dictLimit = end

def ZSTD_window_isEmpty(window) -> "MEM_STATIC U32":
    return window.dictLimit == ZSTD_WINDOW_START_INDEX and
    window.lowLimit == ZSTD_WINDOW_START_INDEX and
    (window.nextSrc - window.base) == ZSTD_WINDOW_START_INDEX

#
# ZSTD_window_hasExtDict():
# Returns non-zero if the window has a non-empty extDict.
def ZSTD_window_hasExtDict(window) -> "MEM_STATIC U32":
    return window.lowLimit < window.dictLimit

#
# ZSTD_matchState_dictMode():
# Inspects the provided matchState and figures out what dictMode should be
# passed to the compressor.
def ZSTD_matchState_dictMode(ms) -> "MEM_STATIC ZSTD_dictMode_e":
    return ZSTD_window_hasExtDict(ms.window) ?
    ZSTD_extDict :
        pass  # TODO(snake): port the rest of this
    ms.dictMatchState != None ?
    (ms.dictMatchState.dedicatedDictSearch ? ZSTD_dedicatedDictSearch : ZSTD_dictMatchState) :
        pass  # TODO(snake): port the rest of this
    ZSTD_noDict

# Defining this macro to non-zero tells zstd to run the overflow correction
# code much more frequently. This is very inefficient, and should only be
# used for tests and fuzzers.
# #ifndef ZSTD_WINDOW_OVERFLOW_CORRECT_FREQUENTLY
# #ifdef FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION
ZSTD_WINDOW_OVERFLOW_CORRECT_FREQUENTLY = 1
# #else
ZSTD_WINDOW_OVERFLOW_CORRECT_FREQUENTLY = 0
# #endif
# #endif

#
# ZSTD_window_canOverflowCorrect():
# Returns non-zero if the indices are large enough for overflow correction
# to work correctly without impacting compression ratio.
def ZSTD_window_canOverflowCorrect(window, cycleLog, maxDist, loadedDictEnd, src) -> "MEM_STATIC U32":
    U32 const cycleSize = 1 << cycleLog
    U32 const curr = ((BYTE const*)src - window.base)
    U32 const minIndexToOverflowCorrect = cycleSize
    + MAX(maxDist, cycleSize)
    + ZSTD_WINDOW_START_INDEX

    # Adjust the min index to backoff the overflow correction frequency,
    # so we don't waste too much CPU in overflow correction. If this
    # computation overflows we don't really care, we just need to make
    # sure it is at least minIndexToOverflowCorrect.
    U32 const adjustment = window.nbOverflowCorrections + 1
    U32 const adjustedIndex = MAX(minIndexToOverflowCorrect * adjustment, minIndexToOverflowCorrect)
    U32 const indexLargeEnough = curr > adjustedIndex

    # Only overflow correct early if the dictionary is invalidated already,
    # so we don't hurt compression ratio.
    U32 const dictionaryInvalidated = curr > maxDist + loadedDictEnd

    return indexLargeEnough and dictionaryInvalidated

#
# ZSTD_window_needOverflowCorrection():
# Returns non-zero if the indices are getting too large and need overflow
# protection.
def ZSTD_window_needOverflowCorrection(window, cycleLog, maxDist, loadedDictEnd, src, srcEnd) -> "MEM_STATIC U32":
    U32 const curr = ((BYTE const*)srcEnd - window.base)
    if ZSTD_WINDOW_OVERFLOW_CORRECT_FREQUENTLY:
        if ZSTD_window_canOverflowCorrect(window, cycleLog, maxDist, loadedDictEnd, src):
            return 1
    return curr > ZSTD_CURRENT_MAX

#
# ZSTD_window_correctOverflow():
# Reduces the indices to protect from index overflow.
# Returns the correction made to the indices, which must be applied to every
# stored index.
#
# The least significant cycleLog bits of the indices must remain the same,
# which may be 0. Every index up to maxDist in the past must be valid.
MEM_STATIC
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_window_correctOverflow(window, cycleLog, maxDist, src) -> "U32":
    # preemptive overflow correction:
    # 1. correction is large enough:
    # lowLimit > (3<<29) ==> current > 3<<29 + 1<<windowLog
    # 1<<windowLog <= newCurrent < 1<<chainLog + 1<<windowLog
    #
    # current - newCurrent
    # > (3<<29 + 1<<windowLog) - (1<<windowLog + 1<<chainLog)
    # > (3<<29) - (1<<chainLog)
    # > (3<<29) - (1<<30)             (NOTE: chainLog <= 30)
    # > 1<<29
    #
    # 2. (ip+ZSTD_CHUNKSIZE_MAX - cctx->base) doesn't overflow:
    # After correction, current is less than (1<<chainLog + 1<<windowLog).
    # In 64-bit mode we are safe, because we have 64-bit ptrdiff_t.
    # In 32-bit mode we are safe, because (chainLog <= 29), so
    # ip+ZSTD_CHUNKSIZE_MAX - cctx->base < 1<<32.
    # 3. (cctx->lowLimit + 1<<windowLog) < 1<<32:
    # windowLog <= 31 ==> 3<<29 + 1<<windowLog < 7<<29 < 1<<32.
    U32 const cycleSize = 1 << cycleLog
    U32 const cycleMask = cycleSize - 1
    U32 const curr = ((BYTE const*)src - window.base)
    U32 const currentCycle = curr & cycleMask
    # Ensure newCurrent - maxDist >= ZSTD_WINDOW_START_INDEX.
    U32 const currentCycleCorrection = currentCycle < ZSTD_WINDOW_START_INDEX
    ? MAX(cycleSize, ZSTD_WINDOW_START_INDEX)
    super().__init__()  # was a C++ initializer list: 0
    U32 const newCurrent = currentCycle
    + currentCycleCorrection
    + MAX(maxDist, cycleSize)
    U32 const correction = curr - newCurrent
    # maxDist must be a power of two so that:
    # (newCurrent & cycleMask) == (curr & cycleMask)
    # This is required to not corrupt the chains / binary tree.
    assert((maxDist & (maxDist - 1)) == 0)
    assert((curr & cycleMask) == (newCurrent & cycleMask))
    assert(curr > newCurrent)
    if not ZSTD_WINDOW_OVERFLOW_CORRECT_FREQUENTLY:
        # Loose bound, should be around 1<<29 (see above)
        assert(correction > 1<<28)

    window.base += correction
    window.dictBase += correction
    if window.lowLimit < correction + ZSTD_WINDOW_START_INDEX:
        window.lowLimit = ZSTD_WINDOW_START_INDEX
    else:
        window.lowLimit -= correction
    if window.dictLimit < correction + ZSTD_WINDOW_START_INDEX:
        window.dictLimit = ZSTD_WINDOW_START_INDEX
    else:
        window.dictLimit -= correction

    # Ensure we can still reference the full window.
    assert(newCurrent >= maxDist)
    assert(newCurrent - maxDist >= ZSTD_WINDOW_START_INDEX)
    # Ensure that lowLimit and dictLimit didn't underflow.
    assert(window.lowLimit <= newCurrent)
    assert(window.dictLimit <= newCurrent)

    window += 1.nbOverflowCorrections

    DEBUGLOG(4, "Correction of 0x%x bytes to lowLimit=0x%x", correction, window.lowLimit)
    return correction

#
# ZSTD_window_enforceMaxDist():
# Updates lowLimit so that:
# (srcEnd - base) - lowLimit == maxDist + loadedDictEnd
#
# It ensures index is valid as long as index >= lowLimit.
# This must be called before a block compression call.
#
# loadedDictEnd is only defined if a dictionary is in use for current compression.
# As the name implies, loadedDictEnd represents the index at end of dictionary.
# The value lies within context's referential, it can be directly compared to blockEndIdx.
#
# If loadedDictEndPtr is NULL, no dictionary is in use, and we use loadedDictEnd == 0.
# If loadedDictEndPtr is not NULL, we set it to zero after updating lowLimit.
# This is because dictionaries are allowed to be referenced fully
# as long as the last byte of the dictionary is in the window.
# Once input has progressed beyond window size, dictionary cannot be referenced anymore.
#
# In normal dict mode, the dictionary lies between lowLimit and dictLimit.
# In dictMatchState mode, lowLimit and dictLimit are the same,
# and the dictionary is below them.
# forceWindow and dictMatchState are therefore incompatible.
void: "MEM_STATIC" = None
def ZSTD_window_enforceMaxDist(window, blockEnd, maxDist, loadedDictEndPtr, dictMatchStatePtr):
    U32 const blockEndIdx = ((BYTE const*)blockEnd - window.base)
    U32 const loadedDictEnd = (loadedDictEndPtr != None) ? *loadedDictEndPtr : 0
    DEBUGLOG(5, "ZSTD_window_enforceMaxDist: blockEndIdx=%u, maxDist=%u, loadedDictEnd=%u", blockEndIdx, maxDist, loadedDictEnd)

    # - When there is no dictionary : loadedDictEnd == 0.
    # In which case, the test (blockEndIdx > maxDist) is merely to avoid
    # overflowing next operation `newLowLimit = blockEndIdx - maxDist`.
    # - When there is a standard dictionary :
    # Index referential is copied from the dictionary,
    # which means it starts from 0.
    # In which case, loadedDictEnd == dictSize,
    # and it makes sense to compare `blockEndIdx > maxDist + dictSize`
    # since `blockEndIdx` also starts from zero.
    # - When there is an attached dictionary :
    # loadedDictEnd is expressed within the referential of the context,
    # so it can be directly compared against blockEndIdx.
    if blockEndIdx > maxDist + loadedDictEnd:
        U32 const newLowLimit = blockEndIdx - maxDist
        if window.lowLimit < newLowLimit:
            window.lowLimit = newLowLimit
        if window.dictLimit < window.lowLimit:
            DEBUGLOG(5, "Update dictLimit to match lowLimit, from %u to %u", window.dictLimit, window.lowLimit)
            window.dictLimit = window.lowLimit
        # On reaching window size, dictionaries are invalidated
        if loadedDictEndPtr:
            *loadedDictEndPtr = 0
        if dictMatchStatePtr:
            *dictMatchStatePtr = None

# Similar to ZSTD_window_enforceMaxDist(),
# but only invalidates dictionary
# when input progresses beyond window size.
# assumption : loadedDictEndPtr and dictMatchStatePtr are valid (non NULL)
# loadedDictEnd uses same referential as window->base
# maxDist is the window size
void: "MEM_STATIC" = None
def ZSTD_checkDictValidity(window, blockEnd, maxDist, loadedDictEndPtr, dictMatchStatePtr):
    assert(loadedDictEndPtr != None)
    assert(dictMatchStatePtr != None)
    { U32 const blockEndIdx = ((BYTE const*)blockEnd - window.base)
    U32 const loadedDictEnd = *loadedDictEndPtr
    DEBUGLOG(5, "ZSTD_checkDictValidity: blockEndIdx=%u, maxDist=%u, loadedDictEnd=%u", blockEndIdx, maxDist, loadedDictEnd)
    assert(blockEndIdx >= loadedDictEnd)

    if blockEndIdx > loadedDictEnd + maxDist or loadedDictEnd != window.dictLimit:
        # On reaching window size, dictionaries are invalidated.
        # For simplification, if window size is reached anywhere within next block,
        # the dictionary is invalidated for the full block.
        #
        # We also have to invalidate the dictionary if ZSTD_window_update() has detected
        # non-contiguous segments, which means that loadedDictEnd != window->dictLimit.
        # loadedDictEnd may be 0, if forceWindow is true, but in that case we never use
        # dictMatchState, so setting it to NULL is not a problem.
        DEBUGLOG(6, "invalidating dictionary for current block (distance > windowSize)")
        *loadedDictEndPtr = 0
        *dictMatchStatePtr = None
    else:
        if *loadedDictEndPtr != 0:
            DEBUGLOG(6, "dictionary considered valid for current block")

def ZSTD_window_init(window) -> "MEM_STATIC void":
    ZSTD_memset(window, 0, len(*window))
    window.base = (BYTE const*)" "
    window.dictBase = (BYTE const*)" "
    ZSTD_STATIC_ASSERT(ZSTD_DUBT_UNSORTED_MARK < ZSTD_WINDOW_START_INDEX); /* Start above ZSTD_DUBT_UNSORTED_MARK */
    window.dictLimit = ZSTD_WINDOW_START_INDEX
    /* start from >0, so that 1st position is valid */
    window.lowLimit = ZSTD_WINDOW_START_INDEX
    /* it ensures first and later CCtx usages compress the same */
    window.nextSrc = window.base + ZSTD_WINDOW_START_INDEX
    /* see issue #1241 */
    window.nbOverflowCorrections = 0

#
# ZSTD_window_update():
# Updates the window by appending [src, src + srcSize) to the window.
# If it is not contiguous, the current prefix becomes the extDict, and we
# forget about the extDict. Handles overlap of the prefix and extDict.
# Returns non-zero if the segment is contiguous.
MEM_STATIC
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_window_update(window, src, srcSize, forceNonContiguous) -> "U32":
    BYTE const* const ip = (BYTE const*)src
    contiguous = 1
    DEBUGLOG(5, "ZSTD_window_update")
    if srcSize == 0:
        return contiguous
    assert(window.base != None)
    assert(window.dictBase != None)
    # Check if blocks follow each other
    if src != window.nextSrc or forceNonContiguous:
        # not contiguous
        size_t const distanceFromBase = (window.nextSrc - window.base)
        DEBUGLOG(5, "Non contiguous blocks, new segment starts at %u", window.dictLimit)
        window.lowLimit = window.dictLimit
        assert(distanceFromBase == distanceFromBase); /* should never overflow */
        window.dictLimit = distanceFromBase
        window.dictBase = window.base
        window.base = ip - distanceFromBase
        # ms->nextToUpdate = window->dictLimit;
        if window.dictLimit - window.lowLimit < HASH_READ_SIZE:
            window.lowLimit = window.dictLimit
            /* too small extDict */
        contiguous = 0
    window.nextSrc = ip + srcSize
    # if input and dictionary overlap : reduce dictionary (area presumed modified by input)
    if (ip+srcSize > window.dictBase + window.lowLimit) & (ip < window.dictBase + window.dictLimit):
        size_t const highInputIdx = ((ip + srcSize) - window.dictBase)
        U32 const lowLimitMax = (highInputIdx > window.dictLimit) ? window.dictLimit : highInputIdx
        assert(highInputIdx < UINT_MAX)
        window.lowLimit = lowLimitMax
        DEBUGLOG(5, "Overlapping extDict and input : new lowLimit = %u", window.lowLimit)
    return contiguous

#
# Returns the lowest allowed match index. It may either be in the ext-dict or the prefix.
def ZSTD_getLowestMatchIndex(ms, curr, windowLog) -> "MEM_STATIC U32":
    U32 const maxDistance = 1 << windowLog
    U32 const lowestValid = ms.window.lowLimit
    U32 const withinWindow = (curr - lowestValid > maxDistance) ? curr - maxDistance : lowestValid
    U32 const isDictionary = (ms.loadedDictEnd != 0)
    # When using a dictionary the entire dictionary is valid if a single byte of the dictionary
    # is within the window. We invalidate the dictionary (and set loadedDictEnd to 0) when it isn't
    # valid for the entire block. So this check is sufficient to find the lowest valid match index.
    U32 const matchLowest = isDictionary ? lowestValid : withinWindow
    return matchLowest

#
# Returns the lowest allowed match index in the prefix.
def ZSTD_getLowestPrefixIndex(ms, curr, windowLog) -> "MEM_STATIC U32":
    U32 const maxDistance = 1 << windowLog
    U32 const lowestValid = ms.window.dictLimit
    U32 const withinWindow = (curr - lowestValid > maxDistance) ? curr - maxDistance : lowestValid
    U32 const isDictionary = (ms.loadedDictEnd != 0)
    # When computing the lowest prefix index we need to take the dictionary into account to handle
    # the edge case where the dictionary and the source are contiguous in memory.
    U32 const matchLowest = isDictionary ? lowestValid : withinWindow
    return matchLowest

# index_safety_check:
# intentional underflow : ensure repIndex isn't overlapping dict + prefix
# @return 1 if values are not overlapping,
# 0 otherwise
def ZSTD_index_overlap_check(prefixLowestIndex, repIndex) -> "MEM_STATIC int":
    return (((prefixLowestIndex-1) - repIndex) >= 3)


# debug functions
# #if (DEBUGLEVEL>=2)

def ZSTD_fWeight(rawStat) -> "MEM_STATIC double":
    U32 const fp_accuracy = 8
    U32 const fp_multiplier = (1 << fp_accuracy)
    U32 const newStat = rawStat + 1
    U32 const hb = ZSTD_highbit32(newStat)
    U32 const BWeight = hb * fp_multiplier
    U32 const FWeight = (newStat << fp_accuracy) >> hb
    U32 const weight = BWeight + FWeight
    assert(hb + fp_accuracy < 31)
    return weight / fp_multiplier

# display a table content,
# listing each element, its frequency, and its predicted bit cost
def ZSTD_debugTable(table, max) -> "MEM_STATIC void":
    sum: "u," = None
    for u in range(0, sum=0, max + 1):
        sum += table[u]
    DEBUGLOG(2, "total nb elts: %u", sum)
    for u in range(0, max + 1):
        DEBUGLOG(2, "%2u: %5u  (%.2f)", u, table[u], ZSTD_fWeight(sum) - ZSTD_fWeight(table[u]) )

# #endif

# Short Cache

# Normally, zstd matchfinders follow this flow:
# 1. Compute hash at ip
# 2. Load index from hashTable[hash]
# 3. Check if *ip == *(base + index)
# In dictionary compression, loading *(base + index) is often an L2 or even L3 miss.
#
# Short cache is an optimization which allows us to avoid step 3 most of the time
# when the data doesn't actually match. With short cache, the flow becomes:
# 1. Compute (hash, currentTag) at ip. currentTag is an 8-bit independent hash at ip.
# 2. Load (index, matchTag) from hashTable[hash]. See ZSTD_writeTaggedIndex to understand how this works.
# 3. Only if currentTag == matchTag, check *ip == *(base + index). Otherwise, continue.
#
# Currently, short cache is only implemented in CDict hashtables. Thus, its use is limited to
# dictMatchState matchfinders.
ZSTD_SHORT_CACHE_TAG_BITS = 8
ZSTD_SHORT_CACHE_TAG_MASK = ((1 << ZSTD_SHORT_CACHE_TAG_BITS) - 1)

# Helper function for ZSTD_fillHashTable and ZSTD_fillDoubleHashTable.
# Unpacks hashAndTag into (hash, tag), then packs (index, tag) into hashTable[hash].
def ZSTD_writeTaggedIndex(hashTable, hashAndTag, index) -> "MEM_STATIC void":
    size_t const hash = hashAndTag >> ZSTD_SHORT_CACHE_TAG_BITS
    U32 const tag = (hashAndTag & ZSTD_SHORT_CACHE_TAG_MASK)
    assert(index >> (32 - ZSTD_SHORT_CACHE_TAG_BITS) == 0)
    hashTable[hash] = (index << ZSTD_SHORT_CACHE_TAG_BITS) | tag

# Helper function for short cache matchfinders.
# Unpacks tag1 and tag2 from lower bits of packedTag1 and packedTag2, then checks if the tags match.
def ZSTD_comparePackedTags(packedTag1, packedTag2) -> "MEM_STATIC int":
    U32 const tag1 = packedTag1 & ZSTD_SHORT_CACHE_TAG_MASK
    U32 const tag2 = packedTag2 & ZSTD_SHORT_CACHE_TAG_MASK
    return tag1 == tag2

# ===============================================================
# Shared internal declarations
# These prototypes may be called from sources not in lib/compress
# ===============================================================

# ZSTD_loadCEntropy() :
# dict : must point at beginning of a valid zstd dictionary.
# return : size of dictionary header (size of magic number + dict ID + entropy tables)
# assumptions : magic number supposed already checked
# and dictSize >= 8
def ZSTD_loadCEntropy(bs, workspace, dict, dictSize) -> "size_t": ...

def ZSTD_reset_compressedBlockState(bs) -> None: ...

# typedef struct  (no idea what this block is)
if True:
    idx: "U32" = None
    /* Index in array of ZSTD_Sequence */
    posInSequence: "U64" = None
    /* Position within sequence at idx. The sum of its lengths may exceed U32. */
    posInSrc: "size_t" = None
    /* Number of bytes given by sequences provided so far */

# for benchmark
def ZSTD_convertBlockSequences(cctx, inSeqs, nbSequences, repcodeResolution) -> "size_t": ...

# typedef struct  (no idea what this block is)
if True:
    nbSequences: "size_t" = None
    blockSize: "size_t" = None
    litSize: "size_t" = None

def ZSTD_get1BlockSummary(seqs, nbSeqs) -> "BlockSummary": ...

# ==============================================================
# Private declarations
# These prototypes shall only be called from within lib/compress
# ==============================================================

# ZSTD_getCParamsFromCCtxParams() :
# cParams are built depending on compressionLevel, src size hints,
# LDM and manually set compression parameters.
# Note: srcSizeHint == 0 means 0!
def ZSTD_getCParamsFromCCtxParams(CCtxParams, srcSizeHint, dictSize, mode) -> "ZSTD_compressionParameters": ...

# ! ZSTD_initCStream_internal() :
# Private use only. Init streaming operation.
# expects params to be valid.
# must receive dict, or cdict, or none, but not both.
# @return : 0, or an error code
def ZSTD_initCStream_internal(zcs, dict, dictSize, cdict, params, pledgedSrcSize) -> "size_t": ...

def ZSTD_resetSeqStore(ssPtr) -> None: ...

# ! ZSTD_getCParamsFromCDict() :
# as the name implies
def ZSTD_getCParamsFromCDict(cdict) -> "ZSTD_compressionParameters": ...

# ZSTD_compressBegin_advanced_internal() :
# Private use only. To be called from zstdmt_compress.c.
def ZSTD_compressBegin_advanced_internal(cctx, dict, dictSize, dictContentType, dtlm, cdict, params, pledgedSrcSize) -> "size_t": ...

# ZSTD_compress_advanced_internal() :
# Private use only. To be called from zstdmt_compress.c.
def ZSTD_compress_advanced_internal(cctx, dst, dstCapacity, src, srcSize, dict, dictSize, params) -> "size_t": ...


# ZSTD_writeLastEmptyBlock() :
# output an empty Block with end-of-frame mark to complete a frame
# @return : size of data written into `dst` (== ZSTD_blockHeaderSize (defined in zstd_internal.h))
# or an error code if `dstCapacity` is too small (<ZSTD_blockHeaderSize)
def ZSTD_writeLastEmptyBlock(dst, dstCapacity) -> "size_t": ...


# ZSTD_referenceExternalSequences() :
# Must be called before starting a compression operation.
# seqs must parse a prefix of the source.
# This cannot be used when long range matching is enabled.
# Zstd will use these sequences, and pass the literals to a secondary block
# compressor.
# NOTE: seqs are not verified! Invalid sequences can cause out-of-bounds memory
# access and data corruption.
def ZSTD_referenceExternalSequences(cctx, seq, nbSeq) -> None: ...

# ZSTD_cycleLog() :
# condition for correct operation : hashLog > 1
def ZSTD_cycleLog(hashLog, strat) -> "U32": ...

# ZSTD_CCtx_trace() :
# Trace the end of a compression call.
def ZSTD_CCtx_trace(cctx, extraCSize) -> None: ...

# Returns 1 if an external sequence producer is registered, otherwise returns 0.
def ZSTD_hasExtSeqProd(params) -> "MEM_STATIC int":
    return params.extSeqProdFunc != None

# ===============================================================
# Deprecated definitions that are still used internally to avoid
# deprecation warnings. These functions are exactly equivalent to
# their public variants, but avoid the deprecation warnings.
# ===============================================================

def ZSTD_compressBegin_usingCDict_deprecated(cctx, cdict) -> "size_t": ...

def ZSTD_compressContinue_public(cctx, dst, dstCapacity, src, srcSize) -> "size_t": ...

def ZSTD_compressEnd_public(cctx, dst, dstCapacity, src, srcSize) -> "size_t": ...

def ZSTD_compressBlock_deprecated(cctx, dst, dstCapacity, src, srcSize) -> "size_t": ...


# #endif /* ZSTD_COMPRESS_H */
