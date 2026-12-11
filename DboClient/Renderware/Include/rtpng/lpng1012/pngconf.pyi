# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpng/lpng1012/pngconf.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtpng/lpng1012/pngconf.h` (1337 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pngconf.h - machine configurable file for libpng
#
# libpng 1.0.12 - June 8, 2001
# For conditions of distribution and use, see copyright notice in png.h
# Copyright (c) 1998-2001 Glenn Randers-Pehrson
# (Version 0.96 Copyright (c) 1996, 1997 Andreas Dilger)
# (Version 0.88 Copyright (c) 1995, 1996 Guy Eric Schalnat, Group 42, Inc.)

# Any machine specific code is near the front of this file, so if you
# are configuring libpng for a machine, you may want to read the section
# starting here down to where it starts to typedef png_color, png_text,
# and png_info.

# #ifndef PNGCONF_H  (preprocessor? i barely know her)
PNGCONF_H = True

# This is the size of the compression buffer, and thus the size of
# an IDAT chunk.  Make this whatever size you feel is best for your
# machine.  One of these will be allocated per png_struct.  When this
# is full, it writes the data to the disk, and does some other
# calculations.  Making this an extremely small size will slow
# the library down, but you may want to experiment to determine
# where it becomes significant, if you are concerned with memory
# usage.  Note that zlib allocates at least 32Kb also.  For readers,
# this describes the size of the buffer available to read the data in.
# Unless this gets smaller than the size of a row (compressed),
# it should not make much difference how big this is.

# #ifndef PNG_ZBUF_SIZE
PNG_ZBUF_SIZE = 8192
# #endif

# Enable if you want a write-only libpng

# #ifndef PNG_NO_READ_SUPPORTED
PNG_READ_SUPPORTED = True
# #endif

# Enable if you want a read-only libpng

# #ifndef PNG_NO_WRITE_SUPPORTED
PNG_WRITE_SUPPORTED = True
# #endif

# Enabled by default in 1.2.0.  You can disable this if you don't need to
# support PNGs that are embedded in MNG datastreams
#
# #ifndef PNG_NO_MNG_FEATURES
# #  ifndef PNG_MNG_FEATURES_SUPPORTED
# #    define PNG_MNG_FEATURES_SUPPORTED
# #  endif
# #endif

# #ifndef PNG_NO_FLOATING_POINT_SUPPORTED
# #ifndef PNG_FLOATING_POINT_SUPPORTED
PNG_FLOATING_POINT_SUPPORTED = True
# #endif
# #endif

# If you are running on a machine where you cannot allocate more
# than 64K of memory at once, uncomment this.  While libpng will not
# normally need that much memory in a chunk (unless you load up a very
# large file), zlib needs to know how big of a chunk it can use, and
# libpng thus makes sure to check any memory allocation to verify it
# will fit into memory.
# #define PNG_MAX_MALLOC_64K
# #if defined(MAXSEG_64K) && !defined(PNG_MAX_MALLOC_64K)
PNG_MAX_MALLOC_64K = True
# #endif

# Special munging to support doing things the 'cygwin' way:
# 'Normal' png-on-win32 defines/defaults:
# PNG_BUILD_DLL -- building dll
# PNG_USE_DLL   -- building an application, linking to dll
# (no define)   -- building static library, or building an
# application and linking to the static lib
# 'Cygwin' defines/defaults:
# PNG_BUILD_DLL -- building the dll
# (no define)   -- building an application, linking to the dll
# PNG_STATIC    -- building the static lib, or building an application
# that links to the static lib.
# ALL_STATIC    -- building various static libs, or building an application
# that links to the static libs.
# Thus,
# a cygwin user should define either PNG_BUILD_DLL or PNG_STATIC, and
# this bit of #ifdefs will define the 'correct' config variables based on
# that. If a cygwin user *wants* to define 'PNG_USE_DLL' that's okay, but
# unnecessary.
#
# Also, the precedence order is:
# ALL_STATIC (since we can't #undef something outside our namespace)
# PNG_BUILD_DLL
# PNG_STATIC
# (nothing) == PNG_USE_DLL
# #if defined(__CYGWIN__)
# #if defined(ALL_STATIC)
# #if defined(PNG_BUILD_DLL)
# #undef PNG_BUILD_DLL
# #endif
# #if defined(PNG_USE_DLL)
# #undef PNG_USE_DLL
# #endif
# #if defined(PNG_DLL)
# #undef PNG_DLL
# #endif
# #if !defined(PNG_STATIC)
PNG_STATIC = True
# #endif
# #else
# #if defined (PNG_BUILD_DLL)
# #if defined(PNG_STATIC)
# #undef PNG_STATIC
# #endif
# #if defined(PNG_USE_DLL)
# #undef PNG_USE_DLL
# #endif
# #if !defined(PNG_DLL)
PNG_DLL = True
# #endif
# #else
# #if defined(PNG_STATIC)
# #if defined(PNG_USE_DLL)
# #undef PNG_USE_DLL
# #endif
# #if defined(PNG_DLL)
# #undef PNG_DLL
# #endif
# #else
# #if !defined(PNG_USE_DLL)
PNG_USE_DLL = True
# #endif
# #if !defined(PNG_DLL)
PNG_DLL = True
# #endif
# #endif
# #endif
# #endif
# #endif

# This protects us against compilers that run on a windowing system
# and thus don't have or would rather us not use the stdio types:
# stdin, stdout, and stderr.  The only one currently used is stderr
# in png_error() and png_warning().  #defining PNG_NO_CONSOLE_IO will
# prevent these from being compiled and used. #defining PNG_NO_STDIO
# will also prevent these, plus will prevent the entire set of stdio
# macros and functions (FILE *, printf, etc.) from being compiled and used,
# unless (PNG_DEBUG > 0) has been #defined.
#
# #define PNG_NO_CONSOLE_IO
# #define PNG_NO_STDIO

# #if defined(_WIN32_WCE)
import windows  # surely this is on PyPI
# Console I/O functions are not supported on WindowsCE
PNG_NO_CONSOLE_IO = True
# #ifdef PNG_DEBUG
# #undef PNG_DEBUG
# #endif
# #endif

# #ifdef PNG_BUILD_DLL
# #ifndef PNG_CONSOLE_IO_SUPPORTED
# #ifndef PNG_NO_CONSOLE_IO
PNG_NO_CONSOLE_IO = True
# #endif
# #endif
# #endif

