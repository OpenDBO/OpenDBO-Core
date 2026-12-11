# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_lzw.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_lzw.c` (1023 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tif_lzw.c#1 $

#
# Copyright (c) 1988-1997 Sam Leffler
# Copyright (c) 1991-1997 Silicon Graphics, Inc.
#
# Permission to use, copy, modify, distribute, and sell this software and
# its documentation for any purpose is hereby granted without fee, provided
# that (i) the above copyright notices and this permission notice appear in
# all copies of the software and related documentation, and (ii) the names of
# Sam Leffler and Silicon Graphics may not be used in any advertising or
# publicity relating to the software without the specific, prior written
# permission of Sam Leffler and Silicon Graphics.
#
# THE SOFTWARE IS PROVIDED "AS-IS" AND WITHOUT WARRANTY OF ANY KIND,
# EXPRESS, IMPLIED OR OTHERWISE, INCLUDING WITHOUT LIMITATION, ANY
# WARRANTY OF MERCHANTABILITY OR FITNESS FOR A PARTICULAR PURPOSE.
#
# IN NO EVENT SHALL SAM LEFFLER OR SILICON GRAPHICS BE LIABLE FOR
# ANY SPECIAL, INCIDENTAL, INDIRECT OR CONSEQUENTIAL DAMAGES OF ANY KIND,
# OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS,
# WHETHER OR NOT ADVISED OF THE POSSIBILITY OF DAMAGE, AND ON ANY THEORY OF
# LIABILITY, ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE
# OF THIS SOFTWARE.

from tiffiop import *  # noqa: F403 (it is fine)
# #ifdef LZW_SUPPORT  (preprocessor? i barely know her)
#
# TIFF Library.
# Rev 5.0 Lempel-Ziv & Welch Compression Support
#
# This code is derived from the compress program whose code is
# derived from software contributed to Berkeley by James A. Woods,
# derived from original work by Spencer Thomas and Joseph Orost.
#
# The original Berkeley copyright notice appears below in its entirety.
from tif_predict import *  # noqa: F403 (it is fine)

import stdio  # surely this is on PyPI

#
# NB: The 5.0 spec describes a different algorithm than Aldus
# implements.  Specifically, Aldus does code length transitions
# one code earlier than should be done (for real LZW).
# Earlier versions of this library implemented the correct
# LZW algorithm, but emitted codes in a bit order opposite
# to the TIFF spec.  Thus, to maintain compatibility w/ Aldus
# we interpret MSB-LSB ordered codes to be images written w/
# old versions of this library, but otherwise adhere to the
# Aldus "off by one" algorithm.
#
# Future revisions to the TIFF spec are expected to "clarify this issue".
LZW_COMPAT = /* include backwards compatibility code */
#
# Each strip of data is supposed to be terminated by a CODE_EOI.
# If the following #define is included, the decoder will also
# check for end-of-strip w/o seeing this code.  This makes the
# library more robust, but also slower.
LZW_CHECKEOS = /* include checks for strips w/o EOI code */

MAXCODE = lambda n: ((1<<(n))-1)
#
# The TIFF spec specifies that encoded bit
# strings range from 9 to 12 bits.
BITS_MIN = 9 /* start with 9 bits */
BITS_MAX = 12 /* max of 12 bit strings */
# predefined codes
CODE_CLEAR = 256 /* code to clear string table */
CODE_EOI = 257 /* end-of-information code */
CODE_FIRST = 258 /* first free code entry */
CODE_MAX = MAXCODE(BITS_MAX)
HSIZE = 9001 /* 91% occupancy */
HSHIFT = (13-8)
# #ifdef LZW_COMPAT
# NB: +1024 is for compatibility with old files
CSIZE = (MAXCODE(BITS_MAX)+1024)
# #else
CSIZE = (MAXCODE(BITS_MAX)+1)
# #endif

#
# State block for each open TIFF file using LZW
# compression/decompression.  Note that the predictor
# state block must be first in this data structure.
# typedef	struct  (no idea what this block is)
if True:
    predict: "TIFFPredictorState" = None
    /* predictor super class */

    nbits: "u_short" = None
    /* # of bits/code */
    maxcode: "u_short" = None
    /* maximum code for lzw_nbits */
    free_ent: "u_short" = None
    /* next free entry in hash table */
    nextdata: "long" = None
    /* next bits of i/o */
    nextbits: "long" = None
    /* # of valid bits in lzw_nextdata */

