# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_fax3.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_fax3.c` (1574 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tif_fax3.c#1 $

#
# Copyright (c) 1990-1997 Sam Leffler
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
# #ifdef CCITT_SUPPORT  (preprocessor? i barely know her)
#
# TIFF Library.
#
# CCITT Group 3 (T.4) and Group 4 (T.6) Compression Support.
#
# This file contains support for decoding and encoding TIFF
# compression algorithms 2, 3, 4, and 32771.
#
# Decoder support is derived, with permission, from the code
# in Frank Cringle's viewfax program;
# Copyright (C) 1990, 1995  Frank D. Cringle.
from tif_fax3 import *  # noqa: F403 (it is fine)
G3CODES = True
from t4 import *  # noqa: F403 (it is fine)
import stdio  # surely this is on PyPI

#
# NB: define PURIFY if you're using purify and you want
# to avoid some harmless array bounds complaints that
# can happen in the _TIFFFax3fillruns routine.

#
# Compression+decompression state blocks are
# derived from this ``base state'' block.
# typedef struct  (no idea what this block is)
if True:
    mode: "int" = None
    /* operating mode */
    rowbytes: "uint32" = None
    /* bytes in a decoded scanline */
    rowpixels: "uint32" = None
    /* pixels in a scanline */

    cleanfaxdata: "uint16" = None
    /* CleanFaxData tag */
    badfaxrun: "uint32" = None
    /* BadFaxRun tag */
    badfaxlines: "uint32" = None
    /* BadFaxLines tag */
    groupoptions: "uint32" = None
    /* Group 3/4 options tag */
    recvparams: "uint32" = None
    /* encoded Class 2 session params */
    subaddress: "char" = None
    /* subaddress string */
    uint32 recvtime; /* time spent receiving (secs) */
    vgetparent: "TIFFVGetMethod" = None
    /* super-class method */
    vsetparent: "TIFFVSetMethod" = None
    /* super-class method */
Fax3State = lambda tif: ((tif).tif_data)

# typedef struct  (no idea what this block is)
if True:
    b: "Fax3BaseState" = None
    bitmap: "u_char" = None
    /* bit reversal table */
    data: "uint32" = None
    /* current i/o byte/word */
    bit: "int" = None
    /* current i/o bit in byte */
    EOLcnt: "int" = None
    /* count of EOL codes recognized */
    fill: "TIFFFaxFillFunc" = None
    /* fill routine */
    runs: "uint32" = None
    /* b&w runs for current/previous row */
    refruns: "uint32" = None
    /* runs for reference line */
    curruns: "uint32" = None
    /* runs for current line */
DecoderState = lambda tif: (Fax3State(tif))

# typedef enum
# typedef struct  (no idea what this block is)
if True:
    b: "Fax3BaseState" = None
    data: "int" = None
    /* current i/o byte */
    bit: "int" = None
    /* current i/o bit in byte */
    tag: "Ttag" = None
    /* encoding state */
    refline: "u_char" = None
    /* reference line for 2d decoding */
    k: "int" = None
    /* #rows left that can be 2d encoded */
    maxk: "int" = None
    /* max #rows that can be 2d encoded */
EncoderState = lambda tif: (Fax3State(tif))

is2DEncoding = lambda sp: None
(sp.b.groupoptions & GROUP3OPT_2DENCODING)
isAligned = lambda p,t: ((((p)) & (len(t)-1)) == 0)

#
# Group 3 and Group 4 Decoding.