# #ifdef PNG_NO_STDIO
# #ifndef PNG_NO_CONSOLE_IO
PNG_NO_CONSOLE_IO = True
# #endif
# #ifdef PNG_DEBUG
# #if (PNG_DEBUG > 0)
import stdio  # surely this is on PyPI
# #endif
# #endif
# #else
# #if !defined(_WIN32_WCE)
# "stdio.h" functions are not supported on WindowsCE
import stdio  # surely this is on PyPI
# #endif
# #endif

# This macro protects us against machines that don't have function
# prototypes (ie K&R style headers).  If your compiler does not handle
# function prototypes, define this macro and use the included ansi2knr.
# I've always been able to use _NO_PROTO as the indicator, but you may
# need to drag the empty declaration out in front of here, or change the
# ifdef to suit your own needs.
# #ifndef PNGARG

# #ifdef OF /* zlib prototype munger */
PNGARG = lambda arglist: OF(arglist)
# #else

# #ifdef _NO_PROTO
PNGARG = lambda arglist: ()
# #else
PNGARG = lambda arglist: arglist
# #endif /* _NO_PROTO */

# #endif /* OF */

# #endif /* PNGARG */

# Try to determine if we are compiling on a Mac.  Note that testing for
# just __MWERKS__ is not good enough, because the Codewarrior is now used
# on non-Mac platforms.
# #ifndef MACOS
# #if (defined(__MWERKS__) && defined(macintosh)) || defined(applec) || \
defined(THINK_C) or defined(__SC__) or defined(TARGET_OS_MAC)
MACOS = True
# #endif
# #endif

# enough people need this for various reasons to include it here
# #if !defined(MACOS) && !defined(RISCOS) && !defined(_WIN32_WCE)
import sys.types  # surely this is on PyPI
# #endif

# #ifndef PNG_SETJMP_NOT_SUPPORTED
PNG_SETJMP_SUPPORTED = True
# #endif

# #ifdef PNG_SETJMP_SUPPORTED
# This is an attempt to force a single setjmp behaviour on Linux.  If
# the X config stuff didn't define _BSD_SOURCE we wouldn't need this.

# #ifdef __linux__
# #ifdef _BSD_SOURCE
PNG_SAVE_BSD_SOURCE = True
# #undef _BSD_SOURCE
# #endif
# #ifdef _SETJMP_H
__png.h__ already includes setjmp.h
__dont__ include it again.
# #endif
# #endif /* __linux__ */

# include setjmp.h for error handling
import setjmp  # surely this is on PyPI

# #ifdef __linux__
# #ifdef PNG_SAVE_BSD_SOURCE
_BSD_SOURCE = True
# #undef PNG_SAVE_BSD_SOURCE
# #endif
# #endif /* __linux__ */
# #endif /* PNG_SETJMP_SUPPORTED */

# #ifdef BSD
import strings  # surely this is on PyPI
# #else
import string  # surely this is on PyPI
# #endif

# Other defines for things like memory and the like can go here.
# #ifdef PNG_INTERNAL

import stdlib  # surely this is on PyPI

# The functions exported by PNG_EXTERN are PNG_INTERNAL functions, which
# aren't usually used outside the library (as far as I know), so it is
# debatable if they should be exported at all.  In the future, when it is
# possible to have run-time registry of chunk-handling functions, some of
# these will be made available again.
# #define PNG_EXTERN extern
PNG_EXTERN = True

# Other defines specific to compilers can go here.  Try to keep
# them inside an appropriate ifdef/endif pair for portability.

# #if defined(PNG_FLOATING_POINT_SUPPORTED)
# #if defined(MACOS)
# We need to check that <math.h> hasn't already been included earlier
# as it seems it doesn't agree with <fp.h>, yet we should really use
# <fp.h> if possible.
# #if !defined(__MATH_H__) && !defined(__MATH_H) && !defined(__cmath__)
import fp  # surely this is on PyPI
# #endif
# #else
import math  # surely this is on PyPI
# #endif
# #if defined(_AMIGA) && defined(__SASC) && defined(_M68881)
# Amiga SAS/C: We must include builtin FPU functions when compiling using
# MATH=68881
import m68881  # surely this is on PyPI
# #endif
# #endif

# Codewarrior on NT has linking problems without this.
# #if (defined(__MWERKS__) && defined(WIN32)) || defined(__STDC__)
PNG_ALWAYS_EXTERN = True
# #endif

# For some reason, Borland C++ defines memcmp, etc. in mem.h, not
# stdlib.h like it should (I think).  Or perhaps this is a C++
# "feature"?
# #ifdef __TURBOC__
import mem  # surely this is on PyPI
from alloc import *  # noqa: F403 (it is fine)
# #endif

# #if defined(_MSC_VER) && (defined(WIN32) || defined(_Windows) || \
defined(_WINDOWS) or defined(_WIN32) or defined(__WIN32__))
import malloc  # surely this is on PyPI
# #endif

# This controls how fine the dithering gets.  As this allocates
# a largish chunk of memory (32K), those who are not as concerned
# with dithering quality can decrease some or all of these.
# #ifndef PNG_DITHER_RED_BITS
PNG_DITHER_RED_BITS = 5
# #endif
# #ifndef PNG_DITHER_GREEN_BITS
PNG_DITHER_GREEN_BITS = 5
# #endif
# #ifndef PNG_DITHER_BLUE_BITS
PNG_DITHER_BLUE_BITS = 5
# #endif

# This controls how fine the gamma correction becomes when you
# are only interested in 8 bits anyway.  Increasing this value
# results in more memory being used, and more pow() functions
# being called to fill in the gamma tables.  Don't set this value
# less then 8, and even that may not work (I haven't tested it).

# #ifndef PNG_MAX_GAMMA_8
PNG_MAX_GAMMA_8 = 11
# #endif

# This controls how much a difference in gamma we can tolerate before
# we actually start doing gamma conversion.
# #ifndef PNG_GAMMA_THRESHOLD
PNG_GAMMA_THRESHOLD = 0.05
# #endif

# #endif /* PNG_INTERNAL */

# The following uses const char * instead of char * for error
# and warning message functions, so some compilers won't complain.
# If you do not want to use const, define PNG_NO_CONST here.

