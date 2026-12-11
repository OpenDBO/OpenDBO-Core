# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_apple.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_apple.c` (257 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tif_apple.c#1 $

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
# TIFF Library Macintosh-specific routines.
#
# These routines use only Toolbox and high-level File Manager traps.
# They make no calls to the THINK C "unix" compatibility library.  Also,
# malloc is not used directly but it is still referenced internally by
# the ANSI library in rare cases.  Heap fragmentation by the malloc ring
# buffer is therefore minimized.
#
# O_RDONLY and O_RDWR are treated identically here.  The tif_mode flag is
# checked in TIFFWriteCheck().
#
# Create below fills in a blank creator signature and sets the file type
# to 'TIFF'.  It is much better for the application to do this by Create'ing
# the file first and TIFFOpen'ing it later.

from tiffiop import *  # noqa: F403 (it is fine)
import errors  # surely this is on PyPI
import files  # surely this is on PyPI
import memory  # surely this is on PyPI

# #if defined(__PPCC__) || defined(__SC__) || defined(__MRC__) || defined(applec)  (preprocessor? i barely know her)
CtoPstr = c2pstr
# #endif

tsize_t: "static" = None
_tiffReadProc(thandle_t fd, tdata_t buf, tsize_t size)
    return (FSRead(fd, (long*) size, buf) == noErr ? size : (tsize_t) -1)

tsize_t: "static" = None
_tiffWriteProc(thandle_t fd, tdata_t buf, tsize_t size)
    return (FSWrite(fd, (long*) size, buf) == noErr ? size : (tsize_t) -1)

toff_t: "static" = None
_tiffSeekProc(thandle_t fd, toff_t off, int whence)
    long fpos, size

    if GetEOF(fd, size) != noErr:
        return EOF
    GetFPos(fd, fpos)

    match whence:
        case SEEK_CUR:
            if off + fpos > size:
                SetEOF(fd, off + fpos)
        if SetFPos(fd, fsFromMark, off) != noErr:
            return EOF
        break
        case SEEK_END:
            if off > 0:
                SetEOF(fd, off + size)
        if SetFPos(fd, fsFromStart, off + size) != noErr:
            return EOF
        break
        case SEEK_SET:
            if off > size:
                SetEOF(fd, off)
        if SetFPos(fd, fsFromStart, off) != noErr:
            return EOF
        break

    return (GetFPos(fd, fpos) == noErr ? fpos : EOF)

int: "static" = None
_tiffMapProc(thandle_t fd, tdata_t* pbase, toff_t* psize)
    return (0)

void: "static" = None
_tiffUnmapProc(thandle_t fd, tdata_t base, toff_t size)

int: "static" = None
_tiffCloseProc(thandle_t fd)
    return (FSClose(fd))

toff_t: "static" = None
_tiffSizeProc(thandle_t fd)
    size: "long" = None

    if GetEOF(fd, size) != noErr:
        TIFFError("_tiffSizeProc", "%s: Cannot get file size")
        return (-1)
    return (size)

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
    pname: "Str255" = None
    finfo: "FInfo" = None
    fref: "short" = None
    err: "OSErr" = None

    strcpy(pname, name)
    CtoPstr(pname)

    match _TIFFgetMode(mode, module):
        case _:
            return ((TIFF*) 0)
        case O_RDWR | O_CREAT | O_TRUNC:
            if GetFInfo(pname, 0, finfo) == noErr:
                FSDelete(pname, 0)
        # fall through
        case O_RDWR | O_CREAT:
            if (err = GetFInfo(pname, 0, finfo)) == fnfErr:
                if Create(pname, 0, '    ', 'TIFF') != noErr:
                    raise GotoError('badCreate')  # python does not do goto. we are sorry.
                if FSOpen(pname, 0, fref) != noErr:
                    raise GotoError('badOpen')  # python does not do goto. we are sorry.
        elif err == noErr:
            if FSOpen(pname, 0, fref) != noErr:
                raise GotoError('badOpen')  # python does not do goto. we are sorry.
        else:
            raise GotoError('badOpen')  # python does not do goto. we are sorry.
        break
        case O_RDONLY:
            case O_RDWR:
                if FSOpen(pname, 0, fref) != noErr:
                    raise GotoError('badOpen')  # python does not do goto. we are sorry.
        break
    return (TIFFFdOpen(fref, name, mode))
    badCreate:
        pass  # TODO(snake): port the rest of this
    TIFFError(module, "%s: Cannot create", name)
    return ((TIFF*) 0)
    badOpen:
        pass  # TODO(snake): port the rest of this
    TIFFError(module, "%s: Cannot open", name)
    return ((TIFF*) 0)

void
_TIFFmemset(tdata_t p, int v, tsize_t c)
    memset(p, v, c)

void
_TIFFmemcpy(tdata_t d, const tdata_t s, tsize_t c)
    memcpy(d, s, c)

int
_TIFFmemcmp(const tdata_t p1, const tdata_t p2, tsize_t c)
    return (memcmp(p1, p2, c))

tdata_t
_TIFFmalloc(tsize_t s)
    return (NewPtr(s))

void
_TIFFfree(tdata_t p)
    DisposePtr(p)

tdata_t
_TIFFrealloc(tdata_t p, tsize_t s)
    n = p

    SetPtrSize(p, s)
    if MemError() and (n = NewPtr(s)) != None:
        BlockMove(p, n, GetPtrSize(p))
        DisposePtr(p)
    return (n)

void: "static" = None
appleWarningHandler(const char* module, const char* fmt, va_list ap)
    if module != None:
        fprintf(stderr, "%s: ", module)
    fprintf(stderr, "Warning, ")
    vfprintf(stderr, fmt, ap)
    fprintf(stderr, ".\n")
_TIFFwarningHandler = appleWarningHandler

void: "static" = None
appleErrorHandler(const char* module, const char* fmt, va_list ap)
    if module != None:
        fprintf(stderr, "%s: ", module)
    vfprintf(stderr, fmt, ap)
    fprintf(stderr, ".\n")
_TIFFerrorHandler = appleErrorHandler
