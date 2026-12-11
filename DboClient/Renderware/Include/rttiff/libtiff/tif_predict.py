# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_predict.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_predict.c` (465 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tif_predict.c#1 $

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

#
# TIFF Library.
#
# Predictor Tag Support (used by multiple codecs).
from tiffiop import *  # noqa: F403 (it is fine)
from tif_predict import *  # noqa: F403 (it is fine)


PredictorState = lambda tif: ((tif).tif_data)

def horAcc8(arg0, tidata_t, tsize_t) -> None: ...
def horAcc16(arg0, tidata_t, tsize_t) -> None: ...
def swabHorAcc16(arg0, tidata_t, tsize_t) -> None: ...
def horDiff8(arg0, tidata_t, tsize_t) -> None: ...
def horDiff16(arg0, tidata_t, tsize_t) -> None: ...
def PredictorDecodeRow(arg0, tidata_t, tsize_t, tsample_t) -> "int": ...
def PredictorDecodeTile(arg0, tidata_t, tsize_t, tsample_t) -> "int": ...
def PredictorEncodeRow(arg0, tidata_t, tsize_t, tsample_t) -> "int": ...
def PredictorEncodeTile(arg0, tidata_t, tsize_t, tsample_t) -> "int": ...

int: "static" = None
def PredictorSetup(tif):
    sp = PredictorState(tif)
    td = &tif.tif_dir

    if sp.predictor == 1:
        /* no differencing */
    return (1)
    if sp.predictor != 2:
        TIFFError(tif.tif_name, "\"Predictor\" value %d not supported", sp.predictor)
        return (0)
    if td.td_bitspersample != 8 and td.td_bitspersample != 16:
        TIFFError(tif.tif_name, "Horizontal differencing \"Predictor\" not supported with %d-bit samples", td.td_bitspersample)
        return (0)
    sp.stride = (td.td_planarconfig == PLANARCONFIG_CONTIG ? td.td_samplesperpixel : 1)
    #
    # Calculate the scanline/tile-width size in bytes.
    if isTiled(tif):
        sp.rowsize = TIFFTileRowSize(tif)
    else:
        sp.rowsize = TIFFScanlineSize(tif)
    return (1)

int: "static" = None
def PredictorSetupDecode(tif):
    sp = PredictorState(tif)
    td = &tif.tif_dir

    if not (*sp.setupdecode)(tif) or not PredictorSetup(tif):
        return (0)
    if sp.predictor == 2:
        match td.td_bitspersample:
            case 8:
                sp.pfunc = horAcc8
                break
            case 16:
                sp.pfunc = horAcc16
                break
        #
        # Override default decoding method with
        # one that does the predictor stuff.
        sp.coderow = tif.tif_decoderow
        tif.tif_decoderow = PredictorDecodeRow
        sp.codestrip = tif.tif_decodestrip
        tif.tif_decodestrip = PredictorDecodeTile
        sp.codetile = tif.tif_decodetile
        tif.tif_decodetile = PredictorDecodeTile
        #
        # If the data is horizontally differenced
        # 16-bit data that requires byte-swapping,
        # then it must be byte swapped before the
        # accumulation step.  We do this with a
        # special-purpose routine and override the
        # normal post decoding logic that the library
        # setup when the directory was read.
        if tif.tif_flags&TIFF_SWAB:
            if sp.pfunc == horAcc16:
                sp.pfunc = swabHorAcc16
                tif.tif_postdecode = _TIFFNoPostDecode
            /* else handle 32-bit case... */
    return (1)

int: "static" = None
def PredictorSetupEncode(tif):
    sp = PredictorState(tif)
    td = &tif.tif_dir

    if not (*sp.setupencode)(tif) or not PredictorSetup(tif):
        return (0)
    if sp.predictor == 2:
        match td.td_bitspersample:
            case 8:
                sp.pfunc = horDiff8
                break
            case 16:
                sp.pfunc = horDiff16
                break
        #
        # Override default encoding method with
        # one that does the predictor stuff.
        sp.coderow = tif.tif_encoderow
        tif.tif_encoderow = PredictorEncodeRow
        sp.codestrip = tif.tif_encodestrip
        tif.tif_encodestrip = PredictorEncodeTile
        sp.codetile = tif.tif_encodetile
        tif.tif_encodetile = PredictorEncodeTile
    return (1)