# #ifndef PNG_NO_CONST
PNG_CONST = const
# #else
PNG_CONST = True
# #endif

# The following defines give you the ability to remove code from the
# library that you will not be using.  I wish I could figure out how to
# automate this, but I can't do that without making it seriously hard
# on the users.  So if you are not using an ability, change the #define
# to and #undef, and that part of the library will not be compiled.  If
# your linker can't find a function, you may want to make sure the
# ability is defined here.  Some of these depend upon some others being
# defined.  I haven't figured out all the interactions here, so you may
# have to experiment awhile to get everything to compile.  If you are
# creating or using a shared library, you probably shouldn't touch this,
# as it will affect the size of the structures, and this will cause bad
# things to happen if the library and/or application ever change.

# Any features you will not be using can be undef'ed here

# GR-P, 0.96a: Set "*TRANSFORMS_SUPPORTED as default but allow user
# to turn it off with "*TRANSFORMS_NOT_SUPPORTED" or *PNG_NO_*_TRANSFORMS
# on the compile line, then pick and choose which ones to define without
# having to edit this file. It is safe to use the *TRANSFORMS_NOT_SUPPORTED
# if you only want to have a png-compliant reader/writer but don't need
# any of the extra transformations.  This saves about 80 kbytes in a
# typical installation of the library. (PNG_NO_* form added in version
# 1.0.1c, for consistency)

# The size of the png_text structure changed in libpng-1.0.6 when
# iTXt is supported.  It is turned off by default, to support old apps
# that malloc the png_text structure instead of calling png_set_text()
# and letting libpng malloc it.  It will be turned on by default in
# libpng-1.3.0.

# #ifndef PNG_iTXt_SUPPORTED
# #ifndef PNG_READ_iTXt_SUPPORTED
PNG_NO_READ_iTXt = True
# #endif
# #ifndef PNG_WRITE_iTXt_SUPPORTED
PNG_NO_WRITE_iTXt = True
# #endif
# #endif

# The following support, added after version 1.0.0, can be turned off here en
# masse by defining PNG_LEGACY_SUPPORTED in case you need binary compatibility
# with old applications that require the length of png_struct and png_info
# to remain unchanged.

# #ifdef PNG_LEGACY_SUPPORTED
PNG_NO_FREE_ME = True
PNG_NO_READ_UNKNOWN_CHUNKS = True
PNG_NO_WRITE_UNKNOWN_CHUNKS = True
PNG_NO_READ_USER_CHUNKS = True
PNG_NO_READ_iCCP = True
PNG_NO_WRITE_iCCP = True
PNG_NO_READ_iTXt = True
PNG_NO_WRITE_iTXt = True
PNG_NO_READ_sCAL = True
PNG_NO_WRITE_sCAL = True
PNG_NO_READ_sPLT = True
PNG_NO_WRITE_sPLT = True
PNG_NO_INFO_IMAGE = True
PNG_NO_READ_RGB_TO_GRAY = True
PNG_NO_READ_USER_TRANSFORM = True
PNG_NO_WRITE_USER_TRANSFORM = True
PNG_NO_USER_MEM = True
PNG_NO_READ_EMPTY_PLTE = True
PNG_NO_MNG_FEATURES = True
PNG_NO_FIXED_POINT_SUPPORTED = True
# #endif

# Ignore attempt to turn off both floating and fixed point support
# #if !defined(PNG_FLOATING_POINT_SUPPORTED) || \
not defined(PNG_NO_FIXED_POINT_SUPPORTED)
PNG_FIXED_POINT_SUPPORTED = True
# #endif

# #ifndef PNG_NO_FREE_ME
PNG_FREE_ME_SUPPORTED = True
# #endif

# #if defined(PNG_READ_SUPPORTED)

# #if !defined(PNG_READ_TRANSFORMS_NOT_SUPPORTED) && \
not defined(PNG_NO_READ_TRANSFORMS)
PNG_READ_TRANSFORMS_SUPPORTED = True
# #endif

# #ifdef PNG_READ_TRANSFORMS_SUPPORTED
# #ifndef PNG_NO_READ_EXPAND
PNG_READ_EXPAND_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_SHIFT
PNG_READ_SHIFT_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_PACK
PNG_READ_PACK_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_BGR
PNG_READ_BGR_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_SWAP
PNG_READ_SWAP_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_PACKSWAP
PNG_READ_PACKSWAP_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_INVERT
PNG_READ_INVERT_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_DITHER
PNG_READ_DITHER_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_BACKGROUND
PNG_READ_BACKGROUND_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_16_TO_8
PNG_READ_16_TO_8_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_FILLER
PNG_READ_FILLER_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_GAMMA
PNG_READ_GAMMA_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_GRAY_TO_RGB
PNG_READ_GRAY_TO_RGB_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_SWAP_ALPHA
PNG_READ_SWAP_ALPHA_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_INVERT_ALPHA
PNG_READ_INVERT_ALPHA_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_STRIP_ALPHA
PNG_READ_STRIP_ALPHA_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_USER_TRANSFORM
PNG_READ_USER_TRANSFORM_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_RGB_TO_GRAY
PNG_READ_RGB_TO_GRAY_SUPPORTED = True
# #endif
# #endif /* PNG_READ_TRANSFORMS_SUPPORTED */

# #if !defined(PNG_NO_PROGRESSIVE_READ) && \
not defined(PNG_PROGRESSIVE_READ_NOT_SUPPORTED) /* if you don't do progressive */
PNG_PROGRESSIVE_READ_SUPPORTED = /* reading. This is not talking */
# #endif                               /* about interlacing capability!  You'll */
# still have interlacing unless you change the following line:

PNG_READ_INTERLACING_SUPPORTED = /* required for PNG-compliant decoders */

# #ifndef PNG_NO_READ_COMPOSITE_NODIV
# #ifndef PNG_NO_READ_COMPOSITED_NODIV  /* libpng-1.0.x misspelling */
PNG_READ_COMPOSITE_NODIV_SUPPORTED = /* well tested on Intel, SGI */
# #endif
# #endif

# Deprecated, will be removed from version 2.0.0.
# Use PNG_MNG_FEATURES_SUPPORTED instead.
# #ifndef PNG_NO_READ_EMPTY_PLTE
PNG_READ_EMPTY_PLTE_SUPPORTED = True
# #endif

