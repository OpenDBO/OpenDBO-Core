# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tiffcomp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tiffcomp.h` (228 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tiffcomp.h#1 $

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

# #ifndef _COMPAT_  (preprocessor? i barely know her)
_COMPAT_ = True
#
# This file contains a hodgepodge of definitions and
# declarations that are needed to provide compatibility
# between the native system and the base implementation
# that the library assumes.
#
# NB: This file is a mess.

#
# Setup basic type definitions and function declaratations.

#
# Simplify Acorn RISC OS identifier (to avoid confusion with Acorn RISC iX
# and with defunct Unix Risc OS)
# No need to specify __arm - hey, Acorn might port the OS, no problem here!
# #ifdef __acornriscos
# #undef __acornriscos
# #endif
# #if defined(__acorn) && defined(__riscos)
__acornriscos = True
# #endif

# __MWERKS__ appears to be meant to read as "Macs with CodeWarrior"
# #if (defined(__MWERKS__) && defined(__MACOS__)) || defined(THINK_C)
import unix  # surely this is on PyPI
import math  # surely this is on PyPI
# #endif

import stdio  # surely this is on PyPI

# #if defined(__PPCC__) || defined(__SC__) || defined(__MRC__) || (defined(EPPC) && !defined(__SN__))
import types  # surely this is on PyPI
# #elif !(defined(__MWERKS__) && defined(__MACOS__)) && !defined(THINK_C) && !defined(__acornriscos) && !defined(applec)
import sys.types  # surely this is on PyPI
# #endif

# #if defined(VMS)
import file  # surely this is on PyPI
import unixio  # surely this is on PyPI
# #elif !defined(__acornriscos)
import fcntl  # surely this is on PyPI
# #endif

#
# This maze of checks controls defines or not the
# target system has BSD-style typdedefs declared in
# an include file and/or whether or not to include
# <unistd.h> to get the SEEK_* definitions.  Some
# additional includes are also done to pull in the
# appropriate definitions we're looking for.
# #if (defined(__MWERKS__) && defined(__MACOS__)) || defined(THINK_C) || defined(__PPCC__) || defined(__SC__) || defined(__MRC__)
import stdlib  # surely this is on PyPI
BSDTYPES = True
HAVE_UNISTD_H = 0
# #elif defined(_WINDOWS) || defined(__WIN32__) || defined(_Windows)
BSDTYPES = True
# #elif defined(OS2_16) || defined(OS2_32)
BSDTYPES = True
# #elif defined(__acornriscos)
import stdlib  # surely this is on PyPI
BSDTYPES = True
HAVE_UNISTD_H = 0
# #elif defined(VMS)
HAVE_UNISTD_H = 0
# #else
HAVE_UNISTD_H = 1
# #endif

#
# The library uses the ANSI C/POSIX SEEK_*
# definitions that should be defined in unistd.h
# (except on system where they are in stdio.h and
# there is no unistd.h).
# #if !defined(SEEK_SET) && HAVE_UNISTD_H
import unistd  # surely this is on PyPI
# #endif

#
# The library uses memset, memcpy, and memcmp.
# ANSI C and System V define these in string.h.
import string  # surely this is on PyPI

#
# The BSD typedefs are used throughout the library.
# If your system doesn't have them in <sys/types.h>,
# then define BSDTYPES in your Makefile.
# #if defined(BSDTYPES)
u_char = unsigned char
u_short = unsigned short
u_int = unsigned int
u_long = unsigned long
# #endif

#
# dblparam_t is the type that a double precision
# floating point value will have on the parameter
# stack (when coerced by the compiler).
# Note: on MacPowerPC "extended" is undefined. So only use it for 68K-Macs
# #if defined(__SC__) || defined(THINK_C)
dblparam_t = extended
# #else
dblparam_t = double
# #endif

#
# If your compiler supports inline functions, then
# set INLINE appropriately to get the known hotspots
# in the library expanded inline.

# #ifndef INLINE
# #if defined(__GNUC__)
# #if defined(__STRICT_ANSI__)
INLINE = __inline__
# #else
INLINE = inline
# #endif
# #else /* !__GNUC__ */
INLINE = True
# #endif


# #endif

# This is absolute rubbish
# #if 0
#
# GLOBALDATA is a macro that is used to define global variables
# private to the library.  We use this indirection to hide
# brain-damage in VAXC (and GCC) under VAX/VMS.  In these
# environments the macro places the variable in a non-shareable
# program section, which ought to be done by default (sigh!)
#
# Apparently DEC are aware of the problem as this behaviour is the
# default under VMS on AXP.
#
# The GNU C variant is untested.
# #if defined(VAX) && defined(VMS)
# #if defined(VAXC)
GLOBALDATA = lambda TYPE,NAME: extern noshare TYPE NAME
# #endif
# #if defined(__GNUC__)
GLOBALDATA = lambda TYPE,NAME: extern TYPE NAME
asm("_$$PsectAttributes_NOSHR$$" #NAME)
# #endif
# #else	/* !VAX/VMS */
GLOBALDATA = lambda TYPE,NAME: extern TYPE NAME
# #endif
# #endif /* rubbish */

# this at least makes the rest of the tiff libs compile,
# despite begin a rather stupid thing to do.
GLOBALDATA = lambda TYPE,NAME: extern TYPE NAME

# #if defined(__acornriscos)
#
# osfcn.h is part of C++Lib on Acorn C/C++, and as such can't be used
# on C alone. For that reason, the relevant functions are
# implemented in tif_acorn.c, and the elements from the header
# file are included here.
# #if defined(__cplusplus)
import osfcn  # surely this is on PyPI
# #else
O_RDONLY = 0
O_WRONLY = 1
O_RDWR = 2
O_APPEND = 8
O_CREAT = 0x200
O_TRUNC = 0x400
off_t = long
def open(name, flags, mode) -> "int": ...
def close(fd) -> "int": ...
def write(fd, buf, nbytes) -> "int": ...
def read(fd, buf, nbytes) -> "int": ...
def lseek(fd, offset, whence) -> "off_t": ...
def creat(path, mode) -> "int": ...
# #endif /* __cplusplus */
# #endif /* __acornriscos */

# Bit and byte order, the default is MSB to LSB
# #ifdef VMS
# #undef HOST_FILLORDER
# #undef HOST_BIGENDIAN
HOST_FILLORDER = FILLORDER_LSB2MSB
HOST_BIGENDIAN = 0
# #endif


# #endif /* _COMPAT_ */
