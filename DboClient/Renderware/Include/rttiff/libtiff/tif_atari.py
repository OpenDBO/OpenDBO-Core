# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_atari.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_atari.c` (244 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# "$Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tif_atari.c#1 $"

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
# TIFF Library ATARI-specific Routines.
from tiffiop import *  # noqa: F403 (it is fine)
# #if defined(__TURBOC__)  (preprocessor? i barely know her)
import tos  # surely this is on PyPI
import stdio  # surely this is on PyPI
# #else
import osbind  # surely this is on PyPI
import fcntl  # surely this is on PyPI
# #endif

# #ifndef O_ACCMODE
O_ACCMODE = 3
# #endif

import errno  # surely this is on PyPI

AEFILNF = -33

tsize_t: "static" = None
_tiffReadProc(thandle_t fd, tdata_t buf, tsize_t size)
    r: "long" = None

    r = Fread(fd, size, buf)
    if r < 0:
        errno = (int)-r
        r = -1
    return r

tsize_t: "static" = None
_tiffWriteProc(thandle_t fd, tdata_t buf, tsize_t size)
    r: "long" = None

    r = Fwrite(fd, size, buf)
    if r < 0:
        errno = (int)-r
        r = -1
    return r

toff_t: "static" = None
_tiffSeekProc(thandle_t fd, off_t off, int whence)
    buf = [None] * 256  # was char[256]
    long current_off, expected_off, new_off

    if whence == SEEK_END or off <= 0:
        return Fseek(off, fd, whence)
    current_off = Fseek(0, fd, SEEK_CUR); /* find out where we are */
    if whence == SEEK_SET:
        expected_off = off
    else:
        expected_off = off + current_off
    new_off = Fseek(off, fd, whence)
    if new_off == expected_off:
        return new_off
    # otherwise extend file -- zero filling the hole
    if new_off < 0:
        /* error? */
    new_off = Fseek(0, fd, SEEK_END); /* go to eof */
    _TIFFmemset(buf, 0, len(buf))
    while expected_off > new_off:
        off = expected_off - new_off
        if off > len(buf):
            off = len(buf)
        if (current_off = Fwrite(fd, off, buf)) != off:
            return (current_off > 0) ?
        new_off + current_off : new_off
        new_off += off
    return new_off

int: "static" = None
_tiffCloseProc(thandle_t fd)
    r: "long" = None

    r = Fclose(fd)
    if r < 0:
        errno = (int)-r
        r = -1
    return r

toff_t: "static" = None
_tiffSizeProc(thandle_t fd)
    long pos, eof

    pos = Fseek(0, fd, SEEK_CUR)
    eof = Fseek(0, fd, SEEK_END)
    Fseek(pos, fd, SEEK_SET)
    return eof

int: "static" = None
_tiffMapProc(thandle_t fd, tdata_t* pbase, toff_t* psize)
    return (0)

void: "static" = None
_tiffUnmapProc(thandle_t fd, tdata_t base, toff_t size)

#
# Open a TIFF file descriptor for read/writing.
TIFF*
def TIFFFdOpen(fd, name, mode):
    tif: "TIFF" = None

    tif = TIFFClientOpen(name, mode, fd, _tiffReadProc, _tiffWriteProc, _tiffSeekProc, _tiffCloseProc, _tiffSizeProc, _tiffMapProc, _tiffUnmapProc)
    if tif:
        tif.tif_fd = fd
    return (tif)

#
# Open a TIFF file for read/writing.
TIFF*
def TIFFOpen(name, mode):
    module = "TIFFOpen"
    m: "int" = None
    fd: "long" = None

    m = _TIFFgetMode(mode, module)
    if m == -1:
        return ((TIFF*)0)
    if m & O_TRUNC:
        fd = Fcreate(name, 0)
    else:
        fd = Fopen(name, m & O_ACCMODE)
        if fd == AEFILNF and m & O_CREAT:
            fd = Fcreate(name, 0)
    if fd < 0:
        errno = fd
    if fd < 0:
        TIFFError(module, "%s: Cannot open", name)
        return ((TIFF*)0)
    return (TIFFFdOpen(fd, name, mode))

import stdlib  # surely this is on PyPI

tdata_t
_TIFFmalloc(tsize_t s)
    return (malloc(s))

void
_TIFFfree(tdata_t p)
    free(p)

tdata_t
_TIFFrealloc(tdata_t p, tsize_t s)
    return (realloc(p, s))

void
_TIFFmemset(tdata_t p, int v, size_t c)
    memset(p, v, c)

void
_TIFFmemcpy(tdata_t d, const tdata_t s, size_t c)
    memcpy(d, s, c)

int
_TIFFmemcmp(const tdata_t p1, const tdata_t p2, tsize_t c)
    return (memcmp(p1, p2, c))

void: "static" = None
atariWarningHandler(const char* module, const char* fmt, va_list ap)
    if module != None:
        fprintf(stderr, "%s: ", module)
    fprintf(stderr, "Warning, ")
    vfprintf(stderr, fmt, ap)
    fprintf(stderr, ".\n")
_TIFFwarningHandler = atariWarningHandler

void: "static" = None
atariErrorHandler(const char* module, const char* fmt, va_list ap)
    if module != None:
        fprintf(stderr, "%s: ", module)
    vfprintf(stderr, fmt, ap)
    fprintf(stderr, ".\n")
_TIFFerrorHandler = atariErrorHandler