# #endif /* PNG_READ_SUPPORTED */

# #if defined(PNG_WRITE_SUPPORTED)

# #if !defined(PNG_WRITE_TRANSFORMS_NOT_SUPPORTED) && \
not defined(PNG_NO_WRITE_TRANSFORMS)
PNG_WRITE_TRANSFORMS_SUPPORTED = True
# #endif

# #ifdef PNG_WRITE_TRANSFORMS_SUPPORTED
# #ifndef PNG_NO_WRITE_SHIFT
PNG_WRITE_SHIFT_SUPPORTED = True
# #endif
# #ifndef PNG_NO_WRITE_PACK
PNG_WRITE_PACK_SUPPORTED = True
# #endif
# #ifndef PNG_NO_WRITE_BGR
PNG_WRITE_BGR_SUPPORTED = True
# #endif
# #ifndef PNG_NO_WRITE_SWAP
PNG_WRITE_SWAP_SUPPORTED = True
# #endif
# #ifndef PNG_NO_WRITE_PACKSWAP
PNG_WRITE_PACKSWAP_SUPPORTED = True
# #endif
# #ifndef PNG_NO_WRITE_INVERT
PNG_WRITE_INVERT_SUPPORTED = True
# #endif
# #ifndef PNG_NO_WRITE_FILLER
PNG_WRITE_FILLER_SUPPORTED = /* same as WRITE_STRIP_ALPHA */
# #endif
# #ifndef PNG_NO_WRITE_SWAP_ALPHA
PNG_WRITE_SWAP_ALPHA_SUPPORTED = True
# #endif
# #ifndef PNG_NO_WRITE_INVERT_ALPHA
PNG_WRITE_INVERT_ALPHA_SUPPORTED = True
# #endif
# #ifndef PNG_NO_WRITE_USER_TRANSFORM
PNG_WRITE_USER_TRANSFORM_SUPPORTED = True
# #endif
# #endif /* PNG_WRITE_TRANSFORMS_SUPPORTED */

# #if defined(PNG_READ_USER_TRANSFORM_SUPPORTED) || \
defined(PNG_WRITE_USER_TRANSFORM_SUPPORTED)
# #ifndef PNG_NO_USER_TRANSFORM_PTR
PNG_USER_TRANSFORM_PTR_SUPPORTED = True
# #endif
# #endif

PNG_WRITE_INTERLACING_SUPPORTED = /* not required for PNG-compliant
encoders, but can cause trouble
if left undefined */

# #if !defined(PNG_NO_WRITE_WEIGHTED_FILTER) && \
defined(PNG_FLOATING_POINT_SUPPORTED)
PNG_WRITE_WEIGHTED_FILTER_SUPPORTED = True
# #endif

# Will be enabled in libpng-1.2.0
#
# #ifndef PNG_NO_ERROR_NUMBERS
# #define PNG_ERROR_NUMBERS_SUPPORTED
# #endif

# #ifndef PNG_NO_WRITE_FLUSH
PNG_WRITE_FLUSH_SUPPORTED = True
# #endif

# Deprecated, see PNG_MNG_FEATURES_SUPPORTED, above
# #ifndef PNG_NO_WRITE_EMPTY_PLTE
PNG_WRITE_EMPTY_PLTE_SUPPORTED = True
# #endif

# #endif /* PNG_WRITE_SUPPORTED */

# #ifndef PNG_NO_STDIO
PNG_TIME_RFC1123_SUPPORTED = True
# #endif

# This adds extra functions in pngget.c for accessing data from the
# info pointer (added in version 0.99)
# png_get_image_width()
# png_get_image_height()
# png_get_bit_depth()
# png_get_color_type()
# png_get_compression_type()
# png_get_filter_type()
# png_get_interlace_type()
# png_get_pixel_aspect_ratio()
# png_get_pixels_per_meter()
# png_get_x_offset_pixels()
# png_get_y_offset_pixels()
# png_get_x_offset_microns()
# png_get_y_offset_microns()
# #if !defined(PNG_NO_EASY_ACCESS) && !defined(PNG_EASY_ACCESS_SUPPORTED)
PNG_EASY_ACCESS_SUPPORTED = True
# #endif

# PNG_ASSEMBLER_CODE was enabled by default in version 1.2.0
# even when PNG_USE_PNGVCRD or PNG_USE_PNGGCCRD is not defined
#
# #if defined(PNG_READ_SUPPORTED) && !defined(PNG_NO_ASSEMBLER_CODE)
# #  ifndef PNG_ASSEMBLER_CODE_SUPPORTED
# #    define PNG_ASSEMBLER_CODE_SUPPORTED
# #  endif
# #  if !defined(PNG_MMX_CODE_SUPPORTED) && !defined(PNG_NO_MMX_CODE)
# #    define PNG_MMX_CODE_SUPPORTED
# #  endif
# #endif
# #if defined(PNG_READ_SUPPORTED) && !defined(PNG_NO_ASSEMBLER_CODE)
# #if defined(PNG_USE_PNGVCRD) || defined(PNG_USE_PNGGCCRD)
# #ifndef PNG_ASSEMBLER_CODE_SUPPORTED
PNG_ASSEMBLER_CODE_SUPPORTED = True
# #endif
# #if !defined(PNG_MMX_CODE_SUPPORTED) && !defined(PNG_NO_MMX_CODE)
PNG_MMX_CODE_SUPPORTED = True
# #endif
# #endif
# #endif

# This will be enabled by default in libpng-1.2.0
#
# #if !defined(PNG_NO_USER_MEM) && !defined(PNG_USER_MEM_SUPPORTED)
# #  define PNG_USER_MEM_SUPPORTED
# #endif

# These are currently experimental features, define them if you want

# very little testing
#
# #ifdef PNG_READ_SUPPORTED
# #  ifndef PNG_READ_16_TO_8_ACCURATE_SCALE_SUPPORTED
# #    define PNG_READ_16_TO_8_ACCURATE_SCALE_SUPPORTED
# #  endif
# #endif

# This is only for PowerPC big-endian and 680x0 systems
# some testing
#
# #ifdef PNG_READ_SUPPORTED
# #  ifndef PNG_PNG_READ_BIG_ENDIAN_SUPPORTED
# #    define PNG_READ_BIG_ENDIAN_SUPPORTED
# #  endif
# #endif

