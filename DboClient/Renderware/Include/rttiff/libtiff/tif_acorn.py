# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_acorn.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_acorn.c` (520 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tif_acorn.c#1 $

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
# TIFF Library RISC OS specific Routines.
# Developed out of the Unix version.
# Peter Greenham, May 1995
from tiffiop import *  # noqa: F403 (it is fine)
import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI

#
# Low-level file handling
# ~~~~~~~~~~~~~~~~~~~~~~~
# The functions in osfcn.h are unavailable when compiling under C, as it's a
# C++ header. Therefore they have been implemented here.
#
# Now, why have I done it this way?
#
# The definitive API library for RISC OS is Jonathan Coxhead's OSLib, which
# uses heavily optimised ARM assembler or even plain inline SWI calls for
# maximum performance and minimum runtime size. However, I don't want to make
# LIBTIFF need that to survive. Therefore I have also emulated the functions
# using macros to _swi() and _swix() defined in the swis.h header, and
# borrowing types from kernel.h, which is less efficient but doesn't need any
# third-party libraries.

# #ifdef INCLUDE_OSLIB  (preprocessor? i barely know her)

from osfile import *  # noqa: F403 (it is fine)
from osgbpb import *  # noqa: F403 (it is fine)
from osargs import *  # noqa: F403 (it is fine)
from osfind import *  # noqa: F403 (it is fine)

# #else

# OSLIB EMULATION STARTS

from kernel import *  # noqa: F403 (it is fine)
from swis import *  # noqa: F403 (it is fine)

# From oslib:types.h
bits = unsigned int
byte = unsigned char
# #ifndef TRUE
TRUE = 1
# #endif
# #ifndef FALSE
FALSE = 0
# #endif
# #ifndef NULL
NULL = 0
# #endif
# #ifndef SKIP
SKIP = 0
# #endif

# From oslib:os.h
os_error = _kernel_oserror
os_f = byte

# From oslib:osfile.h
# #undef  OS_File
OS_File = 0x8

# From oslib:osgbpb.h
# #undef  OS_GBPB
OS_GBPB = 0xC
# #undef  OSGBPB_Write
OSGBPB_Write = 0x2
# #undef  OSGBPB_Read
OSGBPB_Read = 0x4

def xosgbpb_write(file, data, size, unwritten) -> "os_error": ...
def osgbpb_write(file, data, size) -> "int": ...

xosgbpb_write = lambda file, data, size, unwritten: None
_swix(OS_GBPB, _IN(0)|_IN(1)|_IN(2)|_IN(3)|_IN(4)|_OUT(3), \ OSGBPB_WriteAt, \ file, \ data, \ size, \ unwritten)

osgbpb_write = lambda file, data, size: None
_swi(OS_GBPB, _IN(0)|_IN(1)|_IN(2)|_IN(3)|_RETURN(3), \ OSGBPB_Write, \ file, \ data, \ size)

def xosgbpb_read(file, buffer, size, unread) -> "os_error": ...
def osgbpb_read(file, buffer, size) -> "int": ...

xosgbpb_read = lambda file, buffer, size, unread: None
_swix(OS_GBPB, _IN(0)|_IN(1)|_IN(2)|_IN(3)|_OUT(3), \ OSGBPB_Read, \ file, \ buffer, \ size, \ unread)

osgbpb_read = lambda file, buffer, size: None
_swi(OS_GBPB, _IN(0)|_IN(1)|_IN(2)|_IN(3)|_RETURN(3), \ OSGBPB_Read, \ file, \ buffer, \ size)

# From oslib:osfind.h
# #undef  OS_Find
OS_Find = 0xD
# #undef  OSFind_Openin
OSFind_Openin = 0x40
# #undef  OSFind_Openout
OSFind_Openout = 0x80
# #undef  OSFind_Openup
OSFind_Openup = 0xC0
# #undef  OSFind_Close
OSFind_Close = 0x0

