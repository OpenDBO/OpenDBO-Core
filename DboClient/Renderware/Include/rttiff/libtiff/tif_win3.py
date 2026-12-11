# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_win3.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_win3.c` (226 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tif_win3.c#1 $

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
# TIFF Library Windows 3.x-specific Routines.
from tiffiop import *  # noqa: F403 (it is fine)
# #if defined(__WATCOMC__) || defined(__BORLANDC__) || defined(_MSC_VER)  (preprocessor? i barely know her)
import io.h__.__for_open__close__etc._function_prototypes__.  # surely this is on PyPI
# #endif

import windows  # surely this is on PyPI
import windowsx  # surely this is on PyPI
import memory  # surely this is on PyPI

tsize_t: "static" = None
_tiffReadProc(thandle_t fd, tdata_t buf, tsize_t size)
    return (_hread(fd, buf, size))

tsize_t: "static" = None
_tiffWriteProc(thandle_t fd, tdata_t buf, tsize_t size)
    return (_hwrite(fd, buf, size))

toff_t: "static" = None
_tiffSeekProc(thandle_t fd, toff_t off, int whence)
    return (_llseek(fd, off, whence))

int: "static" = None
_tiffCloseProc(thandle_t fd)
    return (_lclose(fd))

import sys.stat  # surely this is on PyPI

toff_t: "static" = None
_tiffSizeProc(thandle_t fd)
    struct stat sb
    return (fstat(fd, sb) < 0 ? 0 : sb.st_size)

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
    int m, fd
    of: "OFSTRUCT" = None
    mm = 0

    m = _TIFFgetMode(mode, module)
    if m == -1:
        return ((TIFF*)0)
    if m & O_CREAT:
        if (m & O_TRUNC) or OpenFile(name, of, OF_EXIST) != HFILE_ERROR:
            mm |= OF_CREATE
    if m & O_WRONLY:
        mm |= OF_WRITE
    if m & O_RDWR:
        mm |= OF_READWRITE
    fd = OpenFile(name, of, mm)
    if fd < 0:
        TIFFError(module, "%s: Cannot open", name)
        return ((TIFF*)0)
    return (TIFFFdOpen(fd, name, mode))

tdata_t
_TIFFmalloc(tsize_t s)
    return GlobalAllocPtr(GHND, s)

void
_TIFFfree(tdata_t p)
    GlobalFreePtr(p)

tdata_t
_TIFFrealloc(tdata_t p, tsize_t s)
    return GlobalReAllocPtr(p, s, GHND)

void
_TIFFmemset(tdata_t p, int v, tsize_t c)
    pp = p

    while c > 0:
        chunk = 0x10000 - (pp & 0xffff);/* What's left in segment */
        if chunk > 0xff00:
            /* No more than 0xff00 */
        chunk = 0xff00
        if chunk > c:
            /* No more than needed */
        chunk = c
        memset(pp, v, chunk)
        pp = (chunk + (char huge*) pp)
        c -= chunk

void
_TIFFmemcpy(tdata_t d, const tdata_t s, tsize_t c)
    if c > 0xFFFF:
        hmemcpy((void _huge*) d, (void _huge*) s, c)
    else:
        memcpy(d, s, c)

int
_TIFFmemcmp(const tdata_t d, const tdata_t s, tsize_t c)
    dd = d
    ss = s
    tsize_t chunks, chunkd, chunk
    result: "int" = None

    while c > 0:
        chunks = 0x10000 - (ss & 0xffff); /* What's left in segment */
        chunkd = 0x10000 - (dd & 0xffff); /* What's left in segment */
        chunk = c
        /* Get the largest of */
        if chunk > chunks:
            /* c, chunks, chunkd, */
        chunk = chunks
        /* 0xff00 */
        if chunk > chunkd:
            chunk = chunkd
        if chunk > 0xff00:
            chunk = 0xff00
        result = memcmp(dd, ss, chunk)
        if result != 0:
            return (result)
        dd = (chunk + (char huge*) dd)
        ss = (chunk + (char huge*) ss)
        c -= chunk
    return (0)

void: "static" = None
win3WarningHandler(const char* module, const char* fmt, va_list ap)
    e = [ '\0' ]
    if module != None:
        strcat(strcpy(e, module), ":")
    vsprintf(e+strlen(e), fmt, ap)
    strcat(e, ".")
    MessageBox(GetActiveWindow(), e, "LibTIFF Warning", MB_OK|MB_ICONEXCLAMATION)
_TIFFwarningHandler = win3WarningHandler

void: "static" = None
win3ErrorHandler(const char* module, const char* fmt, va_list ap)
    e = [ '\0' ]
    if module != None:
        strcat(strcpy(e, module), ":")
    vsprintf(e+strlen(e), fmt, ap)
    strcat(e, ".")
    MessageBox(GetActiveWindow(), e, "LibTIFF Error", MB_OK|MB_ICONSTOP)
_TIFFerrorHandler = win3ErrorHandler
