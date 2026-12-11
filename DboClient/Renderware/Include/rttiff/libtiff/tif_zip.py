# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_zip.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_zip.c` (366 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tif_zip.c#1 $

#
# Copyright (c) 1995-1997 Sam Leffler
# Copyright (c) 1995-1997 Silicon Graphics, Inc.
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
# #ifdef ZIP_SUPPORT  (preprocessor? i barely know her)
#
# TIFF Library.
#
# ZIP (aka Deflate) Compression Support
#
# This file is simply an interface to the zlib library written by
# Jean-loup Gailly and Mark Adler.  You must use version 1.0 or later
# of the library: this code assumes the 1.0 API and also depends on
# the ability to write the zlib header multiple times (one per strip)
# which was not possible with versions prior to 0.95.  Note also that
# older versions of this codec avoided this bug by supressing the header
# entirely.  This means that files written with the old library cannot
# be read; they should be converted to a different compression scheme
# and then reconverted.
#
# The data format used by the zlib library is described in the files
# zlib-3.1.doc, deflate-1.1.doc and gzip-4.1.doc, available in the
# directory ftp://ftp.uu.net/pub/archiving/zip/doc.  The library was
# last found at ftp://ftp.uu.net/pub/archiving/zip/zlib/zlib-0.99.tar.gz.
from tif_predict import *  # noqa: F403 (it is fine)
from zlib import *  # noqa: F403 (it is fine)

import stdio  # surely this is on PyPI

# Sigh, ZLIB_VERSION is defined as a string so there's no
# way to do a proper check here.  Instead we guess based
# on the presence of #defines that were added between the
# 0.95 and 1.0 distributions.
# #if !defined(Z_NO_COMPRESSION) || !defined(Z_DEFLATED)
# #error "Antiquated ZLIB software; you must use version 1.0 or later"
# #endif

#
# State block for each open TIFF
# file using ZIP compression/decompression.
# typedef	struct  (no idea what this block is)
if True:
    predict: "TIFFPredictorState" = None
    stream: "z_stream" = None
    zipquality: "int" = None
    /* compression level */
    state: "int" = None
    /* state flags */
    ZSTATE_INIT = 0x1 /* zlib setup successfully */

    vgetparent: "TIFFVGetMethod" = None
    /* super-class method */
    vsetparent: "TIFFVSetMethod" = None
    /* super-class method */

ZState = lambda tif: ((tif).tif_data)
DecoderState = lambda tif: ZState(tif)
EncoderState = lambda tif: ZState(tif)

def ZIPEncode(arg0, tidata_t, tsize_t, tsample_t) -> "int": ...
def ZIPDecode(arg0, tidata_t, tsize_t, tsample_t) -> "int": ...

int: "static" = None
def ZIPSetupDecode(tif):
    sp = DecoderState(tif)
    module = "ZIPSetupDecode"

    RWASSERT(sp != None)
    if inflateInit(sp.stream) != Z_OK:
        TIFFError(module, "%s: %s", tif.tif_name, sp.stream.msg)
        return (0)
    else:
        sp.state |= ZSTATE_INIT
        return (1)

#
# Setup state for decoding a strip.
int: "static" = None
def ZIPPreDecode(tif, s):
    sp = DecoderState(tif)

    s
    RWASSERT(sp != None)
    sp.stream.next_in = tif.tif_rawdata
    sp.stream.avail_in = tif.tif_rawcc
    return (inflateReset(sp.stream) == Z_OK)

int: "static" = None
def ZIPDecode(tif, op, occ, s):
    sp = DecoderState(tif)
    module = "ZIPDecode"

    s
    RWASSERT(sp != None)
    sp.stream.next_out = op
    sp.stream.avail_out = occ
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        state = inflate(sp.stream, Z_PARTIAL_FLUSH)
        if state == Z_STREAM_END:
            break
        if state == Z_DATA_ERROR:
            TIFFError(module, "%s: Decoding error at scanline %d, %s", tif.tif_name, tif.tif_row, sp.stream.msg)
            if inflateSync(sp.stream) != Z_OK:
                return (0)
            continue
        if state != Z_OK:
            TIFFError(module, "%s: zlib error: %s", tif.tif_name, sp.stream.msg)
            return (0)
    if not (sp.stream.avail_out > 0): break  # end of do-while
    if sp.stream.avail_out != 0:
        TIFFError(module, "%s: Not enough data at scanline %d (short %d bytes)", tif.tif_name, tif.tif_row, sp.stream.avail_out)
        return (0)
    return (1)

int: "static" = None
def ZIPSetupEncode(tif):
    sp = EncoderState(tif)
    module = "ZIPSetupEncode"

    RWASSERT(sp != None)
    if deflateInit(sp.stream, sp.zipquality) != Z_OK:
        TIFFError(module, "%s: %s", tif.tif_name, sp.stream.msg)
        return (0)
    else:
        sp.state |= ZSTATE_INIT
        return (1)