#
# These macros glue the TIFF library state to
# the state expected by Frank's decoder.
DECLARE_STATE = lambda tif, sp, mod: None
module = mod
\
sp = DecoderState(tif); \
a0: "int" = None
/* reference element */ \
lastx = sp.b.rowpixels
/* last element in row */ \
BitAcc: "uint32" = None
/* bit accumulator */ \
BitsAvail: "int" = None
/* # valid bits in BitAcc */ \
RunLength: "int" = None
/* length of current run */ \
cp: "u_char" = None
/* next byte of input data */ \
ep: "u_char" = None
/* end of input data */ \
pa: "uint32" = None
/* place to stuff next run */ \
thisrun: "uint32" = None
/* current row's run array */ \
EOLcnt: "int" = None
/* # EOL codes recognized */ \
bitmap = sp.bitmap
/* input data bit reverser */ \
TabEnt: "TIFFFaxTabEnt" = None
DECLARE_STATE_2D = lambda tif, sp, mod: None
DECLARE_STATE(tif, sp, mod); \
b1: "int" = None
/* next change on prev line */ \
uint32* pb /* next run in reference line */\
#
# Load any state that may be changed during decoding.
CACHE_STATE = lambda tif, sp: do {
BitAcc = sp.data
\
BitsAvail = sp.bit
\
EOLcnt = sp.EOLcnt
\
cp = tif.tif_rawcp; \
ep = cp + tif.tif_rawcc
\
while 0:
    #
    # Save state possibly changed during decoding.
    UNCACHE_STATE = lambda tif, sp: do {
    sp.bit = BitsAvail
    \
sp.data = BitAcc
\
sp.EOLcnt = EOLcnt
\
tif.tif_rawcc -= cp - tif.tif_rawcp; \
tif.tif_rawcp = cp; \
while 0:

    #
    # Setup state for decoding a strip.
    int: "static" = None
def Fax3PreDecode(tif, s):
    sp = DecoderState(tif)

    RWFUNCTION(RWSTRING("Fax3PreDecode"))

    s
    RWASSERT(sp != None)
    sp.bit = 0
    /* force initial read */
    sp.data = 0
    sp.EOLcnt = 0
    /* force initial scan for EOL */
    #
    # Decoder assumes lsb-to-msb bit order.  Note that we select
    # this here rather than in Fax3SetupState so that viewers can
    # hold the image open, fiddle with the FillOrder tag value,
    # and then re-decode the image.  Otherwise they'd need to close
    # and open the image to get the state reset.
    sp.bitmap =
    TIFFGetBitRevTable(tif.tif_dir.td_fillorder != FILLORDER_LSB2MSB)
    if sp.refruns:
        { /* init reference line to white */
    sp.refruns[0] = sp.b.rowpixels
    sp.refruns[1] = 0
def RWRETURN(): ...

#
# Routine for handling various errors/conditions.
# Note how they are "glued into the decoder" by
# overriding the definitions used by the decoder.

void: "static" = None
def Fax3Unexpected(module, tif, a0):
    TIFFError(module, "%s: Bad code word at scanline %d (x %lu)", tif.tif_name, tif.tif_row, a0)
unexpected = lambda table, a0: Fax3Unexpected(module, tif, a0)

void: "static" = None
def Fax3Extension(module, tif, a0):
    TIFFError(module, "%s: Uncompressed data (not supported) at scanline %d (x %lu)", tif.tif_name, tif.tif_row, a0)
extension = lambda a0: Fax3Extension(module, tif, a0)

void: "static" = None
def Fax3BadLength(module, tif, a0, lastx):
    TIFFWarning(module, "%s: %s at scanline %d (got %lu, expected %lu)", tif.tif_name, a0 < lastx ? "Premature EOL" : "Line length mismatch", tif.tif_row, a0, lastx)
badlength = lambda a0,lastx: Fax3BadLength(module, tif, a0, lastx)

void: "static" = None
def Fax3PrematureEOF(module, tif, a0):
    TIFFWarning(module, "%s: Premature EOF at scanline %d (x %lu)", tif.tif_name, tif.tif_row, a0)
prematureEOF = lambda a0: Fax3PrematureEOF(module, tif, a0)

Nop = True

#
# Decode the requested amount of G3 1D-encoded data.
int: "static" = None
def Fax3Decode1D(tif, buf, occ, s):
    DECLARE_STATE(tif, sp, "Fax3Decode1D")

    s
    CACHE_STATE(tif, sp)
    thisrun = sp.curruns
    while occ > 0:
        a0 = 0
        RunLength = 0
        pa = thisrun
        # #ifdef FAX3_DEBUG
        print("\nBitAcc=%08X, BitsAvail = %d\n", BitAcc, BitsAvail)
        print("-------------------- %d\n", tif.tif_row)
        fflush(stdout)
        # #endif
        SYNC_EOL(EOF1D)
        EXPAND1D(EOF1Da)
        (*sp.fill)(buf, thisrun, pa, lastx)
        buf += sp.b.rowbytes
        occ -= sp.b.rowbytes
        if occ != 0:
            tif.tif_row += 1
        continue
        EOF1D: /* premature EOF */
        CLEANUP_RUNS()
        EOF1Da: /* premature EOF */
        (*sp.fill)(buf, thisrun, pa, lastx)
        UNCACHE_STATE(tif, sp)
        return (-1)
    UNCACHE_STATE(tif, sp)
    return (1)

SWAP = lambda t,a,b: { t x; x = (a); (a) = (b); (b) = x; }
#
# Decode the requested amount of G3 2D-encoded data.
int: "static" = None
def Fax3Decode2D(tif, buf, occ, s):
    DECLARE_STATE_2D(tif, sp, "Fax3Decode2D")
    is1D: "int" = None
    /* current line is 1d/2d-encoded */

    s
    CACHE_STATE(tif, sp)
    while occ > 0:
        a0 = 0
        RunLength = 0
        pa = thisrun = sp.curruns
        # #ifdef FAX3_DEBUG
        print("\nBitAcc=%08X, BitsAvail = %d EOLcnt = %d", BitAcc, BitsAvail, EOLcnt)
        # #endif
        SYNC_EOL(EOF2D)
        NeedBits8(1, EOF2D)
        is1D = GetBits(1); /* 1D/2D-encoding tag bit */
        ClrBits(1)
        # #ifdef FAX3_DEBUG
        print(" %s\n-------------------- %d\n", is1D ? "1D" : "2D", tif.tif_row)
        fflush(stdout)
        # #endif
        pb = sp.refruns
        b1 = *pb += 1
        if is1D:
            EXPAND1D(EOF2Da)
        else:
            EXPAND2D(EOF2Da)
        (*sp.fill)(buf, thisrun, pa, lastx)
        SETVAL(0); /* imaginary change for reference */
        SWAP(uint32*, sp.curruns, sp.refruns)
        buf += sp.b.rowbytes
        occ -= sp.b.rowbytes
        if occ != 0:
            tif.tif_row += 1
        continue
        EOF2D: /* premature EOF */
        CLEANUP_RUNS()
        EOF2Da: /* premature EOF */
        (*sp.fill)(buf, thisrun, pa, lastx)
        UNCACHE_STATE(tif, sp)
        return (-1)
    UNCACHE_STATE(tif, sp)
    return (1)
# #undef SWAP

#
# The ZERO & FILL macros must handle spans < 2*sizeof(long) bytes.
# For machines with 64-bit longs this is <16 bytes; otherwise
# this is <8 bytes.  We optimize the code here to reflect the
# machine characteristics.
# #if defined(__alpha) || _MIPS_SZLONG == 64
FILL = lambda n, cp: None
match n:
    { \
case 15:
    (cp)[14] = 0xff
    case 14:(cp)[13] = 0xff
    case 13: (cp)[12] = 0xff
    \
case 12:
    (cp)[11] = 0xff
    case 11:(cp)[10] = 0xff
    case 10: (cp)[9] = 0xff
    \
case 9:
    (cp)[8] = 0xff
    case 8: (cp)[7] = 0xff
    case 7: (cp)[6] = 0xff
    \
case 6:
    (cp)[5] = 0xff
    case 5: (cp)[4] = 0xff
    case 4: (cp)[3] = 0xff
    \
case 3:
    (cp)[2] = 0xff
    case 2: (cp)[1] = 0xff
    \
case 1:
    (cp)[0] = 0xff
    (cp) += (n)
    case 0:
        pass  # TODO(snake): port the rest of this
    \
ZERO = lambda n, cp: None
match n:
    { \
case 15:
    (cp)[14] = 0
    case 14:(cp)[13] = 0
    case 13: (cp)[12] = 0
    \
case 12:
    (cp)[11] = 0
    case 11:(cp)[10] = 0
    case 10: (cp)[9] = 0
    \
case 9:
    (cp)[8] = 0
    case 8: (cp)[7] = 0
    case 7: (cp)[6] = 0
    \
case 6:
    (cp)[5] = 0
    case 5: (cp)[4] = 0
    case 4: (cp)[3] = 0
    \
case 3:
    (cp)[2] = 0
    case 2: (cp)[1] = 0
    \
case 1:
    (cp)[0] = 0
    (cp) += (n)
    case 0:
        pass  # TODO(snake): port the rest of this
    \
# #else
FILL = lambda n, cp: None
match n:
    { \
case 7:
    (cp)[6] = 0xff
    case 6: (cp)[5] = 0xff
    case 5: (cp)[4] = 0xff
    \
case 4:
    (cp)[3] = 0xff
    case 3: (cp)[2] = 0xff
    case 2: (cp)[1] = 0xff
    \
case 1:
    (cp)[0] = 0xff
    (cp) += (n)
    case 0:
        pass  # TODO(snake): port the rest of this
    \
ZERO = lambda n, cp: None
match n:
    { \
case 7:
    (cp)[6] = 0
    case 6: (cp)[5] = 0
    case 5: (cp)[4] = 0
    \
case 4:
    (cp)[3] = 0
    case 3: (cp)[2] = 0
    case 2: (cp)[1] = 0
    \
case 1:
    (cp)[0] = 0
    (cp) += (n)
    case 0:
        pass  # TODO(snake): port the rest of this
    \
# #endif

#
# Bit-fill a row according to the white/black
# runs generated during G3/G4 decoding.
void
_TIFFFax3fillruns(u_char* buf, uint32* runs, uint32* erun, uint32 lastx)
    static const unsigned char _fillmasks[] =
    cp: "u_char" = None
    uint32 x, bx, run
    int32 n, nw
    lp: "long" = None

    RWFUNCTION(RWSTRING("_TIFFFax3fillruns"))

    if (erun-runs)&1:
        *erun += 1 = 0
    x = 0
    while True:  # was: for(; runs < erun; runs += 2)  TODO(snake): figure out what this loop does
        run = runs[0]
        if x+run > lastx or run > lastx:
            run = runs[0] = (lastx - x)
        if run:
            cp = buf + (x>>3)
            bx = x&7
            if run > 8-bx:
                if bx:
                    { /* align to byte boundary */
                *cp += 1 &= 0xff << (8-bx)
                run -= 8-bx
            if (n = run >> 3) != 0:
                { /* multiple bytes to fill */
            if (n/len(long)) > 1:
                #
                # Align to longword boundary and fill.
                while True:  # was: for(; n && !isAligned(cp, long); n--)  TODO(snake): figure out what this loop does
                    *cp += 1 = 0x00
                lp = cp
                nw = (n / len(long))
                n -= nw * len(long)
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    *lp += 1 = 0
                if not (nw -= 1): break  # end of do-while
                cp = lp
            ZERO(n, cp)
            run &= 7
        # #ifdef PURIFY
        if run:
            cp[0] &= 0xff >> run
        # #else
        cp[0] &= 0xff >> run
        # #endif
    else:
        cp[0] &= ~(_fillmasks[run]>>bx)
    x += runs[0]
run = runs[1]
if x+run > lastx or run > lastx:
    run = runs[1] = lastx - x
if run:
    cp = buf + (x>>3)
    bx = x&7
    if run > 8-bx:
        if bx:
            { /* align to byte boundary */
        *cp += 1 |= 0xff >> bx
        run -= 8-bx
    if (n = run>>3) != 0:
        { /* multiple bytes to fill */
    if (n/len(long)) > 1:
        #
        # Align to longword boundary and fill.
        while True:  # was: for(; n && !isAligned(cp, long); n--)  TODO(snake): figure out what this loop does
            *cp += 1 = 0xff
        lp = cp
        nw = (n / len(long))
        n -= nw * len(long)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            *lp += 1 = -1
        if not (nw -= 1): break  # end of do-while
        cp = lp
    FILL(n, cp)
    run &= 7
# #ifdef PURIFY
if run:
    cp[0] |= 0xff00 >> run
# #else
cp[0] |= 0xff00 >> run
# #endif
else:
    cp[0] |= _fillmasks[run]>>bx
x += runs[1]
def RWASSERT(x== lastx): ...

def RWRETURNVOID(): ...
# #undef	ZERO
# #undef	FILL

#
# Setup G3/G4-related compression/decompression state
# before data is processed.  This routine is called once
# per image -- it sets up different state based on whether
# or not decoding or encoding is being done and whether
# 1D- or 2D-encoded data is involved.
int: "static" = None
def Fax3SetupState(tif):
    td = &tif.tif_dir
    sp = Fax3State(tif)
    long rowbytes, rowpixels
    needsRefLine: "int" = None

    if td.td_bitspersample != 1:
        TIFFError(tif.tif_name, "Bits/sample must be 1 for Group 3/4 encoding/decoding")
        return (0)
    #
    # Calculate the scanline/tile widths.
    if isTiled(tif):
        rowbytes = TIFFTileRowSize(tif)
        rowpixels = td.td_tilewidth
    else:
        rowbytes = TIFFScanlineSize(tif)
        rowpixels = td.td_imagewidth
    sp.rowbytes = rowbytes
    sp.rowpixels = rowpixels
    #
    # Allocate any additional space required for decoding/encoding.
    needsRefLine = ( (sp.groupoptions & GROUP3OPT_2DENCODING) or td.td_compression == COMPRESSION_CCITTFAX4 )
    if tif.tif_mode == O_RDONLY:
        { /* 1d/2d decoding */
    dsp = DecoderState(tif)
    nruns = needsRefLine ?
    2*TIFFroundup(rowpixels,32) : rowpixels

    #
    # Problem
    # -------
    #
    # Decoding the file frle_bug.tif causes a crash (such as with tiff2rgba).
    #
    # In particular the array dsp->runs allocated in Fax3SetupState() is overrun
    # by 4-8 bytes.  This occurs when Fax3DecodeRLE() processes the first
    # scanline.  The EXPAND1D() macro advances "pa" to be thisrun+512 (an alias for dsp->runs), pointing just beyond the end of the array.  Then
    # the call to _TIFFFax3fillruns() does an "*erun++ = 0;" which writes beyond
    # the end of the array.
    #
    # In the short term I have modified the dsp->runs allocation to add eight
    # extra bytes to the runs buffer; however, I am only doing this because I
    # don't understand the algorithm well enough to change it without risking
    # more adverse side effects.
    #
    # Frank Warmerdam (warmerda@home.com)
    #

    dsp.runs = _TIFFmalloc(8+nruns*len(uint32))
    if dsp.runs == None:
        TIFFError("Fax3SetupState", "%s: No space for Group 3/4 run arrays", tif.tif_name)
        return (0)
    dsp.curruns = dsp.runs
    if needsRefLine:
        dsp.refruns = dsp.runs + (nruns>>1)
    else:
        dsp.refruns = None
    if is2DEncoding(dsp):
        { /* NB: default is 1D routine */
    tif.tif_decoderow = Fax3Decode2D
    tif.tif_decodestrip = Fax3Decode2D
    tif.tif_decodetile = Fax3Decode2D
elif needsRefLine:
    { /* 2d encoding */
esp = EncoderState(tif)
#
# 2d encoding requires a scanline
# buffer for the ``reference line''; the
# scanline against which delta encoding
# is referenced.  The reference line must
# be initialized to be ``white'' (done elsewhere).
esp.refline = _TIFFmalloc(rowbytes)
if esp.refline == None:
    TIFFError("Fax3SetupState", "%s: No space for Group 3/4 reference line", tif.tif_name)
    return (0)
else:
    /* 1d encoding */
EncoderState(tif).refline = None
return (1)

#
# CCITT Group 3 FAX Encoding.

Fax3FlushBits = lambda tif, sp: {
if (tif).tif_rawcc >= (tif).tif_rawdatasize:
    \
TIFFFlushData1(tif); \
*(tif).tif_rawcp += 1 = (sp).data; \
(tif).tif_rawcc += 1; \
(sp).data = 0, (sp).bit = 8; \
_FlushBits = lambda tif: {
if (tif).tif_rawcc >= (tif).tif_rawdatasize:
    \
TIFFFlushData1(tif); \
*(tif).tif_rawcp += 1 = data; \
(tif).tif_rawcc += 1; \
data = 0, bit = 8
\
static const int _msbmask[9] =
_PutBits = lambda tif, bits, length: {
while length > bit:
    { \
data |= bits >> (length - bit); \
length -= bit
\
_FlushBits(tif); \
\
data |= (bits & _msbmask[length]) << (bit - length); \
bit -= length
\
if bit == 0:
    \
_FlushBits(tif); \

#
# Write a variable-length bit-value to
# the output stream.  Values are
# assumed to be at most 16 bits.
void: "static" = None
def Fax3PutBits(tif, bits, length):
    sp = EncoderState(tif)
    bit = sp.bit
    data = sp.data

    _PutBits(tif, bits, length)

    sp.data = data
    sp.bit = bit

#
# Write a code to the output stream.
putcode = lambda tif, te: Fax3PutBits(tif, (te).code, (te).length)

# #ifdef FAX3_DEBUG
DEBUG_COLOR = lambda w: (tab == TIFFFaxWhiteCodes ? w "W" : w "B")
DEBUG_PRINT = lambda what,len: {
t: "int" = None
\
print("%08X/%-2d: %s%5d\t", data, bit, DEBUG_COLOR(what), len); \
while True:  # was: for(t = length-1; t >= 0; t--)  TODO(snake): figure out what this loop does
    \
putchar(code & (1<<t) ? '1' : '0'); \
putchar('\n'); \
# #endif

#
# Write the sequence of codes that describes
# the specified span of zero's or one's.  The
# appropriate table that holds the make-up and
# terminating codes is supplied.
void: "static" = None
putspan(TIFF* tif, int32 span, const tableentry* tab)
    sp = EncoderState(tif)
    bit = sp.bit
    data = sp.data
    u_int code, length

    RWFUNCTION(RWSTRING("putspan"))

    while span >= 2624:
        te = &tab[63 + (2560>>6)]
        code = te.code, length = te.length
        # #ifdef FAX3_DEBUG
        DEBUG_PRINT("MakeUp", te.runlen)
        # #endif
        _PutBits(tif, code, length)
        span -= te.runlen
    if span >= 64:
        te = &tab[63 + (span>>6)]
        RWASSERT(te.runlen == 64*(span>>6))
        code = te.code, length = te.length
        # #ifdef FAX3_DEBUG
        DEBUG_PRINT("MakeUp", te.runlen)
        # #endif
        _PutBits(tif, code, length)
        span -= te.runlen
    code = tab[span].code, length = tab[span].length
    # #ifdef FAX3_DEBUG
    DEBUG_PRINT("  Term", tab[span].runlen)
    # #endif
    _PutBits(tif, code, length)

    sp.data = data
    sp.bit = bit

    RWRETURNVOID()

#
# Write an EOL code to the output stream.  The zero-fill
# logic for byte-aligning encoded scanlines is handled
# here.  We also handle writing the tag bit for the next
# scanline when doing 2d encoding.
void: "static" = None
def Fax3PutEOL(tif):
    sp = EncoderState(tif)
    bit = sp.bit
    data = sp.data
    u_int code, length, tparm

    if sp.b.groupoptions & GROUP3OPT_FILLBITS:
        #
        # Force bit alignment so EOL will terminate on
        # a byte boundary.  That is, force the bit alignment
        # to 16-12 = 4 before putting out the EOL code.
        align = 8 - 4
        if align != sp.bit:
            if align > sp.bit:
                align = sp.bit + (8 - align)
            else:
                align = sp.bit - align
            code = 0
            tparm=align
            _PutBits(tif, 0, tparm)
    code = EOL, length = 12
    if is2DEncoding(sp):
        code = (code<<1) | (sp.tag == G3_1D), length += 1
    _PutBits(tif, code, length)

    sp.data = data
    sp.bit = bit

#
# Reset encoding state at the start of a strip.
int: "static" = None
def Fax3PreEncode(tif, s):
    sp = EncoderState(tif)
    RWFUNCTION(RWSTRING("Fax3PreEncode"))

    s
    RWASSERT(sp != None)
    sp.bit = 8
    sp.data = 0
    sp.tag = G3_1D
    #
    # This is necessary for Group 4; otherwise it isn't
    # needed because the first scanline of each strip ends
    # up being copied into the refline.
    if sp.refline:
        _TIFFmemset(sp.refline, 0x00, sp.b.rowbytes)
    if is2DEncoding(sp):
        res = tif.tif_dir.td_yresolution
        #
        # The CCITT spec says that when doing 2d encoding, you
        # should only do it on K consecutive scanlines, where K
        # depends on the resolution of the image being encoded
        # (2 for <= 200 lpi, 4 for > 200 lpi).  Since the directory
        # code initializes td_yresolution to 0, this code will
        # select a K of 2 unless the YResolution tag is set
        # appropriately.  (Note also that we fudge a little here
        # and use 150 lpi to avoid problems with units conversion.)
        if tif.tif_dir.td_resolutionunit == RESUNIT_CENTIMETER:
            res *= 2.54
            /* convert to inches */
        sp.maxk = (res > 150 ? 4 : 2)
        sp.k = sp.maxk-1
    else:
        sp.k = sp.maxk = 0
    RWRETURN (1)


zeroruns = [  # initializer list, now a list
    8, 7, 6, 6, 5, 5, 5, 5, 4, 4, 4, 4, 4, 4, 4, 4, /* 0x00 - 0x0f */,
    3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, /* 0x10 - 0x1f */,
    2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, /* 0x20 - 0x2f */,
    2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, /* 0x30 - 0x3f */,
    1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, /* 0x40 - 0x4f */,
    1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, /* 0x50 - 0x5f */,
    1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, /* 0x60 - 0x6f */,
    1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, /* 0x70 - 0x7f */,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, /* 0x80 - 0x8f */,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, /* 0x90 - 0x9f */,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, /* 0xa0 - 0xaf */,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, /* 0xb0 - 0xbf */,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, /* 0xc0 - 0xcf */,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, /* 0xd0 - 0xdf */,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, /* 0xe0 - 0xef */,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, /* 0xf0 - 0xff */,
    ]
oneruns = [  # initializer list, now a list
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, /* 0x00 - 0x0f */,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, /* 0x10 - 0x1f */,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, /* 0x20 - 0x2f */,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, /* 0x30 - 0x3f */,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, /* 0x40 - 0x4f */,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, /* 0x50 - 0x5f */,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, /* 0x60 - 0x6f */,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, /* 0x70 - 0x7f */,
    1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, /* 0x80 - 0x8f */,
    1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, /* 0x90 - 0x9f */,
    1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, /* 0xa0 - 0xaf */,
    1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, /* 0xb0 - 0xbf */,
    2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, /* 0xc0 - 0xcf */,
    2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, /* 0xd0 - 0xdf */,
    3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, /* 0xe0 - 0xef */,
    4, 4, 4, 4, 4, 4, 4, 4, 5, 5, 5, 5, 6, 6, 7, 8, /* 0xf0 - 0xff */,
    ]

#
# On certain systems it pays to inline
# the routines that find pixel spans.
# #ifdef VAXC
def find0span(u_char, int32, int32) -> "int32": ...
def find1span(u_char, int32, int32) -> "int32": ...
# #pragma inline(find0span,find1span)
# #endif

#
# Find a span of ones or zeros using the supplied
# table.  The ``base'' of the bit string is supplied
# along with the start+end bit indices.
INLINE static int32
find0span(u_char* bp, int32 bs, int32 be)
    bits = be - bs
    int32 n, span

    bp += bs>>3
    #
    # Check partial byte on lhs.
    if bits > 0 and (n = (bs & 7)):
        span = zeroruns[(*bp << n) & 0xff]
        if span > 8-n:
            /* table value too generous */
        span = 8-n
        if span > bits:
            /* constrain span to bit range */
        span = bits
        if n+span < 8:
            /* doesn't extend to edge of byte */
        return (span)
        bits -= span
        bp += 1
    else:
        span = 0
    if bits >= 2*8*len(long):
        lp: "long" = None
        #
        # Align to longword boundary and check longwords.
        while not isAligned(bp, long):
            if *bp != 0x00:
                return (span + zeroruns[*bp])
            span += 8, bits -= 8
            bp += 1
        lp = bp
        while bits >= 8*len(long) and *lp == 0:
            span += 8*len(long), bits -= 8*len(long)
            lp += 1
        bp = lp
    #
    # Scan full bytes for all 0's.
    while bits >= 8:
        if *bp != 0x00:
            /* end of run */
        return (span + zeroruns[*bp])
        span += 8, bits -= 8
        bp += 1
    #
    # Check partial byte on rhs.
    if bits > 0:
        n = zeroruns[*bp]
        span += (n > bits ? bits : n)
    return (span)

INLINE static int32
find1span(u_char* bp, int32 bs, int32 be)
    bits = be - bs
    int32 n, span

    bp += bs>>3
    #
    # Check partial byte on lhs.
    if bits > 0 and (n = (bs & 7)):
        span = oneruns[(*bp << n) & 0xff]
        if span > 8-n:
            /* table value too generous */
        span = 8-n
        if span > bits:
            /* constrain span to bit range */
        span = bits
        if n+span < 8:
            /* doesn't extend to edge of byte */
        return (span)
        bits -= span
        bp += 1
    else:
        span = 0
    if bits >= 2*8*len(long):
        lp: "long" = None
        #
        # Align to longword boundary and check longwords.
        while not isAligned(bp, long):
            if *bp != 0xff:
                return (span + oneruns[*bp])
            span += 8, bits -= 8
            bp += 1
        lp = bp
        while bits >= 8*len(long) and *lp == ~0:
            span += 8*len(long), bits -= 8*len(long)
            lp += 1
        bp = lp
    #
    # Scan full bytes for all 1's.
    while bits >= 8:
        if *bp != 0xff:
            /* end of run */
        return (span + oneruns[*bp])
        span += 8, bits -= 8
        bp += 1
    #
    # Check partial byte on rhs.
    if bits > 0:
        n = oneruns[*bp]
        span += (n > bits ? bits : n)
    return (span)

#
# Return the offset of the next bit in the range
# [bs..be] that is different from the specified
# color.  The end, be, is returned if no such bit
# exists.
finddiff = lambda _cp, _bs, _be, _color: None
(_bs + (_color ? find1span(_cp,_bs,_be) : find0span(_cp,_bs,_be)))
#
# Like finddiff, but also check the starting bit
# against the end in case start > end.
finddiff2 = lambda _cp, _bs, _be, _color: None
(_bs < _be ? finddiff(_cp,_bs,_be,_color) : _be)

#
# 1d-encode a row of pixels.  The encoding is
# a sequence of all-white or all-black spans
# of pixels encoded with Huffman codes.
int: "static" = None
def Fax3Encode1DRow(tif, bp, bits):
    sp = EncoderState(tif)
    span: "int32" = None
    bs = 0

    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        span = find0span(bp, bs, bits); /* white span */
        putspan(tif, span, TIFFFaxWhiteCodes)
        bs += span
        if bs >= bits:
            break
        span = find1span(bp, bs, bits); /* black span */
        putspan(tif, span, TIFFFaxBlackCodes)
        bs += span
        if bs >= bits:
            break
    if sp.b.mode & (FAXMODE_BYTEALIGN|FAXMODE_WORDALIGN):
        if sp.bit != 8:
            /* byte-align */
        Fax3FlushBits(tif, sp)
        if (sp.b.mode&FAXMODE_WORDALIGN) and not isAligned(tif.tif_rawcp, uint16):
            Fax3FlushBits(tif, sp)
    return (1)

static const tableentry horizcode =
static const tableentry passcode =
vcodes = [  # initializer list, now a list
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ]

#
# 2d-encode a row of pixels.  Consult the CCITT
# documentation for the algorithm.
int: "static" = None
def Fax3Encode2DRow(tif, bp, rp, bits):
    PIXEL = lambda buf,ix: ((((buf)[(ix)>>3]) >> (7-((ix)&7))) & 1)
    a0 = 0
    a1 = (PIXEL(bp, 0) != 0 ? 0 : finddiff(bp, 0, bits, 0))
    b1 = (PIXEL(rp, 0) != 0 ? 0 : finddiff(rp, 0, bits, 0))
    uint32 a2, b2

    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        b2 = finddiff2(rp, b1, bits, PIXEL(rp,b1))
        if b2 >= a1:
            d = b1 - a1
            if not (-3 <= d and d <= 3):
                { /* horizontal mode */
            a2 = finddiff2(bp, a1, bits, PIXEL(bp,a1))
            putcode(tif, horizcode)
            if a0+a1 == 0 or PIXEL(bp, a0) == 0:
                putspan(tif, a1-a0, TIFFFaxWhiteCodes)
                putspan(tif, a2-a1, TIFFFaxBlackCodes)
            else:
                putspan(tif, a1-a0, TIFFFaxBlackCodes)
                putspan(tif, a2-a1, TIFFFaxWhiteCodes)
            a0 = a2
        else:
            { /* vertical mode */
        putcode(tif, vcodes[d+3])
        a0 = a1
else:
    { /* pass mode */
putcode(tif, passcode)
a0 = b2
if a0 >= bits:
    break
a1 = finddiff(bp, a0, bits, PIXEL(bp,a0))
b1 = finddiff(rp, a0, bits, not PIXEL(bp,a0))
b1 = finddiff(rp, b1, bits, PIXEL(bp,a0))
return (1)
# #undef PIXEL

#
# Encode a buffer of pixels.
int: "static" = None
def Fax3Encode(tif, bp, cc, s):
    sp = EncoderState(tif)

    s
    while cc > 0:
        if (sp.b.mode & FAXMODE_NOEOL) == 0:
            Fax3PutEOL(tif)
        if is2DEncoding(sp):
            if sp.tag == G3_1D:
                if not Fax3Encode1DRow(tif, bp, sp.b.rowpixels):
                    return (0)
                sp.tag = G3_2D
            else:
                if not Fax3Encode2DRow(tif, bp, sp.refline, sp.b.rowpixels):
                    return (0)
                sp.k -= 1
            if sp.k == 0:
                sp.tag = G3_1D
                sp.k = sp.maxk-1
            else:
                _TIFFmemcpy(sp.refline, bp, sp.b.rowbytes)
        else:
            if not Fax3Encode1DRow(tif, bp, sp.b.rowpixels):
                return (0)
        bp += sp.b.rowbytes
        cc -= sp.b.rowbytes
        if cc != 0:
            tif.tif_row += 1
    return (1)

int: "static" = None
def Fax3PostEncode(tif):
    sp = EncoderState(tif)

    if sp.bit != 8:
        Fax3FlushBits(tif, sp)
    return (1)

void: "static" = None
def Fax3Close(tif):
    if (Fax3State(tif).mode & FAXMODE_NORTC) == 0:
        sp = EncoderState(tif)
        code = EOL
        length = 12
        i: "int" = None

        if is2DEncoding(sp):
            code = (code<<1) | (sp.tag == G3_1D), length += 1
        for i in range(0, 6):
            Fax3PutBits(tif, code, length)
        Fax3FlushBits(tif, sp)

void: "static" = None
def Fax3Cleanup(tif):
    if tif.tif_data:
        if tif.tif_mode == O_RDONLY:
            sp = DecoderState(tif)
            if sp.runs:
                _TIFFfree(sp.runs)
        else:
            sp = EncoderState(tif)
            if sp.refline:
                _TIFFfree(sp.refline)
        if Fax3State(tif).subaddress:
            _TIFFfree(Fax3State(tif).subaddress)
        _TIFFfree(tif.tif_data)
        tif.tif_data = None

FIELD_BADFAXLINES = (FIELD_CODEC+0)
FIELD_CLEANFAXDATA = (FIELD_CODEC+1)
FIELD_BADFAXRUN = (FIELD_CODEC+2)
FIELD_RECVPARAMS = (FIELD_CODEC+3)
FIELD_SUBADDRESS = (FIELD_CODEC+4)
FIELD_RECVTIME = (FIELD_CODEC+5)

FIELD_OPTIONS = (FIELD_CODEC+6)

faxFieldInfo = [  # initializer list, now a list
    [ TIFFTAG_FAXMODE, 0, 0, TIFF_ANY, FIELD_PSEUDO,
    False, False, "FaxMode" ],
    [ TIFFTAG_FAXFILLFUNC, 0, 0, TIFF_ANY, FIELD_PSEUDO,
    False, False, "FaxFillFunc" ],
    [ TIFFTAG_BADFAXLINES, 1, 1, TIFF_LONG, FIELD_BADFAXLINES,
    True, False, "BadFaxLines" ],
    [ TIFFTAG_BADFAXLINES, 1, 1, TIFF_SHORT, FIELD_BADFAXLINES,
    True, False, "BadFaxLines" ],
    [ TIFFTAG_CLEANFAXDATA, 1, 1, TIFF_SHORT, FIELD_CLEANFAXDATA,
    True, False, "CleanFaxData" ],
    [ TIFFTAG_CONSECUTIVEBADFAXLINES,1,1, TIFF_LONG, FIELD_BADFAXRUN,
    True, False, "ConsecutiveBadFaxLines" ],
    [ TIFFTAG_CONSECUTIVEBADFAXLINES,1,1, TIFF_SHORT, FIELD_BADFAXRUN,
    True, False, "ConsecutiveBadFaxLines" ],
    [ TIFFTAG_FAXRECVPARAMS, 1, 1, TIFF_LONG, FIELD_RECVPARAMS,
    True, False, "FaxRecvParams" ],
    [ TIFFTAG_FAXSUBADDRESS, -1,-1, TIFF_ASCII, FIELD_SUBADDRESS,
    True, False, "FaxSubAddress" ],
    [ TIFFTAG_FAXRECVTIME, 1, 1, TIFF_LONG, FIELD_RECVTIME,
    True, False, "FaxRecvTime" ],
    ]
fax3FieldInfo = [  # initializer list, now a list
    [ TIFFTAG_GROUP3OPTIONS, 1, 1, TIFF_LONG, FIELD_OPTIONS,
    False, False, "Group3Options" ],
    ]
fax4FieldInfo = [  # initializer list, now a list
    [ TIFFTAG_GROUP4OPTIONS, 1, 1, TIFF_LONG, FIELD_OPTIONS,
    False, False, "Group4Options" ],
    ]
N = lambda a: (len(a) / len(a[0]))

int: "static" = None
def Fax3VSetField(tif, tag, ap):
    sp = Fax3State(tif)

    match tag:
        case TIFFTAG_FAXMODE:
            sp.mode = va_arg(ap, int)
        return (1); /* NB: pseudo tag */
        case TIFFTAG_FAXFILLFUNC:
            if tif.tif_mode == O_RDONLY:
                DecoderState(tif).fill = va_arg(ap, TIFFFaxFillFunc)
        return (1); /* NB: pseudo tag */
        case TIFFTAG_GROUP3OPTIONS:
            case TIFFTAG_GROUP4OPTIONS:
                sp.groupoptions = va_arg(ap, uint32)
        break
        case TIFFTAG_BADFAXLINES:
            sp.badfaxlines = va_arg(ap, uint32)
        break
        case TIFFTAG_CLEANFAXDATA:
            sp.cleanfaxdata = va_arg(ap, int)
        break
        case TIFFTAG_CONSECUTIVEBADFAXLINES:
            sp.badfaxrun = va_arg(ap, uint32)
        break
        case TIFFTAG_FAXRECVPARAMS:
            sp.recvparams = va_arg(ap, uint32)
        break
        case TIFFTAG_FAXSUBADDRESS:
            _TIFFsetString(sp.subaddress, va_arg(ap, char*))
        break
        case TIFFTAG_FAXRECVTIME:
            sp.recvtime = va_arg(ap, uint32)
        break
        case _:
            return (*sp.vsetparent)(tif, tag, ap)
    TIFFSetFieldBit(tif, _TIFFFieldWithTag(tif, tag).field_bit)
    tif.tif_flags |= TIFF_DIRTYDIRECT
    return (1)

int: "static" = None
def Fax3VGetField(tif, tag, ap):
    sp = Fax3State(tif)

    match tag:
        case TIFFTAG_FAXMODE:
            *va_arg(ap, int*) = sp.mode
        break
        case TIFFTAG_FAXFILLFUNC:
            if tif.tif_mode == O_RDONLY:
                *va_arg(ap, TIFFFaxFillFunc*) = DecoderState(tif).fill
        break
        case TIFFTAG_GROUP3OPTIONS:
            case TIFFTAG_GROUP4OPTIONS:
                *va_arg(ap, uint32*) = sp.groupoptions
        break
        case TIFFTAG_BADFAXLINES:
            *va_arg(ap, uint32*) = sp.badfaxlines
        break
        case TIFFTAG_CLEANFAXDATA:
            *va_arg(ap, uint16*) = sp.cleanfaxdata
        break
        case TIFFTAG_CONSECUTIVEBADFAXLINES:
            *va_arg(ap, uint32*) = sp.badfaxrun
        break
        case TIFFTAG_FAXRECVPARAMS:
            *va_arg(ap, uint32*) = sp.recvparams
        break
        case TIFFTAG_FAXSUBADDRESS:
            *va_arg(ap, char**) = sp.subaddress
        break
        case TIFFTAG_FAXRECVTIME:
            *va_arg(ap, uint32*) = sp.recvtime
        break
        case _:
            return (*sp.vgetparent)(tif, tag, ap)
    return (1)

void: "static" = None
def Fax3PrintDir(tif, fd, flags):
    sp = Fax3State(tif)

    flags
    if TIFFFieldSet(tif,FIELD_OPTIONS):
        sep = " "
        if tif.tif_dir.td_compression == COMPRESSION_CCITTFAX4:
            fprintf(fd, "  Group 4 Options:")
            if sp.groupoptions & GROUP4OPT_UNCOMPRESSED:
                fprintf(fd, "%suncompressed data", sep)
        else:

            fprintf(fd, "  Group 3 Options:")
            if sp.groupoptions & GROUP3OPT_2DENCODING:
                fprintf(fd, "%s2-d encoding", sep), sep = "+"
            if sp.groupoptions & GROUP3OPT_FILLBITS:
                fprintf(fd, "%sEOL padding", sep), sep = "+"
            if sp.groupoptions & GROUP3OPT_UNCOMPRESSED:
                fprintf(fd, "%suncompressed data", sep)
        fprintf(fd, " (%lu = 0x%lx)\n", sp.groupoptions, sp.groupoptions)
    if TIFFFieldSet(tif,FIELD_CLEANFAXDATA):
        fprintf(fd, "  Fax Data:")
        match sp.cleanfaxdata:
            case CLEANFAXDATA_CLEAN:
                fprintf(fd, " clean")
            break
            case CLEANFAXDATA_REGENERATED:
                fprintf(fd, " receiver regenerated")
            break
            case CLEANFAXDATA_UNCLEAN:
                fprintf(fd, " uncorrected errors")
            break
        fprintf(fd, " (%u = 0x%x)\n", sp.cleanfaxdata, sp.cleanfaxdata)
    if TIFFFieldSet(tif,FIELD_BADFAXLINES):
        fprintf(fd, "  Bad Fax Lines: %lu\n", sp.badfaxlines)
    if TIFFFieldSet(tif,FIELD_BADFAXRUN):
        fprintf(fd, "  Consecutive Bad Fax Lines: %lu\n", sp.badfaxrun)
    if TIFFFieldSet(tif,FIELD_RECVPARAMS):
        fprintf(fd, "  Fax Receive Parameters: %08lx\n", sp.recvparams)
    if TIFFFieldSet(tif,FIELD_SUBADDRESS):
        fprintf(fd, "  Fax SubAddress: %s\n", sp.subaddress)
    if TIFFFieldSet(tif,FIELD_RECVTIME):
        fprintf(fd, "  Fax Receive Time: %lu secs\n", sp.recvtime)

int: "static" = None
def InitCCITTFax3(tif):
    sp: "Fax3BaseState" = None

    #
    # Allocate state block so tag methods have storage to record values.
    if tif.tif_mode == O_RDONLY:
        tif.tif_data = (tidata_t)
    _TIFFmalloc(len(Fax3DecodeState))
    else:
        tif.tif_data = (tidata_t)
    _TIFFmalloc(len(Fax3EncodeState))

    if tif.tif_data == None:
        TIFFError("TIFFInitCCITTFax3", "%s: No space for state block", tif.tif_name)
        return (0)
    sp = Fax3State(tif)

    #
    # Merge codec-specific tag information and
    # override parent get/set field methods.
    _TIFFMergeFieldInfo(tif, faxFieldInfo, N(faxFieldInfo))
    sp.vgetparent = tif.tif_vgetfield
    tif.tif_vgetfield = Fax3VGetField
    /* hook for codec tags */
    sp.vsetparent = tif.tif_vsetfield
    tif.tif_vsetfield = Fax3VSetField
    /* hook for codec tags */
    tif.tif_printdir = Fax3PrintDir
    /* hook for codec tags */
    sp.groupoptions = 0
    sp.recvparams = 0
    sp.subaddress = None

    if tif.tif_mode == O_RDONLY:
        tif.tif_flags |= TIFF_NOBITREV
        /* decoder does bit reversal */
        DecoderState(tif).runs = None
        TIFFSetField(tif, TIFFTAG_FAXFILLFUNC, _TIFFFax3fillruns)
    else:
        EncoderState(tif).refline = None

    #
    # Install codec methods.
    tif.tif_setupdecode = Fax3SetupState
    tif.tif_predecode = Fax3PreDecode
    tif.tif_decoderow = Fax3Decode1D
    tif.tif_decodestrip = Fax3Decode1D
    tif.tif_decodetile = Fax3Decode1D
    tif.tif_setupencode = Fax3SetupState
    tif.tif_preencode = Fax3PreEncode
    tif.tif_postencode = Fax3PostEncode
    tif.tif_encoderow = Fax3Encode
    tif.tif_encodestrip = Fax3Encode
    tif.tif_encodetile = Fax3Encode
    tif.tif_close = Fax3Close
    tif.tif_cleanup = Fax3Cleanup

    return (1)

int
def TIFFInitCCITTFax3(tif, scheme):
    if InitCCITTFax3(tif):
        _TIFFMergeFieldInfo(tif, fax3FieldInfo, N(fax3FieldInfo))

        #
        # The default format is Class/F-style w/o RTC.
        return TIFFSetField(tif, TIFFTAG_FAXMODE, FAXMODE_CLASSF)
    else:
        return (0)

#
# CCITT Group 4 (T.6) Facsimile-compatible
# Compression Scheme Support.

SWAP = lambda t,a,b: { t x; x = (a); (a) = (b); (b) = x; }
#
# Decode the requested amount of G4-encoded data.
int: "static" = None
def Fax4Decode(tif, buf, occ, s):
    DECLARE_STATE_2D(tif, sp, "Fax4Decode")

    s
    CACHE_STATE(tif, sp)
    while occ > 0:
        a0 = 0
        RunLength = 0
        pa = thisrun = sp.curruns
        pb = sp.refruns
        b1 = *pb += 1
        # #ifdef FAX3_DEBUG
        print("\nBitAcc=%08X, BitsAvail = %d\n", BitAcc, BitsAvail)
        print("-------------------- %d\n", tif.tif_row)
        fflush(stdout)
        # #endif
        EXPAND2D(EOFG4)
        (*sp.fill)(buf, thisrun, pa, lastx)
        SETVAL(0); /* imaginary change for reference */
        SWAP(uint32*, sp.curruns, sp.refruns)
        buf += sp.b.rowbytes
        occ -= sp.b.rowbytes
        if occ != 0:
            tif.tif_row += 1
        continue
        EOFG4:
            pass  # TODO(snake): port the rest of this
        (*sp.fill)(buf, thisrun, pa, lastx)
        UNCACHE_STATE(tif, sp)
        return (-1)
    UNCACHE_STATE(tif, sp)
    return (1)
# #undef	SWAP

#
# Encode the requested amount of data.
int: "static" = None
def Fax4Encode(tif, bp, cc, s):
    sp = EncoderState(tif)

    s
    while cc > 0:
        if not Fax3Encode2DRow(tif, bp, sp.refline, sp.b.rowpixels):
            return (0)
        _TIFFmemcpy(sp.refline, bp, sp.b.rowbytes)
        bp += sp.b.rowbytes
        cc -= sp.b.rowbytes
        if cc != 0:
            tif.tif_row += 1
    return (1)

int: "static" = None
def Fax4PostEncode(tif):
    sp = EncoderState(tif)

    # terminate strip w/ EOFB
    Fax3PutBits(tif, EOL, 12)
    Fax3PutBits(tif, EOL, 12)
    if sp.bit != 8:
        Fax3FlushBits(tif, sp)
    return (1)

int
def TIFFInitCCITTFax4(tif, scheme):
    if InitCCITTFax3(tif):
        { /* reuse G3 support */
    _TIFFMergeFieldInfo(tif, fax4FieldInfo, N(fax4FieldInfo))

    tif.tif_decoderow = Fax4Decode
    tif.tif_decodestrip = Fax4Decode
    tif.tif_decodetile = Fax4Decode
    tif.tif_encoderow = Fax4Encode
    tif.tif_encodestrip = Fax4Encode
    tif.tif_encodetile = Fax4Encode
    tif.tif_postencode = Fax4PostEncode
    #
    # Suppress RTC at the end of each strip.
    return TIFFSetField(tif, TIFFTAG_FAXMODE, FAXMODE_NORTC)
else:
    return (0)

#
# CCITT Group 3 1-D Modified Huffman RLE Compression Support.
# (Compression algorithms 2 and 32771)

#
# Decode the requested amount of RLE-encoded data.
int: "static" = None
def Fax3DecodeRLE(tif, buf, occ, s):
    DECLARE_STATE(tif, sp, "Fax3DecodeRLE")
    mode = sp.b.mode

    s
    CACHE_STATE(tif, sp)
    thisrun = sp.curruns
    while occ > 0:
        a0 = 0
        RunLength = 0
        pa = thisrun
        # #ifdef FAX3_DEBUG
        print("\nBitAcc=%08X, BitsAvail = %d\n", BitAcc, BitsAvail)
        print("-------------------- %d\n", tif.tif_row)
        fflush(stdout)
        # #endif
        EXPAND1D(EOFRLE)
        (*sp.fill)(buf, thisrun, pa, lastx)
        #
        # Cleanup at the end of the row.
        if mode & FAXMODE_BYTEALIGN:
            n = BitsAvail - (BitsAvail &~ 7)
            ClrBits(n)
        elif mode & FAXMODE_WORDALIGN:
            n = BitsAvail - (BitsAvail &~ 15)
            ClrBits(n)
            if BitsAvail == 0 and not isAligned(cp, uint16):
                cp += 1
        buf += sp.b.rowbytes
        occ -= sp.b.rowbytes
        if occ != 0:
            tif.tif_row += 1
        continue
        EOFRLE: /* premature EOF */
        (*sp.fill)(buf, thisrun, pa, lastx)
        UNCACHE_STATE(tif, sp)
        return (-1)
    UNCACHE_STATE(tif, sp)
    return (1)

int
def TIFFInitCCITTRLE(tif, scheme):
    if InitCCITTFax3(tif):
        { /* reuse G3 support */
    tif.tif_decoderow = Fax3DecodeRLE
    tif.tif_decodestrip = Fax3DecodeRLE
    tif.tif_decodetile = Fax3DecodeRLE
    #
    # Suppress RTC+EOLs when encoding and byte-align data.
    return TIFFSetField(tif, TIFFTAG_FAXMODE, FAXMODE_NORTC|FAXMODE_NOEOL|FAXMODE_BYTEALIGN)
else:
    return (0)

int
def TIFFInitCCITTRLEW(tif, scheme):
    if InitCCITTFax3(tif):
        { /* reuse G3 support */
    tif.tif_decoderow = Fax3DecodeRLE
    tif.tif_decodestrip = Fax3DecodeRLE
    tif.tif_decodetile = Fax3DecodeRLE
    #
    # Suppress RTC+EOLs when encoding and word-align data.
    return TIFFSetField(tif, TIFFTAG_FAXMODE, FAXMODE_NORTC|FAXMODE_NOEOL|FAXMODE_WORDALIGN)
else:
    return (0)
# #endif /* CCITT_SUPPORT */
