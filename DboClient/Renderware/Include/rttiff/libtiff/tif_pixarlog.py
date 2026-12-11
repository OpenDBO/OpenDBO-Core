# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_pixarlog.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_pixarlog.c` (1309 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Copyright (c) 1996-1997 Sam Leffler
# Copyright (c) 1996 Pixar
#
# Permission to use, copy, modify, distribute, and sell this software and
# its documentation for any purpose is hereby granted without fee, provided
# that (i) the above copyright notices and this permission notice appear in
# all copies of the software and related documentation, and (ii) the names of
# Pixar, Sam Leffler and Silicon Graphics may not be used in any advertising or
# publicity relating to the software without the specific, prior written
# permission of Pixar, Sam Leffler and Silicon Graphics.
#
# THE SOFTWARE IS PROVIDED "AS-IS" AND WITHOUT WARRANTY OF ANY KIND,
# EXPRESS, IMPLIED OR OTHERWISE, INCLUDING WITHOUT LIMITATION, ANY
# WARRANTY OF MERCHANTABILITY OR FITNESS FOR A PARTICULAR PURPOSE.
#
# IN NO EVENT SHALL PIXAR, SAM LEFFLER OR SILICON GRAPHICS BE LIABLE FOR
# ANY SPECIAL, INCIDENTAL, INDIRECT OR CONSEQUENTIAL DAMAGES OF ANY KIND,
# OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS,
# WHETHER OR NOT ADVISED OF THE POSSIBILITY OF DAMAGE, AND ON ANY THEORY OF
# LIABILITY, ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE
# OF THIS SOFTWARE.

from tiffiop import *  # noqa: F403 (it is fine)
# #ifdef PIXARLOG_SUPPORT  (preprocessor? i barely know her)

#
# TIFF Library.
# PixarLog Compression Support
#
# Contributed by Dan McCoy.
#
# PixarLog film support uses the TIFF library to store companded
# 11 bit values into a tiff file, which are compressed using the
# zip compressor.
#
# The codec can take as input and produce as output 32-bit IEEE float values
# as well as 16-bit or 8-bit unsigned integer values.
#
# On writing any of the above are converted into the internal
# 11-bit log format.   In the case of  8 and 16 bit values, the
# input is assumed to be unsigned linear color values that represent
# the range 0-1.  In the case of IEEE values, the 0-1 range is assumed to
# be the normal linear color range, in addition over 1 values are
# accepted up to a value of about 25.0 to encode "hot" hightlights and such.
# The encoding is lossless for 8-bit values, slightly lossy for the
# other bit depths.  The actual color precision should be better
# than the human eye can perceive with extra room to allow for
# error introduced by further image computation.  As with any quantized
# color format, it is possible to perform image calculations which
# expose the quantization error. This format should certainly be less
# susceptable to such errors than standard 8-bit encodings, but more
# susceptable than straight 16-bit or 32-bit encodings.
#
# On reading the internal format is converted to the desired output format.
# The program can request which format it desires by setting the internal
# pseudo tag TIFFTAG_PIXARLOGDATAFMT to one of these possible values:
# PIXARLOGDATAFMT_FLOAT     = provide IEEE float values.
# PIXARLOGDATAFMT_16BIT     = provide unsigned 16-bit integer values
# PIXARLOGDATAFMT_8BIT      = provide unsigned 8-bit integer values
#
# alternately PIXARLOGDATAFMT_8BITABGR provides unsigned 8-bit integer
# values with the difference that if there are exactly three or four channels
# (rgb or rgba) it swaps the channel order (bgr or abgr).
#
# PIXARLOGDATAFMT_11BITLOG provides the internal encoding directly
# packed in 16-bit values.   However no tools are supplied for interpreting
# these values.
#
# "hot" (over 1.0) areas written in floating point get clamped to
# 1.0 in the integer data types.
#
# When the file is closed after writing, the bit depth and sample format
# are set always to appear as if 8-bit data has been written into it.
# That way a naive program unaware of the particulars of the encoding
# gets the format it is most likely able to handle.
#
# The codec does it's own horizontal differencing step on the coded
# values so the libraries predictor stuff should be turned off.
# The codec also handle byte swapping the encoded values as necessary
# since the library does not have the information necessary
# to know the bit depth of the raw unencoded buffer.
#

from tif_predict import *  # noqa: F403 (it is fine)
from zlib import *  # noqa: F403 (it is fine)
from zutil import *  # noqa: F403 (it is fine)

import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import math  # surely this is on PyPI

# Tables for converting to/from 11 bit coded values

TSIZE = 2048 /* decode table size (11-bit tokens) */
TSIZEP1 = 2049 /* Plus one for slop */
ONE = 1250 /* token value of 1.0 exactly */
RATIO = 1.004 /* nominal ratio for log part */

CODE_MASK = 0x7ff /* 11 bits. */

Fltsize: "float" = None
static float LogK1, LogK2

REPEAT = lambda n, op: { int i; i=n; do { i -= 1; op; } while (i>0); }