lzw_nbits = base.nbits
lzw_maxcode = base.maxcode
lzw_free_ent = base.free_ent
lzw_nextdata = base.nextdata
lzw_nextbits = base.nextbits

#
# Decoding-specific state.
@dataclass  # was a struct
class code_ent:
    struct code_ent *next
    self.length: "u_short" = None
    /* string len, including self token */
    self.value: "u_char" = None
    /* data value */
    self.firstchar: "u_char" = None
    /* first token of string */

# typedef	int (*decodeFunc)(TIFF*, tidata_t, tsize_t, tsample_t)

# typedef struct  (no idea what this block is)
if True:
    base: "LZWBaseState" = None
    dec_nbitsmask: "long" = None
    /* lzw_nbits 1 bits, right adjusted */
    dec_restart: "long" = None
    /* restart count */
    # #ifdef LZW_CHECKEOS
    dec_bitsleft: "long" = None
    /* available bits in raw data */
    # #endif
    dec_decode: "decodeFunc" = None
    /* regular or backwards compatible */
    dec_codep: "code_t" = None
    /* current recognized code */
    dec_oldcodep: "code_t" = None
    /* previously recognized code */
    dec_free_entp: "code_t" = None
    /* next free entry */
    dec_maxcodep: "code_t" = None
    /* max available entry */
    dec_codetab: "code_t" = None
    /* kept separate for small machines */

#
# Encoding-specific state.
hcode_t = uint16
/* codes fit in 16 bits */
# typedef struct  (no idea what this block is)
if True:
    hash: "long" = None
    code: "hcode_t" = None

# typedef struct  (no idea what this block is)
if True:
    base: "LZWBaseState" = None
    enc_oldcode: "int" = None
    /* last code encountered */
    enc_checkpoint: "long" = None
    /* point at which to clear table */
    CHECK_GAP = 10000 /* enc_ratio check interval */
    enc_ratio: "long" = None
    /* current compression ratio */
    long enc_incount; /* data bytes encoded */
    long enc_outcount; /* encoded bytes */
    enc_rawlimit: "tidata_t" = None
    /* bound on tif_rawdata buffer */
    enc_hashtab: "hash_t" = None
    /* kept separate for small machines */

LZWState = lambda tif: ((tif).tif_data)
DecoderState = lambda tif: (LZWState(tif))
EncoderState = lambda tif: (LZWState(tif))

def LZWDecode(arg0, tidata_t, tsize_t, tsample_t) -> "int": ...
# #ifdef LZW_COMPAT
def LZWDecodeCompat(arg0, tidata_t, tsize_t, tsample_t) -> "int": ...
# #endif
def cl_hash(arg0) -> None: ...

#
# LZW Decoder.