REPEAT4 = lambda n, op: None
match n:
    { \
case _:
    i: "int" = None
    for (i = n-4
    i > 0
    i -= 1) { op
    }
case 4:
    op
    \
case 3:
    op
    \
case 2:
    op
    \
case 1:
    op
    \
case 0:
    \

void: "static" = None
horAcc8(TIFF* tif, tidata_t cp0, tsize_t cc)
    sp = PredictorState(tif)
    stride = sp.stride

    cp = cp0
    if cc > stride:
        cc -= stride
        #
        # Pipeline the most common cases.
        if stride == 3:
            cr = cp[0]
            cg = cp[1]
            cb = cp[2]
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                cc -= 3, cp += 3
                cp[0] = (cr += cp[0])
                cp[1] = (cg += cp[1])
                cp[2] = (cb += cp[2])
            if not (cc > 0): break  # end of do-while
        elif stride == 4:
            cr = cp[0]
            cg = cp[1]
            cb = cp[2]
            ca = cp[3]
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                cc -= 4, cp += 4
                cp[0] = (cr += cp[0])
                cp[1] = (cg += cp[1])
                cp[2] = (cb += cp[2])
                cp[3] = (ca += cp[3])
            if not (cc > 0): break  # end of do-while
        else:
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                def REPEAT4(stride, cp=*cp; cp += 1):
                    cc -= stride
            if not (cc > 0): break  # end of do-while

void: "static" = None
swabHorAcc16(TIFF* tif, tidata_t cp0, tsize_t cc)
    sp = PredictorState(tif)
    stride = sp.stride
    wp = cp0
    wc = cc / 2

    if wc > stride:
        TIFFSwabArrayOfShort(wp, wc)
        wc -= stride
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            def REPEAT4(stride, wp=wp[0]; wp += 1):
                wc -= stride
        if not (wc > 0): break  # end of do-while

void: "static" = None
horAcc16(TIFF* tif, tidata_t cp0, tsize_t cc)
    stride = PredictorState(tif).stride
    wp = cp0
    wc = cc / 2

    if wc > stride:
        wc -= stride
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            def REPEAT4(stride, wp=wp[0]; wp += 1):
                wc -= stride
        if not (wc > 0): break  # end of do-while

#
# Decode a scanline and apply the predictor routine.
int: "static" = None
def PredictorDecodeRow(tif, op0, occ0, s):
    sp = PredictorState(tif)

    RWFUNCTION(RWSTRING("PredictorDecodeRow"))
    RWASSERT(sp != None)
    RWASSERT(sp.coderow != None)
    RWASSERT(sp.pfunc != None)
    if (*sp.coderow)(tif, op0, occ0, s):
        (*sp.pfunc)(tif, op0, occ0)
        RWRETURN (1)
    else:
        RWRETURN (0)

#
# Decode a tile/strip and apply the predictor routine.
# Note that horizontal differencing must be done on a
# row-by-row basis.  The width of a "row" has already
# been calculated at pre-decode time according to the
# strip/tile dimensions.
int: "static" = None
def PredictorDecodeTile(tif, op0, occ0, s):
    sp = PredictorState(tif)

    RWFUNCTION(RWSTRING("PredictorDecodeTile"))
    RWASSERT(sp != None)
    RWASSERT(sp.codetile != None)
    if (*sp.codetile)(tif, op0, occ0, s):
        rowsize = sp.rowsize
        RWASSERT(rowsize > 0)
        RWASSERT(sp.pfunc != None)
        while occ0 > 0:
            (*sp.pfunc)(tif, op0, rowsize)
            occ0 -= rowsize
            op0 += rowsize
        RWRETURN (1)
    else:
        RWRETURN (0)

void: "static" = None
horDiff8(TIFF* tif, tidata_t cp0, tsize_t cc)
    sp = PredictorState(tif)
    stride = sp.stride
    cp = cp0

    if cc > stride:
        cc -= stride
        #
        # Pipeline the most common cases.
        if stride == 3:
            int r1, g1, b1
            r2 = cp[0]
            g2 = cp[1]
            b2 = cp[2]
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                r1 = cp[3]
                cp[3] = r1-r2
                r2 = r1
                g1 = cp[4]
                cp[4] = g1-g2
                g2 = g1
                b1 = cp[5]
                cp[5] = b1-b2
                b2 = b1
                cp += 3
            if not ((cc -= 3) > 0): break  # end of do-while
        elif stride == 4:
            int r1, g1, b1, a1
            r2 = cp[0]
            g2 = cp[1]
            b2 = cp[2]
            a2 = cp[3]
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                r1 = cp[4]
                cp[4] = r1-r2
                r2 = r1
                g1 = cp[5]
                cp[5] = g1-g2
                g2 = g1
                b1 = cp[6]
                cp[6] = b1-b2
                b2 = b1
                a1 = cp[7]
                cp[7] = a1-a2
                a2 = a1
                cp += 4
            if not ((cc -= 4) > 0): break  # end of do-while
        else:
            cp += cc - 1
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                def REPEAT4(stride, cp=cp[0]; cp -= 1):
                    pass  # TODO(snake): port the rest of this
                if not ((cc -= stride) > 0): break  # end of do-while

    void: "static" = None
horDiff16(TIFF* tif, tidata_t cp0, tsize_t cc)
    sp = PredictorState(tif)
    stride = sp.stride
    wp = cp0
    wc = cc/2

    if wc > stride:
        wc -= stride
        wp += wc - 1
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            def REPEAT4(stride, wp=wp[0]; wp -= 1):
                wc -= stride
        if not (wc > 0): break  # end of do-while

int: "static" = None
def PredictorEncodeRow(tif, bp, cc, s):
    sp = PredictorState(tif)

    RWFUNCTION(RWSTRING("PredictorEncodeRow"))
    RWASSERT(sp != None)
    RWASSERT(sp.pfunc != None)
    RWASSERT(sp.coderow != None)
    # XXX horizontal differencing alters user's data XXX
    (*sp.pfunc)(tif, bp, cc)
    RWRETURN ((*sp.coderow)(tif, bp, cc, s))

int: "static" = None
def PredictorEncodeTile(tif, bp0, cc0, s):
    sp = PredictorState(tif)
    cc = cc0, rowsize
    bp = bp0

    RWFUNCTION(RWSTRING("PredictorEncodeTile"))
    RWASSERT(sp != None)
    RWASSERT(sp.pfunc != None)
    RWASSERT(sp.codetile != None)
    rowsize = sp.rowsize
    RWASSERT(rowsize > 0)
    while cc > 0:
        (*sp.pfunc)(tif, bp, rowsize)
        cc -= rowsize
        bp += rowsize
    RWRETURN ((*sp.codetile)(tif, bp0, cc0, s))

FIELD_PREDICTOR = (FIELD_CODEC+0) /* XXX */

predictFieldInfo = [  # initializer list, now a list
    [ TIFFTAG_PREDICTOR, 1, 1, TIFF_SHORT, FIELD_PREDICTOR,
    False, False, "Predictor" ],
    ]
N = lambda a: (len(a) / len(a[0]))

int: "static" = None
def PredictorVSetField(tif, tag, ap):
    sp = PredictorState(tif)

    match tag:
        case TIFFTAG_PREDICTOR:
            sp.predictor = va_arg(ap, int)
        TIFFSetFieldBit(tif, FIELD_PREDICTOR)
        break
        case _:
            return (*sp.vsetparent)(tif, tag, ap)
    tif.tif_flags |= TIFF_DIRTYDIRECT
    return (1)

int: "static" = None
def PredictorVGetField(tif, tag, ap):
    sp = PredictorState(tif)

    match tag:
        case TIFFTAG_PREDICTOR:
            *va_arg(ap, uint16*) = sp.predictor
        break
        case _:
            return (*sp.vgetparent)(tif, tag, ap)
    return (1)

void: "static" = None
def PredictorPrintDir(tif, fd, flags):
    sp = PredictorState(tif)

    flags
    if TIFFFieldSet(tif,FIELD_PREDICTOR):
        fprintf(fd, "  Predictor: ")
        match sp.predictor:
            case 1:
                fprintf(fd, "none ")
                break
            case 2:
                fprintf(fd, "horizontal differencing ")
                break
        fprintf(fd, "%u (0x%x)\n", sp.predictor, sp.predictor)
    if sp.printdir:
        (*sp.printdir)(tif, fd, flags)

int
def TIFFPredictorInit(tif):
    sp = PredictorState(tif)

    #
    # Merge codec-specific tag information and
    # override parent get/set field methods.
    _TIFFMergeFieldInfo(tif, predictFieldInfo, N(predictFieldInfo))
    sp.vgetparent = tif.tif_vgetfield
    tif.tif_vgetfield = PredictorVGetField
    /* hook for predictor tag */
    sp.vsetparent = tif.tif_vsetfield
    tif.tif_vsetfield = PredictorVSetField
    /* hook for predictor tag */
    sp.printdir = tif.tif_printdir
    tif.tif_printdir = PredictorPrintDir
    /* hook for predictor tag */

    sp.setupdecode = tif.tif_setupdecode
    tif.tif_setupdecode = PredictorSetupDecode
    sp.setupencode = tif.tif_setupencode
    tif.tif_setupencode = PredictorSetupEncode

    sp.predictor = 1
    /* default value */
    sp.pfunc = None
    /* no predictor routine */
    return (1)