void: "static" = None
horizontalAccumulateF(uint16 *wp, int n, int stride, float *op, float *ToLinearF)
    register unsigned int cr, cg, cb, ca, mask
    register float t0, t1, t2, t3

    if n >= stride:
        mask = CODE_MASK
        if stride == 3:
            t0 = ToLinearF[cr = wp[0]]
            t1 = ToLinearF[cg = wp[1]]
            t2 = ToLinearF[cb = wp[2]]
            op[0] = t0
            op[1] = t1
            op[2] = t2
            n -= 3
            while n > 0:
                wp += 3
                op += 3
                n -= 3
                t0 = ToLinearF[(cr += wp[0]) & mask]
                t1 = ToLinearF[(cg += wp[1]) & mask]
                t2 = ToLinearF[(cb += wp[2]) & mask]
                op[0] = t0
                op[1] = t1
                op[2] = t2
        elif stride == 4:
            t0 = ToLinearF[cr = wp[0]]
            t1 = ToLinearF[cg = wp[1]]
            t2 = ToLinearF[cb = wp[2]]
            t3 = ToLinearF[ca = wp[3]]
            op[0] = t0
            op[1] = t1
            op[2] = t2
            op[3] = t3
            n -= 4
            while n > 0:
                wp += 4
                op += 4
                n -= 4
                t0 = ToLinearF[(cr += wp[0]) & mask]
                t1 = ToLinearF[(cg += wp[1]) & mask]
                t2 = ToLinearF[(cb += wp[2]) & mask]
                t3 = ToLinearF[(ca += wp[3]) & mask]
                op[0] = t0
                op[1] = t1
                op[2] = t2
                op[3] = t3
        else:
            def REPEAT(stride, op=ToLinearF[*wp&mask]; wp += 1; op += 1):
                n -= stride
            while n > 0:
                def REPEAT(stride, wp=*wp; *op = ToLinearF[*wp&mask]; wp += 1; op += 1):
                    n -= stride

void: "static" = None
horizontalAccumulate12(uint16 *wp, int n, int stride, int16 *op, float *ToLinearF)
    register unsigned int cr, cg, cb, ca, mask
    register float t0, t1, t2, t3

    SCALE12 = 2048.0
    CLAMP12 = lambda t: (((t) < 3071) ? (t) : 3071)

    if n >= stride:
        mask = CODE_MASK
        if stride == 3:
            t0 = ToLinearF[cr = wp[0]] * SCALE12
            t1 = ToLinearF[cg = wp[1]] * SCALE12
            t2 = ToLinearF[cb = wp[2]] * SCALE12
            op[0] = CLAMP12(t0)
            op[1] = CLAMP12(t1)
            op[2] = CLAMP12(t2)
            n -= 3
            while n > 0:
                wp += 3
                op += 3
                n -= 3
                t0 = ToLinearF[(cr += wp[0]) & mask] * SCALE12
                t1 = ToLinearF[(cg += wp[1]) & mask] * SCALE12
                t2 = ToLinearF[(cb += wp[2]) & mask] * SCALE12
                op[0] = CLAMP12(t0)
                op[1] = CLAMP12(t1)
                op[2] = CLAMP12(t2)
        elif stride == 4:
            t0 = ToLinearF[cr = wp[0]] * SCALE12
            t1 = ToLinearF[cg = wp[1]] * SCALE12
            t2 = ToLinearF[cb = wp[2]] * SCALE12
            t3 = ToLinearF[ca = wp[3]] * SCALE12
            op[0] = CLAMP12(t0)
            op[1] = CLAMP12(t1)
            op[2] = CLAMP12(t2)
            op[3] = CLAMP12(t3)
            n -= 4
            while n > 0:
                wp += 4
                op += 4
                n -= 4
                t0 = ToLinearF[(cr += wp[0]) & mask] * SCALE12
                t1 = ToLinearF[(cg += wp[1]) & mask] * SCALE12
                t2 = ToLinearF[(cb += wp[2]) & mask] * SCALE12
                t3 = ToLinearF[(ca += wp[3]) & mask] * SCALE12
                op[0] = CLAMP12(t0)
                op[1] = CLAMP12(t1)
                op[2] = CLAMP12(t2)
                op[3] = CLAMP12(t3)
        else:
            def REPEAT(stride, t0=ToLinearF[*wp&mask] * SCALE12; *op = CLAMP12(t0); wp += 1; op += 1):
                n -= stride
            while n > 0:
                def REPEAT(stride, wp=*wp; t0 = ToLinearF[wp[stride]&mask]*SCALE12; *op = CLAMP12(t0); wp += 1; op += 1):
                    n -= stride

void: "static" = None
horizontalAccumulate16(uint16 *wp, int n, int stride, uint16 *op, uint16 *ToLinear16)
    register unsigned int cr, cg, cb, ca, mask

    if n >= stride:
        mask = CODE_MASK
        if stride == 3:
            op[0] = ToLinear16[cr = wp[0]]
            op[1] = ToLinear16[cg = wp[1]]
            op[2] = ToLinear16[cb = wp[2]]
            n -= 3
            while n > 0:
                wp += 3
                op += 3
                n -= 3
                op[0] = ToLinear16[(cr += wp[0]) & mask]
                op[1] = ToLinear16[(cg += wp[1]) & mask]
                op[2] = ToLinear16[(cb += wp[2]) & mask]
        elif stride == 4:
            op[0] = ToLinear16[cr = wp[0]]
            op[1] = ToLinear16[cg = wp[1]]
            op[2] = ToLinear16[cb = wp[2]]
            op[3] = ToLinear16[ca = wp[3]]
            n -= 4
            while n > 0:
                wp += 4
                op += 4
                n -= 4
                op[0] = ToLinear16[(cr += wp[0]) & mask]
                op[1] = ToLinear16[(cg += wp[1]) & mask]
                op[2] = ToLinear16[(cb += wp[2]) & mask]
                op[3] = ToLinear16[(ca += wp[3]) & mask]
        else:
            def REPEAT(stride, op=ToLinear16[*wp&mask]; wp += 1; op += 1):
                n -= stride
            while n > 0:
                def REPEAT(stride, wp=*wp; *op = ToLinear16[*wp&mask]; wp += 1; op += 1):
                    n -= stride