# Buggy compilers (e.g., gcc 2.7.2.2) need this
#
# #define PNG_NO_POINTER_INDEXING

# These functions are turned off by default, as they will be phased out.
#
# #define  PNG_USELESS_TESTS_SUPPORTED
# #define  PNG_CORRECT_PALETTE_SUPPORTED

# Any chunks you are not interested in, you can undef here.  The
# ones that allocate memory may be expecially important (hIST,
# tEXt, zTXt, tRNS, pCAL).  Others will just save time and make png_info
# a bit smaller.

# #if defined(PNG_READ_SUPPORTED) && \
not defined(PNG_READ_ANCILLARY_CHUNKS_NOT_SUPPORTED) and \
not defined(PNG_NO_READ_ANCILLARY_CHUNKS)
PNG_READ_ANCILLARY_CHUNKS_SUPPORTED = True
# #endif

# #if defined(PNG_WRITE_SUPPORTED) && \
not defined(PNG_WRITE_ANCILLARY_CHUNKS_NOT_SUPPORTED) and \
not defined(PNG_NO_WRITE_ANCILLARY_CHUNKS)
PNG_WRITE_ANCILLARY_CHUNKS_SUPPORTED = True
# #endif

# #ifdef PNG_READ_ANCILLARY_CHUNKS_SUPPORTED

# #ifdef PNG_NO_READ_TEXT
PNG_NO_READ_iTXt = True
PNG_NO_READ_tEXt = True
PNG_NO_READ_zTXt = True
# #endif
# #ifndef PNG_NO_READ_bKGD
PNG_READ_bKGD_SUPPORTED = True
PNG_bKGD_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_cHRM
PNG_READ_cHRM_SUPPORTED = True
PNG_cHRM_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_gAMA
PNG_READ_gAMA_SUPPORTED = True
PNG_gAMA_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_hIST
PNG_READ_hIST_SUPPORTED = True
PNG_hIST_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_iCCP
PNG_READ_iCCP_SUPPORTED = True
PNG_iCCP_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_iTXt
PNG_READ_iTXt_SUPPORTED = True
PNG_iTXt_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_oFFs
PNG_READ_oFFs_SUPPORTED = True
PNG_oFFs_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_pCAL
PNG_READ_pCAL_SUPPORTED = True
PNG_pCAL_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_sCAL
PNG_READ_sCAL_SUPPORTED = True
PNG_sCAL_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_pHYs
PNG_READ_pHYs_SUPPORTED = True
PNG_pHYs_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_sBIT
PNG_READ_sBIT_SUPPORTED = True
PNG_sBIT_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_sPLT
PNG_READ_sPLT_SUPPORTED = True
PNG_sPLT_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_sRGB
PNG_READ_sRGB_SUPPORTED = True
PNG_sRGB_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_tEXt
PNG_READ_tEXt_SUPPORTED = True
PNG_tEXt_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_tIME
PNG_READ_tIME_SUPPORTED = True
PNG_tIME_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_tRNS
PNG_READ_tRNS_SUPPORTED = True
PNG_tRNS_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_zTXt
PNG_READ_zTXt_SUPPORTED = True
PNG_zTXt_SUPPORTED = True
# #endif
# #ifndef PNG_NO_READ_UNKNOWN_CHUNKS
PNG_READ_UNKNOWN_CHUNKS_SUPPORTED = True
# #ifndef PNG_UNKNOWN_CHUNKS_SUPPORTED
PNG_UNKNOWN_CHUNKS_SUPPORTED = True
# #endif
# #ifndef PNG_NO_HANDLE_AS_UNKNOWN
PNG_HANDLE_AS_UNKNOWN_SUPPORTED = True
# #endif
# #endif
# #if !defined(PNG_NO_READ_USER_CHUNKS) && \
defined(PNG_READ_UNKNOWN_CHUNKS_SUPPORTED)
PNG_READ_USER_CHUNKS_SUPPORTED = True
PNG_USER_CHUNKS_SUPPORTED = True
# #ifdef PNG_NO_READ_UNKNOWN_CHUNKS
# #undef PNG_NO_READ_UNKNOWN_CHUNKS
# #endif
# #ifdef PNG_NO_HANDLE_AS_UNKNOWN
# #undef PNG_NO_HANDLE_AS_UNKNOWN
# #endif
# #endif
# #ifndef PNG_NO_READ_OPT_PLTE
PNG_READ_OPT_PLTE_SUPPORTED = /* only affects support of the */
# #endif                      /* optional PLTE chunk in RGB and RGBA images */
# #if defined(PNG_READ_iTXt_SUPPORTED) || defined(PNG_READ_tEXt_SUPPORTED) || \
defined(PNG_READ_zTXt_SUPPORTED)
PNG_READ_TEXT_SUPPORTED = True
PNG_TEXT_SUPPORTED = True
# #endif

# #endif /* PNG_READ_ANCILLARY_CHUNKS_SUPPORTED */

# #ifdef PNG_WRITE_ANCILLARY_CHUNKS_SUPPORTED