xosfind_open = lambda reason, file_name, path, file: None
_swix(OS_Find, _IN(0)|_IN(1)|_IN(2)|_OUT(0), \ reason, file_name, path, file)

osfind_open = lambda reason, file_name, path: None
_swi(OS_Find, _IN(0)|_IN(1)|_IN(2)|_RETURN(0), \ reason, file_name, path)

def xosfind_openin(flags, file_name, path, file) -> "os_error": ...
def osfind_openin(flags, file_name, path) -> "os_f": ...

xosfind_openin = lambda flags, file_name, path, file: None
xosfind_open(flags | OSFind_Openin, file_name, path, file)

osfind_openin = lambda flags, file_name, path: None
osfind_open(flags | OSFind_Openin, file_name, path)

def xosfind_openout(flags, file_name, path, file) -> "os_error": ...
def osfind_openout(flags, file_name, path) -> "os_f": ...

xosfind_openout = lambda flags, file_name, path, file: None
xosfind_open(flags | OSFind_Openout, file_name, path, file)

osfind_openout = lambda flags, file_name, path: None
osfind_open(flags | OSFind_Openout, file_name, path)

def xosfind_openup(flags, file_name, path, file) -> "os_error": ...
def osfind_openup(flags, file_name, path) -> "os_f": ...

xosfind_openup = lambda flags, file_name, path, file: None
xosfind_open(flags | OSFind_Openup, file_name, path, file)

osfind_openup = lambda flags, file_name, path: None
osfind_open(flags | OSFind_Openup, file_name, path)

def xosfind_close(file) -> "os_error": ...
def osfind_close(file) -> None: ...

xosfind_close = lambda file: None
_swix(OS_Find, _IN(0)|_IN(1), \ OSFind_Close, \ file)

osfind_close = lambda file: None
_swi(OS_Find, _IN(0)|_IN(1), \ OSFind_Close, \ file)

# From oslib:osargs.h
# #undef  OS_Args
OS_Args = 0x9
# #undef  OSArgs_ReadPtr
OSArgs_ReadPtr = 0x0
# #undef  OSArgs_SetPtr
OSArgs_SetPtr = 0x1
# #undef  OSArgs_ReadExt
OSArgs_ReadExt = 0x2

def xosargs_read_ptr(file, ptr) -> "os_error": ...
def osargs_read_ptr(file) -> "int": ...

xosargs_read_ptr = lambda file, ptr: None
_swix(OS_Args, _IN(0)|_IN(1)|_OUT(2), \ OSArgs_ReadPtr, \ file, \ ptr)

osargs_read_ptr = lambda file: None
_swi(OS_Args, _IN(0)|_IN(1)|_RETURN(2), \ OSArgs_ReadPtr, \ file)

def xosargs_set_ptr(file, ptr) -> "os_error": ...
def osargs_set_ptr(file, ptr) -> None: ...

xosargs_set_ptr = lambda file, ptr: None
_swix(OS_Args, _IN(0)|_IN(1)|_IN(2), \ OSArgs_SetPtr, \ file, \ ptr)

osargs_set_ptr = lambda file, ptr: None
_swi(OS_Args, _IN(0)|_IN(1)|_IN(2), \ OSArgs_SetPtr, \ file, \ ptr)

def xosargs_read_ext(file, ext) -> "os_error": ...
def osargs_read_ext(file) -> "int": ...

xosargs_read_ext = lambda file, ext: None
_swix(OS_Args, _IN(0)|_IN(1)|_OUT(2), \ OSArgs_ReadExt, \ file, \ ext)

osargs_read_ext = lambda file: None
_swi(OS_Args, _IN(0)|_IN(1)|_RETURN(2), \ OSArgs_ReadExt, \ file)

# OSLIB EMULATION ENDS

# #endif

# #ifndef __osfcn_h
# Will be set or not during tiffcomp.h
# You get this to compile under C++? Please say how!

