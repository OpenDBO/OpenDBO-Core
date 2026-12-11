# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/compress/zstd_compress_superblock.py

Python module, lovingly hand-ported from `NtlLib/Shared/zstd/lib/compress/zstd_compress_superblock.c` (698 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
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

# -
# Dependencies
from zstd_compress_superblock import *  # noqa: F403 (it is fine)

from ...common.zstd_internal.h__.__ZSTD_getSequenceLength__. import *  # noqa: F403 (it is fine)
from hist.h_____________________.__HIST_countFast_wksp__. import *  # noqa: F403 (it is fine)
from zstd_compress_internal.h___.__ZSTD__huf_fse_entropy_CTablesMetadata_t__. import *  # noqa: F403 (it is fine)
from zstd_compress_sequences import *  # noqa: F403 (it is fine)
from zstd_compress_literals import *  # noqa: F403 (it is fine)

# ZSTD_compressSubBlock_literal() :
# Compresses literals section for a sub-block.
# When we have to write the Huffman table we will sometimes choose a header
# size larger than necessary. This is because we have to pick the header size
# before we know the table size + compressed size, so we have a bound on the
# table size. If we guessed incorrectly, we fall back to uncompressed literals.
#
# We write the header when writeEntropy=1 and set entropyWritten=1 when we succeeded
# in writing the header, otherwise it is set to 0.
#
# hufMetadata->hType has literals block type info.
# If it is set_basic, all sub-blocks literals section will be Raw_Literals_Block.
# If it is set_rle, all sub-blocks literals section will be RLE_Literals_Block.
# If it is set_compressed, first sub-block's literals section will be Compressed_Literals_Block
# If it is set_compressed, first sub-block's literals section will be Treeless_Literals_Block
# and the following sub-blocks' literals sections will be Treeless_Literals_Block.
# @return : compressed size of literals section of a sub-block
# Or 0 if unable to compress.
# Or error code
size_t: "static" = None
def ZSTD_compressSubBlock_literal(hufTable, hufMetadata, literals, litSize, dst, dstSize, bmi2, writeEntropy, entropyWritten):
    size_t const header = writeEntropy ? 200 : 0
    size_t const lhSize = 3 + (litSize >= (1 KB - header)) + (litSize >= (16 KB - header))
    BYTE* const ostart = dst
    BYTE* const oend = ostart + dstSize
    op = ostart
    U32 const singleStream = lhSize == 3
    hType = writeEntropy ? hufMetadata.hType : set_repeat
    cLitSize = 0

    DEBUGLOG(5, "ZSTD_compressSubBlock_literal (litSize=%zu, lhSize=%zu, writeEntropy=%d)", litSize, lhSize, writeEntropy)

    *entropyWritten = 0
    if litSize == 0 or hufMetadata.hType == set_basic:
        DEBUGLOG(5, "ZSTD_compressSubBlock_literal using raw literal")
        return ZSTD_noCompressLiterals(dst, dstSize, literals, litSize)
    elif hufMetadata.hType == set_rle:
        DEBUGLOG(5, "ZSTD_compressSubBlock_literal using rle literal")
        RETURN_ERROR_IF(dstSize < 4, dstSize_tooSmall, "")
        return ZSTD_compressRleLiteralsBlock(dst, dstSize, literals, litSize)

    assert(litSize > 0)
    assert(hufMetadata.hType == set_compressed or hufMetadata.hType == set_repeat)

    RETURN_ERROR_IF(dstSize < lhSize, dstSize_tooSmall, "")
    op += lhSize
    if writeEntropy and hufMetadata.hType == set_compressed:
        RETURN_ERROR_IF(hufMetadata.hufDesSize > (oend-op), dstSize_tooSmall, "")
        ZSTD_memcpy(op, hufMetadata.hufDesBuffer, hufMetadata.hufDesSize)
        op += hufMetadata.hufDesSize
        cLitSize += hufMetadata.hufDesSize
        DEBUGLOG(5, "ZSTD_compressSubBlock_literal (hSize=%zu)", hufMetadata.hufDesSize)

    { int const flags = bmi2 ? HUF_flags_bmi2 : 0
    cSize = singleStream ? HUF_compress1X_usingCTable(op, (oend-op), literals, litSize, hufTable, flags)
    super().__init__()  # was a C++ initializer list: HUF_compress4X_usingCTable(op, (size_t)(oend-op), literals, litSize, hufTable, flags)
    if cSize == 0 or ERR_isError(cSize):
        DEBUGLOG(5, "Failed to write entropy tables %s", ZSTD_getErrorName(cSize))
        return 0
    op += cSize
    cLitSize += cSize
    # If we expand and we aren't writing a header then emit uncompressed
    if not writeEntropy and cLitSize >= litSize:
        DEBUGLOG(5, "ZSTD_compressSubBlock_literal using raw literal because uncompressible")
        return ZSTD_noCompressLiterals(dst, dstSize, literals, litSize)
    # If we are writing headers then allow expansion that doesn't change our header size.
    if lhSize < (3 + (cLitSize >= 1 KB) + (cLitSize >= 16 KB)):
        assert(cLitSize > litSize)
        DEBUGLOG(5, "Literals expanded beyond allowed header size")
        return ZSTD_noCompressLiterals(dst, dstSize, literals, litSize)
    DEBUGLOG(5, "ZSTD_compressSubBlock_literal (cSize=%zu)", cSize)

# Build header
match lhSize:
    case 3:
        /* 2 - 2 - 10 - 10 */
    { U32 const lhc = hType + ((not singleStream) << 2) + (litSize<<4) + (cLitSize<<14)
    MEM_writeLE24(ostart, lhc)
    break
case 4:
    /* 2 - 2 - 14 - 14 */
{ U32 const lhc = hType + (2 << 2) + (litSize<<4) + (cLitSize<<18)
def MEM_writeLE32(ostart, lhc): ...
break
case 5:
    /* 2 - 2 - 18 - 18 */
{ U32 const lhc = hType + (3 << 2) + (litSize<<4) + (cLitSize<<22)
def MEM_writeLE32(ostart, lhc): ...
ostart[4] = (cLitSize >> 10)
break
case _:
    /* not possible : lhSize is
assert(0)
*entropyWritten = 1
def DEBUGLOG(ostart): ...
return (op-ostart)

size_t: "static" = None
def ZSTD_seqDecompressedSize(seqStore, sequences, nbSeqs, litSize, lastSubBlock):
    matchLengthSum = 0
    litLengthSum = 0
    n: "size_t" = None
    for n in range(0, nbSeqs):
        seqLen = ZSTD_getSequenceLength(seqStore, sequences+n)
        litLengthSum += seqLen.litLength
        matchLengthSum += seqLen.matchLength
    DEBUGLOG(5, "ZSTD_seqDecompressedSize: %u sequences from %p: %u literals + %u matchlength", nbSeqs, sequences, litLengthSum, matchLengthSum)
    if not lastSubBlock:
        assert(litLengthSum == litSize)
    else:
        assert(litLengthSum <= litSize)
    litLengthSum
    return matchLengthSum + litSize

# ZSTD_compressSubBlock_sequences() :
# Compresses sequences section for a sub-block.
# fseMetadata->llType, fseMetadata->ofType, and fseMetadata->mlType have
# symbol compression modes for the super-block.
# The first successfully compressed block will have these in its header.
# We set entropyWritten=1 when we succeed in compressing the sequences.
# The following sub-blocks will always have repeat mode.
# @return : compressed size of sequences section of a sub-block
# Or 0 if it is unable to compress
# Or error code.
size_t: "static" = None
def ZSTD_compressSubBlock_sequences(fseTables, fseMetadata, sequences, nbSeq, llCode, mlCode, ofCode, cctxParams, dst, dstCapacity, bmi2, writeEntropy, entropyWritten):
    longOffsets = cctxParams.cParams.windowLog > STREAM_ACCUMULATOR_MIN
    BYTE* const ostart = dst
    BYTE* const oend = ostart + dstCapacity
    op = ostart
    seqHead: "BYTE" = None

    DEBUGLOG(5, "ZSTD_compressSubBlock_sequences (nbSeq=%zu, writeEntropy=%d, longOffsets=%d)", nbSeq, writeEntropy, longOffsets)

    *entropyWritten = 0
    # Sequences Header
    RETURN_ERROR_IF((oend-op) < 3 /*max nbSeq Size*/ + 1 /*seqHead*/, dstSize_tooSmall, "")
    if nbSeq < 128:
        *op += 1 = nbSeq
    elif nbSeq < LONGNBSEQ:
        op[0] = ((nbSeq>>8) + 0x80), op[1] = nbSeq, op+=2
    else:
        op[0]=0xFF, MEM_writeLE16(op+1, (nbSeq - LONGNBSEQ)), op+=3
    if nbSeq==0:
        return (op - ostart)

    # seqHead : flags for FSE encoding type
    seqHead = op += 1

    DEBUGLOG(5, "ZSTD_compressSubBlock_sequences (seqHeadSize=%u)", (op-ostart))

    if writeEntropy:
        LLtype = fseMetadata.llType
        Offtype = fseMetadata.ofType
        MLtype = fseMetadata.mlType
        DEBUGLOG(5, "ZSTD_compressSubBlock_sequences (fseTablesSize=%zu)", fseMetadata.fseTablesSize)
        RETURN_ERROR_IF(fseMetadata.fseTablesSize > (oend-op), dstSize_tooSmall, "")
        *seqHead = ((LLtype<<6) + (Offtype<<4) + (MLtype<<2))
        ZSTD_memcpy(op, fseMetadata.fseTablesBuffer, fseMetadata.fseTablesSize)
        op += fseMetadata.fseTablesSize
    else:
        repeat = set_repeat
        *seqHead = ((repeat<<6) + (repeat<<4) + (repeat<<2))

    { size_t const bitstreamSize = ZSTD_encodeSequences( op, (oend - op), fseTables.matchlengthCTable, mlCode, fseTables.offcodeCTable, ofCode, fseTables.litlengthCTable, llCode, sequences, nbSeq, longOffsets, bmi2)
    FORWARD_IF_ERROR(bitstreamSize, "ZSTD_encodeSequences failed")
    op += bitstreamSize
    # zstd versions <= 1.3.4 mistakenly report corruption when
    # FSE_readNCount() receives a buffer < 4 bytes.
    # Fixed by https://github.com/facebook/zstd/pull/1146.
    # This can happen when the last set_compressed table present is 2
    # bytes and the bitstream is only one byte.
    # In this exceedingly rare case, we will simply emit an uncompressed
    # block, since it isn't worth optimizing.
    # #ifndef FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION  (preprocessor? i barely know her)
    if writeEntropy and fseMetadata.lastCountSize and fseMetadata.lastCountSize + bitstreamSize < 4:
        # NCountSize >= 2 && bitstreamSize > 0 ==> lastCountSize == 3
        assert(fseMetadata.lastCountSize + bitstreamSize == 3)
        DEBUGLOG(5, "Avoiding bug in zstd decoder in versions <= 1.3.4 by " "emitting an uncompressed block.")
        return 0
    # #endif
    DEBUGLOG(5, "ZSTD_compressSubBlock_sequences (bitstreamSize=%zu)", bitstreamSize)

# zstd versions <= 1.4.0 mistakenly report error when
# sequences section body size is less than 3 bytes.
# Fixed by https://github.com/facebook/zstd/pull/1664.
# This can happen when the previous sequences section block is compressed
# with rle mode and the current block's sequences section is compressed
# with repeat mode where sequences section body size can be 1 byte.
# #ifndef FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION
if op-seqHead < 4:
    DEBUGLOG(5, "Avoiding bug in zstd decoder in versions <= 1.4.0 by emitting " "an uncompressed block when sequences are < 4 bytes")
    return 0
# #endif

*entropyWritten = 1
return (op - ostart)

# ZSTD_compressSubBlock() :
# Compresses a single sub-block.
# @return : compressed size of the sub-block
# Or 0 if it failed to compress.
def ZSTD_compressSubBlock(entropy, entropyMetadata, sequences, nbSeq, literals, litSize, llCode, mlCode, ofCode, cctxParams, dst, dstCapacity, bmi2, writeLitEntropy, writeSeqEntropy, litEntropyWritten, seqEntropyWritten, lastBlock) -> "size_t":
    BYTE* const ostart = dst
    BYTE* const oend = ostart + dstCapacity
    op = ostart
    DEBUGLOG(5, "ZSTD_compressSubBlock (litSize=%zu, nbSeq=%zu, writeLitEntropy=%d, writeSeqEntropy=%d, lastBlock=%d)", litSize, nbSeq, writeLitEntropy, writeSeqEntropy, lastBlock)
    RETURN_ERROR_IF(dstCapacity < ZSTD_blockHeaderSize, dstSize_tooSmall, "")
    op += ZSTD_blockHeaderSize
    { size_t cLitSize = ZSTD_compressSubBlock_literal(entropy.huf.CTable, entropyMetadata.hufMetadata, literals, litSize, op, (oend-op), bmi2, writeLitEntropy, litEntropyWritten)
    FORWARD_IF_ERROR(cLitSize, "ZSTD_compressSubBlock_literal failed")
    if cLitSize == 0:
        return 0
    op += cLitSize
{ size_t cSeqSize = ZSTD_compressSubBlock_sequences(entropy.fse, entropyMetadata.fseMetadata, sequences, nbSeq, llCode, mlCode, ofCode, cctxParams, op, (oend-op), bmi2, writeSeqEntropy, seqEntropyWritten)
def FORWARD_IF_ERROR(cSeqSize, failed): ...
if cSeqSize == 0:
    return 0
op += cSeqSize
# Write block header
{ size_t cSize = (op-ostart) - ZSTD_blockHeaderSize
U32 const cBlockHeader24 = lastBlock + ((bt_compressed)<<1) + (cSize << 3)
def MEM_writeLE24(ostart, cBlockHeader24): ...
return (op-ostart)

def ZSTD_estimateSubBlockSize_literal(literals, litSize, huf, hufMetadata, workspace, wkspSize, writeEntropy) -> "size_t":
    unsigned* const countWksp = workspace
    maxSymbolValue = 255
    literalSectionHeaderSize = 3
    /* Use hard coded size of 3 bytes */

    if hufMetadata.hType == set_basic:
        return litSize
    elif hufMetadata.hType == set_rle:
        return 1
    elif hufMetadata.hType == set_compressed or hufMetadata.hType == set_repeat:
        size_t const largest = HIST_count_wksp (countWksp, maxSymbolValue, literals, litSize, workspace, wkspSize)
        if ZSTD_isError(largest):
            return litSize
        { size_t cLitSizeEstimate = HUF_estimateCompressedSize(huf.CTable, countWksp, maxSymbolValue)
        if writeEntropy:
            cLitSizeEstimate += hufMetadata.hufDesSize
        return cLitSizeEstimate + literalSectionHeaderSize
assert(0); /* impossible */
return 0

def ZSTD_estimateSubBlockSize_symbolType(type, codeTable, maxCode, nbSeq, fseCTable, additionalBits, defaultNorm, defaultNormLog, defaultMax, workspace, wkspSize) -> "size_t":
    unsigned* const countWksp = workspace
    ctp = codeTable
    const BYTE* const ctStart = ctp
    const BYTE* const ctEnd = ctStart + nbSeq
    cSymbolTypeSizeEstimateInBits = 0
    max = maxCode

    HIST_countFast_wksp(countWksp, max, codeTable, nbSeq, workspace, wkspSize); /* can't fail */
    if type == set_basic:
        # We selected this encoding type, so it must be valid.
        assert(max <= defaultMax)
        cSymbolTypeSizeEstimateInBits = max <= defaultMax
        ? ZSTD_crossEntropyCost(defaultNorm, defaultNormLog, countWksp, max)
        super().__init__()  # was a C++ initializer list: ERROR(GENERIC)
    elif type == set_rle:
        cSymbolTypeSizeEstimateInBits = 0
    elif type == set_compressed or type == set_repeat:
        cSymbolTypeSizeEstimateInBits = ZSTD_fseBitCost(fseCTable, countWksp, max)
    if ZSTD_isError(cSymbolTypeSizeEstimateInBits):
        return nbSeq * 10
    while ctp < ctEnd:
        if additionalBits:
            cSymbolTypeSizeEstimateInBits += additionalBits[*ctp]
        else:
            cSymbolTypeSizeEstimateInBits += *ctp
            /* for offset, offset code is also the number of additional bits */
        ctp += 1
    return cSymbolTypeSizeEstimateInBits / 8

def ZSTD_estimateSubBlockSize_sequences(ofCodeTable, llCodeTable, mlCodeTable, nbSeq, fseTables, fseMetadata, workspace, wkspSize, writeEntropy) -> "size_t":
    size_t const sequencesSectionHeaderSize = 3
    /* Use hard coded size of 3 bytes */
    cSeqSizeEstimate = 0
    if nbSeq == 0:
        return sequencesSectionHeaderSize
    cSeqSizeEstimate += ZSTD_estimateSubBlockSize_symbolType(fseMetadata.ofType, ofCodeTable, MaxOff, nbSeq, fseTables.offcodeCTable, None, OF_defaultNorm, OF_defaultNormLog, DefaultMaxOff, workspace, wkspSize)
    cSeqSizeEstimate += ZSTD_estimateSubBlockSize_symbolType(fseMetadata.llType, llCodeTable, MaxLL, nbSeq, fseTables.litlengthCTable, LL_bits, LL_defaultNorm, LL_defaultNormLog, MaxLL, workspace, wkspSize)
    cSeqSizeEstimate += ZSTD_estimateSubBlockSize_symbolType(fseMetadata.mlType, mlCodeTable, MaxML, nbSeq, fseTables.matchlengthCTable, ML_bits, ML_defaultNorm, ML_defaultNormLog, MaxML, workspace, wkspSize)
    if writeEntropy:
        cSeqSizeEstimate += fseMetadata.fseTablesSize
    return cSeqSizeEstimate + sequencesSectionHeaderSize

# typedef struct  (no idea what this block is)
if True:
    estLitSize: "size_t" = None
    estBlockSize: "size_t" = None
def ZSTD_estimateSubBlockSize(literals, litSize, ofCodeTable, llCodeTable, mlCodeTable, nbSeq, entropy, entropyMetadata, workspace, wkspSize, writeLitEntropy, writeSeqEntropy) -> "EstimatedBlockSize":
    ebs: "EstimatedBlockSize" = None
    ebs.estLitSize = ZSTD_estimateSubBlockSize_literal(literals, litSize, entropy.huf, entropyMetadata.hufMetadata, workspace, wkspSize, writeLitEntropy)
    ebs.estBlockSize = ZSTD_estimateSubBlockSize_sequences(ofCodeTable, llCodeTable, mlCodeTable, nbSeq, entropy.fse, entropyMetadata.fseMetadata, workspace, wkspSize, writeSeqEntropy)
    ebs.estBlockSize += ebs.estLitSize + ZSTD_blockHeaderSize
    return ebs

def ZSTD_needSequenceEntropyTables(fseMetadata) -> "int":
    if fseMetadata.llType == set_compressed or fseMetadata.llType == set_rle:
        return 1
    if fseMetadata.mlType == set_compressed or fseMetadata.mlType == set_rle:
        return 1
    if fseMetadata.ofType == set_compressed or fseMetadata.ofType == set_rle:
        return 1
    return 0

def countLiterals(seqStore, sp, seqCount) -> "size_t":
    size_t n, total = 0
    assert(sp != None)
    for n in range(0, seqCount):
        total += ZSTD_getSequenceLength(seqStore, sp+n).litLength
    DEBUGLOG(6, "countLiterals for %zu sequences from %p => %zu bytes", seqCount, sp, total)
    return total

BYTESCALE = 256

def sizeBlockSequences(sp, nbSeqs, targetBudget, avgLitCost, avgSeqCost, firstSubBlock) -> "size_t":
    size_t n, budget = 0, inSize=0
    # entropy headers
    size_t const headerSize = firstSubBlock * 120 * BYTESCALE; /* generous estimate */
    assert(firstSubBlock==0 or firstSubBlock==1)
    budget += headerSize

    # first sequence => at least one sequence
    budget += sp[0].litLength * avgLitCost + avgSeqCost
    if budget > targetBudget:
        return 1
    inSize = sp[0].litLength + (sp[0].mlBase+MINMATCH)

    # loop over sequences
    for n in range(1, nbSeqs):
        currentCost = sp[n].litLength * avgLitCost + avgSeqCost
        budget += currentCost
        inSize += sp[n].litLength + (sp[n].mlBase+MINMATCH)
        # stop when sub-block budget is reached
        if (budget > targetBudget) /* though continue to expand until the sub-block is deemed compressible */ and (budget < inSize * BYTESCALE):
            break

    return n

# ZSTD_compressSubBlock_multi() :
# Breaks super-block into multiple sub-blocks and compresses them.
# Entropy will be written into the first block.
# The following blocks use repeat_mode to compress.
# Sub-blocks are all compressed, except the last one when beneficial.
# @return : compressed size of the super block (which features multiple ZSTD blocks)
# or 0 if it failed to compress.
def ZSTD_compressSubBlock_multi(seqStorePtr, prevCBlock, nextCBlock, entropyMetadata, cctxParams, dst, dstCapacity, src, srcSize, bmi2, lastBlock, workspace, wkspSize) -> "size_t":
    const SeqDef* const sstart = seqStorePtr.sequencesStart
    const SeqDef* const send = seqStorePtr.sequences
    sp = sstart
    /* tracks progresses within seqStorePtr.sequences */
    size_t const nbSeqs = (send - sstart)
    const BYTE* const lstart = seqStorePtr.litStart
    const BYTE* const lend = seqStorePtr.lit
    lp = lstart
    size_t const nbLiterals = (lend - lstart)
    BYTE const* ip = (BYTE const*)src
    BYTE const* const iend = ip + srcSize
    BYTE* const ostart = dst
    BYTE* const oend = ostart + dstCapacity
    op = ostart
    llCodePtr = seqStorePtr.llCode
    mlCodePtr = seqStorePtr.mlCode
    ofCodePtr = seqStorePtr.ofCode
    size_t const minTarget = ZSTD_TARGETCBLOCKSIZE_MIN
    /* enforce minimum size, to reduce undesirable side effects */
    size_t const targetCBlockSize = MAX(minTarget, cctxParams.targetCBlockSize)
    writeLitEntropy = (entropyMetadata.hufMetadata.hType == set_compressed)
    writeSeqEntropy = 1

    DEBUGLOG(5, "ZSTD_compressSubBlock_multi (srcSize=%u, litSize=%u, nbSeq=%u)", srcSize, (lend-lstart), (send-sstart))

    # let's start by a general estimation for the full block
    if nbSeqs > 0:
        EstimatedBlockSize const ebs =
        ZSTD_estimateSubBlockSize(lp, nbLiterals, ofCodePtr, llCodePtr, mlCodePtr, nbSeqs, nextCBlock.entropy, entropyMetadata, workspace, wkspSize, writeLitEntropy, writeSeqEntropy)
        # quick estimation
        size_t const avgLitCost = nbLiterals ? (ebs.estLitSize * BYTESCALE) / nbLiterals : BYTESCALE
        size_t const avgSeqCost = ((ebs.estBlockSize - ebs.estLitSize) * BYTESCALE) / nbSeqs
        nbSubBlocks = MAX((ebs.estBlockSize + (targetCBlockSize/2)) / targetCBlockSize, 1)
        size_t n, avgBlockBudget, blockBudgetSupp=0
        avgBlockBudget = (ebs.estBlockSize * BYTESCALE) / nbSubBlocks
        DEBUGLOG(5, "estimated fullblock size=%u bytes ; avgLitCost=%.2f ; avgSeqCost=%.2f ; targetCBlockSize=%u, nbSubBlocks=%u ; avgBlockBudget=%.0f bytes", ebs.estBlockSize, avgLitCost/BYTESCALE, avgSeqCost/BYTESCALE, targetCBlockSize, nbSubBlocks, avgBlockBudget/BYTESCALE)
        # simplification: if estimates states that the full superblock doesn't compress, just bail out immediately
        # this will result in the production of a single uncompressed block covering @srcSize.
        if ebs.estBlockSize > srcSize:
            return 0

        # compress and write sub-blocks
        assert(nbSubBlocks>0)
        for n in range(0, nbSubBlocks-1):
            # determine nb of sequences for current sub-block + nbLiterals from next sequence
            size_t const seqCount = sizeBlockSequences(sp, (send-sp), avgBlockBudget + blockBudgetSupp, avgLitCost, avgSeqCost, n==0)
            # if reached last sequence : break to last sub-block (simplification)
            assert(seqCount <= (send-sp))
            if sp + seqCount == send:
                break
            assert(seqCount > 0)
            # compress sub-block
            { int litEntropyWritten = 0
            seqEntropyWritten = 0
            litSize = countLiterals(seqStorePtr, sp, seqCount)
            const size_t decompressedSize =
            ZSTD_seqDecompressedSize(seqStorePtr, sp, seqCount, litSize, 0)
            size_t const cSize = ZSTD_compressSubBlock(nextCBlock.entropy, entropyMetadata, sp, seqCount, lp, litSize, llCodePtr, mlCodePtr, ofCodePtr, cctxParams, op, (oend-op), bmi2, writeLitEntropy, writeSeqEntropy, litEntropyWritten, seqEntropyWritten, 0)
            FORWARD_IF_ERROR(cSize, "ZSTD_compressSubBlock failed")

            # check compressibility, update state components
            if cSize > 0 and cSize < decompressedSize:
                DEBUGLOG(5, "Committed sub-block compressing %u bytes => %u bytes", decompressedSize, cSize)
                assert(ip + decompressedSize <= iend)
                ip += decompressedSize
                lp += litSize
                op += cSize
                llCodePtr += seqCount
                mlCodePtr += seqCount
                ofCodePtr += seqCount
                # Entropy only needs to be written once
                if litEntropyWritten:
                    writeLitEntropy = 0
                if seqEntropyWritten:
                    writeSeqEntropy = 0
                sp += seqCount
                blockBudgetSupp = 0
        # otherwise : do not compress yet, coalesce current sub-block with following one
/* if (nbSeqs > 0) */

# write last block
def DEBUGLOG(remaining, sp): ...
{ int litEntropyWritten = 0
seqEntropyWritten = 0
litSize = (lend - lp)
seqCount = (send - sp)
const size_t decompressedSize =
def ZSTD_seqDecompressedSize(seqStorePtr, sp, seqCount, litSize): ...
size_t const cSize = ZSTD_compressSubBlock(nextCBlock.entropy, entropyMetadata, sp, seqCount, lp, litSize, llCodePtr, mlCodePtr, ofCodePtr, cctxParams, op, (oend-op), bmi2, writeLitEntropy, writeSeqEntropy, litEntropyWritten, seqEntropyWritten, lastBlock)
def FORWARD_IF_ERROR(cSize, failed): ...

# update pointers, the nb of literals borrowed from next sequence must be preserved
if cSize > 0 and cSize < decompressedSize:
    DEBUGLOG(5, "Last sub-block compressed %u bytes => %u bytes", decompressedSize, cSize)
    assert(ip + decompressedSize <= iend)
    ip += decompressedSize
    lp += litSize
    op += cSize
    llCodePtr += seqCount
    mlCodePtr += seqCount
    ofCodePtr += seqCount
    # Entropy only needs to be written once
    if litEntropyWritten:
        writeLitEntropy = 0
    if seqEntropyWritten:
        writeSeqEntropy = 0
    sp += seqCount


if writeLitEntropy:
    DEBUGLOG(5, "Literal entropy tables were never written")
    ZSTD_memcpy(nextCBlock.entropy.huf, prevCBlock.entropy.huf, len(prevCBlock.entropy.huf))
if writeSeqEntropy and ZSTD_needSequenceEntropyTables(entropyMetadata.fseMetadata):
    # If we haven't written our entropy tables, then we've violated our contract and
    # must emit an uncompressed block.
    DEBUGLOG(5, "Sequence entropy tables were never written => cancel, emit an uncompressed block")
    return 0

if ip < iend:
    # some data left : last part of the block sent uncompressed
    size_t const rSize = ((iend - ip))
    size_t const cSize = ZSTD_noCompressBlock(op, (oend - op), ip, rSize, lastBlock)
    DEBUGLOG(5, "Generate last uncompressed sub-block of %u bytes", (rSize))
    FORWARD_IF_ERROR(cSize, "ZSTD_noCompressBlock failed")
    assert(cSize != 0)
    op += cSize
    # We have to regenerate the repcodes because we've skipped some sequences
    if sp < send:
        seq: "SeqDef" = None
        rep: "Repcodes_t" = None
        ZSTD_memcpy(rep, prevCBlock.rep, len(rep))
        for seq in range(sstart, sp):
            ZSTD_updateRep(rep.rep, seq.offBase, ZSTD_getSequenceLength(seqStorePtr, seq).litLength == 0)
        ZSTD_memcpy(nextCBlock.rep, rep, len(rep))

def DEBUGLOG(size=%u", ostart): ...
return (op-ostart)

def ZSTD_compressSuperBlock(zc, dst, dstCapacity, src, srcSize, lastBlock) -> "size_t":
    entropyMetadata: "ZSTD_entropyCTablesMetadata_t" = None

    FORWARD_IF_ERROR(ZSTD_buildBlockEntropyStats(zc.seqStore, zc.blockState.prevCBlock.entropy, zc.blockState.nextCBlock.entropy, zc.appliedParams, entropyMetadata, zc.tmpWorkspace, zc.tmpWkspSize /* statically allocated in resetCCtx */), "")

    return ZSTD_compressSubBlock_multi(zc.seqStore, zc.blockState.prevCBlock, zc.blockState.nextCBlock, entropyMetadata, zc.appliedParams, dst, dstCapacity, src, srcSize, ZSTD_CCtx_get_bmi2(zc), lastBlock, zc.tmpWorkspace, zc.tmpWkspSize /* statically allocated in resetCCtx */)