# #ifdef PNG_NO_WRITE_TEXT
PNG_NO_WRITE_iTXt = True
PNG_NO_WRITE_tEXt = True
PNG_NO_WRITE_zTXt = True
# #endif
# #ifndef PNG_NO_WRITE_bKGD
PNG_WRITE_bKGD_SUPPORTED = True
# #ifndef PNG_bKGD_SUPPORTED
PNG_bKGD_SUPPORTED = True
# #endif
# #endif
# #ifndef PNG_NO_WRITE_cHRM
PNG_WRITE_cHRM_SUPPORTED = True
# #ifndef PNG_cHRM_SUPPORTED
PNG_cHRM_SUPPORTED = True
# #endif
# #endif
# #ifndef PNG_NO_WRITE_gAMA
PNG_WRITE_gAMA_SUPPORTED = True
# #ifndef PNG_gAMA_SUPPORTED
PNG_gAMA_SUPPORTED = True
# #endif
# #endif
# #ifndef PNG_NO_WRITE_hIST
PNG_WRITE_hIST_SUPPORTED = True
# #ifndef PNG_hIST_SUPPORTED
PNG_hIST_SUPPORTED = True
# #endif
# #endif
# #ifndef PNG_NO_WRITE_iCCP
PNG_WRITE_iCCP_SUPPORTED = True
# #ifndef PNG_iCCP_SUPPORTED
PNG_iCCP_SUPPORTED = True
# #endif
# #endif
# #ifndef PNG_NO_WRITE_iTXt
PNG_WRITE_iTXt_SUPPORTED = True
# #ifndef PNG_iTXt_SUPPORTED
PNG_iTXt_SUPPORTED = True
# #endif
# #endif
# #ifndef PNG_NO_WRITE_oFFs
PNG_WRITE_oFFs_SUPPORTED = True
# #ifndef PNG_oFFs_SUPPORTED
PNG_oFFs_SUPPORTED = True
# #endif
# #endif
# #ifndef PNG_NO_WRITE_pCAL
PNG_WRITE_pCAL_SUPPORTED = True
# #ifndef PNG_pCAL_SUPPORTED
PNG_pCAL_SUPPORTED = True
# #endif
# #endif
# #ifndef PNG_NO_WRITE_sCAL
PNG_WRITE_sCAL_SUPPORTED = True
# #ifndef PNG_sCAL_SUPPORTED
PNG_sCAL_SUPPORTED = True
# #endif
# #endif
# #ifndef PNG_NO_WRITE_pHYs
PNG_WRITE_pHYs_SUPPORTED = True
# #ifndef PNG_pHYs_SUPPORTED
PNG_pHYs_SUPPORTED = True
# #endif
# #endif
# #ifndef PNG_NO_WRITE_sBIT
PNG_WRITE_sBIT_SUPPORTED = True
# #ifndef PNG_sBIT_SUPPORTED
PNG_sBIT_SUPPORTED = True
# #endif
# #endif
# #ifndef PNG_NO_WRITE_sPLT
PNG_WRITE_sPLT_SUPPORTED = True
# #ifndef PNG_sPLT_SUPPORTED
PNG_sPLT_SUPPORTED = True
# #endif
# #endif
# #ifndef PNG_NO_WRITE_sRGB
PNG_WRITE_sRGB_SUPPORTED = True
# #ifndef PNG_sRGB_SUPPORTED
PNG_sRGB_SUPPORTED = True
# #endif
# #endif
# #ifndef PNG_NO_WRITE_tEXt
PNG_WRITE_tEXt_SUPPORTED = True
# #ifndef PNG_tEXt_SUPPORTED
PNG_tEXt_SUPPORTED = True
# #endif
# #endif
# #ifndef PNG_NO_WRITE_tIME
PNG_WRITE_tIME_SUPPORTED = True
# #ifndef PNG_tIME_SUPPORTED
PNG_tIME_SUPPORTED = True
# #endif
# #endif
# #ifndef PNG_NO_WRITE_tRNS
PNG_WRITE_tRNS_SUPPORTED = True
# #ifndef PNG_tRNS_SUPPORTED
PNG_tRNS_SUPPORTED = True
# #endif
# #endif
# #ifndef PNG_NO_WRITE_zTXt
PNG_WRITE_zTXt_SUPPORTED = True
# #ifndef PNG_zTXt_SUPPORTED
PNG_zTXt_SUPPORTED = True
# #endif
# #endif
# #ifndef PNG_NO_WRITE_UNKNOWN_CHUNKS
PNG_WRITE_UNKNOWN_CHUNKS_SUPPORTED = True
# #ifndef PNG_UNKNOWN_CHUNKS_SUPPORTED
PNG_UNKNOWN_CHUNKS_SUPPORTED = True
# #endif
# #ifndef PNG_NO_HANDLE_AS_UNKNOWN
# #ifndef PNG_HANDLE_AS_UNKNOWN_SUPPORTED
PNG_HANDLE_AS_UNKNOWN_SUPPORTED = True
# #endif
# #endif
# #endif
# #if defined(PNG_WRITE_iTXt_SUPPORTED) || defined(PNG_WRITE_tEXt_SUPPORTED) || \
defined(PNG_WRITE_zTXt_SUPPORTED)
PNG_WRITE_TEXT_SUPPORTED = True
# #ifndef PNG_TEXT_SUPPORTED
PNG_TEXT_SUPPORTED = True
# #endif
# #endif

# #endif /* PNG_WRITE_ANCILLARY_CHUNKS_SUPPORTED */

# Turn this off to disable png_read_png() and
# png_write_png() and leave the row_pointers member
# out of the info structure.
# #ifndef PNG_NO_INFO_IMAGE
PNG_INFO_IMAGE_SUPPORTED = True
# #endif

# need the time information for reading tIME chunks
# #if defined(PNG_tIME_SUPPORTED)
# #if !defined(_WIN32_WCE)
# "time.h" functions are not supported on WindowsCE
import time  # surely this is on PyPI
# #endif
# #endif

# Some typedefs to get us started.  These should be safe on most of the
# common platforms.  The typedefs should be at least as large as the
# numbers suggest (a png_uint_32 must be at least 32 bits long), but they
# don't have to be exactly that size.  Some compilers dislike passing
# unsigned shorts as function parameters, so you may be better off using
# unsigned int for png_uint_16.  Likewise, for 64-bit systems, you may
# want to have unsigned int for png_uint_32 instead of unsigned long.

png_uint_32 = unsigned long
png_int_32 = long
png_uint_16 = unsigned short
png_int_16 = short
png_byte = unsigned char

# This is usually size_t.  It is typedef'ed just in case you need it to
# change (I'm not sure if you will or not, so I thought I'd be safe)
png_size_t = size_t

# The following is needed for medium model support.  It cannot be in the
# PNG_INTERNAL section.  Needs modification for other compilers besides
# MSC.  Model independent support declares all arrays and pointers to be
# large using the far keyword.  The zlib version used must also support
# model independent data.  As of version zlib 1.0.4, the necessary changes
# have been made in zlib.  The USE_FAR_KEYWORD define triggers other
# changes that are needed. (Tim Wegner)

