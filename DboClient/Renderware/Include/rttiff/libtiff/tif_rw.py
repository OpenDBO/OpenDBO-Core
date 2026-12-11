# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_rw.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_rw.c` (324 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/tif_rw.c#1 $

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
# TIFF Library Win32-specific Routines.  Adapted from tif_unix.c 4/5/95 by
# Scott Wagner (wagner@itek.com), Itek Graphix, Rochester, NY USA
from tiffiop import *  # noqa: F403 (it is fine)

#
# tiffcomp.h Line 154 defines INLINE in a really stupid way
# This screws up with the Sony headers, libdma.h, included by rwcore.h
# since it defines functions dozens of times in your library.
# So put it back the way Sony would have done it...
# #undef INLINE

# This MUST be included AFTER libtiff or on PS2 we get weird clashing
import rwcore  # surely this is on PyPI
from rtfsyst import *  # noqa: F403 (it is fine)


tsize_t: "static" = None
_tiffReadProc(thandle_t fd, tdata_t buf, tsize_t size)
    return ((RwFread(buf, 1, size, fd)))

tsize_t: "static" = None
_tiffWriteProc(thandle_t fd, tdata_t buf, tsize_t size)
    return ((RwFwrite(buf, 1, size, fd)))

toff_t: "static" = None
_tiffSeekProc(thandle_t fd, toff_t off, int whence)
    pos: "int" = None

    # we use this as a special code, so avoid accepting it
    if off == 0xFFFFFFFF:
        return 0xFFFFFFFF

    RwFseek(fd, off, whence)

    pos = RwFtell(fd)

    return pos

int: "static" = None
_tiffCloseProc(thandle_t fd)
    return (RwFclose(fd) ? 0 : -1)

toff_t: "static" = None
_tiffSizeProc(thandle_t fd __RWUNUSED__)
    # return ((toff_t)GetFileSize(fd, NULL));
    return 0

int: "static" = None
_tiffMapProc(thandle_t fd, tdata_t* pbase, toff_t* psize)
    fd; pbase; psize
    return (0)

void: "static" = None
_tiffUnmapProc(thandle_t fd, tdata_t base, toff_t size)
    fd; base; size

# stream functions
tsize_t: "static" = None
_tiffReadStreamProc(thandle_t fd, tdata_t buf, tsize_t size)
    return ((RwStreamRead(fd, buf, size)))

tsize_t: "static" = None
_tiffWriteStreamProc(thandle_t fd, tdata_t buf, tsize_t size)
    return 0

toff_t: "static" = None
_tiffSeekStreamProc(thandle_t fd, toff_t off, int whence)
    stream = fd

    # we use this as a special code, so avoid accepting it
    if off == 0xFFFFFFFF:

        if stream.type != rwSTREAMMEMORY:
            return 0xFFFFFFFF

    match whence:
        case SEEK_CUR:
            RwStreamSkip(stream, off)
        break

        case SEEK_END:
            stream.Type.memory.position = stream.Type.memory.nSize - off
        break

        case SEEK_SET:
            stream.Type.memory.position = off
        break

    return stream.Type.memory.position

int: "static" = None
_tiffCloseStreamProc(thandle_t fd)
    return 0

toff_t: "static" = None
_tiffSizeStreamProc(thandle_t fd __RWUNUSED__)
    stream = fd

    if stream.type != rwSTREAMMEMORY:
        return 0xFFFFFFFF

    return stream.Type.memory.nSize

#
# Open a TIFF file descriptor for read/writing.
TIFF*
def TIFFFdOpen(fd, name, mode):
    tif: "TIFF" = None

    tif = TIFFClientOpen(name, mode, fd, _tiffReadProc, _tiffWriteProc, _tiffSeekProc, _tiffCloseProc, _tiffSizeProc, _tiffMapProc, _tiffUnmapProc)
    if tif:
        tif.tif_fd = fd
    return (tif)

TIFF*
def TIFFStreamOpen(stream, name, mode):
    tif: "TIFF" = None

    tif = TIFFClientOpen(name, mode, stream, _tiffReadStreamProc, _tiffWriteStreamProc, _tiffSeekStreamProc, _tiffCloseStreamProc, _tiffSizeStreamProc, _tiffMapProc, _tiffUnmapProc)
    if tif:
        tif.tif_fd = stream
    return (tif)


#
# Open a TIFF file for read/writing.
TIFF*
def TIFFOpen(name, mode):
    module = "TIFFOpen"
    int m, fd

    m = _TIFFgetMode(mode, module)
    if m == -1:
        return ((TIFF*)0)

    fd = RwFopen(name, mode)

    if fd == 0:
        TIFFError(module, "%s: Cannot open", name)
        return ((TIFF *)0)
    return (TIFFFdOpen(fd, name, mode))

TIFF*
def TIFFOpenStream(stream, name, mode):
    module = "TIFFOpenStream"
    m: "int" = None

    m = _TIFFgetMode(mode, module)
    if m == -1:
        return ((TIFF*)0)

    #
    # fd = (int)RwFopen(name, mode);
    #
    # if (fd == 0) {
    # TIFFError(module, "%s: Cannot open", name);
    # return ((TIFF *)0);
    # }
    return (TIFFStreamOpen(stream, name, mode))


tdata_t
_TIFFmalloc(tsize_t s)
    return (RwMalloc(s, rwID_TIFFIMAGEPLUGIN | rwMEMHINTDUR_EVENT))

void
_TIFFfree(tdata_t p)
    RwFree(p)
    return

tdata_t
_TIFFrealloc(tdata_t p, tsize_t s)
    pvTmp: "void" = None

    pvTmp = RwRealloc(p, s, rwID_TIFFIMAGEPLUGIN | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)

    return (pvTmp)

void
_TIFFmemset(void* p, int v, tsize_t c)
    count: "tsize_t" = None

    for count in range(0, c):
        (p)[count] = v

void
_TIFFmemcpy(void* d, const tdata_t s, tsize_t c)
    count: "tsize_t" = None

    for count in range(0, c):
        (d)[count] = (s)[count]

int
_TIFFmemcmp(const tdata_t p1, const tdata_t p2, tsize_t c)
    pb1 = p1
    pb2 = p2
    dwTmp = c
    iTmp: "int" = None
    while True:  # was: for(iTmp = 0; dwTmp-- && !iTmp; iTmp = (int)*pb1++ - (int)*pb2++)  TODO(snake): figure out what this loop does
    return (iTmp)

void: "static" = None
renderwareWarningHandler(const char* module __RWUNUSED__, const char* fmt __RWUNUSED__, va_list ap __RWUNUSED__)
    # #if 0  (preprocessor? i barely know her)
    if module != None:
        fprintf(stderr, "%s: ", module)
    fprintf(stderr, "Warning, ")
    vfprintf(stderr, fmt, ap)
    fprintf(stderr, ".\n")
    # #endif
_TIFFwarningHandler = renderwareWarningHandler

void: "static" = None
renderwareErrorHandler(const char* module __RWUNUSED__, const char* fmt __RWUNUSED__, va_list ap __RWUNUSED__)
    # #if 0
    if module != None:
        fprintf(stderr, "%s: ", module)
    vfprintf(stderr, fmt, ap)
    fprintf(stderr, ".\n")
    # #endif
_TIFFerrorHandler = renderwareErrorHandler