#
# Returns the log encoded 11-bit values with the horizontal
# differencing undone.
void: "static" = None
horizontalAccumulate11(uint16 *wp, int n, int stride, uint16 *op)
    register unsigned int cr, cg, cb, ca, mask

    if n >= stride:
        mask = CODE_MASK
        if stride == 3:
            op[0] = cr = wp[0]
            op[1] = cg = wp[1]
            op[2] = cb = wp[2]
            n -= 3
            while n > 0:
                wp += 3
                op += 3
                n -= 3
                op[0] = (cr += wp[0]) & mask
                op[1] = (cg += wp[1]) & mask
                op[2] = (cb += wp[2]) & mask
        elif stride == 4:
            op[0] = cr = wp[0]
            op[1] = cg = wp[1]
            op[2] = cb = wp[2]
            op[3] = ca = wp[3]
            n -= 4
            while n > 0:
                wp += 4
                op += 4
                n -= 4
                op[0] = (cr += wp[0]) & mask
                op[1] = (cg += wp[1]) & mask
                op[2] = (cb += wp[2]) & mask
                op[3] = (ca += wp[3]) & mask
        else:
            def REPEAT(stride, op=*wp&mask; wp += 1; op += 1):
                n -= stride
            while n > 0:
                def REPEAT(stride, wp=*wp; *op = *wp&mask; wp += 1; op += 1):
                    n -= stride

void: "static" = None
horizontalAccumulate8(uint16 *wp, int n, int stride, unsigned char *op, unsigned char *ToLinear8)
    register unsigned int cr, cg, cb, ca, mask

    if n >= stride:
        mask = CODE_MASK
        if stride == 3:
            op[0] = ToLinear8[cr = wp[0]]
            op[1] = ToLinear8[cg = wp[1]]
            op[2] = ToLinear8[cb = wp[2]]
            n -= 3
            while n > 0:
                n -= 3
                wp += 3
                op += 3
                op[0] = ToLinear8[(cr += wp[0]) & mask]
                op[1] = ToLinear8[(cg += wp[1]) & mask]
                op[2] = ToLinear8[(cb += wp[2]) & mask]
        elif stride == 4:
            op[0] = ToLinear8[cr = wp[0]]
            op[1] = ToLinear8[cg = wp[1]]
            op[2] = ToLinear8[cb = wp[2]]
            op[3] = ToLinear8[ca = wp[3]]
            n -= 4
            while n > 0:
                n -= 4
                wp += 4
                op += 4
                op[0] = ToLinear8[(cr += wp[0]) & mask]
                op[1] = ToLinear8[(cg += wp[1]) & mask]
                op[2] = ToLinear8[(cb += wp[2]) & mask]
                op[3] = ToLinear8[(ca += wp[3]) & mask]
        else:
            def REPEAT(stride, op=ToLinear8[*wp&mask]; wp += 1; op += 1):
                n -= stride
            while n > 0:
                def REPEAT(stride, wp=*wp; *op = ToLinear8[*wp&mask]; wp += 1; op += 1):
                    n -= stride


void: "static" = None
horizontalAccumulate8abgr(uint16 *wp, int n, int stride, unsigned char *op, unsigned char *ToLinear8)
    register unsigned int cr, cg, cb, ca, mask
    register unsigned char t0, t1, t2, t3

    if n >= stride:
        mask = CODE_MASK
        if stride == 3:
            op[0] = 0
            t1 = ToLinear8[cb = wp[2]]
            t2 = ToLinear8[cg = wp[1]]
            t3 = ToLinear8[cr = wp[0]]
            op[1] = t1
            op[2] = t2
            op[3] = t3
            n -= 3
            while n > 0:
                n -= 3
                wp += 3
                op += 4
                op[0] = 0
                t1 = ToLinear8[(cb += wp[2]) & mask]
                t2 = ToLinear8[(cg += wp[1]) & mask]
                t3 = ToLinear8[(cr += wp[0]) & mask]
                op[1] = t1
                op[2] = t2
                op[3] = t3
        elif stride == 4:
            t0 = ToLinear8[ca = wp[3]]
            t1 = ToLinear8[cb = wp[2]]
            t2 = ToLinear8[cg = wp[1]]
            t3 = ToLinear8[cr = wp[0]]
            op[0] = t0
            op[1] = t1
            op[2] = t2
            op[3] = t3
            n -= 4
            while n > 0:
                n -= 4
                wp += 4
                op += 4
                t0 = ToLinear8[(ca += wp[3]) & mask]
                t1 = ToLinear8[(cb += wp[2]) & mask]
                t2 = ToLinear8[(cg += wp[1]) & mask]
                t3 = ToLinear8[(cr += wp[0]) & mask]
                op[0] = t0
                op[1] = t1
                op[2] = t2
                op[3] = t3
        else:
            def REPEAT(stride, op=ToLinear8[*wp&mask]; wp += 1; op += 1):
                n -= stride
            while n > 0:
                def REPEAT(stride, wp=*wp; *op = ToLinear8[*wp&mask]; wp += 1; op += 1):
                    n -= stride

#
# State block for each open TIFF
# file using PixarLog compression/decompression.
# typedef	struct  (no idea what this block is)
if True:
    predict: "TIFFPredictorState" = None
    stream: "z_stream" = None
    tbuf: "uint16" = None
    stride: "uint16" = None
    state: "int" = None
    user_datafmt: "int" = None
    quality: "int" = None
    PLSTATE_INIT = 1

    vgetparent: "TIFFVSetMethod" = None
    /* super-class method */
    vsetparent: "TIFFVSetMethod" = None
    /* super-class method */

    ToLinearF: "float" = None
    ToLinear16: "uint16" = None
    ToLinear8: "char" = None
    FromLT2: "uint16" = None
    From14: "uint16" = None
    /* Really for 16-bit data, but we shift down 2 */
    From8: "uint16" = None