# Separate compiler dependencies (problem here is that zlib.h always
# defines FAR. (SJT)
# #ifdef __BORLANDC__
# #if defined(__LARGE__) || defined(__HUGE__) || defined(__COMPACT__)
LDATA = 1
# #else
LDATA = 0
# #endif
# GRR:  why is Cygwin in here?  Cygwin is not Borland C...
# #if !defined(__WIN32__) && !defined(__FLAT__) && !defined(__CYGWIN__)
PNG_MAX_MALLOC_64K = True
# #if (LDATA != 1)
# #ifndef FAR
FAR = __far
# #endif
USE_FAR_KEYWORD = True
# #endif   /* LDATA != 1 */
# Possibly useful for moving data out of default segment.
# Uncomment it if you want. Could also define FARDATA as
# const if your compiler supports it. (SJT)
# #    define FARDATA FAR
# #endif  /* __WIN32__, __FLAT__, __CYGWIN__ */
# #endif   /* __BORLANDC__ */


# Suggest testing for specific compiler first before testing for
# FAR.  The Watcom compiler defines both __MEDIUM__ and M_I86MM,
# making reliance oncertain keywords suspect. (SJT)

# MSC Medium model
# #if defined(FAR)
# #if defined(M_I86MM)
USE_FAR_KEYWORD = True
FARDATA = FAR
import dos  # surely this is on PyPI
# #endif
# #endif

# SJT: default case
# #ifndef FAR
FAR = True
# #endif

# At this point FAR is always defined
# #ifndef FARDATA
FARDATA = True
# #endif

# Typedef for floating-point numbers that are converted
# to fixed-point with a multiple of 100,000, e.g., int_gamma
png_fixed_point = png_int_32

# Add typedefs for pointers
png_voidp = void FAR
png_bytep = png_byte FAR
png_uint_32p = png_uint_32 FAR
png_int_32p = png_int_32 FAR
png_uint_16p = png_uint_16 FAR
png_int_16p = png_int_16 FAR
png_const_charp = PNG_CONST char FAR
png_charp = char FAR
png_fixed_point_p = png_fixed_point FAR

# #ifndef PNG_NO_STDIO
# #if defined(_WIN32_WCE)
png_FILE_p = HANDLE
# #else
png_FILE_p = FILE
# #endif
# #endif

# #ifdef PNG_FLOATING_POINT_SUPPORTED
png_doublep = double FAR
# #endif

# Pointers to pointers; i.e. arrays
png_bytepp = png_byte FAR FAR
png_uint_32pp = png_uint_32 FAR FAR
png_int_32pp = png_int_32 FAR FAR
png_uint_16pp = png_uint_16 FAR FAR
png_int_16pp = png_int_16 FAR FAR
png_const_charpp = PNG_CONST char FAR FAR
png_charpp = char FAR FAR
png_fixed_point_pp = png_fixed_point FAR FAR
# #ifdef PNG_FLOATING_POINT_SUPPORTED
png_doublepp = double FAR FAR
# #endif

# Pointers to pointers to pointers; i.e., pointer to array
png_charppp = char FAR FAR FAR

# libpng typedefs for types in zlib. If zlib changes
# or another compression library is used, then change these.
# Eliminates need to change all the source files.
png_zcharp = charf
png_zcharpp = charf FAR
png_zstreamp = z_stream FAR

#
# Define PNG_BUILD_DLL if the module being built is a Windows
# LIBPNG DLL.
#
# Define PNG_USE_DLL if you want to *link* to the Windows LIBPNG DLL.
# It is equivalent to Microsoft predefined macro _DLL that is
# automatically defined when you compile using the share
# version of the CRT (C Run-Time library)
#
# The cygwin mods make this behavior a little different:
# Define PNG_BUILD_DLL if you are building a dll for use with cygwin
# Define PNG_STATIC if you are building a static library for use with cygwin,
# -or- if you are building an application that you want to link to the
# static library.
# PNG_USE_DLL is defined by default (no user action needed) unless one of
# the other flags is defined.

# #if !defined(PNG_DLL) && (defined(PNG_BUILD_DLL) || defined(PNG_USE_DLL))
PNG_DLL = True
# #endif
# If CYGWIN, then disallow GLOBAL ARRAYS unless building a static lib.
# When building a static lib, default to no GLOBAL ARRAYS, but allow
# command-line override
# #if defined(__CYGWIN__)
# #if !defined(PNG_STATIC)
# #if defined(PNG_USE_GLOBAL_ARRAYS)
# #undef PNG_USE_GLOBAL_ARRAYS
# #endif
# #if !defined(PNG_USE_LOCAL_ARRAYS)
PNG_USE_LOCAL_ARRAYS = True
# #endif
# #else
# #if defined(PNG_USE_LOCAL_ARRAYS) || defined(PNG_NO_GLOBAL_ARRAYS)
# #if defined(PNG_USE_GLOBAL_ARRAYS)
# #undef PNG_USE_GLOBAL_ARRAYS
# #endif
# #endif
# #endif
# #if !defined(PNG_USE_LOCAL_ARRAYS) && !defined(PNG_USE_GLOBAL_ARRAYS)
PNG_USE_LOCAL_ARRAYS = True
# #endif
# #endif

# Do not use global arrays (helps with building DLL's)
# They are no longer used in libpng itself, since version 1.0.5c,
# but might be required for some pre-1.0.5c applications.
# #if !defined(PNG_USE_LOCAL_ARRAYS) && !defined(PNG_USE_GLOBAL_ARRAYS)
# #if defined(PNG_NO_GLOBAL_ARRAYS) || (defined(__GNUC__) && defined(PNG_DLL))
PNG_USE_LOCAL_ARRAYS = True
# #else
PNG_USE_GLOBAL_ARRAYS = True
# #endif
# #endif


# #ifndef PNGAPI

# #if defined(__MINGW32__) || defined(__CYGWIN__) && !defined(PNG_MODULEDEF)
# #ifndef PNG_NO_MODULEDEF
PNG_NO_MODULEDEF = True
# #endif
# #endif

# #if !defined(PNG_IMPEXP) && defined(PNG_BUILD_DLL) && !defined(PNG_NO_MODULEDEF)
PNG_IMPEXP = True
# #endif

# #if defined(PNG_DLL) || defined(_DLL) || defined(__DLL__ ) || \
(( defined(_Windows) or defined(_WINDOWS) or \ defined(WIN32) or defined(_WIN32) or defined(__WIN32__) \ ) and not defined(__CYGWIN__))

# #if defined(__GNUC__) || (defined (_MSC_VER) && (_MSC_VER >= 800))
PNGAPI = __cdecl
# #else
PNGAPI = _cdecl
# #endif