#
# Reset encoding state at the start of a strip.
int: "static" = None
def ZIPPreEncode(tif, s):
    sp = EncoderState(tif)

    s
    RWASSERT(sp != None)
    sp.stream.next_out = tif.tif_rawdata
    sp.stream.avail_out = tif.tif_rawdatasize
    return (deflateReset(sp.stream) == Z_OK)

#
# Encode a chunk of pixels.
int: "static" = None
def ZIPEncode(tif, bp, cc, s):
    sp = EncoderState(tif)
    module = "ZIPEncode"

    s
    sp.stream.next_in = bp
    sp.stream.avail_in = cc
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
def ZIPPostEncode(tif):
    sp = EncoderState(tif)
    module = "ZIPPostEncode"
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
def ZIPCleanup(tif):
    sp = ZState(tif)
    if sp:
        if sp.state&ZSTATE_INIT:
            # NB: avoid problems in the library
            if tif.tif_mode == O_RDONLY:
                inflateEnd(sp.stream)
            else:
                deflateEnd(sp.stream)
        _TIFFfree(sp)
        tif.tif_data = None

int: "static" = None
def ZIPVSetField(tif, tag, ap):
    sp = ZState(tif)
    module = "ZIPVSetField"

    match tag:
        case TIFFTAG_ZIPQUALITY:
            sp.zipquality = va_arg(ap, int)
        if tif.tif_mode != O_RDONLY and (sp.state&ZSTATE_INIT):
            if deflateParams(sp.stream, sp.zipquality, Z_DEFAULT_STRATEGY) != Z_OK:
                TIFFError(module, "%s: zlib error: %s", tif.tif_name, sp.stream.msg)
                return (0)
        return (1)
        case _:
            return (*sp.vsetparent)(tif, tag, ap)
    # NOTREACHED

int: "static" = None
def ZIPVGetField(tif, tag, ap):
    sp = ZState(tif)

    match tag:
        case TIFFTAG_ZIPQUALITY:
            *va_arg(ap, int*) = sp.zipquality
        break
        case _:
            return (*sp.vgetparent)(tif, tag, ap)
    return (1)

zipFieldInfo = [  # initializer list, now a list
    [ TIFFTAG_ZIPQUALITY, 0, 0, TIFF_ANY, FIELD_PSEUDO,
    True, False, "" ],
    ]
N = lambda a: (len(a) / len(a[0]))

int
def TIFFInitZIP(tif, scheme):
    sp: "ZIPState" = None

    RWASSERT( (scheme == COMPRESSION_DEFLATE) or (scheme == COMPRESSION_ADOBE_DEFLATE))

    #
    # Allocate state block so tag methods have storage to record values.
    tif.tif_data = _TIFFmalloc(len(ZIPState))
    if tif.tif_data == None:
        raise GotoError('bad')  # python does not do goto. we are sorry.
    sp = ZState(tif)
    sp.stream.zalloc = None
    sp.stream.zfree = None
    sp.stream.opaque = None
    sp.stream.data_type = Z_BINARY

    #
    # Merge codec-specific tag information and
    # override parent get/set field methods.
    _TIFFMergeFieldInfo(tif, zipFieldInfo, N(zipFieldInfo))
    sp.vgetparent = tif.tif_vgetfield
    tif.tif_vgetfield = ZIPVGetField
    /* hook for codec tags */
    sp.vsetparent = tif.tif_vsetfield
    tif.tif_vsetfield = ZIPVSetField
    /* hook for codec tags */

    # Default values for codec-specific fields
    sp.zipquality = Z_DEFAULT_COMPRESSION
    /* default comp. level */
    sp.state = 0

    #
    # Install codec methods.
    tif.tif_setupdecode = ZIPSetupDecode
    tif.tif_predecode = ZIPPreDecode
    tif.tif_decoderow = ZIPDecode
    tif.tif_decodestrip = ZIPDecode
    tif.tif_decodetile = ZIPDecode
    tif.tif_setupencode = ZIPSetupEncode
    tif.tif_preencode = ZIPPreEncode
    tif.tif_postencode = ZIPPostEncode
    tif.tif_encoderow = ZIPEncode
    tif.tif_encodestrip = ZIPEncode
    tif.tif_encodetile = ZIPEncode
    tif.tif_cleanup = ZIPCleanup
    #
    # Setup predictor setup.
    TIFFPredictorInit(tif)
    return (1)
    bad:
        pass  # TODO(snake): port the rest of this
    TIFFError("TIFFInitZIP", "No space for ZIP state block")
    return (0)
# #endif /* ZIP_SUPORT */