int: "static" = None
def PixarLogMakeTables(sp):

    #
    # We make several tables here to convert between various external
    # representations (float, 16-bit, and 8-bit) and the internal
    # 11-bit companded representation.  The 11-bit representation has two
    # distinct regions.  A linear bottom end up through .018316 in steps
    # of about .000073, and a region of constant ratio up to about 25.
    # These floating point numbers are stored in the main table ToLinearF.
    # All other tables are derived from this one.  The tables (and the
    # ratios) are continuous at the internal seam.

    int nlin, lt2size
    int i, j
    double b, c, linstep, max
    double k, v, dv, r, lr2, r2
    ToLinearF: "float" = None
    ToLinear16: "uint16" = None
    ToLinear8: "char" = None
    FromLT2: "uint16" = None
    From14: "uint16" = None
    /* Really for 16-bit data, but we shift down 2 */
    From8: "uint16" = None

    c = log(RATIO)
    nlin = 1./c
    /* nlin must be an integer */
    c = 1./nlin
    b = exp(-c*ONE); /* multiplicative scale factor [b*exp(c*ONE) = 1] */
    linstep = b*c*exp(1.)

    LogK1 = 1./c; /* if (v >= 2) token = k1*log(v*k2) */
    LogK2 = 1./b
    lt2size = (2./linstep)+1
    FromLT2 = _TIFFmalloc(lt2size*len(uint16))
    From14 = _TIFFmalloc(16384*len(uint16))
    From8 = _TIFFmalloc(256*len(uint16))
    ToLinearF = _TIFFmalloc(TSIZEP1 * len(float))
    ToLinear16 = _TIFFmalloc(TSIZEP1 * len(uint16))
    ToLinear8 = _TIFFmalloc(TSIZEP1 * len(unsigned char))
    if FromLT2 == None or From14 == None or From8 == None or ToLinearF == None or ToLinear16 == None or ToLinear8 == None:
        if FromLT2:
            _TIFFfree(FromLT2)
        if From14:
            _TIFFfree(From14)
        if From8:
            _TIFFfree(From8)
        if ToLinearF:
            _TIFFfree(ToLinearF)
        if ToLinear16:
            _TIFFfree(ToLinear16)
        if ToLinear8:
            _TIFFfree(ToLinear8)
        sp.FromLT2 = None
        sp.From14 = None
        sp.From8 = None
        sp.ToLinearF = None
        sp.ToLinear16 = None
        sp.ToLinear8 = None
        return 0

    j = 0

    for i in range(0, nlin):
        v = i * linstep
        ToLinearF[j += 1] = v

    for i in range(nlin, TSIZE):
        ToLinearF[j += 1] = b*exp(c*i)

    ToLinearF[2048] = ToLinearF[2047]

    for i in range(0, TSIZEP1):
        v = ToLinearF[i]*65535.0 + 0.5
        ToLinear16[i] = (v > 65535.0) ? 65535 : v
        v = ToLinearF[i]*255.0 + 0.5
        ToLinear8[i] = (v > 255.0) ? 255 : v

    j = 0
    for i in range(0, lt2size):
        if (i*linstep)*(i*linstep) > ToLinearF[j]*ToLinearF[j+1]:
            j += 1
        FromLT2[i] = j

    #
    # Since we lose info anyway on 16-bit data, we set up a 14-bit
    # table and shift 16-bit values down two bits on input.
    # saves a little table space.
    j = 0
    for i in range(0, 16384):
        while (i/16383.)*(i/16383.) > ToLinearF[j]*ToLinearF[j+1]:
            j += 1
        From14[i] = j

    j = 0
    for i in range(0, 256):
        while (i/255.)*(i/255.) > ToLinearF[j]*ToLinearF[j+1]:
            j += 1
        From8[i] = j

    Fltsize = lt2size/2

    sp.ToLinearF = ToLinearF
    sp.ToLinear16 = ToLinear16
    sp.ToLinear8 = ToLinear8
    sp.FromLT2 = FromLT2
    sp.From14 = From14
    sp.From8 = From8

    return 1

DecoderState = lambda tif: ((tif).tif_data)
EncoderState = lambda tif: ((tif).tif_data)

def PixarLogEncode(arg0, tidata_t, tsize_t, tsample_t) -> "int": ...
def PixarLogDecode(arg0, tidata_t, tsize_t, tsample_t) -> "int": ...

N = lambda a: (len(a)/len(a[0]))
PIXARLOGDATAFMT_UNKNOWN = -1

int: "static" = None
def PixarLogGuessDataFmt(td):
    guess = PIXARLOGDATAFMT_UNKNOWN
    format = td.td_sampleformat

    # If the user didn't tell us his datafmt,
    # take our best guess from the bitspersample.
    match td.td_bitspersample:
        case 32:
            if format == SAMPLEFORMAT_IEEEFP:
                guess = PIXARLOGDATAFMT_FLOAT
        break
        case 16:
            if format == SAMPLEFORMAT_VOID or format == SAMPLEFORMAT_UINT:
                guess = PIXARLOGDATAFMT_16BIT
        break
        case 12:
            if format == SAMPLEFORMAT_VOID or format == SAMPLEFORMAT_INT:
                guess = PIXARLOGDATAFMT_12BITPICIO
        break
        case 11:
            if format == SAMPLEFORMAT_VOID or format == SAMPLEFORMAT_UINT:
                guess = PIXARLOGDATAFMT_11BITLOG
        break
        case 8:
            if format == SAMPLEFORMAT_VOID or format == SAMPLEFORMAT_UINT:
                guess = PIXARLOGDATAFMT_8BIT
        break

    return guess

int: "static" = None
def PixarLogSetupDecode(tif):
    td = &tif.tif_dir
    sp = DecoderState(tif)
    module = "PixarLogSetupDecode"

    RWASSERT(sp != None)

    # Make sure no byte swapping happens on the data
    # after decompression.
    tif.tif_postdecode = _TIFFNoPostDecode

    # for some reason, we can't do this in TIFFInitPixarLog

    sp.stride = (td.td_planarconfig == PLANARCONFIG_CONTIG ? td.td_samplesperpixel : 1)
    sp.tbuf = _TIFFmalloc(sp.stride * td.td_imagewidth * td.td_rowsperstrip * len(uint16))
    if sp.user_datafmt == PIXARLOGDATAFMT_UNKNOWN:
        sp.user_datafmt = PixarLogGuessDataFmt(td)
    if sp.user_datafmt == PIXARLOGDATAFMT_UNKNOWN:
        TIFFError(module, "PixarLog compression can't handle bits depth/data format combination (depth: %d)", td.td_bitspersample)
        return (0)

    if inflateInit(sp.stream) != Z_OK:
        TIFFError(module, "%s: %s", tif.tif_name, sp.stream.msg)
        return (0)
    else:
        sp.state |= PLSTATE_INIT
        return (1)