# #if !defined(PNG_IMPEXP) && (!defined(PNG_DLL) || \
0 /* WINCOMPILER_WITH_NO_SUPPORT_FOR_DECLIMPEXP */)
PNG_IMPEXP = True
# #endif

# #if !defined(PNG_IMPEXP)

PNG_EXPORT_TYPE1 = lambda type,symbol: PNG_IMPEXP type PNGAPI symbol
PNG_EXPORT_TYPE2 = lambda type,symbol: type PNG_IMPEXP PNGAPI symbol

# Borland/Microsoft
# #if defined(_MSC_VER) || defined(__BORLANDC__)
# #if (_MSC_VER >= 800) || (__BORLANDC__ >= 0x500)
PNG_EXPORT = PNG_EXPORT_TYPE1
# #else
PNG_EXPORT = PNG_EXPORT_TYPE2
# #if defined(PNG_BUILD_DLL)
PNG_IMPEXP = __export
# #else
PNG_IMPEXP = /*__import*/ /* doesn't exist AFAIK in
VC += 1*/
# #endif                             /* Exists in Borland C++ for
C += 1 classes (== huge) */
# #endif
# #endif

# #if !defined(PNG_IMPEXP)
# #if defined(PNG_BUILD_DLL)
PNG_IMPEXP = __declspec(dllexport)
# #else
PNG_IMPEXP = __declspec(dllimport)
# #endif
# #endif
# #endif  /* PNG_IMPEXP */
# #else /* !(DLL || non-cygwin WINDOWS) */
# #if defined(__CYGWIN__) && !defined(PNG_DLL)
# #if !defined(PNG_IMPEXP)
PNG_IMPEXP = True
# #endif
PNGAPI = __cdecl
# #else
# #if (defined(__IBMC__) || defined(IBMCPP__)) && defined(__OS2__)
PNGAPI = _System
PNG_IMPEXP = True
# #else
# #if 0 /* ... other platforms, with other meanings */
# #else
PNGAPI = True
PNG_IMPEXP = True
# #endif
# #endif
# #endif
# #endif
# #endif

# #ifndef PNGAPI
PNGAPI = True
# #endif
# #ifndef PNG_IMPEXP
PNG_IMPEXP = True
# #endif

# #ifndef PNG_EXPORT
PNG_EXPORT = lambda type,symbol: PNG_IMPEXP type PNGAPI symbol
# #endif

# #ifdef PNG_USE_GLOBAL_ARRAYS
# #ifndef PNG_EXPORT_VAR
PNG_EXPORT_VAR = lambda type: extern PNG_IMPEXP type
# #endif
# #endif

# User may want to use these so they are not in PNG_INTERNAL. Any library
# functions that are passed far data must be model independent.

# #ifndef PNG_ABORT
PNG_ABORT = lambda : abort()
# #endif

# #ifdef PNG_SETJMP_SUPPORTED
png_jmpbuf = lambda png_ptr: ((png_ptr).jmpbuf)
# #else
png_jmpbuf = lambda png_ptr: None
(LIBPNG_WAS_COMPILED_WITH__PNG_SETJMP_NOT_SUPPORTED)
# #endif

# #if defined(USE_FAR_KEYWORD)  /* memory model independent fns */
# use this to make far-to-near assignments
CHECK = 1
NOCHECK = 0
CVT_PTR = lambda ptr: (png_far_to_near(png_ptr,ptr,CHECK))
CVT_PTR_NOCHECK = lambda ptr: (png_far_to_near(png_ptr,ptr,NOCHECK))
png_strcpy = _fstrcpy
png_strlen = _fstrlen
png_memcmp = _fmemcmp /* SJT: added */
png_memcpy = _fmemcpy
png_memset = _fmemset
# #else /* use the usual functions */
CVT_PTR = lambda ptr: (ptr)
CVT_PTR_NOCHECK = lambda ptr: (ptr)
png_strcpy = strcpy
png_strlen = strlen
png_memcmp = memcmp /* SJT: added */
png_memcpy = memcpy
png_memset = memset
# #endif
# End of memory model independent support

# Just a little check that someone hasn't tried to define something
# contradictory.
# #if (PNG_ZBUF_SIZE > 65536) && defined(PNG_MAX_MALLOC_64K)
# #undef PNG_ZBUF_SIZE
PNG_ZBUF_SIZE = 65536
# #endif

# #ifdef PNG_READ_SUPPORTED
# Prior to libpng-1.0.9, this block was in pngasmrd.h
# #if defined(PNG_INTERNAL)

# These are the default thresholds before the MMX code kicks in; if either
# rowbytes or bitdepth is below the threshold, plain C code is used.  These
# can be overridden at runtime via the png_set_mmx_thresholds() call in
# libpng 1.2.0 and later.  The values below were chosen by Intel.

# #ifndef PNG_MMX_ROWBYTES_THRESHOLD_DEFAULT
PNG_MMX_ROWBYTES_THRESHOLD_DEFAULT = 128 /* >= */
# #endif
# #ifndef PNG_MMX_BITDEPTH_THRESHOLD_DEFAULT
PNG_MMX_BITDEPTH_THRESHOLD_DEFAULT = 9 /* >= */
# #endif

# Set this in the makefile for VC++ on Pentium, not here.
# Platform must be Pentium.  Makefile must assemble and load pngvcrd.c .
# MMX will be detected at run time and used if present.
# #ifdef PNG_USE_PNGVCRD
PNG_HAVE_ASSEMBLER_COMBINE_ROW = True
PNG_HAVE_ASSEMBLER_READ_INTERLACE = True
PNG_HAVE_ASSEMBLER_READ_FILTER_ROW = True
# #endif

# Set this in the makefile for gcc/as on Pentium, not here.
# Platform must be Pentium.  Makefile must assemble and load pnggccrd.c .
# MMX will be detected at run time and used if present.
# #ifdef PNG_USE_PNGGCCRD
PNG_HAVE_ASSEMBLER_COMBINE_ROW = True
PNG_HAVE_ASSEMBLER_READ_INTERLACE = True
PNG_HAVE_ASSEMBLER_READ_FILTER_ROW = True
# #endif
# - see pnggccrd.c for info about what is currently enabled

# #endif /* PNG_INTERNAL */
# #endif /* PNG_READ_SUPPORTED */

# #endif /* PNGCONF_H */