def open(name, flags, mode) -> "int":
    # From what I can tell, should return <0 for failure
    e = (os_error*) 1; /* Cheeky way to use a pointer eh? :-) */
    file = (os_f) -1

    flags = flags

    match mode:
        case O_RDONLY:
            e = xosfind_openin(SKIP, name, SKIP, file)
            break
        case O_WRONLY:
            case O_RDWR|O_CREAT:
                case O_RDWR|O_CREAT|O_TRUNC:
                    e = xosfind_openout(SKIP, name, SKIP, file)
                    break
        case O_RDWR:
            e = xosfind_openup(SKIP, name, SKIP, file)
            break
    if e:
        file = (os_f) -1
    return (file)

def close(fd) -> "int":
    return (xosfind_close(fd))

def write(fd, buf, nbytes) -> "int":
    # Returns number of bytes written
    return (nbytes - osgbpb_write(fd, buf, nbytes))

def read(fd, buf, nbytes) -> "int":
    # Returns number of bytes read
    return (nbytes - osgbpb_read(fd, buf, nbytes))

def lseek(fd, offset, whence) -> "off_t":
    absolute = 0

    match whence:
        case SEEK_SET:
            absolute = offset
            break
        case SEEK_CUR:
            absolute = osargs_read_ptr(fd) + offset
            break
        case SEEK_END:
            absolute = osargs_read_ext(fd) + offset
            break

    osargs_set_ptr(fd, absolute)

    return (osargs_read_ptr(fd))
# #endif

tsize_t: "static" = None
_tiffReadProc(thandle_t fd, tdata_t buf, tsize_t size)
    return (read(fd, buf, size))

tsize_t: "static" = None
_tiffWriteProc(thandle_t fd, tdata_t buf, tsize_t size)
    return (write(fd, buf, size))

toff_t: "static" = None
_tiffSeekProc(thandle_t fd, toff_t off, int whence)
    return (lseek(fd, off, whence))

int: "static" = None
_tiffCloseProc(thandle_t fd)
    return (close(fd))

toff_t: "static" = None
_tiffSizeProc(thandle_t fd)
    return (lseek(fd, SEEK_END, SEEK_SET))

# #ifdef HAVE_MMAP
# #error "I didn't know Acorn had that!"
# #endif

# !HAVE_MMAP
int: "static" = None
_tiffMapProc(thandle_t fd, tdata_t* pbase, toff_t* psize)
    fd; pbase; psize
    return (0)

void: "static" = None
_tiffUnmapProc(thandle_t fd, tdata_t base, toff_t size)
    fd; base; size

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

    m = _TIFFgetMode(mode, module)

    if m == -1:
        return ((TIFF*) 0)

    fd = open(name, 0, m)

    if fd < 0:
        TIFFError(module, "%s: Cannot open", name)
        return ((TIFF *)0)
    return (TIFFFdOpen(fd, name, mode))

void*
_TIFFmalloc(tsize_t s)
    return (malloc(s))

void
_TIFFfree(tdata_t p)
    free(p)

void*
_TIFFrealloc(tdata_t p, tsize_t s)
    return (realloc(p, s))

void
_TIFFmemset(tdata_t p, int v, tsize_t c)
    memset(p, v, c)

void
_TIFFmemcpy(tdata_t d, const tdata_t s, tsize_t c)
    memcpy(d, s, c)

int
_TIFFmemcmp(const tdata_t p1, const tdata_t p2, tsize_t c)
    return (memcmp(p1, p2, c))

void: "static" = None
acornWarningHandler(const char* module, const char* fmt, va_list ap)
    if module != None:
        fprintf(stderr, "%s: ", module)
    fprintf(stderr, "Warning, ")
    vfprintf(stderr, fmt, ap)
    fprintf(stderr, ".\n")
_TIFFwarningHandler = acornWarningHandler

void: "static" = None
acornErrorHandler(const char* module, const char* fmt, va_list ap)
    if module != None:
        fprintf(stderr, "%s: ", module)
    vfprintf(stderr, fmt, ap)
    fprintf(stderr, ".\n")
_TIFFerrorHandler = acornErrorHandler