#
# Setup state for decoding a strip.
int: "static" = None
def PixarLogPreDecode(tif, s):
    td = &tif.tif_dir
    sp = DecoderState(tif)

    s
    RWASSERT(sp != None)
    sp.stream.next_in = tif.tif_rawdata
    sp.stream.avail_in = tif.tif_rawcc
    return (inflateReset(sp.stream) == Z_OK)

int: "static" = None
def PixarLogDecode(tif, op, occ, s):
    td = &tif.tif_dir
    sp = DecoderState(tif)
    module = "PixarLogDecode"
    int i, nsamples, llen
    up: "uint16" = None

    match sp.user_datafmt:
        case PIXARLOGDATAFMT_FLOAT:
            nsamples = occ / len(float); /* XXX float == 32 bits */
        break
        case PIXARLOGDATAFMT_16BIT:
            case PIXARLOGDATAFMT_12BITPICIO:
                case PIXARLOGDATAFMT_11BITLOG:
                    nsamples = occ / len(uint16); /* XXX uint16 == 16 bits */
        break
        case PIXARLOGDATAFMT_8BIT:
            case PIXARLOGDATAFMT_8BITABGR:
                nsamples = occ
        break
        case _:
            TIFFError(tif.tif_name, "%d bit input not supported in PixarLog", td.td_bitspersample)
        return 0

    llen = sp.stride * td.td_imagewidth

    s
    RWASSERT(sp != None)
    sp.stream.next_out = sp.tbuf
    sp.stream.avail_out = nsamples * len(uint16)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        state = inflate(sp.stream, Z_PARTIAL_FLUSH)
        if state == Z_STREAM_END:
            break
            /* XXX */
        if state == Z_DATA_ERROR:
            TIFFError(module, "%s: Decoding error at scanline %d, %s", tif.tif_name, tif.tif_row, sp.stream.msg)
            if inflateSync(sp.stream) != Z_OK:
                return (0)
            continue
        if state != Z_OK:
            TIFFError(module, "%s: zlib error: %s", tif.tif_name, sp.stream.msg)
            return (0)
    if not (sp.stream.avail_out > 0): break  # end of do-while

    # hopefully, we got all the bytes we needed
    if sp.stream.avail_out != 0:
        TIFFError(module, "%s: Not enough data at scanline %d (short %d bytes)", tif.tif_name, tif.tif_row, sp.stream.avail_out)
        return (0)

    up = sp.tbuf
    # Swap bytes in the data if from a different endian machine.
    if tif.tif_flags & TIFF_SWAB:
        TIFFSwabArrayOfShort(up, nsamples)

    while True:  # was: for(i = 0; i < nsamples; i += llen, up += llen)  TODO(snake): figure out what this loop does
        match sp.user_datafmt:
            case PIXARLOGDATAFMT_FLOAT:
                horizontalAccumulateF(up, llen, sp.stride, op, sp.ToLinearF)
            op += llen * len(float)
            break
            case PIXARLOGDATAFMT_16BIT:
                horizontalAccumulate16(up, llen, sp.stride, op, sp.ToLinear16)
            op += llen * len(uint16)
            break
            case PIXARLOGDATAFMT_12BITPICIO:
                horizontalAccumulate12(up, llen, sp.stride, op, sp.ToLinearF)
            op += llen * len(int16)
            break
            case PIXARLOGDATAFMT_11BITLOG:
                horizontalAccumulate11(up, llen, sp.stride, op)
            op += llen * len(uint16)
            break
            case PIXARLOGDATAFMT_8BIT:
                horizontalAccumulate8(up, llen, sp.stride, op, sp.ToLinear8)
            op += llen * len(unsigned char)
            break
            case PIXARLOGDATAFMT_8BITABGR:
                horizontalAccumulate8abgr(up, llen, sp.stride, op, sp.ToLinear8)
            op += llen * len(unsigned char)
            break
            case _:
                TIFFError(tif.tif_name, "PixarLogDecode: unsupported bits/sample: %d", td.td_bitspersample)
            return (0)

    return (1)

int: "static" = None
def PixarLogSetupEncode(tif):
    td = &tif.tif_dir
    sp = EncoderState(tif)
    module = "PixarLogSetupEncode"

    RWASSERT(sp != None)

    # for some reason, we can't do this in TIFFInitPixarLog

    sp.stride = (td.td_planarconfig == PLANARCONFIG_CONTIG ? td.td_samplesperpixel : 1)
    sp.tbuf = _TIFFmalloc(sp.stride * td.td_imagewidth * td.td_rowsperstrip * len(uint16))
    if sp.user_datafmt == PIXARLOGDATAFMT_UNKNOWN:
        sp.user_datafmt = PixarLogGuessDataFmt(td)
    if sp.user_datafmt == PIXARLOGDATAFMT_UNKNOWN:
        TIFFError(module, "PixarLog compression can't handle %d bit linear encodings", td.td_bitspersample)
        return (0)

    if deflateInit(sp.stream, sp.quality) != Z_OK:
        TIFFError(module, "%s: %s", tif.tif_name, sp.stream.msg)
        return (0)
    else:
        sp.state |= PLSTATE_INIT
        return (1)