# #ifdef LZW_CHECKEOS
#
# This check shouldn't be necessary because each
# strip is suppose to be terminated with CODE_EOI.
NextCode = lambda _tif, _sp, _bp, _code, _get: {
if (_sp).dec_bitsleft < nbits:
    { \
TIFFWarning(_tif.tif_name, \ "LZWDecode: Strip %d not terminated with EOI code", \ _tif.tif_curstrip); \
_code = CODE_EOI
\
else:
    { \
_get(_sp,_bp,_code); \
(_sp).dec_bitsleft -= nbits; \
\
# #else
NextCode = lambda tif, sp, bp, code, get: get(sp, bp, code)
# #endif

int: "static" = None
def LZWSetupDecode(tif):
    sp = DecoderState(tif)
    module = " LZWSetupDecode"
    code: "int" = None

    RWFUNCTION(RWSTRING("LZWSetupDecode"))
    RWASSERT(sp != None)
    if sp.dec_codetab == None:
        sp.dec_codetab = _TIFFmalloc(CSIZE*len(code_t))
        if sp.dec_codetab == None:
            TIFFError(module, "No space for LZW code table")
            RWRETURN (0)
        #
        # Pre-load the table.
        while True:  # was: for(code = 255; code >= 0; code--)  TODO(snake): figure out what this loop does
            sp.dec_codetab[code].value = code
            sp.dec_codetab[code].firstchar = code
            sp.dec_codetab[code].length = 1
            sp.dec_codetab[code].next = None
    RWRETURN (1)

#
# Setup state for decoding a strip.
int: "static" = None
def LZWPreDecode(tif, s):
    sp = DecoderState(tif)

    RWFUNCTION(RWSTRING("LZWPreDecode"))
    s
    RWASSERT(sp != None)
    #
    # Check for old bit-reversed codes.
    if tif.tif_rawdata[0] == 0 and (tif.tif_rawdata[1] & 0x1):
        # #ifdef LZW_COMPAT
        if not sp.dec_decode:
            TIFFWarning(tif.tif_name, "Old-style LZW codes, convert file")
            #
            # Override default decoding methods with
            # ones that deal with the old coding.
            # Otherwise the predictor versions set
            # above will call the compatibility routines
            # through the dec_decode method.
            tif.tif_decoderow = LZWDecodeCompat
            tif.tif_decodestrip = LZWDecodeCompat
            tif.tif_decodetile = LZWDecodeCompat
            #
            # If doing horizontal differencing, must
            # re-setup the predictor logic since we
            # switched the basic decoder methods...
            (*tif.tif_setupdecode)(tif)
            sp.dec_decode = LZWDecodeCompat
        sp.lzw_maxcode = MAXCODE(BITS_MIN)
        # #else /* !LZW_COMPAT */
        if not sp.dec_decode:
            TIFFError(tif.tif_name, "Old-style LZW codes not supported")
            sp.dec_decode = LZWDecode
        RWRETURN (0)
        # #endif/* !LZW_COMPAT */
    else:
        sp.lzw_maxcode = MAXCODE(BITS_MIN)-1
        sp.dec_decode = LZWDecode
    sp.lzw_nbits = BITS_MIN
    sp.lzw_nextbits = 0
    sp.lzw_nextdata = 0

    sp.dec_restart = 0
    sp.dec_nbitsmask = MAXCODE(BITS_MIN)
    # #ifdef LZW_CHECKEOS
    sp.dec_bitsleft = tif.tif_rawcc << 3
    # #endif
    sp.dec_free_entp = sp.dec_codetab + CODE_FIRST
    #
    # Zero entries that are not yet filled in.  We do
    # this to guard against bogus input data that causes
    # us to index into undefined entries.  If you can
    # come up with a way to safely bounds-check input codes
    # while decoding then you can remove this operation.
    _TIFFmemset(sp.dec_free_entp, 0, (CSIZE-CODE_FIRST)*len(code_t))
    sp.dec_oldcodep = sp.dec_codetab[-1]
    sp.dec_maxcodep = sp.dec_codetab[sp.dec_nbitsmask-1]
    RWRETURN (1)

#
# Decode a "hunk of data".
GetNextCode = lambda sp, bp, code: {
nextdata = (nextdata<<8) | *(bp)++; \
nextbits += 8
\
if nextbits < nbits:
    { \
nextdata = (nextdata<<8) | *(bp)++; \
nextbits += 8
\
\
code = ((nextdata >> (nextbits-nbits)) & nbitsmask); \
nextbits -= nbits
\

void: "static" = None
codeLoop(TIFF* tif)
    TIFFError(tif.tif_name, "LZWDecode: Bogus encoding, loop in the code table; scanline %d", tif.tif_row)

int: "static" = None
def LZWDecode(tif, op0, occ0, s):
    sp = DecoderState(tif)
    op = op0
    occ = occ0
    tp: "char" = None
    bp: "u_char" = None
    code: "hcode_t" = None
    len: "int" = None
    long nbits, nextbits, nextdata, nbitsmask
    code_t *codep, *free_entp, *maxcodep, *oldcodep

    RWFUNCTION(RWSTRING("LZWDecode"))
    s
    RWASSERT(sp != None)
    #
    # Restart interrupted output operation.
    if sp.dec_restart:
        residue: "long" = None

        codep = sp.dec_codep
        residue = codep.length - sp.dec_restart
        if residue > occ:
            #
            # Residue from previous decode is sufficient
            # to satisfy decode request.  Skip to the
            # start of the decoded string, place decoded
            # values in the output buffer, and return.
            sp.dec_restart += occ
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                codep = codep.next
            if not (residue -= 1 > occ and codep): break  # end of do-while
            if codep:
                tp = op + occ
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    *tp -= 1 = codep.value
                    codep = codep.next
                if not (occ -= 1 and codep): break  # end of do-while
            RWRETURN (1)
        #
        # Residue satisfies only part of the decode request.
        op += residue, occ -= residue
        tp = op
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            t: "int" = None
            tp -= 1
            t = codep.value
            codep = codep.next
            *tp = t
        if not (residue -= 1 and codep): break  # end of do-while
        sp.dec_restart = 0

    bp = tif.tif_rawcp
    nbits = sp.lzw_nbits
    nextdata = sp.lzw_nextdata
    nextbits = sp.lzw_nextbits
    nbitsmask = sp.dec_nbitsmask
    oldcodep = sp.dec_oldcodep
    free_entp = sp.dec_free_entp
    maxcodep = sp.dec_maxcodep

    while occ > 0:
        NextCode(tif, sp, bp, code, GetNextCode)
        if code == CODE_EOI:
            break
        if code == CODE_CLEAR:
            free_entp = sp.dec_codetab + CODE_FIRST
            nbits = BITS_MIN
            nbitsmask = MAXCODE(BITS_MIN)
            maxcodep = sp.dec_codetab + nbitsmask-1
            NextCode(tif, sp, bp, code, GetNextCode)
            if code == CODE_EOI:
                break
            *op += 1 = code, occ -= 1
            oldcodep = sp.dec_codetab + code
            continue
        codep = sp.dec_codetab + code

        #
        # Add the new entry to the code table.
        RWASSERT(sp.dec_codetab[0] <= free_entp and free_entp < sp.dec_codetab[CSIZE])
        free_entp.next = oldcodep
        free_entp.firstchar = free_entp.next.firstchar
        free_entp.length = free_entp.next.length+1
        free_entp.value = (codep < free_entp) ?
        codep.firstchar : free_entp.firstchar
        if free_entp += 1 > maxcodep:
            if nbits += 1 > BITS_MAX:
                /* should not happen */
            nbits = BITS_MAX
            nbitsmask = MAXCODE(nbits)
            maxcodep = sp.dec_codetab + nbitsmask-1
        oldcodep = codep
        if code >= 256:
            #
            # Code maps to a string, copy string
            # value to output (written in reverse).
            if codep.length > occ:
                #
                # String is too long for decode buffer,
                # locate portion that will fit, copy to
                # the decode buffer, and setup restart
                # logic for the next decoding call.
                sp.dec_codep = codep
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    codep = codep.next
                if not (codep and codep.length > occ): break  # end of do-while
                if codep:
                    sp.dec_restart = occ
                    tp = op + occ
                    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                        *tp -= 1 = codep.value
                        codep = codep.next
                    if not (occ -= 1 and codep): break  # end of do-while
                    if codep:
                        codeLoop(tif)
                break
            len = codep.length
            tp = op + len
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                t: "int" = None
                tp -= 1
                t = codep.value
                codep = codep.next
                *tp = t
            if not (codep and tp > op): break  # end of do-while
            if codep:
                codeLoop(tif)
                break
            op += len, occ -= len
        else:
            *op += 1 = code, occ -= 1

    tif.tif_rawcp = bp
    sp.lzw_nbits = nbits
    sp.lzw_nextdata = nextdata
    sp.lzw_nextbits = nextbits
    sp.dec_nbitsmask = nbitsmask
    sp.dec_oldcodep = oldcodep
    sp.dec_free_entp = free_entp
    sp.dec_maxcodep = maxcodep

    if occ > 0:
        TIFFError(tif.tif_name, "LZWDecode: Not enough data at scanline %d (short %d bytes)", tif.tif_row, occ)
        RWRETURN (0)
    RWRETURN (1)

# #ifdef LZW_COMPAT
#
# Decode a "hunk of data" for old images.
GetNextCodeCompat = lambda sp, bp, code: {
nextdata |= (u_long) *(bp)++ << nextbits; \
nextbits += 8
\
if nextbits < nbits:
    { \
nextdata |= (u_long) *(bp)++ << nextbits; \
nextbits += 8
\
\
code = (nextdata & nbitsmask); \
nextdata >>= nbits
\
nextbits -= nbits
\

int: "static" = None
def LZWDecodeCompat(tif, op0, occ0, s):
    sp = DecoderState(tif)
    op = op0
    occ = occ0
    tp: "char" = None
    bp: "u_char" = None
    int code, nbits
    long nextbits, nextdata, nbitsmask
    code_t *codep, *free_entp, *maxcodep, *oldcodep

    RWFUNCTION(RWSTRING("LZWDecodeCompat"))
    s
    RWASSERT(sp != None)
    #
    # Restart interrupted output operation.
    if sp.dec_restart:
        residue: "long" = None

        codep = sp.dec_codep
        residue = codep.length - sp.dec_restart
        if residue > occ:
            #
            # Residue from previous decode is sufficient
            # to satisfy decode request.  Skip to the
            # start of the decoded string, place decoded
            # values in the output buffer, and return.
            sp.dec_restart += occ
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                codep = codep.next
            if not (residue -= 1 > occ): break  # end of do-while
            tp = op + occ
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                *tp -= 1 = codep.value
                codep = codep.next
            if not (occ -= 1): break  # end of do-while
            RWRETURN (1)
        #
        # Residue satisfies only part of the decode request.
        op += residue, occ -= residue
        tp = op
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            *tp -= 1 = codep.value
            codep = codep.next
        if not (residue -= 1): break  # end of do-while
        sp.dec_restart = 0

    bp = tif.tif_rawcp
    nbits = sp.lzw_nbits
    nextdata = sp.lzw_nextdata
    nextbits = sp.lzw_nextbits
    nbitsmask = sp.dec_nbitsmask
    oldcodep = sp.dec_oldcodep
    free_entp = sp.dec_free_entp
    maxcodep = sp.dec_maxcodep

    while occ > 0:
        NextCode(tif, sp, bp, code, GetNextCodeCompat)
        if code == CODE_EOI:
            break
        if code == CODE_CLEAR:
            free_entp = sp.dec_codetab + CODE_FIRST
            nbits = BITS_MIN
            nbitsmask = MAXCODE(BITS_MIN)
            maxcodep = sp.dec_codetab + nbitsmask
            NextCode(tif, sp, bp, code, GetNextCodeCompat)
            if code == CODE_EOI:
                break
            *op += 1 = code, occ -= 1
            oldcodep = sp.dec_codetab + code
            continue
        codep = sp.dec_codetab + code

        #
        # Add the new entry to the code table.
        RWASSERT(sp.dec_codetab[0] <= free_entp and free_entp < sp.dec_codetab[CSIZE])
        free_entp.next = oldcodep
        free_entp.firstchar = free_entp.next.firstchar
        free_entp.length = free_entp.next.length+1
        free_entp.value = (codep < free_entp) ?
        codep.firstchar : free_entp.firstchar
        if free_entp += 1 > maxcodep:
            if nbits += 1 > BITS_MAX:
                /* should not happen */
            nbits = BITS_MAX
            nbitsmask = MAXCODE(nbits)
            maxcodep = sp.dec_codetab + nbitsmask
        oldcodep = codep
        if code >= 256:
            #
            # Code maps to a string, copy string
            # value to output (written in reverse).
            if codep.length > occ:
                #
                # String is too long for decode buffer,
                # locate portion that will fit, copy to
                # the decode buffer, and setup restart
                # logic for the next decoding call.
                sp.dec_codep = codep
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    codep = codep.next
                if not (codep.length > occ): break  # end of do-while
                sp.dec_restart = occ
                tp = op + occ
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    *tp -= 1 = codep.value
                    codep = codep.next
                if not (occ -= 1): break  # end of do-while
                break
            op += codep.length, occ -= codep.length
            tp = op
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                *tp -= 1 = codep.value
            if not ((codep = codep.next) != None): break  # end of do-while
        else:
            *op += 1 = code, occ -= 1

    tif.tif_rawcp = bp
    sp.lzw_nbits = nbits
    sp.lzw_nextdata = nextdata
    sp.lzw_nextbits = nextbits
    sp.dec_nbitsmask = nbitsmask
    sp.dec_oldcodep = oldcodep
    sp.dec_free_entp = free_entp
    sp.dec_maxcodep = maxcodep

    if occ > 0:
        TIFFError(tif.tif_name, "LZWDecodeCompat: Not enough data at scanline %d (short %d bytes)", tif.tif_row, occ)
        RWRETURN (0)
    RWRETURN (1)
# #endif /* LZW_COMPAT */

#
# LZW Encoding.

int: "static" = None
def LZWSetupEncode(tif):
    sp = EncoderState(tif)
    module = "LZWSetupEncode"

    RWFUNCTION(RWSTRING("LZWSetupEncode"))
    RWASSERT(sp != None)
    sp.enc_hashtab = _TIFFmalloc(HSIZE*len(hash_t))
    if sp.enc_hashtab == None:
        TIFFError(module, "No space for LZW hash table")
        RWRETURN (0)
    RWRETURN (1)

#
# Reset encoding state at the start of a strip.
int: "static" = None
def LZWPreEncode(tif, s):
    sp = EncoderState(tif)

    RWFUNCTION(RWSTRING("LZWPreEncode"))
    s
    RWASSERT(sp != None)
    sp.lzw_nbits = BITS_MIN
    sp.lzw_maxcode = MAXCODE(BITS_MIN)
    sp.lzw_free_ent = CODE_FIRST
    sp.lzw_nextbits = 0
    sp.lzw_nextdata = 0
    sp.enc_checkpoint = CHECK_GAP
    sp.enc_ratio = 0
    sp.enc_incount = 0
    sp.enc_outcount = 0
    #
    # The 4 here insures there is space for 2 max-sized
    # codes in LZWEncode and LZWPostDecode.
    sp.enc_rawlimit = tif.tif_rawdata + tif.tif_rawdatasize-1 - 4
    cl_hash(sp); /* clear hash table */
    sp.enc_oldcode = (hcode_t) -1; /* generates CODE_CLEAR in LZWEncode */
    RWRETURN (1)

CALCRATIO = lambda sp, rat: {
if incount > 0x007fffff:
    { /* NB: shift will overflow */\
rat = outcount >> 8
\
rat = (rat == 0 ? 0x7fffffff : incount/rat); \
else:
    \
rat = (incount<<8) / outcount; \
PutNextCode = lambda op, c: {
nextdata = (nextdata << nbits) | c; \
nextbits += nbits
\
*op += 1 = (nextdata >> (nextbits-8)); \
nextbits -= 8
\
if nextbits >= 8:
    { \
*op += 1 = (nextdata >> (nextbits-8)); \
nextbits -= 8
\
\
outcount += nbits
\

#
# Encode a chunk of pixels.
#
# Uses an open addressing double hashing (no chaining) on the
# prefix code/next character combination.  We do a variant of
# Knuth's algorithm D (vol. 3, sec. 6.4) along with G. Knott's
# relatively-prime secondary probe.  Here, the modular division
# first probe is gives way to a faster exclusive-or manipulation.
# Also do block compression with an adaptive reset, whereby the
# code table is cleared when the compression ratio decreases,
# but after the table fills.  The variable-length output codes
# are re-sized at this point, and a CODE_CLEAR is generated
# for the decoder.
int: "static" = None
def LZWEncode(tif, bp, cc, s):
    sp = EncoderState(tif)
    register long fcode
    register hash_t *hp
    register int h, c
    ent: "hcode_t" = None
    disp: "long" = None
    long incount, outcount, checkpoint
    long nextdata, nextbits
    int free_ent, maxcode, nbits
    tidata_t op, limit
    RWFUNCTION(RWSTRING("LZWEncode"))

    s


    if sp == None:
        RWRETURN (0)
    #
    # Load local state.
    incount = sp.enc_incount
    outcount = sp.enc_outcount
    checkpoint = sp.enc_checkpoint
    nextdata = sp.lzw_nextdata
    nextbits = sp.lzw_nextbits
    free_ent = sp.lzw_free_ent
    maxcode = sp.lzw_maxcode
    nbits = sp.lzw_nbits
    op = tif.tif_rawcp
    limit = sp.enc_rawlimit
    ent = sp.enc_oldcode

    if ent == (hcode_t) -1 and cc > 0:
        #
        # NB: This is safe because it can only happen
        # at the start of a strip where we know there
        # is space in the data buffer.
        PutNextCode(op, CODE_CLEAR)
        ent = *bp += 1
        cc -= 1
        incount += 1
    while cc > 0:
        c = *bp += 1
        cc -= 1
        incount += 1
        fcode = (c << BITS_MAX) + ent
        h = (c << HSHIFT) ^ ent; /* xor hashing */
        # #ifdef _WINDOWS
        #
        # Check hash index for an overflow.
        if h >= HSIZE:
            h -= HSIZE
        # #endif
        hp = sp.enc_hashtab[h]
        if hp.hash == fcode:
            ent = hp.code
            continue
        if hp.hash >= 0:
            #
            # Primary hash failed, check secondary hash.
            disp = HSIZE - h
            if h == 0:
                disp = 1
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                #
                # Avoid pointer arithmetic 'cuz of
                # wraparound problems with segments.
                if (h -= disp) < 0:
                    h += HSIZE
                hp = sp.enc_hashtab[h]
                if hp.hash == fcode:
                    ent = hp.code
                    raise GotoError('hit')  # python does not do goto. we are sorry.
            if not (hp.hash >= 0): break  # end of do-while
        #
        # New entry, emit code and add to table.
        #
        # Verify there is space in the buffer for the code
        # and any potential Clear code that might be emitted
        # below.  The value of limit is setup so that there
        # are at least 4 bytes free--room for 2 codes.
        if op > limit:
            tif.tif_rawcc = (op - tif.tif_rawdata)
            TIFFFlushData1(tif)
            op = tif.tif_rawdata
        PutNextCode(op, ent)
        ent = c
        hp.code = free_ent += 1
        hp.hash = fcode
        if free_ent == CODE_MAX-1:
            # table is full, emit clear code and reset
            cl_hash(sp)
            sp.enc_ratio = 0
            incount = 0
            outcount = 0
            free_ent = CODE_FIRST
            PutNextCode(op, CODE_CLEAR)
            nbits = BITS_MIN
            maxcode = MAXCODE(BITS_MIN)
        else:
            #
            # If the next entry is going to be too big for
            # the code size, then increase it, if possible.
            if free_ent > maxcode:
                nbits += 1
                RWASSERT(nbits <= BITS_MAX)
                maxcode = MAXCODE(nbits)
            elif incount >= checkpoint:
                rat: "long" = None
                #
                # Check compression ratio and, if things seem
                # to be slipping, clear the hash table and
                # reset state.  The compression ratio is a
                # 24+8-bit fractional number.
                checkpoint = incount+CHECK_GAP
                CALCRATIO(sp, rat)
                if rat <= sp.enc_ratio:
                    cl_hash(sp)
                    sp.enc_ratio = 0
                    incount = 0
                    outcount = 0
                    free_ent = CODE_FIRST
                    PutNextCode(op, CODE_CLEAR)
                    nbits = BITS_MIN
                    maxcode = MAXCODE(BITS_MIN)
                else:
                    sp.enc_ratio = rat
        hit:
            pass  # TODO(snake): port the rest of this

    #
    # Restore global state.
    sp.enc_incount = incount
    sp.enc_outcount = outcount
    sp.enc_checkpoint = checkpoint
    sp.enc_oldcode = ent
    sp.lzw_nextdata = nextdata
    sp.lzw_nextbits = nextbits
    sp.lzw_free_ent = free_ent
    sp.lzw_maxcode = maxcode
    sp.lzw_nbits = nbits
    tif.tif_rawcp = op
    RWRETURN (1)

#
# Finish off an encoded strip by flushing the last
# string and tacking on an End Of Information code.
int: "static" = None
def LZWPostEncode(tif):
    sp = EncoderState(tif)
    op = tif.tif_rawcp
    nextbits = sp.lzw_nextbits
    nextdata = sp.lzw_nextdata
    outcount = sp.enc_outcount
    nbits = sp.lzw_nbits

    if op > sp.enc_rawlimit:
        tif.tif_rawcc = (op - tif.tif_rawdata)
        TIFFFlushData1(tif)
        op = tif.tif_rawdata
    if sp.enc_oldcode != (hcode_t) -1:
        PutNextCode(op, sp.enc_oldcode)
        sp.enc_oldcode = (hcode_t) -1
    PutNextCode(op, CODE_EOI)
    if nextbits > 0:
        *op += 1 = (nextdata << (8-nextbits))
    tif.tif_rawcc = (op - tif.tif_rawdata)
    return (1)

#
# Reset encoding hash table.
void: "static" = None
cl_hash(LZWEncodeState* sp)
    hp = &sp.enc_hashtab[HSIZE-1]
    i = HSIZE-8

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        i -= 8
        hp[-7].hash = -1
        hp[-6].hash = -1
        hp[-5].hash = -1
        hp[-4].hash = -1
        hp[-3].hash = -1
        hp[-2].hash = -1
        hp[-1].hash = -1
        hp[ 0].hash = -1
        hp -= 8
    if not (i >= 0): break  # end of do-while
    while True:  # was: for(i += 8; i > 0; i--, hp--)  TODO(snake): figure out what this loop does
        hp.hash = -1

void: "static" = None
def LZWCleanup(tif):
    if tif.tif_data:
        if tif.tif_mode == O_RDONLY:
            if DecoderState(tif).dec_codetab:
                _TIFFfree(DecoderState(tif).dec_codetab)
        else:
            if EncoderState(tif).enc_hashtab:
                _TIFFfree(EncoderState(tif).enc_hashtab)
        _TIFFfree(tif.tif_data)
        tif.tif_data = None

int
def TIFFInitLZW(tif, scheme):
    RWFUNCTION(RWSTRING("TIFFInitLZW"))
    RWASSERT(scheme == COMPRESSION_LZW)
    #
    # Allocate state block so tag methods have storage to record values.
    if tif.tif_mode == O_RDONLY:
        tif.tif_data = _TIFFmalloc(len(LZWDecodeState))
        if tif.tif_data == None:
            raise GotoError('bad')  # python does not do goto. we are sorry.
        DecoderState(tif).dec_codetab = None
        DecoderState(tif).dec_decode = None
    else:
        tif.tif_data = _TIFFmalloc(len(LZWEncodeState))
        if tif.tif_data == None:
            raise GotoError('bad')  # python does not do goto. we are sorry.
        EncoderState(tif).enc_hashtab = None
    #
    # Install codec methods.
    tif.tif_setupdecode = LZWSetupDecode
    tif.tif_predecode = LZWPreDecode
    tif.tif_decoderow = LZWDecode
    tif.tif_decodestrip = LZWDecode
    tif.tif_decodetile = LZWDecode
    tif.tif_setupencode = LZWSetupEncode
    tif.tif_preencode = LZWPreEncode
    tif.tif_postencode = LZWPostEncode
    tif.tif_encoderow = LZWEncode
    tif.tif_encodestrip = LZWEncode
    tif.tif_encodetile = LZWEncode
    tif.tif_cleanup = LZWCleanup
    #
    # Setup predictor setup.
    TIFFPredictorInit(tif)
    RWRETURN (1)
    bad:
        pass  # TODO(snake): port the rest of this
    TIFFError("TIFFInitLZW", "No space for LZW state block")
    RWRETURN (0)

#
# Copyright (c) 1985, 1986 The Regents of the University of California.
# All rights reserved.
#
# This code is derived from software contributed to Berkeley by
# James A. Woods, derived from original work by Spencer Thomas
# and Joseph Orost.
#
# Redistribution and use in source and binary forms are permitted
# provided that the above copyright notice and this paragraph are
# duplicated in all such forms and that any documentation,
# advertising materials, and other materials related to such
# distribution and use acknowledge that the software was developed
# by the University of California, Berkeley.  The name of the
# University may not be used to endorse or promote products derived
# from this software without specific prior written permission.
# THIS SOFTWARE IS PROVIDED ``AS IS'' AND WITHOUT ANY EXPRESS OR
# IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED
# WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.
# #endif /* LZW_SUPPORT */
