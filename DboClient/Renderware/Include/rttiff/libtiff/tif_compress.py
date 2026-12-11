# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_compress.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_compress.c` (232 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tif_compress.c#1 $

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
# TIFF Library
#
# Compression Scheme Configuration Support.
from tiffiop import *  # noqa: F403 (it is fine)

int: "static" = None
def TIFFNoEncode(tif, method):
    c = TIFFFindCODEC(tif.tif_dir.td_compression)

    if c:
        if not strncmp(c.name, "LZW", 3):
            TIFFError(tif.tif_name, "%s %s encoding is no longer implemented due to Unisys patent enforcement", c.name, method)
        else:
            TIFFError(tif.tif_name, "%s %s encoding is not implemented", c.name, method)
    else:
        TIFFError(tif.tif_name, "Compression scheme %u %s encoding is not implemented", tif.tif_dir.td_compression, method)
    return (-1)

int
_TIFFNoRowEncode(TIFF* tif, tidata_t pp, tsize_t cc, tsample_t s)
    pp; cc; s
    return (TIFFNoEncode(tif, "scanline"))

int
_TIFFNoStripEncode(TIFF* tif, tidata_t pp, tsize_t cc, tsample_t s)
    pp; cc; s
    return (TIFFNoEncode(tif, "strip"))

int
_TIFFNoTileEncode(TIFF* tif, tidata_t pp, tsize_t cc, tsample_t s)
    pp; cc; s
    return (TIFFNoEncode(tif, "tile"))

int: "static" = None
def TIFFNoDecode(tif, method):
    c = TIFFFindCODEC(tif.tif_dir.td_compression)

    if c:
        TIFFError(tif.tif_name, "%s %s decoding is not implemented", c.name, method)
    else:
        TIFFError(tif.tif_name, "Compression scheme %u %s decoding is not implemented", tif.tif_dir.td_compression, method)
    return (-1)

int
_TIFFNoRowDecode(TIFF* tif, tidata_t pp, tsize_t cc, tsample_t s)
    pp; cc; s
    return (TIFFNoDecode(tif, "scanline"))

int
_TIFFNoStripDecode(TIFF* tif, tidata_t pp, tsize_t cc, tsample_t s)
    pp; cc; s
    return (TIFFNoDecode(tif, "strip"))

int
_TIFFNoTileDecode(TIFF* tif, tidata_t pp, tsize_t cc, tsample_t s)
    pp; cc; s
    return (TIFFNoDecode(tif, "tile"))

int
_TIFFNoSeek(TIFF* tif, uint32 off)
    off
    TIFFError(tif.tif_name, "Compression algorithm does not support random access")
    return (0)

int
_TIFFNoPreCode(TIFF* tif, tsample_t s)
    tif; s
    return (1)

def _TIFFtrue(tif) -> "int":
    tif
    return (1)
def _TIFFvoid(tif) -> None:
    tif

void
_TIFFSetDefaultCompressionState(TIFF* tif)
    tif.tif_setupdecode = _TIFFtrue
    tif.tif_predecode = _TIFFNoPreCode
    tif.tif_decoderow = _TIFFNoRowDecode
    tif.tif_decodestrip = _TIFFNoStripDecode
    tif.tif_decodetile = _TIFFNoTileDecode
    tif.tif_setupencode = _TIFFtrue
    tif.tif_preencode = _TIFFNoPreCode
    tif.tif_postencode = _TIFFtrue
    tif.tif_encoderow = _TIFFNoRowEncode
    tif.tif_encodestrip = _TIFFNoStripEncode
    tif.tif_encodetile = _TIFFNoTileEncode
    tif.tif_close = _TIFFvoid
    tif.tif_seek = _TIFFNoSeek
    tif.tif_cleanup = _TIFFvoid
    tif.tif_defstripsize = _TIFFDefaultStripSize
    tif.tif_deftilesize = _TIFFDefaultTileSize
    tif.tif_flags &= ~TIFF_NOBITREV

int
def TIFFSetCompressionScheme(tif, scheme):
    c = TIFFFindCODEC(scheme)

    _TIFFSetDefaultCompressionState(tif)
    #
    # Don't treat an unknown compression scheme as an error.
    # This permits applications to open files with data that
    # the library does not have builtin support for, but which
    # may still be meaningful.
    return (c ? (*c.init)(tif, scheme) : 1)

#
# Other compression schemes may be registered.  Registered
# schemes can also override the builtin versions provided
# by this library.
@dataclass  # was a struct
class _codec:
    struct _codec* next
    self.info: "TIFFCodec" = None
registeredCODECS = None

const TIFFCodec*
def TIFFFindCODEC(scheme):
    c: "TIFFCodec" = None
    cd: "codec_t" = None

    while True:  # was: for(cd = registeredCODECS; cd; cd = cd->next)  TODO(snake): figure out what this loop does
        if cd.info.scheme == scheme:
            return (cd.info)
    while True:  # was: for(c = _TIFFBuiltinCODECS; c->name; c++)  TODO(snake): figure out what this loop does
        if c.scheme == scheme:
            return (c)
    return ((const TIFFCodec*) 0)

TIFFCodec*
def TIFFRegisterCODEC(scheme, name, init):
    cd = (codec_t*)
    _TIFFmalloc(len(codec_t) + len(TIFFCodec) + strlen(name)+1)

    if cd != None:
        cd.info = (cd + len(codec_t))
        cd.info.name = (char*)
        (cd.info + len(TIFFCodec))
        strcpy(cd.info.name, name)
        cd.info.scheme = scheme
        cd.info.init = init
        cd.next = registeredCODECS
        registeredCODECS = cd
    else:
        TIFFError("TIFFRegisterCODEC", "No space to register compression scheme %s", name)
    return (cd.info)

void
def TIFFUnRegisterCODEC(c):
    cd: "codec_t" = None
    pcd: "codec_t" = None

    while True:  # was: for(pcd = &registeredCODECS; (cd = *pcd); pcd = &cd->next)  TODO(snake): figure out what this loop does
        if cd.info == c:
            *pcd = cd.next
            _TIFFfree(cd)
            return
    TIFFError("TIFFUnRegisterCODEC", "Cannot remove compression scheme %s; not registered", c.name)