#
# Reset encoding state at the start of a strip.
int: "static" = None
def PixarLogPreEncode(tif, s):
    td = &tif.tif_dir
    sp = EncoderState(tif)

    s
    RWASSERT(sp != None)
    sp.stream.next_out = tif.tif_rawdata
    sp.stream.avail_out = tif.tif_rawdatasize
    return (deflateReset(sp.stream) == Z_OK)

void: "static" = None
horizontalDifferenceF(float *ip, int n, int stride, uint16 *wp, uint16 *FromLT2)

    register int r1, g1, b1, a1, r2, g2, b2, a2, mask
    fltsize = Fltsize

    CLAMP = lambda v: ( (v<(float)0.) ? 0
    super().__init__()  # was a C++ initializer list: (v<(float)2.)   ? FromLT2[(int)(v*fltsize)]	\
    super().__init__()  # was a C++ initializer list: (v>(float)24.2) ? 2047			\
    super().__init__()  # was a C++ initializer list: LogK1*log(v*LogK2) + 0.5 )

    mask = CODE_MASK
    if n >= stride:
        if stride == 3:
            r2 = wp[0] = CLAMP(ip[0]); g2 = wp[1] = CLAMP(ip[1])
            b2 = wp[2] = CLAMP(ip[2])
            n -= 3
            while n > 0:
                n -= 3
                wp += 3
                ip += 3
                r1 = CLAMP(ip[0]); wp[0] = (r1-r2) & mask; r2 = r1
                g1 = CLAMP(ip[1]); wp[1] = (g1-g2) & mask; g2 = g1
                b1 = CLAMP(ip[2]); wp[2] = (b1-b2) & mask; b2 = b1
        elif stride == 4:
            r2 = wp[0] = CLAMP(ip[0]); g2 = wp[1] = CLAMP(ip[1])
            b2 = wp[2] = CLAMP(ip[2]); a2 = wp[3] = CLAMP(ip[3])
            n -= 4
            while n > 0:
                n -= 4
                wp += 4
                ip += 4
                r1 = CLAMP(ip[0]); wp[0] = (r1-r2) & mask; r2 = r1
                g1 = CLAMP(ip[1]); wp[1] = (g1-g2) & mask; g2 = g1
                b1 = CLAMP(ip[2]); wp[2] = (b1-b2) & mask; b2 = b1
                a1 = CLAMP(ip[3]); wp[3] = (a1-a2) & mask; a2 = a1
        else:
            ip += n - 1
            /* point to last one */
            wp += n - 1
            /* point to last one */
            n -= stride
            while n > 0:
                def REPEAT(stride, wp=CLAMP(ip[0]); wp[stride] -= wp[0]; wp[stride] &= mask; wp -= 1; ip -= 1):
                    n -= stride
            def REPEAT(stride, wp=CLAMP(ip[0]); wp -= 1; ip -= 1):
                pass  # TODO(snake): port the rest of this

    void: "static" = None
horizontalDifference16(unsigned short *ip, int n, int stride, unsigned short *wp, uint16 *From14)
    register int r1, g1, b1, a1, r2, g2, b2, a2, mask

    # assumption is unsigned pixel values
    # #undef   CLAMP
    CLAMP = lambda v: From14[(v) >> 2]

    mask = CODE_MASK
    if n >= stride:
        if stride == 3:
            r2 = wp[0] = CLAMP(ip[0]); g2 = wp[1] = CLAMP(ip[1])
            b2 = wp[2] = CLAMP(ip[2])
            n -= 3
            while n > 0:
                n -= 3
                wp += 3
                ip += 3
                r1 = CLAMP(ip[0]); wp[0] = (r1-r2) & mask; r2 = r1
                g1 = CLAMP(ip[1]); wp[1] = (g1-g2) & mask; g2 = g1
                b1 = CLAMP(ip[2]); wp[2] = (b1-b2) & mask; b2 = b1
        elif stride == 4:
            r2 = wp[0] = CLAMP(ip[0]); g2 = wp[1] = CLAMP(ip[1])
            b2 = wp[2] = CLAMP(ip[2]); a2 = wp[3] = CLAMP(ip[3])
            n -= 4
            while n > 0:
                n -= 4
                wp += 4
                ip += 4
                r1 = CLAMP(ip[0]); wp[0] = (r1-r2) & mask; r2 = r1
                g1 = CLAMP(ip[1]); wp[1] = (g1-g2) & mask; g2 = g1
                b1 = CLAMP(ip[2]); wp[2] = (b1-b2) & mask; b2 = b1
                a1 = CLAMP(ip[3]); wp[3] = (a1-a2) & mask; a2 = a1
        else:
            ip += n - 1
            /* point to last one */
            wp += n - 1
            /* point to last one */
            n -= stride
            while n > 0:
                def REPEAT(stride, wp=CLAMP(ip[0]); wp[stride] -= wp[0]; wp[stride] &= mask; wp -= 1; ip -= 1):
                    n -= stride
            def REPEAT(stride, wp=CLAMP(ip[0]); wp -= 1; ip -= 1):
                pass  # TODO(snake): port the rest of this


    void: "static" = None
horizontalDifference8(unsigned char *ip, int n, int stride, unsigned short *wp, uint16 *From8)
    register int r1, g1, b1, a1, r2, g2, b2, a2, mask

    # #undef	 CLAMP
    CLAMP = lambda v: (From8[(v)])

    mask = CODE_MASK
    if n >= stride:
        if stride == 3:
            r2 = wp[0] = CLAMP(ip[0]); g2 = wp[1] = CLAMP(ip[1])
            b2 = wp[2] = CLAMP(ip[2])
            n -= 3
            while n > 0:
                n -= 3
                r1 = CLAMP(ip[3]); wp[3] = (r1-r2) & mask; r2 = r1
                g1 = CLAMP(ip[4]); wp[4] = (g1-g2) & mask; g2 = g1
                b1 = CLAMP(ip[5]); wp[5] = (b1-b2) & mask; b2 = b1
                wp += 3
                ip += 3
        elif stride == 4:
            r2 = wp[0] = CLAMP(ip[0]); g2 = wp[1] = CLAMP(ip[1])
            b2 = wp[2] = CLAMP(ip[2]); a2 = wp[3] = CLAMP(ip[3])
            n -= 4
            while n > 0:
                n -= 4
                r1 = CLAMP(ip[4]); wp[4] = (r1-r2) & mask; r2 = r1
                g1 = CLAMP(ip[5]); wp[5] = (g1-g2) & mask; g2 = g1
                b1 = CLAMP(ip[6]); wp[6] = (b1-b2) & mask; b2 = b1
                a1 = CLAMP(ip[7]); wp[7] = (a1-a2) & mask; a2 = a1
                wp += 4
                ip += 4
        else:
            wp += n + stride - 1
            /* point to last one */
            ip += n + stride - 1
            /* point to last one */
            n -= stride
            while n > 0:
                def REPEAT(stride, wp=CLAMP(ip[0]); wp[stride] -= wp[0]; wp[stride] &= mask; wp -= 1; ip -= 1):
                    n -= stride
            def REPEAT(stride, wp=CLAMP(ip[0]); wp -= 1; ip -= 1):
                pass  # TODO(snake): port the rest of this

    #
    # Encode a chunk of pixels.
    int: "static" = None
def PixarLogEncode(tif, bp, cc, s):
    td = &tif.tif_dir
    sp = EncoderState(tif)
    module = "PixarLogEncode"
    int i, n, llen
    up: "short" = None

    s

    match sp.user_datafmt:
        case PIXARLOGDATAFMT_FLOAT:
            n = cc / len(float); /* XXX float == 32 bits */
        break
        case PIXARLOGDATAFMT_16BIT:
            case PIXARLOGDATAFMT_12BITPICIO:
                case PIXARLOGDATAFMT_11BITLOG:
                    n = cc / len(uint16); /* XXX uint16 == 16 bits */
        break
        case PIXARLOGDATAFMT_8BIT:
            case PIXARLOGDATAFMT_8BITABGR:
                n = cc
        break
        case _:
            TIFFError(tif.tif_name, "%d bit input not supported in PixarLog", td.td_bitspersample)
        return 0

    llen = sp.stride * td.td_imagewidth

    while True:  # was: for(i = 0, up = sp->tbuf; i < n; i += llen, up += llen)  TODO(snake): figure out what this loop does
        match sp.user_datafmt:
            case PIXARLOGDATAFMT_FLOAT:
                horizontalDifferenceF(bp, llen, sp.stride, up, sp.FromLT2)
            bp += llen * len(float)
            break
            case PIXARLOGDATAFMT_16BIT:
                horizontalDifference16(bp, llen, sp.stride, up, sp.From14)
            bp += llen * len(uint16)
            break
            case PIXARLOGDATAFMT_8BIT:
                horizontalDifference8(bp, llen, sp.stride, up, sp.From8)
            bp += llen * len(unsigned char)
            break
            case _:
                TIFFError(tif.tif_name, "%d bit input not supported in PixarLog", td.td_bitspersample)
            return 0

    sp.stream.next_in = sp.tbuf
    sp.stream.avail_in = n * len(uint16)

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if deflate(sp.stream, Z_NO_FLUSH) != Z_OK:
            TIFFError(module, "%s: Encoder error: %s", tif.tif_name, sp.stream.msg)
            return (0)
        if sp.stream.avail_out == 0:
            tif.tif_rawcc = tif.tif_rawdatasize
            TIFFFlushData1(tif)
            sp.stream.next_out = tif.tif_rawdata
            sp.stream.avail_out = tif.tif_rawdatasize
    if not (sp.stream.avail_in > 0): break  # end of do-while
    return (1)

#
# Finish off an encoded strip by flushing the last
# string and tacking on an End Of Information code.

int: "static" = None
def PixarLogPostEncode(tif):
    sp = EncoderState(tif)
    module = "PixarLogPostEncode"
    state: "int" = None

    sp.stream.avail_in = 0

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        state = deflate(sp.stream, Z_FINISH)
        match state:
            case Z_STREAM_END:
                case Z_OK:
                    if sp.stream.avail_out != tif.tif_rawdatasize:
                        tif.tif_rawcc =
                        tif.tif_rawdatasize - sp.stream.avail_out
                        TIFFFlushData1(tif)
                        sp.stream.next_out = tif.tif_rawdata
                        sp.stream.avail_out = tif.tif_rawdatasize
            break
            case _:
                TIFFError(module, "%s: zlib error: %s", tif.tif_name, sp.stream.msg)
            return (0)
    if not (state != Z_STREAM_END): break  # end of do-while
    return (1)

void: "static" = None
def PixarLogClose(tif):
    td = &tif.tif_dir

    # In a really sneaky maneuver, on close, we covertly modify both
    # bitspersample and sampleformat in the directory to indicate
    # 8-bit linear.  This way, the decode "just works" even for
    # readers that don't know about PixarLog, or how to set
    # the PIXARLOGDATFMT pseudo-tag.
    td.td_bitspersample = 8
    td.td_sampleformat = SAMPLEFORMAT_UINT

void: "static" = None
def PixarLogCleanup(tif):
    sp = tif.tif_data

    if sp:
        if sp.FromLT2:
            _TIFFfree(sp.FromLT2)
        if sp.From14:
            _TIFFfree(sp.From14)
        if sp.From8:
            _TIFFfree(sp.From8)
        if sp.ToLinearF:
            _TIFFfree(sp.ToLinearF)
        if sp.ToLinear16:
            _TIFFfree(sp.ToLinear16)
        if sp.ToLinear8:
            _TIFFfree(sp.ToLinear8)
        if sp.state&PLSTATE_INIT:
            if tif.tif_mode == O_RDONLY:
                inflateEnd(sp.stream)
            else:
                deflateEnd(sp.stream)
        if sp.tbuf:
            _TIFFfree(sp.tbuf)
        _TIFFfree(sp)
        tif.tif_data = None

int: "static" = None
def PixarLogVSetField(tif, tag, ap):
    sp = tif.tif_data
    result: "int" = None
    module = "PixarLogVSetField"

    match tag:
        case TIFFTAG_PIXARLOGQUALITY:
            sp.quality = va_arg(ap, int)
        if tif.tif_mode != O_RDONLY and (sp.state&PLSTATE_INIT):
            if deflateParams(sp.stream, sp.quality, Z_DEFAULT_STRATEGY) != Z_OK:
                TIFFError(module, "%s: zlib error: %s", tif.tif_name, sp.stream.msg)
                return (0)
        return (1)
        case TIFFTAG_PIXARLOGDATAFMT:
            sp.user_datafmt = va_arg(ap, int)
        # Tweak the TIFF header so that the rest of libtiff knows what
        # size of data will be passed between app and library, and
        # assume that the app knows what it is doing and is not
        # confused by these header manipulations...
        match sp.user_datafmt:
            case PIXARLOGDATAFMT_8BIT:
                case PIXARLOGDATAFMT_8BITABGR:
                    TIFFSetField(tif, TIFFTAG_BITSPERSAMPLE, 8)
            TIFFSetField(tif, TIFFTAG_SAMPLEFORMAT, SAMPLEFORMAT_UINT)
            break
            case PIXARLOGDATAFMT_11BITLOG:
                TIFFSetField(tif, TIFFTAG_BITSPERSAMPLE, 16)
            TIFFSetField(tif, TIFFTAG_SAMPLEFORMAT, SAMPLEFORMAT_UINT)
            break
            case PIXARLOGDATAFMT_12BITPICIO:
                TIFFSetField(tif, TIFFTAG_BITSPERSAMPLE, 16)
            TIFFSetField(tif, TIFFTAG_SAMPLEFORMAT, SAMPLEFORMAT_INT)
            break
            case PIXARLOGDATAFMT_16BIT:
                TIFFSetField(tif, TIFFTAG_BITSPERSAMPLE, 16)
            TIFFSetField(tif, TIFFTAG_SAMPLEFORMAT, SAMPLEFORMAT_UINT)
            break
            case PIXARLOGDATAFMT_FLOAT:
                TIFFSetField(tif, TIFFTAG_BITSPERSAMPLE, 32)
            TIFFSetField(tif, TIFFTAG_SAMPLEFORMAT, SAMPLEFORMAT_IEEEFP)
            break
        #
        # Must recalculate sizes should bits/sample change.
        tif.tif_tilesize = TIFFTileSize(tif)
        tif.tif_scanlinesize = TIFFScanlineSize(tif)
        result = 1
        /* NB: pseudo tag */
        break
        case _:
            result = (*sp.vsetparent)(tif, tag, ap)
    return (result)

int: "static" = None
def PixarLogVGetField(tif, tag, ap):
    sp = tif.tif_data

    match tag:
        case TIFFTAG_PIXARLOGQUALITY:
            *va_arg(ap, int*) = sp.quality
        break
        case TIFFTAG_PIXARLOGDATAFMT:
            *va_arg(ap, int*) = sp.user_datafmt
        break
        case _:
            return (*sp.vgetparent)(tif, tag, ap)
    return (1)

pixarlogFieldInfo = [  # initializer list, now a list
    ,
    ,
    ]

int
def TIFFInitPixarLog(tif, scheme):
    sp: "PixarLogState" = None

    RWASSERT(scheme == COMPRESSION_PIXARLOG)

    #
    # Allocate state block so tag methods have storage to record values.
    tif.tif_data = _TIFFmalloc(len(PixarLogState))
    if tif.tif_data == None:
        raise GotoError('bad')  # python does not do goto. we are sorry.
    sp = tif.tif_data
    memset(sp, 0, len(*sp))
    sp.stream.data_type = Z_BINARY
    sp.user_datafmt = PIXARLOGDATAFMT_UNKNOWN

    #
    # Install codec methods.
    tif.tif_setupdecode = PixarLogSetupDecode
    tif.tif_predecode = PixarLogPreDecode
    tif.tif_decoderow = PixarLogDecode
    tif.tif_decodestrip = PixarLogDecode
    tif.tif_decodetile = PixarLogDecode
    tif.tif_setupencode = PixarLogSetupEncode
    tif.tif_preencode = PixarLogPreEncode
    tif.tif_postencode = PixarLogPostEncode
    tif.tif_encoderow = PixarLogEncode
    tif.tif_encodestrip = PixarLogEncode
    tif.tif_encodetile = PixarLogEncode
    tif.tif_close = PixarLogClose
    tif.tif_cleanup = PixarLogCleanup

    # Override SetField so we can handle our private pseudo-tag
    _TIFFMergeFieldInfo(tif, pixarlogFieldInfo, N(pixarlogFieldInfo))
    sp.vgetparent = tif.tif_vgetfield
    tif.tif_vgetfield = PixarLogVGetField
    /* hook for codec tags */
    sp.vsetparent = tif.tif_vsetfield
    tif.tif_vsetfield = PixarLogVSetField
    /* hook for codec tags */

    # Default values for codec-specific fields
    sp.quality = Z_DEFAULT_COMPRESSION
    /* default comp. level */
    sp.state = 0

    # we don't wish to use the predictor,
    # the default is none, which predictor value 1
    TIFFPredictorInit(tif)

    #
    # build the companding tables
    PixarLogMakeTables(sp)

    return (1)
    bad:
        pass  # TODO(snake): port the rest of this
    TIFFError("TIFFInitPixarLog", "No space for PixarLog state block")
    return (0)
# #endif /* PIXARLOG_SUPPORT */
