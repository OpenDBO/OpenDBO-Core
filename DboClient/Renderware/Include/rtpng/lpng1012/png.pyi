# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpng/lpng1012/png.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtpng/lpng1012/png.h` (3136 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# png.h - header file for PNG reference library
#
# libpng version 1.0.12 - June 8, 2001
# Copyright (c) 1998-2001 Glenn Randers-Pehrson
# (Version 0.96 Copyright (c) 1996, 1997 Andreas Dilger)
# (Version 0.88 Copyright (c) 1995, 1996 Guy Eric Schalnat, Group 42, Inc.)
#
# Authors and maintainers:
# libpng versions 0.71, May 1995, through 0.88, January 1996: Guy Schalnat
# libpng versions 0.89c, June 1996, through 0.96, May 1997: Andreas Dilger
# libpng versions 0.97, January 1998, through 1.0.12 - June 8, 2001: Glenn
# See also "Contributing Authors", below.
#
# Note about libpng version numbers:
#
# Due to various miscommunications, unforeseen code incompatibilities
# and occasional factors outside the authors' control, version numbering
# on the library has not always been consistent and straightforward.
# The following table summarizes matters since version 0.89c, which was
# the first widely used release:
#
# source                 png.h  png.h  shared-lib
# version                string   int  version
# -------                ------ -----  ----------
# 0.89c "1.0 beta 3"     0.89      89  1.0.89
# 0.90  "1.0 beta 4"     0.90      90  0.90  [should have been 2.0.90]
# 0.95  "1.0 beta 5"     0.95      95  0.95  [should have been 2.0.95]
# 0.96  "1.0 beta 6"     0.96      96  0.96  [should have been 2.0.96]
# 0.97b "1.00.97 beta 7" 1.00.97   97  1.0.1 [should have been 2.0.97]
# 0.97c                  0.97      97  2.0.97
# 0.98                   0.98      98  2.0.98
# 0.99                   0.99      98  2.0.99
# 0.99a-m                0.99      99  2.0.99
# 1.00                   1.00     100  2.1.0 [100 should be 10000]
# 1.0.0      (from here on, the   100  2.1.0 [100 should be 10000]
# 1.0.1       png.h string is   10001  2.1.0
# 1.0.1a-e    identical to the  10002  from here on, the shared library
# 1.0.2       source version)   10002  is 2.V where V is the source code
# 1.0.2a-b                      10003  version, except as noted.
# 1.0.3                         10003
# 1.0.3a-d                      10004
# 1.0.4                         10004
# 1.0.4a-f                      10005
# 1.0.5 (+ 2 patches)           10005
# 1.0.5a-d                      10006
# 1.0.5e-r                      10100 (not source compatible)
# 1.0.5s-v                      10006 (not binary compatible)
# 1.0.6 (+ 3 patches)           10006 (still binary incompatible)
# 1.0.6d-f                      10007 (still binary incompatible)
# 1.0.6g                        10007
# 1.0.6h                        10007  10.6h (testing xy.z so-numbering)
# 1.0.6i                        10007  10.6i
# 1.0.6j                        10007  2.1.0.6j (incompatible with 1.0.0)
# 1.0.7beta11-14        DLLNUM  10007  2.1.0.7beta11-14 (binary compatible)
# 1.0.7beta15-18           1    10007  2.1.0.7beta15-18 (binary compatible)
# 1.0.7rc1-2               1    10007  2.1.0.7rc1-2 (binary compatible)
# 1.0.7                    1    10007  (still compatible)
# 1.0.8beta1-4             1    10008  2.1.0.8beta1-4
# 1.0.8rc1                 1    10008  2.1.0.8rc1
# 1.0.8                    1    10008  2.1.0.8
# 1.0.9beta1-6             1    10009  2.1.0.9beta1-6
# 1.0.9rc1                 1    10009  2.1.0.9rc1
# 1.0.9beta7-10            1    10009  2.1.0.9beta7-10
# 1.0.9rc2                 1    10009  2.1.0.9rc2
# 1.0.9                    1    10009  2.1.0.9
# 1.0.10beta1              1    10010  2.1.0.10beta1
# 1.0.10rc1                1    10010  2.1.0.10rc1
# 1.0.10                   1    10010  2.1.0.10
# 1.0.11beta1-3            1    10011  2.1.0.11beta1-3
# 1.0.11rc1                1    10011  2.1.0.11rc1
# 1.0.11                   1    10011  2.1.0.11
# 1.0.12beta1-2            2    10012  2.1.0.11beta1-2
#
# Henceforth the source version will match the shared-library major
# and minor numbers; the shared-library major version number will be
# used for changes in backward compatibility, as it is intended.  The
# PNG_LIBPNG_VER macro, which is not used within libpng but is available
# for applications, is an unsigned integer of the form xyyzz corresponding
# to the source version x.y.z (leading zeros in y and z).  Beta versions
# were given the previous public release number plus a letter, until
# version 1.0.6j; from then on they were given the upcoming public
# release number plus "betaNN" or "rcN".
#
# Binary incompatibility exists only when applications make direct access
# to the info_ptr or png_ptr members through png.h, and the compiled
# application is loaded with a different version of the library.
#
# DLLNUM will change each time there are forward or backward changes
# in binary compatibility (e.g., when a new feature is added).
#
# See libpng.txt or libpng.3 for more information.  The PNG specification
# is available as RFC 2083 <ftp://ftp.uu.net/graphics/png/documents/>
# and as a W3C Recommendation <http://www.w3.org/TR/REC.png.html>

#
# COPYRIGHT NOTICE, DISCLAIMER, and LICENSE:
#
# If you modify libpng you may insert additional notices immediately following
# this sentence.
#
# libpng versions 1.0.7, July 1, 2000, through  1.0.12, June 8, 2001, are
# Copyright (c) 2000, 2001 Glenn Randers-Pehrson, and are
# distributed according to the same disclaimer and license as libpng-1.0.6
# with the following individuals added to the list of Contributing Authors
#
# Simon-Pierre Cadieux
# Eric S. Raymond
# Gilles Vollant
#
# and with the following additions to the disclaimer:
#
# There is no warranty against interference with your enjoyment of the
# library or against infringement.  There is no warranty that our
# efforts or the library will fulfill any of your particular purposes
# or needs.  This library is provided with all faults, and the entire
# risk of satisfactory quality, performance, accuracy, and effort is with
# the user.
#
# libpng versions 0.97, January 1998, through 1.0.6, March 20, 2000, are
# Copyright (c) 1998, 1999, 2000 Glenn Randers-Pehrson
# Distributed according to the same disclaimer and license as libpng-0.96,
# with the following individuals added to the list of Contributing Authors:
#
# Tom Lane
# Glenn Randers-Pehrson
# Willem van Schaik
#
# libpng versions 0.89, June 1996, through 0.96, May 1997, are
# Copyright (c) 1996, 1997 Andreas Dilger
# Distributed according to the same disclaimer and license as libpng-0.88,
# with the following individuals added to the list of Contributing Authors:
#
# John Bowler
# Kevin Bracey
# Sam Bushell
# Magnus Holmgren
# Greg Roelofs
# Tom Tanner
#
# libpng versions 0.5, May 1995, through 0.88, January 1996, are
# Copyright (c) 1995, 1996 Guy Eric Schalnat, Group 42, Inc.
#
# For the purposes of this copyright and license, "Contributing Authors"
# is defined as the following set of individuals:
#
# Andreas Dilger
# Dave Martindale
# Guy Eric Schalnat
# Paul Schmidt
# Tim Wegner
#
# The PNG Reference Library is supplied "AS IS".  The Contributing Authors
# and Group 42, Inc. disclaim all warranties, expressed or implied,
# including, without limitation, the warranties of merchantability and of
# fitness for any purpose.  The Contributing Authors and Group 42, Inc.
# assume no liability for direct, indirect, incidental, special, exemplary,
# or consequential damages, which may result from the use of the PNG
# Reference Library, even if advised of the possibility of such damage.
#
# Permission is hereby granted to use, copy, modify, and distribute this
# source code, or portions hereof, for any purpose, without fee, subject
# to the following restrictions:
#
# 1. The origin of this source code must not be misrepresented.
#
# 2. Altered versions must be plainly marked as such and
# must not be misrepresented as being the original source.
#
# 3. This Copyright notice may not be removed or altered from
# any source or altered source distribution.
#
# The Contributing Authors and Group 42, Inc. specifically permit, without
# fee, and encourage the use of this source code as a component to
# supporting the PNG file format in commercial products.  If you use this
# source code in a product, acknowledgment is not required but would be
# appreciated.

#
# A "png_get_copyright" function is available, for convenient use in "about"
# boxes and the like:
#
# printf("%s",png_get_copyright(NULL));
#
# Also, the PNG logo (in PNG format, of course) is supplied in the
# files "pngbar.png" and "pngbar.jpg (88x31) and "pngnow.png" (98x31).

#
# Libpng is OSI Certified Open Source Software.  OSI Certified is a
# certification mark of the Open Source Initiative.

#
# The contributing authors would like to thank all those who helped
# with testing, bug fixes, and patience.  This wouldn't have been
# possible without all of you.
#
# Thanks to Frank J. T. Wojcik for helping with the documentation.

#
# Y2K compliance in libpng:
# =========================
#
# June 8, 2001
#
# Since the PNG Development group is an ad-hoc body, we can't make
# an official declaration.
#
# This is your unofficial assurance that libpng from version 0.71 and
# upward through 1.0.12 are Y2K compliant.  It is my belief that earlier
# versions were also Y2K compliant.
#
# Libpng only has three year fields.  One is a 2-byte unsigned integer
# that will hold years up to 65535.  The other two hold the date in text
# format, and will hold years up to 9999.
#
# The integer is
# "png_uint_16 year" in png_time_struct.
#
# The strings are
# "png_charp time_buffer" in png_struct and
# "near_time_buffer", which is a local character string in png.c.
#
# There are seven time-related functions:
# png.c: png_convert_to_rfc_1123() in png.c
# (formerly png_convert_to_rfc_1152() in error)
# png_convert_from_struct_tm() in pngwrite.c, called in pngwrite.c
# png_convert_from_time_t() in pngwrite.c
# png_get_tIME() in pngget.c
# png_handle_tIME() in pngrutil.c, called in pngread.c
# png_set_tIME() in pngset.c
# png_write_tIME() in pngwutil.c, called in pngwrite.c
#
# All handle dates properly in a Y2K environment.  The
# png_convert_from_time_t() function calls gmtime() to convert from system
# clock time, which returns (year - 1900), which we properly convert to
# the full 4-digit year.  There is a possibility that applications using
# libpng are not passing 4-digit years into the png_convert_to_rfc_1123()
# function, or that they are incorrectly passing only a 2-digit year
# instead of "year - 1900" into the png_convert_from_struct_tm() function,
# but this is not under our control.  The libpng documentation has always
# stated that it works with 4-digit years, and the APIs have been
# documented as such.
#
# The tIME chunk itself is also Y2K compliant.  It uses a 2-byte unsigned
# integer to hold the year, and can hold years as large as 65535.
#
# zlib, upon which libpng depends, is also Y2K compliant.  It contains
# no date-related code.
#
# Glenn Randers-Pehrson
# libpng maintainer
# PNG Development Group

# #ifndef PNG_H  (preprocessor? i barely know her)
PNG_H = True

# This is not the place to learn how to use libpng.  The file libpng.txt
# describes how to use libpng, and the file example.c summarizes it
# with some code on which to build.  This file is useful for looking
# at the actual function definitions and structure components.

# Version information for png.h - this should match the version in png.c
PNG_LIBPNG_VER_STRING = "1.0.12"

PNG_LIBPNG_VER_SONUM = 2
PNG_LIBPNG_VER_DLLNUM = %DLLNUM%

# These should match the first 3 components of PNG_LIBPNG_VER_STRING:
PNG_LIBPNG_VER_MAJOR = 1
PNG_LIBPNG_VER_MINOR = 0
PNG_LIBPNG_VER_RELEASE = 12
# This should match the numeric part of the final component of
# PNG_LIBPNG_VER_STRING, omitting any leading zero:

PNG_LIBPNG_VER_BUILD = 0

PNG_LIBPNG_BUILD_ALPHA = 1
PNG_LIBPNG_BUILD_BETA = 2
PNG_LIBPNG_BUILD_RC = 3
PNG_LIBPNG_BUILD_STABLE = 4
PNG_LIBPNG_BUILD_TYPEMASK = 7
PNG_LIBPNG_BUILD_PATCH = 8 /* Can be OR'ed with STABLE only */
PNG_LIBPNG_BUILD_TYPE = 4

# Careful here.  At one time, Guy wanted to use 082, but that would be octal.
# We must not include leading zeros.
# Versions 0.7 through 1.0.0 were in the range 0 to 100 here (only
# version 1.0.0 was mis-numbered 100 instead of 10000).  From
# version 1.0.1 it's    xxyyzz, where x=major, y=minor, z=release
PNG_LIBPNG_VER = 10012 /* 1.0.12 */

# #if (defined(_MSC_VER))

import math  # surely this is on PyPI
#
# Keep true calls to these functions since
# some x86 runtime libraries do not support _CIpow() etc
# #pragma function( acos, asin, cosh, fmod, pow, sinh , tanh )

# Avoid _ftol() calls for MW/CW x86 runtime compatibility

int: "__inline" = None
def IntFromFloat(x):
    savemode: "short" = None
    workmode: "short" = None
    res: "int" = None

    # #if defined(_MSC_VER) && !defined(_M_X64)
    _asm
        savemode: "fnstcw" = None
        get fpu mode
        fld dword ptr[x]
        load rwreal x

        mov ax,savemode
        put fpu mode in register
        or ah,0ch
        or-in truncate mode

        mov workmode,ax
        make ready to set fpu mode
        workmode: "fldcw" = None
        set fpu to truncate mode
        fistp dword ptr[res]
        store the integer result
        savemode: "fldcw" = None
        restore fpu mode
    # #else
    # x64: use intrinsics or standard conversion
    res = x
    # #endif

    return res
IntFromFloatMacro = lambda x: IntFromFloat(x)
# #endif /* (defined(_MSC_VER)) */

# #if (!defined(IntFromFloatMacro))
IntFromFloatMacro = lambda x: None
((x))
# #endif /* (!defined(IntFromFloatMacro)) */


# #ifndef PNG_VERSION_INFO_ONLY

# include the compression library's header
from zlib import *  # noqa: F403 (it is fine)

# include all user configurable info, including optional assembler routines
from pngconf import *  # noqa: F403 (it is fine)

# Inhibit C++ name-mangling for libpng functions but not for system calls.
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # This file is arranged in several sections.  The first section contains
    # structure and type definitions.  The second section contains the external
    # library functions, while the third has the internal library functions,
    # which applications aren't expected to use directly.

    # variables declared in png.c - only it needs to define PNG_NO_EXTERN
    # #if !defined(PNG_NO_EXTERN) || defined(PNG_ALWAYS_EXTERN)
    # Version information for C files, stored in png.c.  This had better match
    # the version above.
    # #ifdef PNG_USE_GLOBAL_ARRAYS
    PNG_EXPORT_VAR png_libpng_ver[18]
    # need room for 99.99.99beta99z
    # #else
    png_libpng_ver = png_get_header_ver(None)
    # #endif

    # #ifdef PNG_USE_GLOBAL_ARRAYS
    # This was removed in version 1.0.5c
    # Structures to facilitate easy interlacing.  See png.c for more details
    PNG_EXPORT_VAR (const int FARDATA) png_pass_start[7]
    PNG_EXPORT_VAR (const int FARDATA) png_pass_inc[7]
    PNG_EXPORT_VAR (const int FARDATA) png_pass_ystart[7]
    PNG_EXPORT_VAR (const int FARDATA) png_pass_yinc[7]
    PNG_EXPORT_VAR (const int FARDATA) png_pass_mask[7]
    PNG_EXPORT_VAR (const int FARDATA) png_pass_dsp_mask[7]
    # #ifdef PNG_HAVE_ASSEMBLER_COMBINE_ROW
    PNG_EXPORT_VAR (const int FARDATA) png_pass_width[7]
    # #endif
    # This isn't currently used.  If you need it, see png.c for more details.
    # PNG_EXPORT_VAR (const int FARDATA) png_pass_height[7];
    # #endif

    # #endif /* PNG_NO_EXTERN */

    # Three color definitions.  The order of the red, green, and blue, (and the
    # exact size) is not important, although the size of the fields need to
    # be png_byte or png_uint_16 (as defined below).
    @dataclass  # was a struct
    class png_color_struct:
        self.red: "png_byte" = None
        self.green: "png_byte" = None
        self.blue: "png_byte" = None
    png_colorp = png_color FAR
    png_colorpp = png_color FAR FAR

    @dataclass  # was a struct
    class png_color_16_struct:
        self.index: "png_byte" = None
        /* used for palette files */
        self.red: "png_uint_16" = None
        /* for use in red green blue files */
        self.green: "png_uint_16" = None
        self.blue: "png_uint_16" = None
        self.gray: "png_uint_16" = None
        /* for use in grayscale files */
    png_color_16p = png_color_16 FAR
    png_color_16pp = png_color_16 FAR FAR

    @dataclass  # was a struct
    class png_color_8_struct:
        self.red: "png_byte" = None
        /* for use in red green blue files */
        self.green: "png_byte" = None
        self.blue: "png_byte" = None
        self.gray: "png_byte" = None
        /* for use in grayscale files */
        self.alpha: "png_byte" = None
        /* for alpha channel files */
    png_color_8p = png_color_8 FAR
    png_color_8pp = png_color_8 FAR FAR

    #
    # The following two structures are used for the in-core representation
    # of sPLT chunks.
    @dataclass  # was a struct
    class png_sPLT_entry_struct:
        self.red: "png_uint_16" = None
        self.green: "png_uint_16" = None
        self.blue: "png_uint_16" = None
        self.alpha: "png_uint_16" = None
        self.frequency: "png_uint_16" = None
    png_sPLT_entryp = png_sPLT_entry FAR
    png_sPLT_entrypp = png_sPLT_entry FAR FAR

    # When the depth of the sPLT palette is 8 bits, the color and alpha samples
    # occupy the LSB of their respective members, and the MSB of each member
    # is zero-filled.  The frequency member always occupies the full 16 bits.

    @dataclass  # was a struct
    class png_sPLT_struct:
        self.name: "png_charp" = None
        /* palette name */
        self.depth: "png_byte" = None
        /* depth of palette samples */
        self.entries: "png_sPLT_entryp" = None
        /* palette entries */
        self.nentries: "png_int_32" = None
        /* number of palette entries */
    png_sPLT_tp = png_sPLT_t FAR
    png_sPLT_tpp = png_sPLT_t FAR FAR

    # #ifdef PNG_TEXT_SUPPORTED
    # png_text holds the contents of a text/ztxt/itxt chunk in a PNG file,
    # and whether that contents is compressed or not.  The "key" field
    # points to a regular zero-terminated C string.  The "text", "lang", and
    # "lang_key" fields can be regular C strings, empty strings, or NULL pointers.
    # However, the * structure returned by png_get_text() will always contain
    # regular zero-terminated C strings (possibly empty), never NULL pointers,
    # so they can be safely used in printf() and other string-handling functions.
    @dataclass  # was a struct
    class png_text_struct:
        self.compression: "int" = None
        /* compression value:
            pass  # TODO(snake): port the rest of this
        -1: tEXt, none
        0: zTXt, deflate
        1: iTXt, none
        2: iTXt, deflate */
        self.key: "png_charp" = None
        /* keyword, 1-79 character description of "text" */
        png_charp text; /* comment, may be an empty string (ie "")
        or a None pointer */
        self.text_length: "png_size_t" = None
        /* length of the text string */
        # #ifdef PNG_iTXt_SUPPORTED
        self.itxt_length: "png_size_t" = None
        /* length of the itxt string */
        self.lang: "png_charp" = None
        /* language code, 0-79 characters
        or a None pointer */
        self.lang_key: "png_charp" = None
        /* keyword translated UTF-8 string, 0 or more
        chars or a None pointer */
        # #endif
    png_textp = png_text FAR
    png_textpp = png_text FAR FAR
    # #endif

    # Supported compression types for text in PNG files (tEXt, and zTXt).
    # The values of the PNG_TEXT_COMPRESSION_ defines should NOT be changed.
    PNG_TEXT_COMPRESSION_NONE_WR = -3
    PNG_TEXT_COMPRESSION_zTXt_WR = -2
    PNG_TEXT_COMPRESSION_NONE = -1
    PNG_TEXT_COMPRESSION_zTXt = 0
    PNG_ITXT_COMPRESSION_NONE = 1
    PNG_ITXT_COMPRESSION_zTXt = 2
    PNG_TEXT_COMPRESSION_LAST = 3 /* Not a valid value */

    # png_time is a way to hold the time in an machine independent way.
    # Two conversions are provided, both from time_t and struct tm.  There
    # is no portable way to convert to either of these structures, as far
    # as I know.  If you know of a portable way, send it to me.  As a side
    # note - PNG has always been Year 2000 compliant!
    @dataclass  # was a struct
    class png_time_struct:
        self.year: "png_uint_16" = None
        /* full year, as in, 1995 */
        self.month: "png_byte" = None
        /* month of year, 1 - 12 */
        self.day: "png_byte" = None
        /* day of month, 1 - 31 */
        self.hour: "png_byte" = None
        /* hour of day, 0 - 23 */
        self.minute: "png_byte" = None
        /* minute of hour, 0 - 59 */
        png_byte second; /* second of minute, 0 - 60 (for leap seconds) */
    png_timep = png_time FAR
    png_timepp = png_time FAR FAR

    # #if defined(PNG_UNKNOWN_CHUNKS_SUPPORTED)
    # png_unknown_chunk is a structure to hold queued chunks for which there is
    # no specific support.  The idea is that we can use this to queue
    # up private chunks for output even though the library doesn't actually
    # know about their semantics.
    @dataclass  # was a struct
    class png_unknown_chunk_t:
        self.name = [None] * 5  # was png_byte[5]
        self.data: "png_byte" = None
        self.size: "png_size_t" = None

        # libpng-using applications should NOT directly modify this byte.
        self.location: "png_byte" = None
        /* mode of operation at read time */
    png_unknown_chunk
    png_unknown_chunkp = png_unknown_chunk FAR
    png_unknown_chunkpp = png_unknown_chunk FAR FAR
    # #endif

    # png_info is a structure that holds the information in a PNG file so
    # that the application can find out the characteristics of the image.
    # If you are reading the file, this structure will tell you what is
    # in the PNG file.  If you are writing the file, fill in the information
    # you want to put into the PNG file, then call png_write_info().
    # The names chosen should be very close to the PNG specification, so
    # consult that document for information about the meaning of each field.
    #
    # With libpng < 0.95, it was only possible to directly set and read the
    # the values in the png_info_struct, which meant that the contents and
    # order of the values had to remain fixed.  With libpng 0.95 and later,
    # however, there are now functions that abstract the contents of
    # png_info_struct from the application, so this makes it easier to use
    # libpng with dynamic libraries, and even makes it possible to use
    # libraries that don't have all of the libpng ancillary chunk-handing
    # functionality.
    #
    # In any case, the order of the parameters in png_info_struct should NOT
    # be changed for as long as possible to keep compatibility with applications
    # that use the old direct-access method with png_info_struct.
    #
    # The following members may have allocated storage attached that should be
    # cleaned up before the structure is discarded: palette, trans, text,
    # pcal_purpose, pcal_units, pcal_params, hist, iccp_name, iccp_profile,
    # splt_palettes, scal_unit, row_pointers, and unknowns.   By default, these
    # are automatically freed when the info structure is deallocated, if they were
    # allocated internally by libpng.  This behavior can be changed by means
    # of the png_data_freer() function.
    #
    # More allocation details: all the chunk-reading functions that
    # change these members go through the corresponding png_set_*
    # functions.  A function to clear these members is available: see
    # png_free_data().  The png_set_* functions do not depend on being
    # able to point info structure members to any of the storage they are
    # passed (they make their own copies), EXCEPT that the png_set_text
    # functions use the same storage passed to them in the text_ptr or
    # itxt_ptr structure argument, and the png_set_rows and png_set_unknowns
    # functions do not make their own copies.
    @dataclass  # was a struct
    class png_info_struct:
        # the following are necessary for every PNG file
        png_uint_32 width; /* width of image in pixels (from IHDR) */
        png_uint_32 height; /* height of image in pixels (from IHDR) */
        png_uint_32 valid; /* valid chunk data (see PNG_INFO_ below) */
        self.rowbytes: "png_uint_32" = None
        /* bytes needed to hold an untransformed row */
        png_colorp palette; /* array of color values (valid & PNG_INFO_PLTE) */
        png_uint_16 num_palette; /* number of color entries in "palette" (PLTE) */
        png_uint_16 num_trans; /* number of transparent palette color (tRNS) */
        png_byte bit_depth; /* 1, 2, 4, 8, or 16 bits/channel (from IHDR) */
        png_byte color_type; /* see PNG_COLOR_TYPE_ below (from IHDR) */
        # The following three should have been named *_method not *_type
        png_byte compression_type; /* must be PNG_COMPRESSION_TYPE_BASE (IHDR) */
        png_byte filter_type; /* must be PNG_FILTER_TYPE_BASE (from IHDR) */
        self.interlace_type: "png_byte" = None
        /* One of PNG_INTERLACE_NONE, PNG_INTERLACE_ADAM7 */

        # The following is informational only on read, and not used on writes.
        png_byte channels; /* number of data channels per pixel (1, 2, 3, 4)*/
        self.pixel_depth: "png_byte" = None
        /* number of bits per pixel */
        self.spare_byte: "png_byte" = None
        /* to align the data, and for future use */
        self.signature = [None] * 8  # was png_byte[8]
        /* magic bytes read by libpng from start of file */

        # The rest of the data is optional.  If you are reading, check the
        # valid field to see if the information in these are valid.  If you
        # are writing, set the valid field to those chunks you want written,
        # and initialize the appropriate fields below.

        # #if defined(PNG_gAMA_SUPPORTED) && defined(PNG_FLOATING_POINT_SUPPORTED)
        # The gAMA chunk describes the gamma characteristics of the system
        # on which the image was created, normally in the range [1.0, 2.5].
        # Data is valid if (valid & PNG_INFO_gAMA) is non-zero.
        float gamma; /* gamma value of image, if (valid & PNG_INFO_gAMA) */
        # #endif

        # #if defined(PNG_sRGB_SUPPORTED)
        # GR-P, 0.96a
        # Data valid if (valid & PNG_INFO_sRGB) non-zero.
        self.srgb_intent: "png_byte" = None
        /* sRGB rendering intent [0, 1, 2, or 3] */
        # #endif

        # #if defined(PNG_TEXT_SUPPORTED)
        # The tEXt, and zTXt chunks contain human-readable textual data in
        # uncompressed, compressed, and optionally compressed forms, respectively.
        # The data in "text" is an array of pointers to uncompressed,
        # null-terminated C strings. Each chunk has a keyword that describes the
        # textual data contained in that chunk.  Keywords are not required to be
        # unique, and the text string may be empty.  Any number of text chunks may
        # be in an image.
        self.num_text: "int" = None
        /* number of comments read/to write */
        self.max_text: "int" = None
        /* current size of text array */
        self.text: "png_textp" = None
        /* array of comments read/to write */
        # #endif /* PNG_TEXT_SUPPORTED */

        # #if defined(PNG_tIME_SUPPORTED)
        # The tIME chunk holds the last time the displayed image data was
        # modified.  See the png_time struct for the contents of this struct.
        self.mod_time: "png_time" = None
        # #endif

        # #if defined(PNG_sBIT_SUPPORTED)
        # The sBIT chunk specifies the number of significant high-order bits
        # in the pixel data.  Values are in the range [1, bit_depth], and are
        # only specified for the channels in the pixel data.  The contents of
        # the low-order bits is not specified.  Data is valid if
        # (valid & PNG_INFO_sBIT) is non-zero.
        self.sig_bit: "png_color_8" = None
        /* significant bits in color channels */
        # #endif

        # #if defined(PNG_tRNS_SUPPORTED) || defined(PNG_READ_EXPAND_SUPPORTED) || \
        def defined(self, arg1):
            # The tRNS chunk supplies transparency data for paletted images and
            # other image types that don't need a full alpha channel.  There are
            # "num_trans" transparency values for a paletted image, stored in the
            # same order as the palette colors, starting from index 0.  Values
            # for the data are in the range [0, 255], ranging from fully transparent
            # to fully opaque, respectively.  For non-paletted images, there is a
            # single color specified that should be treated as fully transparent.
            # Data is valid if (valid & PNG_INFO_tRNS) is non-zero.
            self.trans: "png_bytep" = None
            /* transparent values for paletted image */
        self.trans_values: "png_color_16" = None
        /* transparent color for non-palette image */
        # #endif

        # #if defined(PNG_bKGD_SUPPORTED) || defined(PNG_READ_BACKGROUND_SUPPORTED)
        # The bKGD chunk gives the suggested image background color if the
        # display program does not have its own background color and the image
        # is needs to composited onto a background before display.  The colors
        # in "background" are normally in the same color space/depth as the
        # pixel data.  Data is valid if (valid & PNG_INFO_bKGD) is non-zero.
        self.background: "png_color_16" = None
        # #endif

        # #if defined(PNG_oFFs_SUPPORTED)
        # The oFFs chunk gives the offset in "offset_unit_type" units rightwards
        # and downwards from the top-left corner of the display, page, or other
        # application-specific co-ordinate space.  See the PNG_OFFSET_ defines
        # below for the unit types.  Valid if (valid & PNG_INFO_oFFs) non-zero.
        self.x_offset: "png_int_32" = None
        /* x offset on page */
        self.y_offset: "png_int_32" = None
        /* y offset on page */
        self.offset_unit_type: "png_byte" = None
        /* offset units type */
        # #endif

        # #if defined(PNG_pHYs_SUPPORTED)
        # The pHYs chunk gives the physical pixel density of the image for
        # display or printing in "phys_unit_type" units (see PNG_RESOLUTION_
        # defines below).  Data is valid if (valid & PNG_INFO_pHYs) is non-zero.
        self.x_pixels_per_unit: "png_uint_32" = None
        /* horizontal pixel density */
        self.y_pixels_per_unit: "png_uint_32" = None
        /* vertical pixel density */
        png_byte phys_unit_type; /* resolution type (see PNG_RESOLUTION_ below) */
        # #endif

        # #if defined(PNG_hIST_SUPPORTED)
        # The hIST chunk contains the relative frequency or importance of the
        # various palette entries, so that a viewer can intelligently select a
        # reduced-color palette, if required.  Data is an array of "num_palette"
        # values in the range [0,65535]. Data valid if (valid & PNG_INFO_hIST)
        # is non-zero.
        self.hist: "png_uint_16p" = None
        # #endif

        # #ifdef PNG_cHRM_SUPPORTED
        # The cHRM chunk describes the CIE color characteristics of the monitor
        # on which the PNG was created.  This data allows the viewer to do gamut
        # mapping of the input image to ensure that the viewer sees the same
        # colors in the image as the creator.  Values are in the range
        # [0.0, 0.8].  Data valid if (valid & PNG_INFO_cHRM) non-zero.
        # #ifdef PNG_FLOATING_POINT_SUPPORTED
        self.x_white: "float" = None
        self.y_white: "float" = None
        self.x_red: "float" = None
        self.y_red: "float" = None
        self.x_green: "float" = None
        self.y_green: "float" = None
        self.x_blue: "float" = None
        self.y_blue: "float" = None
        # #endif
        # #endif

        # #if defined(PNG_pCAL_SUPPORTED)
        # The pCAL chunk describes a transformation between the stored pixel
        # values and original physical data values used to create the image.
        # The integer range [0, 2^bit_depth - 1] maps to the floating-point
        # range given by [pcal_X0, pcal_X1], and are further transformed by a
        # (possibly non-linear) transformation function given by "pcal_type"
        # and "pcal_params" into "pcal_units".  Please see the PNG_EQUATION_
        # defines below, and the PNG-Group's PNG extensions document for a
        # complete description of the transformations and how they should be
        # implemented, and for a description of the ASCII parameter strings.
        # Data values are valid if (valid & PNG_INFO_pCAL) non-zero.
        self.pcal_purpose: "png_charp" = None
        /* pCAL chunk description string */
        self.pcal_X0: "png_int_32" = None
        /* minimum value */
        self.pcal_X1: "png_int_32" = None
        /* maximum value */
        self.pcal_units: "png_charp" = None
        /* Latin-1 string giving physical units */
        self.pcal_params: "png_charpp" = None
        /* ASCII strings containing parameter values */
        png_byte pcal_type; /* equation type (see PNG_EQUATION_ below) */
        self.pcal_nparams: "png_byte" = None
        /* number of parameters given in pcal_params */
        # #endif

        # New members added in libpng-1.0.6
        # #ifdef PNG_FREE_ME_SUPPORTED
        self.free_me: "png_uint_32" = None
        /* flags items libpng is responsible for freeing */
        # #endif

        # #if defined(PNG_UNKNOWN_CHUNKS_SUPPORTED)
        # storage for unknown chunks that the library doesn't recognize.
        self.unknown_chunks: "png_unknown_chunkp" = None
        self.unknown_chunks_num: "png_size_t" = None
        # #endif

        # #if defined(PNG_iCCP_SUPPORTED)
        # iCCP chunk data.
        self.iccp_name: "png_charp" = None
        /* profile name */
        self.iccp_profile: "png_charp" = None
        /* International Color Consortium profile data */
        # Note to maintainer: should be png_bytep
        self.iccp_proflen: "png_uint_32" = None
        /* ICC profile data length */
        self.iccp_compression: "png_byte" = None
        /* Always zero */
        # #endif

        # #if defined(PNG_sPLT_SUPPORTED)
        # data on sPLT chunks (there may be more than one).
        self.splt_palettes: "png_sPLT_tp" = None
        self.splt_palettes_num: "png_uint_32" = None
        # #endif

        # #if defined(PNG_sCAL_SUPPORTED)
        # The sCAL chunk describes the actual physical dimensions of the
        # subject matter of the graphic.  The chunk contains a unit specification
        # a byte value, and two ASCII strings representing floating-point
        # values.  The values are width and height corresponsing to one pixel
        # in the image.  This external representation is converted to double
        # here.  Data values are valid if (valid & PNG_INFO_sCAL) is non-zero.
        self.scal_unit: "png_byte" = None
        /* unit of physical scale */
        # #ifdef PNG_FLOATING_POINT_SUPPORTED
        self.scal_pixel_width: "double" = None
        /* width of one pixel */
        self.scal_pixel_height: "double" = None
        /* height of one pixel */
        # #endif
        # #ifdef PNG_FIXED_POINT_SUPPORTED
        self.scal_s_width: "png_charp" = None
        /* string containing height */
        self.scal_s_height: "png_charp" = None
        /* string containing width */
        # #endif
        # #endif

        # #if defined(PNG_INFO_IMAGE_SUPPORTED)
        # Memory has been allocated if (valid & PNG_ALLOCATED_INFO_ROWS) non-zero
        # Data valid if (valid & PNG_INFO_IDAT) non-zero
        self.row_pointers: "png_bytepp" = None
        /* the image bits */
        # #endif

        # #if defined(PNG_FIXED_POINT_SUPPORTED) && defined(PNG_gAMA_SUPPORTED)
        png_fixed_point int_gamma; /* gamma of image, if (valid & PNG_INFO_gAMA) */
        # #endif

        # #if defined(PNG_cHRM_SUPPORTED) && defined(PNG_FIXED_POINT_SUPPORTED)
        self.int_x_white: "png_fixed_point" = None
        self.int_y_white: "png_fixed_point" = None
        self.int_x_red: "png_fixed_point" = None
        self.int_y_red: "png_fixed_point" = None
        self.int_x_green: "png_fixed_point" = None
        self.int_y_green: "png_fixed_point" = None
        self.int_x_blue: "png_fixed_point" = None
        self.int_y_blue: "png_fixed_point" = None
        # #endif


    png_infop = png_info FAR
    png_infopp = png_info FAR FAR

    # Maximum positive integer used in PNG is (2^31)-1
    PNG_MAX_UINT = ((png_uint_32)0x7fffffff)

    # These describe the color_type field in png_info.
    # color type masks
    PNG_COLOR_MASK_PALETTE = 1
    PNG_COLOR_MASK_COLOR = 2
    PNG_COLOR_MASK_ALPHA = 4

    # color types.  Note that not all combinations are legal
    PNG_COLOR_TYPE_GRAY = 0
    PNG_COLOR_TYPE_PALETTE = (PNG_COLOR_MASK_COLOR | PNG_COLOR_MASK_PALETTE)
    PNG_COLOR_TYPE_RGB = (PNG_COLOR_MASK_COLOR)
    PNG_COLOR_TYPE_RGB_ALPHA = (PNG_COLOR_MASK_COLOR | PNG_COLOR_MASK_ALPHA)
    PNG_COLOR_TYPE_GRAY_ALPHA = (PNG_COLOR_MASK_ALPHA)
    # aliases
    PNG_COLOR_TYPE_RGBA = PNG_COLOR_TYPE_RGB_ALPHA
    PNG_COLOR_TYPE_GA = PNG_COLOR_TYPE_GRAY_ALPHA

    # This is for compression type. PNG 1.0-1.2 only define the single type.
    PNG_COMPRESSION_TYPE_BASE = 0 /* Deflate method 8, 32K window */
    PNG_COMPRESSION_TYPE_DEFAULT = PNG_COMPRESSION_TYPE_BASE

    # This is for filter type. PNG 1.0-1.2 only define the single type.
    PNG_FILTER_TYPE_BASE = 0 /* Single row per-byte filtering */
    PNG_INTRAPIXEL_DIFFERENCING = 64 /* Used only in MNG datastreams */
    PNG_FILTER_TYPE_DEFAULT = PNG_FILTER_TYPE_BASE

    # These are for the interlacing type.  These values should NOT be changed.
    PNG_INTERLACE_NONE = 0 /* Non-interlaced image */
    PNG_INTERLACE_ADAM7 = 1 /* Adam7 interlacing */
    PNG_INTERLACE_LAST = 2 /* Not a valid value */

    # These are for the oFFs chunk.  These values should NOT be changed.
    PNG_OFFSET_PIXEL = 0 /* Offset in pixels */
    PNG_OFFSET_MICROMETER = 1 /* Offset in micrometers (1/10^6 meter) */
    PNG_OFFSET_LAST = 2 /* Not a valid value */

    # These are for the pCAL chunk.  These values should NOT be changed.
    PNG_EQUATION_LINEAR = 0 /* Linear transformation */
    PNG_EQUATION_BASE_E = 1 /* Exponential base e transform */
    PNG_EQUATION_ARBITRARY = 2 /* Arbitrary base exponential transform */
    PNG_EQUATION_HYPERBOLIC = 3 /* Hyperbolic sine transformation */
    PNG_EQUATION_LAST = 4 /* Not a valid value */

    # These are for the sCAL chunk.  These values should NOT be changed.
    PNG_SCALE_UNKNOWN = 0 /* unknown unit (image scale) */
    PNG_SCALE_METER = 1 /* meters per pixel */
    PNG_SCALE_RADIAN = 2 /* radians per pixel */
    PNG_SCALE_LAST = 3 /* Not a valid value */

    # These are for the pHYs chunk.  These values should NOT be changed.
    PNG_RESOLUTION_UNKNOWN = 0 /* pixels/unknown unit (aspect ratio) */
    PNG_RESOLUTION_METER = 1 /* pixels/meter */
    PNG_RESOLUTION_LAST = 2 /* Not a valid value */

    # These are for the sRGB chunk.  These values should NOT be changed.
    PNG_sRGB_INTENT_PERCEPTUAL = 0
    PNG_sRGB_INTENT_RELATIVE = 1
    PNG_sRGB_INTENT_SATURATION = 2
    PNG_sRGB_INTENT_ABSOLUTE = 3
    PNG_sRGB_INTENT_LAST = 4 /* Not a valid value */

    # This is for text chunks
    PNG_KEYWORD_MAX_LENGTH = 79

    # Maximum number of entries in PLTE/sPLT/tRNS arrays
    PNG_MAX_PALETTE_LENGTH = 256

    # These determine if an ancillary chunk's data has been successfully read
    # from the PNG header, or if the application has filled in the corresponding
    # data in the info_struct to be written into the output file.  The values
    # of the PNG_INFO_<chunk> defines should NOT be changed.
    PNG_INFO_gAMA = 0x0001
    PNG_INFO_sBIT = 0x0002
    PNG_INFO_cHRM = 0x0004
    PNG_INFO_PLTE = 0x0008
    PNG_INFO_tRNS = 0x0010
    PNG_INFO_bKGD = 0x0020
    PNG_INFO_hIST = 0x0040
    PNG_INFO_pHYs = 0x0080
    PNG_INFO_oFFs = 0x0100
    PNG_INFO_tIME = 0x0200
    PNG_INFO_pCAL = 0x0400
    PNG_INFO_sRGB = 0x0800 /* GR-P, 0.96a */
    PNG_INFO_iCCP = 0x1000 /* ESR, 1.0.6 */
    PNG_INFO_sPLT = 0x2000 /* ESR, 1.0.6 */
    PNG_INFO_sCAL = 0x4000 /* ESR, 1.0.6 */
    PNG_INFO_IDAT = 0x8000 /* ESR, 1.0.6 */

    # This is used for the transformation routines, as some of them
    # change these values for the row.  It also should enable using
    # the routines for other purposes.
    @dataclass  # was a struct
    class png_row_info_struct:
        self.width: "png_uint_32" = None
        /* width of row */
        self.rowbytes: "png_uint_32" = None
        /* number of bytes in row */
        self.color_type: "png_byte" = None
        /* color type of row */
        self.bit_depth: "png_byte" = None
        /* bit depth of row */
        png_byte channels; /* number of channels (1, 2, 3, or 4) */
        png_byte pixel_depth; /* bits per pixel (depth * channels) */

    png_row_infop = png_row_info FAR
    png_row_infopp = png_row_info FAR FAR

    # These are the function types for the I/O functions and for the functions
    # that allow the user to override the default I/O functions with his or her
    # own.  The png_error_ptr type should match that of user-supplied warning
    # and error functions, while the png_rw_ptr type should match that of the
    # user read/write data functions.
    png_struct = struct png_struct_def
    png_structp = png_struct FAR

    # typedef void (PNGAPI *png_error_ptr) PNGARG((png_structp, png_const_charp))
    # typedef void (PNGAPI *png_rw_ptr) PNGARG((png_structp, png_bytep, png_size_t))
    # typedef void (PNGAPI *png_flush_ptr) PNGARG((png_structp))
    # typedef void (PNGAPI *png_read_status_ptr) PNGARG((png_structp, png_uint_32, int))
    # typedef void (PNGAPI *png_write_status_ptr) PNGARG((png_structp, png_uint_32, int))

    # #ifdef PNG_PROGRESSIVE_READ_SUPPORTED
    # typedef void (PNGAPI *png_progressive_info_ptr) PNGARG((png_structp, png_infop))
    # typedef void (PNGAPI *png_progressive_end_ptr) PNGARG((png_structp, png_infop))
    # typedef void (PNGAPI *png_progressive_row_ptr) PNGARG((png_structp, png_bytep, png_uint_32, int))
    # #endif

    # #if defined(PNG_READ_USER_TRANSFORM_SUPPORTED) || \
    defined(PNG_WRITE_USER_TRANSFORM_SUPPORTED) or \
    defined(PNG_LEGACY_SUPPORTED)
    # typedef void (PNGAPI *png_user_transform_ptr) PNGARG((png_structp, png_row_infop, png_bytep))
    # #endif

    # #if defined(PNG_USER_CHUNKS_SUPPORTED)
    # typedef int (PNGAPI *png_user_chunk_ptr) PNGARG((png_structp, png_unknown_chunkp))
    # #endif
    # #if defined(PNG_UNKNOWN_CHUNKS_SUPPORTED)
    # typedef void (PNGAPI *png_unknown_chunk_ptr) PNGARG((png_structp))
    # #endif

    # Transform masks for the high-level interface
    PNG_TRANSFORM_IDENTITY = 0x0000 /* read and write */
    PNG_TRANSFORM_STRIP_16 = 0x0001 /* read only */
    PNG_TRANSFORM_STRIP_ALPHA = 0x0002 /* read only */
    PNG_TRANSFORM_PACKING = 0x0004 /* read and write */
    PNG_TRANSFORM_PACKSWAP = 0x0008 /* read and write */
    PNG_TRANSFORM_EXPAND = 0x0010 /* read only */
    PNG_TRANSFORM_INVERT_MONO = 0x0020 /* read and write */
    PNG_TRANSFORM_SHIFT = 0x0040 /* read and write */
    PNG_TRANSFORM_BGR = 0x0080 /* read and write */
    PNG_TRANSFORM_SWAP_ALPHA = 0x0100 /* read and write */
    PNG_TRANSFORM_SWAP_ENDIAN = 0x0200 /* read and write */
    PNG_TRANSFORM_INVERT_ALPHA = 0x0400 /* read and write */
    PNG_TRANSFORM_STRIP_FILLER = 0x0800 /* WRITE only */

    # Flags for MNG supported features
    PNG_FLAG_MNG_EMPTY_PLTE = 0x01
    PNG_FLAG_MNG_FILTER_64 = 0x04
    PNG_ALL_MNG_FEATURES = 0x05

    # typedef png_voidp (*png_malloc_ptr) PNGARG((png_structp, png_size_t))
    # typedef void (*png_free_ptr) PNGARG((png_structp, png_voidp))

    # The structure that holds the information to read and write PNG files.
    # The only people who need to care about what is inside of this are the
    # people who will be modifying the library for their own special needs.
    # It should NOT be accessed directly by an application, except to store
    # the jmp_buf.

    @dataclass  # was a struct
    class png_struct_def:
        # #ifdef PNG_SETJMP_SUPPORTED
        self.jmpbuf: "jmp_buf" = None
        /* used in png_error */
        # #endif
        self.error_fn: "png_error_ptr" = None
        /* function for printing errors and aborting */
        self.warning_fn: "png_error_ptr" = None
        /* function for printing warnings */
        self.error_ptr: "png_voidp" = None
        /* user supplied struct for error functions */
        self.write_data_fn: "png_rw_ptr" = None
        /* function for writing output data */
        self.read_data_fn: "png_rw_ptr" = None
        /* function for reading input data */
        self.io_ptr: "png_voidp" = None
        /* ptr to application struct for I/O functions*/

        # #if defined(PNG_READ_USER_TRANSFORM_SUPPORTED)
        self.read_user_transform_fn: "png_user_transform_ptr" = None
        /* user read transform */
        # #endif

        # #if defined(PNG_WRITE_USER_TRANSFORM_SUPPORTED)
        self.write_user_transform_fn: "png_user_transform_ptr" = None
        /* user write transform */
        # #endif

        # These were added in libpng-1.0.2
        # #if defined(PNG_USER_TRANSFORM_PTR_SUPPORTED)
        # #if defined(PNG_READ_USER_TRANSFORM_SUPPORTED) || \
        def defined(self, arg1):
            self.user_transform_ptr: "png_voidp" = None
            /* user supplied struct for user transform */
        self.user_transform_depth: "png_byte" = None
        /* bit depth of user transformed pixels */
        self.user_transform_channels: "png_byte" = None
        /* channels in user transformed pixels */
        # #endif
        # #endif

        self.mode: "png_uint_32" = None
        /* tells us where we are in the PNG file */
        self.flags: "png_uint_32" = None
        /* flags indicating various things to libpng */
        self.transformations: "png_uint_32" = None
        /* which transformations to perform */

        z_stream zstream; /* pointer to decompression structure (below) */
        self.zbuf: "png_bytep" = None
        /* buffer for zlib */
        self.zbuf_size: "png_size_t" = None
        /* size of zbuf */
        self.zlib_level: "int" = None
        /* holds zlib compression level */
        self.zlib_method: "int" = None
        /* holds zlib compression method */
        self.zlib_window_bits: "int" = None
        /* holds zlib compression window bits */
        self.zlib_mem_level: "int" = None
        /* holds zlib compression memory level */
        self.zlib_strategy: "int" = None
        /* holds zlib compression strategy */

        self.width: "png_uint_32" = None
        /* width of image in pixels */
        self.height: "png_uint_32" = None
        /* height of image in pixels */
        self.num_rows: "png_uint_32" = None
        /* number of rows in current pass */
        self.usr_width: "png_uint_32" = None
        /* width of row at start of write */
        self.rowbytes: "png_uint_32" = None
        /* size of row in bytes */
        self.irowbytes: "png_uint_32" = None
        /* size of current interlaced row in bytes */
        self.iwidth: "png_uint_32" = None
        /* width of current interlaced row in pixels */
        self.row_number: "png_uint_32" = None
        /* current row in interlace pass */
        png_bytep prev_row; /* buffer to save previous row */
        png_bytep row_buf; /* buffer to save current row */
        self.sub_row: "png_bytep" = None
        /* buffer to save "sub" row when filtering */
        self.up_row: "png_bytep" = None
        /* buffer to save "up" row when filtering */
        self.avg_row: "png_bytep" = None
        /* buffer to save "avg" row when filtering */
        self.paeth_row: "png_bytep" = None
        /* buffer to save "Paeth" row when filtering */
        self.row_info: "png_row_info" = None
        /* used for transformation routines */

        self.idat_size: "png_uint_32" = None
        /* current IDAT size for read */
        self.crc: "png_uint_32" = None
        /* current chunk CRC value */
        self.palette: "png_colorp" = None
        /* palette from the input file */
        self.num_palette: "png_uint_16" = None
        /* number of color entries in palette */
        self.num_trans: "png_uint_16" = None
        /* number of transparency values */
        self.chunk_name = [None] * 5  # was png_byte[5]
        /* null-terminated name of current chunk */
        png_byte compression; /* file compression type (always 0) */
        png_byte filter; /* file filter type (always 0) */
        self.interlaced: "png_byte" = None
        /* PNG_INTERLACE_NONE, PNG_INTERLACE_ADAM7 */
        png_byte pass; /* current interlace pass (0 - 6) */
        png_byte do_filter; /* row filter flags (see PNG_FILTER_ below ) */
        self.color_type: "png_byte" = None
        /* color type of file */
        self.bit_depth: "png_byte" = None
        /* bit depth of file */
        self.usr_bit_depth: "png_byte" = None
        /* bit depth of users row */
        self.pixel_depth: "png_byte" = None
        /* number of bits per pixel */
        self.channels: "png_byte" = None
        /* number of channels in file */
        self.usr_channels: "png_byte" = None
        /* channels at start of write */
        self.sig_bytes: "png_byte" = None
        /* magic bytes read/written from start of file */

        # #if defined(PNG_READ_FILLER_SUPPORTED) || defined(PNG_WRITE_FILLER_SUPPORTED)
        # #ifdef PNG_LEGACY_SUPPORTED
        self.filler: "png_byte" = None
        /* filler byte for pixel expansion */
        # #else
        self.filler: "png_uint_16" = None
        /* filler bytes for pixel expansion */
        # #endif
        # #endif

        # #if defined(PNG_bKGD_SUPPORTED)
        self.background_gamma_type: "png_byte" = None
        # #ifdef PNG_FLOATING_POINT_SUPPORTED
        self.background_gamma: "float" = None
        # #endif
        self.background: "png_color_16" = None
        /* background color in screen gamma space */
        # #if defined(PNG_READ_GAMMA_SUPPORTED)
        self.background_1: "png_color_16" = None
        /* background normalized to gamma 1.0 */
        # #endif /* PNG_READ_GAMMA && PNG_bKGD_SUPPORTED */
        # #endif /* PNG_bKGD_SUPPORTED */

        # #if defined(PNG_WRITE_FLUSH_SUPPORTED)
        self.output_flush_fn: "png_flush_ptr" = None
        /* Function for flushing output */
        self.flush_dist: "png_uint_32" = None
        /* how many rows apart to flush, 0 - no flush */
        self.flush_rows: "png_uint_32" = None
        /* number of rows written since last flush */
        # #endif

        # #if defined(PNG_READ_GAMMA_SUPPORTED) || defined(PNG_READ_BACKGROUND_SUPPORTED)
        self.gamma_shift: "int" = None
        /* number of "insignificant" bits 16-bit gamma */
        # #ifdef PNG_FLOATING_POINT_SUPPORTED
        self.gamma: "float" = None
        /* file gamma value */
        float screen_gamma; /* screen gamma value (display_exponent) */
        # #endif
        # #endif

        # #if defined(PNG_READ_GAMMA_SUPPORTED) || defined(PNG_READ_BACKGROUND_SUPPORTED)
        self.gamma_table: "png_bytep" = None
        /* gamma table for 8-bit depth files */
        self.gamma_from_1: "png_bytep" = None
        /* converts from 1.0 to screen */
        self.gamma_to_1: "png_bytep" = None
        /* converts from file to 1.0 */
        self.gamma_16_table: "png_uint_16pp" = None
        /* gamma table for 16-bit depth files */
        self.gamma_16_from_1: "png_uint_16pp" = None
        /* converts from 1.0 to screen */
        self.gamma_16_to_1: "png_uint_16pp" = None
        /* converts from file to 1.0 */
        # #endif

        # #if defined(PNG_READ_GAMMA_SUPPORTED) || defined(PNG_sBIT_SUPPORTED)
        self.sig_bit: "png_color_8" = None
        /* significant bits in each available channel */
        # #endif

        # #if defined(PNG_READ_SHIFT_SUPPORTED) || defined(PNG_WRITE_SHIFT_SUPPORTED)
        self.shift: "png_color_8" = None
        /* shift for significant bit tranformation */
        # #endif

        # #if defined(PNG_tRNS_SUPPORTED) || defined(PNG_READ_BACKGROUND_SUPPORTED) \
        or defined(PNG_READ_EXPAND_SUPPORTED) or defined(PNG_READ_BACKGROUND_SUPPORTED)
        self.trans: "png_bytep" = None
        /* transparency values for paletted files */
        self.trans_values: "png_color_16" = None
        /* transparency values for non-paletted files */
        # #endif

        self.read_row_fn: "png_read_status_ptr" = None
        /* called after each row is decoded */
        self.write_row_fn: "png_write_status_ptr" = None
        /* called after each row is encoded */
        # #ifdef PNG_PROGRESSIVE_READ_SUPPORTED
        self.info_fn: "png_progressive_info_ptr" = None
        /* called after header data fully read */
        self.row_fn: "png_progressive_row_ptr" = None
        /* called after each prog. row is decoded */
        self.end_fn: "png_progressive_end_ptr" = None
        /* called after image is complete */
        self.save_buffer_ptr: "png_bytep" = None
        /* current location in save_buffer */
        self.save_buffer: "png_bytep" = None
        /* buffer for previously read data */
        self.current_buffer_ptr: "png_bytep" = None
        /* current location in current_buffer */
        self.current_buffer: "png_bytep" = None
        /* buffer for recently used data */
        self.push_length: "png_uint_32" = None
        /* size of current input chunk */
        self.skip_length: "png_uint_32" = None
        /* bytes to skip in input data */
        self.save_buffer_size: "png_size_t" = None
        /* amount of data now in save_buffer */
        self.save_buffer_max: "png_size_t" = None
        /* total size of save_buffer */
        self.buffer_size: "png_size_t" = None
        /* total amount of available input data */
        self.current_buffer_size: "png_size_t" = None
        /* amount of data now in current_buffer */
        self.process_mode: "int" = None
        /* what push library is currently doing */
        self.cur_palette: "int" = None
        /* current push library palette index */

        # #if defined(PNG_TEXT_SUPPORTED)
        self.current_text_size: "png_size_t" = None
        /* current size of text input data */
        self.current_text_left: "png_size_t" = None
        /* how much text left to read in input */
        self.current_text: "png_charp" = None
        /* current text chunk buffer */
        self.current_text_ptr: "png_charp" = None
        /* current location in current_text */
        # #endif /* PNG_PROGRESSIVE_READ_SUPPORTED && PNG_TEXT_SUPPORTED */

        # #endif /* PNG_PROGRESSIVE_READ_SUPPORTED */

        # #if defined(__TURBOC__) && !defined(_Windows) && !defined(__FLAT__)
        # for the Borland special 64K segment handler
        self.offset_table_ptr: "png_bytepp" = None
        self.offset_table: "png_bytep" = None
        self.offset_table_number: "png_uint_16" = None
        self.offset_table_count: "png_uint_16" = None
        self.offset_table_count_free: "png_uint_16" = None
        # #endif

        # #if defined(PNG_READ_DITHER_SUPPORTED)
        self.palette_lookup: "png_bytep" = None
        /* lookup table for dithering */
        self.dither_index: "png_bytep" = None
        /* index translation for palette files */
        # #endif

        # #if defined(PNG_READ_DITHER_SUPPORTED) || defined(PNG_hIST_SUPPORTED)
        self.hist: "png_uint_16p" = None
        /* histogram */
        # #endif

        # #if defined(PNG_WRITE_WEIGHTED_FILTER_SUPPORTED)
        self.heuristic_method: "png_byte" = None
        /* heuristic for row filter selection */
        self.num_prev_filters: "png_byte" = None
        /* number of weights for previous rows */
        png_bytep prev_filters; /* filter typeof previous row(s) */
        png_uint_16p filter_weights; /* weightfor previous line(s) */
        png_uint_16p inv_filter_weights; /* 1/weightfor previous line(s) */
        self.filter_costs: "png_uint_16p" = None
        /* relative filter calculation cost */
        self.inv_filter_costs: "png_uint_16p" = None
        /* 1/relative filter calculation cost */
        # #endif

        # #if defined(PNG_TIME_RFC1123_SUPPORTED)
        self.time_buffer: "png_charp" = None
        /* String to hold RFC 1123 time text */
        # #endif

        # New members added in libpng-1.0.6

        # #ifdef PNG_FREE_ME_SUPPORTED
        self.free_me: "png_uint_32" = None
        /* flags items libpng is responsible for freeing */
        # #endif

        # #if defined(PNG_USER_CHUNKS_SUPPORTED)
        self.user_chunk_ptr: "png_voidp" = None
        self.read_user_chunk_fn: "png_user_chunk_ptr" = None
        /* user read chunk handler */
        # #endif

        # #if defined(PNG_UNKNOWN_CHUNKS_SUPPORTED)
        self.num_chunk_list: "int" = None
        self.chunk_list: "png_bytep" = None
        # #endif

        # New members added in libpng-1.0.3
        # #if defined(PNG_READ_RGB_TO_GRAY_SUPPORTED)
        self.rgb_to_gray_status: "png_byte" = None
        # These were changed from png_byte in libpng-1.0.6
        self.rgb_to_gray_red_coeff: "png_uint_16" = None
        self.rgb_to_gray_green_coeff: "png_uint_16" = None
        self.rgb_to_gray_blue_coeff: "png_uint_16" = None
        # #endif

        # New member added in libpng-1.0.4 (renamed in 1.0.9)
        # #if defined(PNG_MNG_FEATURES_SUPPORTED) || \
        defined(PNG_READ_EMPTY_PLTE_SUPPORTED) or \
        def defined(self, arg1):
            # changed from png_byte to png_uint_32 at version 1.2.0
            self.mng_features_permitted: "png_byte" = None
        # #endif

        # New member added in libpng-1.0.7
        # #if defined(PNG_READ_GAMMA_SUPPORTED) || defined(PNG_READ_BACKGROUND_SUPPORTED)
        self.int_gamma: "png_fixed_point" = None
        # #endif

        # New member added in libpng-1.0.9, ifdef'ed out in 1.0.12, enabled in 1.2.0
        # #if defined(PNG_MNG_FEATURES_SUPPORTED)
        self.filter_type: "png_byte" = None
        # #endif

        # #if defined(PNG_DEBUG) && defined(PNG_USE_PNGGCCRD)
        # New member added in libpng-1.0.10, ifdef'ed out in 1.2.0
        self.row_buf_size: "png_uint_32" = None
        # #endif

        # New members added in libpng-1.2.0
        # #if defined(PNG_ASSEMBLER_CODE_SUPPORTED)
        self.mmx_bitdepth_threshold: "png_byte" = None
        self.mmx_rowbytes_threshold: "png_uint_32" = None
        self.asm_flags: "png_uint_32" = None
        # #endif

        # New members added in libpng-1.0.2 but first enabled by default in 1.2.0
        # #ifdef PNG_USER_MEM_SUPPORTED
        self.mem_ptr: "png_voidp" = None
        /* user supplied struct for mem functions */
        self.malloc_fn: "png_malloc_ptr" = None
        /* function for allocating memory */
        self.free_fn: "png_free_ptr" = None
        /* function for freeing memory */
        # #endif



    # This prevents a compiler error in png_get_copyright() in png.c if png.c
    # and png.h are both at version 1.0.12
    version_1_0_12 = png_structp

    png_structpp = png_struct FAR FAR

    # Here are the function definitions most commonly used.  This is not
    # the place to find out how to use libpng.  See libpng.txt for the
    # full explanation, see example.c for the summary.  This just provides
    # a simple one line description of the use of each function.

    # Returns the version number of the library
    extern PNG_EXPORT(png_uint_32,png_access_version_number) PNGARG((void))

    # Tell lib we have already handled the first <num_bytes> magic bytes.
    # Handling more than 8 bytes from the beginning of the file is an error.
    extern PNG_EXPORT(void,png_set_sig_bytes) PNGARG((png_structp png_ptr, int num_bytes))

    # Check sig[start] through sig[start + num_to_check - 1] to see if it's a
    # PNG file.  Returns zero if the supplied bytes match the 8-byte PNG
    # signature, and non-zero otherwise.  Having num_to_check == 0 or
    # start > 7 will always fail (ie return non-zero).
    extern PNG_EXPORT(int,png_sig_cmp) PNGARG((png_bytep sig, png_size_t start, png_size_t num_to_check))

    # Simple signature checking function.  This is the same as calling
    # png_check_sig(sig, n) := !png_sig_cmp(sig, 0, n).
    extern PNG_EXPORT(int,png_check_sig) PNGARG((png_bytep sig, int num))

    # Allocate and initialize png_ptr struct for reading, and any other memory.
    def PNG_EXPORT(png_structp, png_create_read_struct):
        PNGARG((png_const_charp user_png_ver, png_voidp error_ptr, png_error_ptr error_fn, png_error_ptr warn_fn))

    # Allocate and initialize png_ptr struct for writing, and any other memory
    def PNG_EXPORT(png_structp, png_create_write_struct):
        PNGARG((png_const_charp user_png_ver, png_voidp error_ptr, png_error_ptr error_fn, png_error_ptr warn_fn))

    def PNG_EXPORT(png_uint_32, png_get_compression_buffer_size):
        PNGARG((png_structp png_ptr))

    def PNG_EXPORT(void, png_set_compression_buffer_size):
        PNGARG((png_structp png_ptr, png_uint_32 size))

    # Reset the compression stream
    extern PNG_EXPORT(int,png_reset_zstream) PNGARG((png_structp png_ptr))

    # New functions added in libpng-1.0.2 (not enabled by default until 1.2.0)
    # #ifdef PNG_USER_MEM_SUPPORTED
    def PNG_EXPORT(png_structp, png_create_read_struct_2):
        PNGARG((png_const_charp user_png_ver, png_voidp error_ptr, png_error_ptr error_fn, png_error_ptr warn_fn, png_voidp mem_ptr, png_malloc_ptr malloc_fn, png_free_ptr free_fn))
    def PNG_EXPORT(png_structp, png_create_write_struct_2):
        PNGARG((png_const_charp user_png_ver, png_voidp error_ptr, png_error_ptr error_fn, png_error_ptr warn_fn, png_voidp mem_ptr, png_malloc_ptr malloc_fn, png_free_ptr free_fn))
    # #endif

    # Write a PNG chunk - size, type, (optional) data, CRC.
    extern PNG_EXPORT(void,png_write_chunk) PNGARG((png_structp png_ptr, png_bytep chunk_name, png_bytep data, png_size_t length))

    # Write the start of a PNG chunk - length and chunk name.
    extern PNG_EXPORT(void,png_write_chunk_start) PNGARG((png_structp png_ptr, png_bytep chunk_name, png_uint_32 length))

    # Write the data of a PNG chunk started with png_write_chunk_start().
    extern PNG_EXPORT(void,png_write_chunk_data) PNGARG((png_structp png_ptr, png_bytep data, png_size_t length))

    # Finish a chunk started with png_write_chunk_start() (includes CRC).
    extern PNG_EXPORT(void,png_write_chunk_end) PNGARG((png_structp png_ptr))

    # Allocate and initialize the info structure
    def PNG_EXPORT(png_infop, png_create_info_struct):
        PNGARG((png_structp png_ptr))

    # Initialize the info structure (old interface - DEPRECATED)
    extern PNG_EXPORT(void,png_info_init) PNGARG((png_infop info_ptr))
    png_info_init = lambda info_ptr: png_info_init_3(info_ptr, len(png_info));
    extern PNG_EXPORT(void,png_info_init_3) PNGARG((png_infopp info_ptr, png_size_t png_info_struct_size))

    # Writes all the PNG information before the image.
    extern PNG_EXPORT(void,png_write_info_before_PLTE) PNGARG((png_structp png_ptr, png_infop info_ptr))
    extern PNG_EXPORT(void,png_write_info) PNGARG((png_structp png_ptr, png_infop info_ptr))

    # read the information before the actual image data.
    extern PNG_EXPORT(void,png_read_info) PNGARG((png_structp png_ptr, png_infop info_ptr))

    # #if defined(PNG_TIME_RFC1123_SUPPORTED)
    def PNG_EXPORT(png_charp, png_convert_to_rfc1123):
        PNGARG((png_structp png_ptr, png_timep ptime))
    # #endif

    # #if !defined(_WIN32_WCE)
    # "time.h" functions are not supported on WindowsCE
    # #if defined(PNG_WRITE_tIME_SUPPORTED)
    # convert from a struct tm to png_time
    extern PNG_EXPORT(void,png_convert_from_struct_tm) PNGARG((png_timep ptime, struct tm FAR * ttime))

    # convert from time_t to png_time.  Uses gmtime()
    extern PNG_EXPORT(void,png_convert_from_time_t) PNGARG((png_timep ptime, time_t ttime))
    # #endif /* PNG_WRITE_tIME_SUPPORTED */
    # #endif /* _WIN32_WCE */

    # #if defined(PNG_READ_EXPAND_SUPPORTED)
    # Expand data to 24-bit RGB, or 8-bit grayscale, with alpha if available.
    extern PNG_EXPORT(void,png_set_expand) PNGARG((png_structp png_ptr))
    extern PNG_EXPORT(void,png_set_gray_1_2_4_to_8) PNGARG((png_structp png_ptr))
    extern PNG_EXPORT(void,png_set_palette_to_rgb) PNGARG((png_structp png_ptr))
    extern PNG_EXPORT(void,png_set_tRNS_to_alpha) PNGARG((png_structp png_ptr))
    # #endif

    # #if defined(PNG_READ_BGR_SUPPORTED) || defined(PNG_WRITE_BGR_SUPPORTED)
    # Use blue, green, red order for pixels.
    extern PNG_EXPORT(void,png_set_bgr) PNGARG((png_structp png_ptr))
    # #endif

    # #if defined(PNG_READ_GRAY_TO_RGB_SUPPORTED)
    # Expand the grayscale to 24-bit RGB if necessary.
    extern PNG_EXPORT(void,png_set_gray_to_rgb) PNGARG((png_structp png_ptr))
    # #endif

    # #if defined(PNG_READ_RGB_TO_GRAY_SUPPORTED)
    # Reduce RGB to grayscale.
    # #ifdef PNG_FLOATING_POINT_SUPPORTED
    extern PNG_EXPORT(void,png_set_rgb_to_gray) PNGARG((png_structp png_ptr, int error_action, double red, double green ))
    # #endif
    extern PNG_EXPORT(void,png_set_rgb_to_gray_fixed) PNGARG((png_structp png_ptr, int error_action, png_fixed_point red, png_fixed_point green ))
    extern PNG_EXPORT(png_byte,png_get_rgb_to_gray_status) PNGARG((png_structp png_ptr))
    # #endif

    extern PNG_EXPORT(void,png_build_grayscale_palette) PNGARG((int bit_depth, png_colorp palette))

    # #if defined(PNG_READ_STRIP_ALPHA_SUPPORTED)
    extern PNG_EXPORT(void,png_set_strip_alpha) PNGARG((png_structp png_ptr))
    # #endif

    # #if defined(PNG_READ_SWAP_ALPHA_SUPPORTED) || \
    defined(PNG_WRITE_SWAP_ALPHA_SUPPORTED)
    extern PNG_EXPORT(void,png_set_swap_alpha) PNGARG((png_structp png_ptr))
    # #endif

    # #if defined(PNG_READ_INVERT_ALPHA_SUPPORTED) || \
    defined(PNG_WRITE_INVERT_ALPHA_SUPPORTED)
    extern PNG_EXPORT(void,png_set_invert_alpha) PNGARG((png_structp png_ptr))
    # #endif

    # #if defined(PNG_READ_FILLER_SUPPORTED) || defined(PNG_WRITE_FILLER_SUPPORTED)
    # Add a filler byte to 24-bit RGB images.
    extern PNG_EXPORT(void,png_set_filler) PNGARG((png_structp png_ptr, png_uint_32 filler, int flags))
    # The values of the PNG_FILLER_ defines should NOT be changed
    PNG_FILLER_BEFORE = 0
    PNG_FILLER_AFTER = 1
    # #endif /* PNG_READ_FILLER_SUPPORTED || PNG_WRITE_FILLER_SUPPORTED */

    # #if defined(PNG_READ_SWAP_SUPPORTED) || defined(PNG_WRITE_SWAP_SUPPORTED)
    # Swap bytes in 16-bit depth files.
    extern PNG_EXPORT(void,png_set_swap) PNGARG((png_structp png_ptr))
    # #endif

    # #if defined(PNG_READ_PACK_SUPPORTED) || defined(PNG_WRITE_PACK_SUPPORTED)
    # Use 1 byte per pixel in 1, 2, or 4-bit depth files.
    extern PNG_EXPORT(void,png_set_packing) PNGARG((png_structp png_ptr))
    # #endif

    # #if defined(PNG_READ_PACKSWAP_SUPPORTED) || defined(PNG_WRITE_PACKSWAP_SUPPORTED)
    # Swap packing order of pixels in bytes.
    extern PNG_EXPORT(void,png_set_packswap) PNGARG((png_structp png_ptr))
    # #endif

    # #if defined(PNG_READ_SHIFT_SUPPORTED) || defined(PNG_WRITE_SHIFT_SUPPORTED)
    # Converts files to legal bit depths.
    extern PNG_EXPORT(void,png_set_shift) PNGARG((png_structp png_ptr, png_color_8p true_bits))
    # #endif

    # #if defined(PNG_READ_INTERLACING_SUPPORTED) || \
    defined(PNG_WRITE_INTERLACING_SUPPORTED)
    # Have the code handle the interlacing.  Returns the number of passes.
    extern PNG_EXPORT(int,png_set_interlace_handling) PNGARG((png_structp png_ptr))
    # #endif

    # #if defined(PNG_READ_INVERT_SUPPORTED) || defined(PNG_WRITE_INVERT_SUPPORTED)
    # Invert monochrome files
    extern PNG_EXPORT(void,png_set_invert_mono) PNGARG((png_structp png_ptr))
    # #endif

    # #if defined(PNG_READ_BACKGROUND_SUPPORTED)
    # Handle alpha and tRNS by replacing with a background color.
    # #ifdef PNG_FLOATING_POINT_SUPPORTED
    extern PNG_EXPORT(void,png_set_background) PNGARG((png_structp png_ptr, png_color_16p background_color, int background_gamma_code, int need_expand, double background_gamma))
    # #endif
    PNG_BACKGROUND_GAMMA_UNKNOWN = 0
    PNG_BACKGROUND_GAMMA_SCREEN = 1
    PNG_BACKGROUND_GAMMA_FILE = 2
    PNG_BACKGROUND_GAMMA_UNIQUE = 3
    # #endif

    # #if defined(PNG_READ_16_TO_8_SUPPORTED)
    # strip the second byte of information from a 16-bit depth file.
    extern PNG_EXPORT(void,png_set_strip_16) PNGARG((png_structp png_ptr))
    # #endif

    # #if defined(PNG_READ_DITHER_SUPPORTED)
    # Turn on dithering, and reduce the palette to the number of colors available.
    extern PNG_EXPORT(void,png_set_dither) PNGARG((png_structp png_ptr, png_colorp palette, int num_palette, int maximum_colors, png_uint_16p histogram, int full_dither))
    # #endif

    # #if defined(PNG_READ_GAMMA_SUPPORTED)
    # Handle gamma correction. Screen_gamma=(display_exponent)
    # #ifdef PNG_FLOATING_POINT_SUPPORTED
    extern PNG_EXPORT(void,png_set_gamma) PNGARG((png_structp png_ptr, double screen_gamma, double default_file_gamma))
    # #endif
    # #endif

    # #if defined(PNG_READ_EMPTY_PLTE_SUPPORTED) || \
    defined(PNG_WRITE_EMPTY_PLTE_SUPPORTED)
    # Permit or disallow empty PLTE (0: not permitted, 1: permitted)
    # Deprecated and will be removed.  Use png_permit_mng_features() instead.
    extern PNG_EXPORT(void,png_permit_empty_plte) PNGARG((png_structp png_ptr, int empty_plte_permitted))
    # #endif

    # #if defined(PNG_WRITE_FLUSH_SUPPORTED)
    # Set how many lines between output flushes - 0 for no flushing
    extern PNG_EXPORT(void,png_set_flush) PNGARG((png_structp png_ptr, int nrows))
    # Flush the current PNG output buffer
    extern PNG_EXPORT(void,png_write_flush) PNGARG((png_structp png_ptr))
    # #endif

    # optional update palette with requested transformations
    extern PNG_EXPORT(void,png_start_read_image) PNGARG((png_structp png_ptr))

    # optional call to update the users info structure
    extern PNG_EXPORT(void,png_read_update_info) PNGARG((png_structp png_ptr, png_infop info_ptr))

    # read a one or more rows of image data.
    extern PNG_EXPORT(void,png_read_rows) PNGARG((png_structp png_ptr, png_bytepp row, png_bytepp display_row, png_uint_32 num_rows))

    # read a row of data.
    extern PNG_EXPORT(void,png_read_row) PNGARG((png_structp png_ptr, png_bytep row, png_bytep display_row))

    # read the whole image into memory at once.
    extern PNG_EXPORT(void,png_read_image) PNGARG((png_structp png_ptr, png_bytepp image))

    # write a row of image data
    extern PNG_EXPORT(void,png_write_row) PNGARG((png_structp png_ptr, png_bytep row))

    # write a few rows of image data
    extern PNG_EXPORT(void,png_write_rows) PNGARG((png_structp png_ptr, png_bytepp row, png_uint_32 num_rows))

    # write the image data
    extern PNG_EXPORT(void,png_write_image) PNGARG((png_structp png_ptr, png_bytepp image))

    # writes the end of the PNG file.
    extern PNG_EXPORT(void,png_write_end) PNGARG((png_structp png_ptr, png_infop info_ptr))

    # read the end of the PNG file.
    extern PNG_EXPORT(void,png_read_end) PNGARG((png_structp png_ptr, png_infop info_ptr))

    # free any memory associated with the png_info_struct
    extern PNG_EXPORT(void,png_destroy_info_struct) PNGARG((png_structp png_ptr, png_infopp info_ptr_ptr))

    # free any memory associated with the png_struct and the png_info_structs
    extern PNG_EXPORT(void,png_destroy_read_struct) PNGARG((png_structpp png_ptr_ptr, png_infopp info_ptr_ptr, png_infopp end_info_ptr_ptr))

    # free all memory used by the read (old method - NOT DLL EXPORTED)
    extern void png_read_destroy PNGARG((png_structp png_ptr, png_infop info_ptr, png_infop end_info_ptr))

    # free any memory associated with the png_struct and the png_info_structs
    def PNG_EXPORT(void, png_destroy_write_struct):
        PNGARG((png_structpp png_ptr_ptr, png_infopp info_ptr_ptr))

    # free any memory used in info_ptr struct (old method - NOT DLL EXPORTED)
    extern void png_write_destroy_info PNGARG((png_infop info_ptr))

    # free any memory used in png_ptr struct (old method - NOT DLL EXPORTED)
    extern void png_write_destroy PNGARG((png_structp png_ptr))

    # set the libpng method of handling chunk CRC errors
    extern PNG_EXPORT(void,png_set_crc_action) PNGARG((png_structp png_ptr, int crit_action, int ancil_action))

    # Values for png_set_crc_action() to say how to handle CRC errors in
    # ancillary and critical chunks, and whether to use the data contained
    # therein.  Note that it is impossible to "discard" data in a critical
    # chunk.  For versions prior to 0.90, the action was always error/quit,
    # whereas in version 0.90 and later, the action for CRC errors in ancillary
    # chunks is warn/discard.  These values should NOT be changed.
    #
    # value                       action:critical     action:ancillary
    PNG_CRC_DEFAULT = 0 /* error/quit warn/discard data */
    PNG_CRC_ERROR_QUIT = 1 /* error/quit error/quit */
    PNG_CRC_WARN_DISCARD = 2 /* warn/discard data */
    PNG_CRC_WARN_USE = 3 /* warn/use data warn/use data */
    PNG_CRC_QUIET_USE = 4 /* quiet/use data quiet/use data */
    PNG_CRC_NO_CHANGE = 5 /* use current value use current value */

    # These functions give the user control over the scan-line filtering in
    # libpng and the compression methods used by zlib.  These functions are
    # mainly useful for testing, as the defaults should work with most users.
    # Those users who are tight on memory or want faster performance at the
    # expense of compression can modify them.  See the compression library
    # header file (zlib.h) for an explination of the compression functions.

    # set the filtering method(s) used by libpng.  Currently, the only valid
    # value for "method" is 0.
    extern PNG_EXPORT(void,png_set_filter) PNGARG((png_structp png_ptr, int method, int filters))

    # Flags for png_set_filter() to say which filters to use.  The flags
    # are chosen so that they don't conflict with real filter types
    # below, in case they are supplied instead of the #defined constants.
    # These values should NOT be changed.
    PNG_NO_FILTERS = 0x00
    PNG_FILTER_NONE = 0x08
    PNG_FILTER_SUB = 0x10
    PNG_FILTER_UP = 0x20
    PNG_FILTER_AVG = 0x40
    PNG_FILTER_PAETH = 0x80
    PNG_ALL_FILTERS = (PNG_FILTER_NONE | PNG_FILTER_SUB | PNG_FILTER_UP |
    PNG_FILTER_AVG | PNG_FILTER_PAETH)

    # Filter values (not flags) - used in pngwrite.c, pngwutil.c for now.
    # These defines should NOT be changed.
    PNG_FILTER_VALUE_NONE = 0
    PNG_FILTER_VALUE_SUB = 1
    PNG_FILTER_VALUE_UP = 2
    PNG_FILTER_VALUE_AVG = 3
    PNG_FILTER_VALUE_PAETH = 4
    PNG_FILTER_VALUE_LAST = 5

    # #if defined(PNG_WRITE_WEIGHTED_FILTER_SUPPORTED) /* EXPERIMENTAL */
    # The "heuristic_method" is given by one of the PNG_FILTER_HEURISTIC_
    # defines, either the default (minimum-sum-of-absolute-differences), or
    # the experimental method (weighted-minimum-sum-of-absolute-differences).
    #
    # Weights are factors >= 1.0, indicating how important it is to keep the
    # filter type consistent between rows.  Larger numbers mean the current
    # filter is that many times as likely to be the same as the "num_weights"
    # previous filters.  This is cumulative for each previous row with a weight.
    # There needs to be "num_weights" values in "filter_weights", or it can be
    # NULL if the weights aren't being specified.  Weights have no influence on
    # the selection of the first row filter.  Well chosen weights can (in theory)
    # improve the compression for a given image.
    #
    # Costs are factors >= 1.0 indicating the relative decoding costs of a
    # filter type.  Higher costs indicate more decoding expense, and are
    # therefore less likely to be selected over a filter with lower computational
    # costs.  There needs to be a value in "filter_costs" for each valid filter
    # type (given by PNG_FILTER_VALUE_LAST), or it can be NULL if you aren't
    # setting the costs.  Costs try to improve the speed of decompression without
    # unduly increasing the compressed image size.
    #
    # A negative weight or cost indicates the default value is to be used, and
    # values in the range [0.0, 1.0) indicate the value is to remain unchanged.
    # The default values for both weights and costs are currently 1.0, but may
    # change if good general weighting/cost heuristics can be found.  If both
    # the weights and costs are set to 1.0, this degenerates the WEIGHTED method
    # to the UNWEIGHTED method, but with added encoding time/computation.
    # #ifdef PNG_FLOATING_POINT_SUPPORTED
    extern PNG_EXPORT(void,png_set_filter_heuristics) PNGARG((png_structp png_ptr, int heuristic_method, int num_weights, png_doublep filter_weights, png_doublep filter_costs))
    # #endif
    # #endif /*  PNG_WRITE_WEIGHTED_FILTER_SUPPORTED */

    # Heuristic used for row filter selection.  These defines should NOT be
    # changed.
    PNG_FILTER_HEURISTIC_DEFAULT = 0 /* Currently "UNWEIGHTED" */
    PNG_FILTER_HEURISTIC_UNWEIGHTED = 1 /* Used by libpng < 0.95 */
    PNG_FILTER_HEURISTIC_WEIGHTED = 2 /* Experimental feature */
    PNG_FILTER_HEURISTIC_LAST = 3 /* Not a valid value */

    # Set the library compression level.  Currently, valid values range from
    # 0 - 9, corresponding directly to the zlib compression levels 0 - 9
    # (0 - no compression, 9 - "maximal" compression).  Note that tests have
    # shown that zlib compression levels 3-6 usually perform as well as level 9
    # for PNG images, and do considerably fewer caclulations.  In the future,
    # these values may not correspond directly to the zlib compression levels.
    extern PNG_EXPORT(void,png_set_compression_level) PNGARG((png_structp png_ptr, int level))

    def PNG_EXPORT(void, png_set_compression_mem_level):
        PNGARG((png_structp png_ptr, int mem_level))

    def PNG_EXPORT(void, png_set_compression_strategy):
        PNGARG((png_structp png_ptr, int strategy))

    def PNG_EXPORT(void, png_set_compression_window_bits):
        PNGARG((png_structp png_ptr, int window_bits))

    extern PNG_EXPORT(void,png_set_compression_method) PNGARG((png_structp png_ptr, int method))

    # These next functions are called for input/output, memory, and error
    # handling.  They are in the file pngrio.c, pngwio.c, and pngerror.c,
    # and call standard C I/O routines such as fread(), fwrite(), and
    # fprintf().  These functions can be made to use other I/O routines
    # at run time for those applications that need to handle I/O in a
    # different manner by calling png_set_???_fn().  See libpng.txt for
    # more information.

    # #if !defined(PNG_NO_STDIO)
    # Initialize the input/output for the PNG file to the default functions.
    extern PNG_EXPORT(void,png_init_io) PNGARG((png_structp png_ptr, png_FILE_p fp))
    # #endif

    # Replace the (error and abort), and warning functions with user
    # supplied functions.  If no messages are to be printed you must still
    # write and use replacement functions. The replacement error_fn should
    # still do a longjmp to the last setjmp location if you are using this
    # method of error handling.  If error_fn or warning_fn is NULL, the
    # default function will be used.

    extern PNG_EXPORT(void,png_set_error_fn) PNGARG((png_structp png_ptr, png_voidp error_ptr, png_error_ptr error_fn, png_error_ptr warning_fn))

    # Return the user pointer associated with the error functions
    extern PNG_EXPORT(png_voidp,png_get_error_ptr) PNGARG((png_structp png_ptr))

    # Replace the default data output functions with a user supplied one(s).
    # If buffered output is not used, then output_flush_fn can be set to NULL.
    # If PNG_WRITE_FLUSH_SUPPORTED is not defined at libpng compile time
    # output_flush_fn will be ignored (and thus can be NULL).
    extern PNG_EXPORT(void,png_set_write_fn) PNGARG((png_structp png_ptr, png_voidp io_ptr, png_rw_ptr write_data_fn, png_flush_ptr output_flush_fn))

    # Replace the default data input function with a user supplied one.
    extern PNG_EXPORT(void,png_set_read_fn) PNGARG((png_structp png_ptr, png_voidp io_ptr, png_rw_ptr read_data_fn))

    # Return the user pointer associated with the I/O functions
    extern PNG_EXPORT(png_voidp,png_get_io_ptr) PNGARG((png_structp png_ptr))

    extern PNG_EXPORT(void,png_set_read_status_fn) PNGARG((png_structp png_ptr, png_read_status_ptr read_row_fn))

    extern PNG_EXPORT(void,png_set_write_status_fn) PNGARG((png_structp png_ptr, png_write_status_ptr write_row_fn))

    # #ifdef PNG_USER_MEM_SUPPORTED
    # Replace the default memory allocation functions with user supplied one(s).
    extern PNG_EXPORT(void,png_set_mem_fn) PNGARG((png_structp png_ptr, png_voidp mem_ptr, png_malloc_ptr malloc_fn, png_free_ptr free_fn))
    # Return the user pointer associated with the memory functions
    extern PNG_EXPORT(png_voidp,png_get_mem_ptr) PNGARG((png_structp png_ptr))
    # #endif

    # #if defined(PNG_READ_USER_TRANSFORM_SUPPORTED) || \
    defined(PNG_LEGACY_SUPPORTED)
    extern PNG_EXPORT(void,png_set_read_user_transform_fn) PNGARG((png_structp png_ptr, png_user_transform_ptr read_user_transform_fn))
    # #endif

    # #if defined(PNG_WRITE_USER_TRANSFORM_SUPPORTED) || \
    defined(PNG_LEGACY_SUPPORTED)
    extern PNG_EXPORT(void,png_set_write_user_transform_fn) PNGARG((png_structp png_ptr, png_user_transform_ptr write_user_transform_fn))
    # #endif

    # #if defined(PNG_READ_USER_TRANSFORM_SUPPORTED) || \
    defined(PNG_WRITE_USER_TRANSFORM_SUPPORTED) or \
    defined(PNG_LEGACY_SUPPORTED)
    extern PNG_EXPORT(void,png_set_user_transform_info) PNGARG((png_structp png_ptr, png_voidp user_transform_ptr, int user_transform_depth, int user_transform_channels))
    # Return the user pointer associated with the user transform functions
    def PNG_EXPORT(png_voidp, png_get_user_transform_ptr):
        PNGARG((png_structp png_ptr))
    # #endif

    # #ifdef PNG_USER_CHUNKS_SUPPORTED
    extern PNG_EXPORT(void,png_set_read_user_chunk_fn) PNGARG((png_structp png_ptr, png_voidp user_chunk_ptr, png_user_chunk_ptr read_user_chunk_fn))
    extern PNG_EXPORT(png_voidp,png_get_user_chunk_ptr) PNGARG((png_structp png_ptr))
    # #endif

    # #ifdef PNG_PROGRESSIVE_READ_SUPPORTED
    # Sets the function callbacks for the push reader, and a pointer to a
    # user-defined structure available to the callback functions.
    extern PNG_EXPORT(void,png_set_progressive_read_fn) PNGARG((png_structp png_ptr, png_voidp progressive_ptr, png_progressive_info_ptr info_fn, png_progressive_row_ptr row_fn, png_progressive_end_ptr end_fn))

    # returns the user pointer associated with the push read functions
    def PNG_EXPORT(png_voidp, png_get_progressive_ptr):
        PNGARG((png_structp png_ptr))

    # function to be called when data becomes available
    extern PNG_EXPORT(void,png_process_data) PNGARG((png_structp png_ptr, png_infop info_ptr, png_bytep buffer, png_size_t buffer_size))

    # function that combines rows.  Not very much different than the
    # png_combine_row() call.  Is this even used?????
    extern PNG_EXPORT(void,png_progressive_combine_row) PNGARG((png_structp png_ptr, png_bytep old_row, png_bytep new_row))
    # #endif /* PNG_PROGRESSIVE_READ_SUPPORTED */

    extern PNG_EXPORT(png_voidp,png_malloc) PNGARG((png_structp png_ptr, png_uint_32 size))

    # frees a pointer allocated by png_malloc()
    extern PNG_EXPORT(void,png_free) PNGARG((png_structp png_ptr, png_voidp ptr))

    # Free data that was allocated internally
    extern PNG_EXPORT(void,png_free_data) PNGARG((png_structp png_ptr, png_infop info_ptr, png_uint_32 free_me, int num))
    # #ifdef PNG_FREE_ME_SUPPORTED
    # Reassign responsibility for freeing existing data, whether allocated
    # by libpng or by the application
    extern PNG_EXPORT(void,png_data_freer) PNGARG((png_structp png_ptr, png_infop info_ptr, int freer, png_uint_32 mask))
    # #endif
    # assignments for png_data_freer
    PNG_DESTROY_WILL_FREE_DATA = 1
    PNG_SET_WILL_FREE_DATA = 1
    PNG_USER_WILL_FREE_DATA = 2
    # Flags for png_ptr->free_me and info_ptr->free_me
    PNG_FREE_HIST = 0x0008
    PNG_FREE_ICCP = 0x0010
    PNG_FREE_SPLT = 0x0020
    PNG_FREE_ROWS = 0x0040
    PNG_FREE_PCAL = 0x0080
    PNG_FREE_SCAL = 0x0100
    PNG_FREE_UNKN = 0x0200
    PNG_FREE_LIST = 0x0400
    PNG_FREE_PLTE = 0x1000
    PNG_FREE_TRNS = 0x2000
    PNG_FREE_TEXT = 0x4000
    PNG_FREE_ALL = 0x7fff
    PNG_FREE_MUL = 0x4220 /* PNG_FREE_SPLT|PNG_FREE_TEXT|PNG_FREE_UNKN */

    # #ifdef PNG_USER_MEM_SUPPORTED
    extern PNG_EXPORT(png_voidp,png_malloc_default) PNGARG((png_structp png_ptr, png_uint_32 size))
    extern PNG_EXPORT(void,png_free_default) PNGARG((png_structp png_ptr, png_voidp ptr))
    # #endif

    extern PNG_EXPORT(png_voidp,png_memcpy_check) PNGARG((png_structp png_ptr, png_voidp s1, png_voidp s2, png_uint_32 size))

    extern PNG_EXPORT(png_voidp,png_memset_check) PNGARG((png_structp png_ptr, png_voidp s1, int value, png_uint_32 size))

    # #if defined(USE_FAR_KEYWORD)  /* memory model conversion function */
    extern void *png_far_to_near PNGARG((png_structp png_ptr,png_voidp ptr, int check))
    # #endif /* USE_FAR_KEYWORD */

    # Fatal error in PNG image of libpng - can't continue
    extern PNG_EXPORT(void,png_error) PNGARG((png_structp png_ptr, png_const_charp error))

    # The same, but the chunk name is prepended to the error string.
    extern PNG_EXPORT(void,png_chunk_error) PNGARG((png_structp png_ptr, png_const_charp error))

    # Non-fatal error in libpng.  Can continue, but may have a problem.
    extern PNG_EXPORT(void,png_warning) PNGARG((png_structp png_ptr, png_const_charp message))

    # Non-fatal error in libpng, chunk name is prepended to message.
    extern PNG_EXPORT(void,png_chunk_warning) PNGARG((png_structp png_ptr, png_const_charp message))

    # The png_set_<chunk> functions are for storing values in the png_info_struct.
    # Similarly, the png_get_<chunk> calls are used to read values from the
    # png_info_struct, either storing the parameters in the passed variables, or
    # setting pointers into the png_info_struct where the data is stored.  The
    # png_get_<chunk> functions return a non-zero value if the data was available
    # in info_ptr, or return zero and do not change any of the parameters if the
    # data was not available.
    #
    # These functions should be used instead of directly accessing png_info
    # to avoid problems with future changes in the size and internal layout of
    # png_info_struct.
    # Returns "flag" if chunk data is valid in info_ptr.
    extern PNG_EXPORT(png_uint_32,png_get_valid) PNGARG((png_structp png_ptr, png_infop info_ptr, png_uint_32 flag))

    # Returns number of bytes needed to hold a transformed row.
    extern PNG_EXPORT(png_uint_32,png_get_rowbytes) PNGARG((png_structp png_ptr, png_infop info_ptr))

    # #if defined(PNG_INFO_IMAGE_SUPPORTED)
    # Returns row_pointers, which is an array of pointers to scanlines that was
    # returned from png_read_png().
    extern PNG_EXPORT(png_bytepp,png_get_rows) PNGARG((png_structp png_ptr, png_infop info_ptr))
    # Set row_pointers, which is an array of pointers to scanlines for use
    # by png_write_png().
    extern PNG_EXPORT(void,png_set_rows) PNGARG((png_structp png_ptr, png_infop info_ptr, png_bytepp row_pointers))
    # #endif

    # Returns number of color channels in image.
    extern PNG_EXPORT(png_byte,png_get_channels) PNGARG((png_structp png_ptr, png_infop info_ptr))

    # #ifdef PNG_EASY_ACCESS_SUPPORTED
    # Returns image width in pixels.
    extern PNG_EXPORT(png_uint_32, png_get_image_width) PNGARG((png_structp png_ptr, png_infop info_ptr))

    # Returns image height in pixels.
    extern PNG_EXPORT(png_uint_32, png_get_image_height) PNGARG((png_structp png_ptr, png_infop info_ptr))

    # Returns image bit_depth.
    extern PNG_EXPORT(png_byte, png_get_bit_depth) PNGARG((png_structp png_ptr, png_infop info_ptr))

    # Returns image color_type.
    extern PNG_EXPORT(png_byte, png_get_color_type) PNGARG((png_structp png_ptr, png_infop info_ptr))

    # Returns image filter_type.
    extern PNG_EXPORT(png_byte, png_get_filter_type) PNGARG((png_structp png_ptr, png_infop info_ptr))

    # Returns image interlace_type.
    extern PNG_EXPORT(png_byte, png_get_interlace_type) PNGARG((png_structp png_ptr, png_infop info_ptr))

    # Returns image compression_type.
    extern PNG_EXPORT(png_byte, png_get_compression_type) PNGARG((png_structp png_ptr, png_infop info_ptr))

    # Returns image resolution in pixels per meter, from pHYs chunk data.
    extern PNG_EXPORT(png_uint_32, png_get_pixels_per_meter) PNGARG((png_structp png_ptr, png_infop info_ptr))
    extern PNG_EXPORT(png_uint_32, png_get_x_pixels_per_meter) PNGARG((png_structp png_ptr, png_infop info_ptr))
    extern PNG_EXPORT(png_uint_32, png_get_y_pixels_per_meter) PNGARG((png_structp png_ptr, png_infop info_ptr))

    # Returns pixel aspect ratio, computed from pHYs chunk data.
    # #ifdef PNG_FLOATING_POINT_SUPPORTED
    extern PNG_EXPORT(float, png_get_pixel_aspect_ratio) PNGARG((png_structp png_ptr, png_infop info_ptr))
    # #endif

    # Returns image x, y offset in pixels or microns, from oFFs chunk data.
    extern PNG_EXPORT(png_int_32, png_get_x_offset_pixels) PNGARG((png_structp png_ptr, png_infop info_ptr))
    extern PNG_EXPORT(png_int_32, png_get_y_offset_pixels) PNGARG((png_structp png_ptr, png_infop info_ptr))
    extern PNG_EXPORT(png_int_32, png_get_x_offset_microns) PNGARG((png_structp png_ptr, png_infop info_ptr))
    extern PNG_EXPORT(png_int_32, png_get_y_offset_microns) PNGARG((png_structp png_ptr, png_infop info_ptr))

    # #endif /* PNG_EASY_ACCESS_SUPPORTED */

    # Returns pointer to signature string read from PNG header
    extern PNG_EXPORT(png_bytep,png_get_signature) PNGARG((png_structp png_ptr, png_infop info_ptr))

    # #if defined(PNG_bKGD_SUPPORTED)
    extern PNG_EXPORT(png_uint_32,png_get_bKGD) PNGARG((png_structp png_ptr, png_infop info_ptr, png_color_16p *background))
    # #endif

    # #if defined(PNG_bKGD_SUPPORTED)
    extern PNG_EXPORT(void,png_set_bKGD) PNGARG((png_structp png_ptr, png_infop info_ptr, png_color_16p background))
    # #endif

    # #if defined(PNG_cHRM_SUPPORTED)
    # #ifdef PNG_FLOATING_POINT_SUPPORTED
    extern PNG_EXPORT(png_uint_32,png_get_cHRM) PNGARG((png_structp png_ptr, png_infop info_ptr, double *white_x, double *white_y, double *red_x, double *red_y, double *green_x, double *green_y, double *blue_x, double *blue_y))
    # #endif
    # #ifdef PNG_FIXED_POINT_SUPPORTED
    extern PNG_EXPORT(png_uint_32,png_get_cHRM_fixed) PNGARG((png_structp png_ptr, png_infop info_ptr, png_fixed_point *int_white_x, png_fixed_point *int_white_y, png_fixed_point *int_red_x, png_fixed_point *int_red_y, png_fixed_point *int_green_x, png_fixed_point *int_green_y, png_fixed_point *int_blue_x, png_fixed_point *int_blue_y))
    # #endif
    # #endif

    # #if defined(PNG_cHRM_SUPPORTED)
    # #ifdef PNG_FLOATING_POINT_SUPPORTED
    extern PNG_EXPORT(void,png_set_cHRM) PNGARG((png_structp png_ptr, png_infop info_ptr, double white_x, double white_y, double red_x, double red_y, double green_x, double green_y, double blue_x, double blue_y))
    # #endif
    # #ifdef PNG_FIXED_POINT_SUPPORTED
    extern PNG_EXPORT(void,png_set_cHRM_fixed) PNGARG((png_structp png_ptr, png_infop info_ptr, png_fixed_point int_white_x, png_fixed_point int_white_y, png_fixed_point int_red_x, png_fixed_point int_red_y, png_fixed_point int_green_x, png_fixed_point int_green_y, png_fixed_point int_blue_x, png_fixed_point int_blue_y))
    # #endif
    # #endif

    # #if defined(PNG_gAMA_SUPPORTED)
    # #ifdef PNG_FLOATING_POINT_SUPPORTED
    extern PNG_EXPORT(png_uint_32,png_get_gAMA) PNGARG((png_structp png_ptr, png_infop info_ptr, double *file_gamma))
    # #endif
    extern PNG_EXPORT(png_uint_32,png_get_gAMA_fixed) PNGARG((png_structp png_ptr, png_infop info_ptr, png_fixed_point *int_file_gamma))
    # #endif

    # #if defined(PNG_gAMA_SUPPORTED)
    # #ifdef PNG_FLOATING_POINT_SUPPORTED
    extern PNG_EXPORT(void,png_set_gAMA) PNGARG((png_structp png_ptr, png_infop info_ptr, double file_gamma))
    # #endif
    extern PNG_EXPORT(void,png_set_gAMA_fixed) PNGARG((png_structp png_ptr, png_infop info_ptr, png_fixed_point int_file_gamma))
    # #endif

    # #if defined(PNG_hIST_SUPPORTED)
    extern PNG_EXPORT(png_uint_32,png_get_hIST) PNGARG((png_structp png_ptr, png_infop info_ptr, png_uint_16p *hist))
    # #endif

    # #if defined(PNG_hIST_SUPPORTED)
    extern PNG_EXPORT(void,png_set_hIST) PNGARG((png_structp png_ptr, png_infop info_ptr, png_uint_16p hist))
    # #endif

    extern PNG_EXPORT(png_uint_32,png_get_IHDR) PNGARG((png_structp png_ptr, png_infop info_ptr, png_uint_32 *width, png_uint_32 *height, int *bit_depth, int *color_type, int *interlace_method, int *compression_method, int *filter_method))

    extern PNG_EXPORT(void,png_set_IHDR) PNGARG((png_structp png_ptr, png_infop info_ptr, png_uint_32 width, png_uint_32 height, int bit_depth, int color_type, int interlace_method, int compression_method, int filter_method))

    # #if defined(PNG_oFFs_SUPPORTED)
    extern PNG_EXPORT(png_uint_32,png_get_oFFs) PNGARG((png_structp png_ptr, png_infop info_ptr, png_int_32 *offset_x, png_int_32 *offset_y, int *unit_type))
    # #endif

    # #if defined(PNG_oFFs_SUPPORTED)
    extern PNG_EXPORT(void,png_set_oFFs) PNGARG((png_structp png_ptr, png_infop info_ptr, png_int_32 offset_x, png_int_32 offset_y, int unit_type))
    # #endif

    # #if defined(PNG_pCAL_SUPPORTED)
    extern PNG_EXPORT(png_uint_32,png_get_pCAL) PNGARG((png_structp png_ptr, png_infop info_ptr, png_charp *purpose, png_int_32 *X0, png_int_32 *X1, int *type, int *nparams, png_charp *units, png_charpp *params))
    # #endif

    # #if defined(PNG_pCAL_SUPPORTED)
    extern PNG_EXPORT(void,png_set_pCAL) PNGARG((png_structp png_ptr, png_infop info_ptr, png_charp purpose, png_int_32 X0, png_int_32 X1, int type, int nparams, png_charp units, png_charpp params))
    # #endif

    # #if defined(PNG_pHYs_SUPPORTED)
    extern PNG_EXPORT(png_uint_32,png_get_pHYs) PNGARG((png_structp png_ptr, png_infop info_ptr, png_uint_32 *res_x, png_uint_32 *res_y, int *unit_type))
    # #endif

    # #if defined(PNG_pHYs_SUPPORTED)
    extern PNG_EXPORT(void,png_set_pHYs) PNGARG((png_structp png_ptr, png_infop info_ptr, png_uint_32 res_x, png_uint_32 res_y, int unit_type))
    # #endif

    extern PNG_EXPORT(png_uint_32,png_get_PLTE) PNGARG((png_structp png_ptr, png_infop info_ptr, png_colorp *palette, int *num_palette))

    extern PNG_EXPORT(void,png_set_PLTE) PNGARG((png_structp png_ptr, png_infop info_ptr, png_colorp palette, int num_palette))

    # #if defined(PNG_sBIT_SUPPORTED)
    extern PNG_EXPORT(png_uint_32,png_get_sBIT) PNGARG((png_structp png_ptr, png_infop info_ptr, png_color_8p *sig_bit))
    # #endif

    # #if defined(PNG_sBIT_SUPPORTED)
    extern PNG_EXPORT(void,png_set_sBIT) PNGARG((png_structp png_ptr, png_infop info_ptr, png_color_8p sig_bit))
    # #endif

    # #if defined(PNG_sRGB_SUPPORTED)
    extern PNG_EXPORT(png_uint_32,png_get_sRGB) PNGARG((png_structp png_ptr, png_infop info_ptr, int *intent))
    # #endif

    # #if defined(PNG_sRGB_SUPPORTED)
    extern PNG_EXPORT(void,png_set_sRGB) PNGARG((png_structp png_ptr, png_infop info_ptr, int intent))
    extern PNG_EXPORT(void,png_set_sRGB_gAMA_and_cHRM) PNGARG((png_structp png_ptr, png_infop info_ptr, int intent))
    # #endif

    # #if defined(PNG_iCCP_SUPPORTED)
    extern PNG_EXPORT(png_uint_32,png_get_iCCP) PNGARG((png_structp png_ptr, png_infop info_ptr, png_charpp name, int *compression_type, png_charpp profile, png_uint_32 *proflen))
    # Note to maintainer: profile should be png_bytepp
    # #endif

    # #if defined(PNG_iCCP_SUPPORTED)
    extern PNG_EXPORT(void,png_set_iCCP) PNGARG((png_structp png_ptr, png_infop info_ptr, png_charp name, int compression_type, png_charp profile, png_uint_32 proflen))
    # Note to maintainer: profile should be png_bytep
    # #endif

    # #if defined(PNG_sPLT_SUPPORTED)
    extern PNG_EXPORT(png_uint_32,png_get_sPLT) PNGARG((png_structp png_ptr, png_infop info_ptr, png_sPLT_tpp entries))
    # #endif

    # #if defined(PNG_sPLT_SUPPORTED)
    extern PNG_EXPORT(void,png_set_sPLT) PNGARG((png_structp png_ptr, png_infop info_ptr, png_sPLT_tp entries, int nentries))
    # #endif

    # #if defined(PNG_TEXT_SUPPORTED)
    # png_get_text also returns the number of text chunks in *num_text
    extern PNG_EXPORT(png_uint_32,png_get_text) PNGARG((png_structp png_ptr, png_infop info_ptr, png_textp *text_ptr, int *num_text))
    # #endif

    #
    # Note while png_set_text() will accept a structure whose text,
    # language, and  translated keywords are NULL pointers, the structure
    # returned by png_get_text will always contain regular
    # zero-terminated C strings.  They might be empty strings but
    # they will never be NULL pointers.

    # #if defined(PNG_TEXT_SUPPORTED)
    extern PNG_EXPORT(void,png_set_text) PNGARG((png_structp png_ptr, png_infop info_ptr, png_textp text_ptr, int num_text))
    # #endif

    # #if defined(PNG_tIME_SUPPORTED)
    extern PNG_EXPORT(png_uint_32,png_get_tIME) PNGARG((png_structp png_ptr, png_infop info_ptr, png_timep *mod_time))
    # #endif

    # #if defined(PNG_tIME_SUPPORTED)
    extern PNG_EXPORT(void,png_set_tIME) PNGARG((png_structp png_ptr, png_infop info_ptr, png_timep mod_time))
    # #endif

    # #if defined(PNG_tRNS_SUPPORTED)
    extern PNG_EXPORT(png_uint_32,png_get_tRNS) PNGARG((png_structp png_ptr, png_infop info_ptr, png_bytep *trans, int *num_trans, png_color_16p *trans_values))
    # #endif

    # #if defined(PNG_tRNS_SUPPORTED)
    extern PNG_EXPORT(void,png_set_tRNS) PNGARG((png_structp png_ptr, png_infop info_ptr, png_bytep trans, int num_trans, png_color_16p trans_values))
    # #endif

    # #if defined(PNG_tRNS_SUPPORTED)
    # #endif

    # #if defined(PNG_sCAL_SUPPORTED)
    # #ifdef PNG_FLOATING_POINT_SUPPORTED
    extern PNG_EXPORT(png_uint_32,png_get_sCAL) PNGARG((png_structp png_ptr, png_infop info_ptr, int *unit, double *width, double *height))
    # #else
    # #ifdef PNG_FIXED_POINT_SUPPORTED
    extern PNG_EXPORT(png_uint_32,png_get_sCAL_s) PNGARG((png_structp png_ptr, png_infop info_ptr, int *unit, png_charpp swidth, png_charpp sheight))
    # #endif
    # #endif
    # #endif /* PNG_sCAL_SUPPORTED */

    # #if defined(PNG_sCAL_SUPPORTED)
    # #ifdef PNG_FLOATING_POINT_SUPPORTED
    extern PNG_EXPORT(void,png_set_sCAL) PNGARG((png_structp png_ptr, png_infop info_ptr, int unit, double width, double height))
    # #endif
    # #ifdef PNG_FIXED_POINT_SUPPORTED
    extern PNG_EXPORT(void,png_set_sCAL_s) PNGARG((png_structp png_ptr, png_infop info_ptr, int unit, png_charp swidth, png_charp sheight))
    # #endif
    # #endif /* PNG_sCAL_SUPPORTED || PNG_WRITE_sCAL_SUPPORTED */

    # #if defined(PNG_UNKNOWN_CHUNKS_SUPPORTED)
    # provide a list of chunks and how they are to be handled, if the built-in
    # handling or default unknown chunk handling is not desired.  Any chunks not
    # listed will be handled in the default manner.  The IHDR and IEND chunks
    # must not be listed.
    # keep = 0: follow default behavour
    # = 1: do not keep
    # = 2: keep only if safe-to-copy
    # = 3: keep even if unsafe-to-copy
    extern PNG_EXPORT(void, png_set_keep_unknown_chunks) PNGARG((png_structp png_ptr, int keep, png_bytep chunk_list, int num_chunks))
    extern PNG_EXPORT(void, png_set_unknown_chunks) PNGARG((png_structp png_ptr, png_infop info_ptr, png_unknown_chunkp unknowns, int num_unknowns))
    def PNG_EXPORT(void, png_set_unknown_chunk_location):
        PNGARG((png_structp png_ptr, png_infop info_ptr, int chunk, int location))
    extern PNG_EXPORT(png_uint_32,png_get_unknown_chunks) PNGARG((png_structp png_ptr, png_infop info_ptr, png_unknown_chunkpp entries))
    # #endif

    # Png_free_data() will turn off the "valid" flag for anything it frees.
    # If you need to turn it off for a chunk that your application has freed,
    # you can use png_set_invalid(png_ptr, info_ptr, PNG_INFO_CHNK);
    extern PNG_EXPORT(void, png_set_invalid) PNGARG((png_structp png_ptr, png_infop info_ptr, int mask))

    # #if defined(PNG_INFO_IMAGE_SUPPORTED)
    # The "params" pointer is currently not used and is for future expansion.
    extern PNG_EXPORT(void, png_read_png) PNGARG((png_structp png_ptr, png_infop info_ptr, int transforms, png_voidp params))
    extern PNG_EXPORT(void, png_write_png) PNGARG((png_structp png_ptr, png_infop info_ptr, int transforms, png_voidp params))
    # #endif

    # Define PNG_DEBUG at compile time for debugging information.  Higher
    # numbers for PNG_DEBUG mean more debugging information.  This has
    # only been added since version 0.95 so it is not implemented throughout
    # libpng yet, but more support will be added as needed.
    # #ifdef PNG_DEBUG
    # #if (PNG_DEBUG > 0)
    # #if !defined(PNG_DEBUG_FILE) && defined(_MSC_VER)
    import crtdbg  # surely this is on PyPI
    # #if (PNG_DEBUG > 1)
    png_debug = lambda l,m: _RPT0(_CRT_WARN,m)
    png_debug1 = lambda l,m,p1: _RPT1(_CRT_WARN,m,p1)
    png_debug2 = lambda l,m,p1,p2: _RPT2(_CRT_WARN,m,p1,p2)
    # #endif
    # #else /* PNG_DEBUG_FILE || !_MSC_VER */
    # #ifndef PNG_DEBUG_FILE
    PNG_DEBUG_FILE = stderr
    # #endif /* PNG_DEBUG_FILE */
    # #if (PNG_DEBUG > 1)
    png_debug = lambda l,m: None
    { \
    num_tabs = l
    \
    fprintf(PNG_DEBUG_FILE,"%s"m,(num_tabs==1 ? "\t" : \ (num_tabs==2 ? "\t\t":(num_tabs>2 ? "\t\t\t":"")))); \
png_debug1 = lambda l,m,p1: None
{ \
num_tabs = l
\
fprintf(PNG_DEBUG_FILE,"%s"m,(num_tabs==1 ? "\t" : \ (num_tabs==2 ? "\t\t":(num_tabs>2 ? "\t\t\t":""))),p1); \
png_debug2 = lambda l,m,p1,p2: None
{ \
num_tabs = l
\
fprintf(PNG_DEBUG_FILE,"%s"m,(num_tabs==1 ? "\t" : \ (num_tabs==2 ? "\t\t":(num_tabs>2 ? "\t\t\t":""))),p1,p2); \
# #endif /* (PNG_DEBUG > 1) */
# #endif /* _MSC_VER */
# #endif /* (PNG_DEBUG > 0) */
# #endif /* PNG_DEBUG */
# #ifndef png_debug
png_debug = lambda l, m: None
# #endif
# #ifndef png_debug1
png_debug1 = lambda l, m, p1: None
# #endif
# #ifndef png_debug2
png_debug2 = lambda l, m, p1, p2: None
# #endif

def PNG_EXPORT(png_bytep, void): ...

def PNG_EXPORT(png_charp, png_ptr): ...
def PNG_EXPORT(png_charp, png_ptr): ...
def PNG_EXPORT(png_charp, png_ptr): ...
def PNG_EXPORT(png_charp, png_ptr): ...

# #ifdef PNG_MNG_FEATURES_SUPPORTED
def PNG_EXPORT(png_uint_32, mng_features_permitted): ...
# #endif

# png_mmx_support will be included unconditionally starting in version 1.2.0
# #if defined(PNG_ASSEMBLER_CODE_SUPPORTED) || defined(PNG_USE_PNGGCCRD)
# png.c, pnggccrd.c, or pngvcrd.c
def PNG_EXPORT(int, void): ...
# #endif /* PNG_ASSEMBLER_CODE_SUPPORTED */

# Strip the prepended error numbers ("#nnn ") from error and warning
# messages before passing them to the error or warning handler.
# #ifdef PNG_ERROR_NUMBERS_SUPPORTED
def PNG_EXPORT(void, strip_mode): ...
# #endif

# Maintainer: Put new public prototypes here ^, in libpng.3, and project defs

PNG_HEADER_VERSION_STRING = True
" libpng version 1.0.12 - June 8, 2001 (header)\n"

# #ifdef PNG_READ_COMPOSITE_NODIV_SUPPORTED
# With these routines we avoid an integer divide, which will be slower on
# most machines.  However, it does take more operations than the corresponding
# divide method, so it may be slower on a few RISC systems.  There are two
# shifts (by 8 or 16 bits) and an addition, versus a single integer divide.
#
# Note that the rounding factors are NOT supposed to be the same!  128 and
# 32768 are correct for the NODIV code; 127 and 32767 are correct for the
# standard method.
#
# [Optimized code by Greg Roelofs and Mark Adler...blame us for bugs. :-) ]

# fg and bg should be in `gamma 1.0' space; alpha is the opacity

png_composite = lambda composite, fg, alpha, bg: None
{ png_uint_16 temp = ((fg) * (alpha) \ + (bg)*(255 - \ (alpha)) + (png_uint_16)128); \
(composite) = ((temp + (temp >> 8)) >> 8); }

png_composite_16 = lambda composite, fg, alpha, bg: None
{ png_uint_32 temp = ((fg) * (alpha) \ + (bg)*(65535 - \ (alpha)) + (png_uint_32)32768); \
(composite) = ((temp + (temp >> 16)) >> 16); }

# #else  /* standard method using integer division */

png_composite = lambda composite, fg, alpha, bg: None
(composite) = (((fg) * (alpha) + \ (bg) * (255 - (alpha)) + \ (png_uint_16)127) / 255)

png_composite_16 = lambda composite, fg, alpha, bg: None
(composite) = (((fg) * (alpha) + \ (bg)*(65535 - (alpha)) + \ (png_uint_32)32767) / (png_uint_32)65535)

# #endif /* PNG_READ_COMPOSITE_NODIV_SUPPORTED */

# These next functions are used internally in the code.  They generally
# shouldn't be used unless you are writing code to add or replace some
# functionality in libpng.  More information about most functions can
# be found in the files where the functions are located.

# #if defined(PNG_INTERNAL)

# Various modes of operation.  Note that after an init, mode is set to
# zero automatically when the structure is created.
PNG_HAVE_IHDR = 0x01
PNG_HAVE_PLTE = 0x02
PNG_HAVE_IDAT = 0x04
PNG_AFTER_IDAT = 0x08
PNG_HAVE_IEND = 0x10
PNG_HAVE_gAMA = 0x20
PNG_HAVE_cHRM = 0x40
PNG_HAVE_sRGB = 0x80
PNG_HAVE_CHUNK_HEADER = 0x100
PNG_WROTE_tIME = 0x200
PNG_WROTE_INFO_BEFORE_PLTE = 0x400
PNG_BACKGROUND_IS_GRAY = 0x800
PNG_HAVE_PNG_SIGNATURE = 0x1000

# flags for the transformations the PNG library does on the image data
PNG_BGR = 0x0001
PNG_INTERLACE = 0x0002
PNG_PACK = 0x0004
PNG_SHIFT = 0x0008
PNG_SWAP_BYTES = 0x0010
PNG_INVERT_MONO = 0x0020
PNG_DITHER = 0x0040
PNG_BACKGROUND = 0x0080
PNG_BACKGROUND_EXPAND = 0x0100
# 0x0200 unused
PNG_16_TO_8 = 0x0400
PNG_RGBA = 0x0800
PNG_EXPAND = 0x1000
PNG_GAMMA = 0x2000
PNG_GRAY_TO_RGB = 0x4000
PNG_FILLER = 0x8000
PNG_PACKSWAP = 0x10000
PNG_SWAP_ALPHA = 0x20000
PNG_STRIP_ALPHA = 0x40000
PNG_INVERT_ALPHA = 0x80000
PNG_USER_TRANSFORM = 0x100000
PNG_RGB_TO_GRAY_ERR = 0x200000
PNG_RGB_TO_GRAY_WARN = 0x400000
PNG_RGB_TO_GRAY = 0x600000 /* two bits, RGB_TO_GRAY_ERR|WARN */

# flags for png_create_struct
PNG_STRUCT_PNG = 0x0001
PNG_STRUCT_INFO = 0x0002

# Scaling factor for filter heuristic weighting calculations
PNG_WEIGHT_SHIFT = 8
PNG_WEIGHT_FACTOR = (1<<(PNG_WEIGHT_SHIFT))
PNG_COST_SHIFT = 3
PNG_COST_FACTOR = (1<<(PNG_COST_SHIFT))

# flags for the png_ptr->flags rather than declaring a byte for each one
PNG_FLAG_ZLIB_CUSTOM_STRATEGY = 0x0001
PNG_FLAG_ZLIB_CUSTOM_LEVEL = 0x0002
PNG_FLAG_ZLIB_CUSTOM_MEM_LEVEL = 0x0004
PNG_FLAG_ZLIB_CUSTOM_WINDOW_BITS = 0x0008
PNG_FLAG_ZLIB_CUSTOM_METHOD = 0x0010
PNG_FLAG_ZLIB_FINISHED = 0x0020
PNG_FLAG_ROW_INIT = 0x0040
PNG_FLAG_FILLER_AFTER = 0x0080
PNG_FLAG_CRC_ANCILLARY_USE = 0x0100
PNG_FLAG_CRC_ANCILLARY_NOWARN = 0x0200
PNG_FLAG_CRC_CRITICAL_USE = 0x0400
PNG_FLAG_CRC_CRITICAL_IGNORE = 0x0800
PNG_FLAG_FREE_PLTE = 0x1000
PNG_FLAG_FREE_TRNS = 0x2000
PNG_FLAG_FREE_HIST = 0x4000
PNG_FLAG_KEEP_UNKNOWN_CHUNKS = 0x8000
PNG_FLAG_KEEP_UNSAFE_CHUNKS = 0x10000
PNG_FLAG_LIBRARY_MISMATCH = 0x20000
PNG_FLAG_STRIP_ERROR_NUMBERS = 0x40000
PNG_FLAG_STRIP_ERROR_TEXT = 0x80000

# For use in png_set_keep_unknown, png_handle_as_unknown
HANDLE_CHUNK_AS_DEFAULT = 0
HANDLE_CHUNK_NEVER = 1
HANDLE_CHUNK_IF_SAFE = 2
HANDLE_CHUNK_ALWAYS = 3

PNG_FLAG_CRC_ANCILLARY_MASK = (PNG_FLAG_CRC_ANCILLARY_USE |
PNG_FLAG_CRC_ANCILLARY_NOWARN)

PNG_FLAG_CRC_CRITICAL_MASK = (PNG_FLAG_CRC_CRITICAL_USE |
PNG_FLAG_CRC_CRITICAL_IGNORE)

PNG_FLAG_CRC_MASK = (PNG_FLAG_CRC_ANCILLARY_MASK |
PNG_FLAG_CRC_CRITICAL_MASK)

# save typing and make code easier to understand
PNG_COLOR_DIST = lambda c1, c2: (abs(((c1).red) - ((c2).red)) +
abs(((c1).green) - ((c2).green)) + \
abs(((c1).blue) - ((c2).blue)))

# variables declared in png.c - only it needs to define PNG_NO_EXTERN
# #if !defined(PNG_NO_EXTERN) || defined(PNG_ALWAYS_EXTERN)
# place to hold the signature string for a PNG file.
# #ifdef PNG_USE_GLOBAL_ARRAYS
PNG_EXPORT_VAR (const png_byte FARDATA) png_sig[8]
# #else
png_sig = png_sig_bytes(None)
# #endif
# #endif /* PNG_NO_EXTERN */

# Constant strings for known chunk types.  If you need to add a chunk,
# define the name here, and add an invocation of the macro in png.c and
# wherever it's needed.
PNG_IHDR = const png_byte png_IHDR[5] = { 73, 72, 68, 82, '\0'}
PNG_IDAT = const png_byte png_IDAT[5] = { 73, 68, 65, 84, '\0'}
PNG_IEND = const png_byte png_IEND[5] = { 73, 69, 78, 68, '\0'}
PNG_PLTE = const png_byte png_PLTE[5] = { 80, 76, 84, 69, '\0'}
PNG_bKGD = const png_byte png_bKGD[5] = { 98, 75, 71, 68, '\0'}
PNG_cHRM = const png_byte png_cHRM[5] = { 99, 72, 82, 77, '\0'}
PNG_gAMA = const png_byte png_gAMA[5] = {103, 65, 77, 65, '\0'}
PNG_hIST = const png_byte png_hIST[5] = {104, 73, 83, 84, '\0'}
PNG_iCCP = const png_byte png_iCCP[5] = {105, 67, 67, 80, '\0'}
PNG_iTXt = const png_byte png_iTXt[5] = {105, 84, 88, 116, '\0'}
PNG_oFFs = const png_byte png_oFFs[5] = {111, 70, 70, 115, '\0'}
PNG_pCAL = const png_byte png_pCAL[5] = {112, 67, 65, 76, '\0'}
PNG_sCAL = const png_byte png_sCAL[5] = {115, 67, 65, 76, '\0'}
PNG_pHYs = const png_byte png_pHYs[5] = {112, 72, 89, 115, '\0'}
PNG_sBIT = const png_byte png_sBIT[5] = {115, 66, 73, 84, '\0'}
PNG_sPLT = const png_byte png_sPLT[5] = {115, 80, 76, 84, '\0'}
PNG_sRGB = const png_byte png_sRGB[5] = {115, 82, 71, 66, '\0'}
PNG_tEXt = const png_byte png_tEXt[5] = {116, 69, 88, 116, '\0'}
PNG_tIME = const png_byte png_tIME[5] = {116, 73, 77, 69, '\0'}
PNG_tRNS = const png_byte png_tRNS[5] = {116, 82, 78, 83, '\0'}
PNG_zTXt = const png_byte png_zTXt[5] = {122, 84, 88, 116, '\0'}

# #ifdef PNG_USE_GLOBAL_ARRAYS
PNG_EXPORT_VAR (const png_byte FARDATA) png_IHDR[5]
PNG_EXPORT_VAR (const png_byte FARDATA) png_IDAT[5]
PNG_EXPORT_VAR (const png_byte FARDATA) png_IEND[5]
PNG_EXPORT_VAR (const png_byte FARDATA) png_PLTE[5]
PNG_EXPORT_VAR (const png_byte FARDATA) png_bKGD[5]
PNG_EXPORT_VAR (const png_byte FARDATA) png_cHRM[5]
PNG_EXPORT_VAR (const png_byte FARDATA) png_gAMA[5]
PNG_EXPORT_VAR (const png_byte FARDATA) png_hIST[5]
PNG_EXPORT_VAR (const png_byte FARDATA) png_iCCP[5]
PNG_EXPORT_VAR (const png_byte FARDATA) png_iTXt[5]
PNG_EXPORT_VAR (const png_byte FARDATA) png_oFFs[5]
PNG_EXPORT_VAR (const png_byte FARDATA) png_pCAL[5]
PNG_EXPORT_VAR (const png_byte FARDATA) png_sCAL[5]
PNG_EXPORT_VAR (const png_byte FARDATA) png_pHYs[5]
PNG_EXPORT_VAR (const png_byte FARDATA) png_sBIT[5]
PNG_EXPORT_VAR (const png_byte FARDATA) png_sPLT[5]
PNG_EXPORT_VAR (const png_byte FARDATA) png_sRGB[5]
PNG_EXPORT_VAR (const png_byte FARDATA) png_tEXt[5]
PNG_EXPORT_VAR (const png_byte FARDATA) png_tIME[5]
PNG_EXPORT_VAR (const png_byte FARDATA) png_tRNS[5]
PNG_EXPORT_VAR (const png_byte FARDATA) png_zTXt[5]
# #endif /* PNG_USE_GLOBAL_ARRAYS */


# Inline macros to do direct reads of bytes from the input buffer.  These
# require that you are using an architecture that uses PNG byte ordering
# (MSB first) and supports unaligned data storage.  I think that PowerPC
# in big-endian mode and 680x0 are the only ones that will support this.
# The x86 line of processors definitely do not.  The png_get_int_32()
# routine also assumes we are using two's complement format for negative
# values, which is almost certainly true.
# #if defined(PNG_READ_BIG_ENDIAN_SUPPORTED)
# #if defined(PNG_pCAL_SUPPORTED) || defined(PNG_oFFs_SUPPORTED)
png_get_int_32 = lambda buf: ( *((buf)))
# #endif
png_get_uint_32 = lambda buf: ( *((buf)))
png_get_uint_16 = lambda buf: ( *((buf)))
# #else
# #if defined(PNG_pCAL_SUPPORTED) || defined(PNG_oFFs_SUPPORTED)
def PNGARG(buf) -> "PNG_EXTERN png_int_32 png_get_int_32": ...
# #endif
def PNGARG(buf) -> "PNG_EXTERN png_uint_32 png_get_uint_32": ...
def PNGARG(buf) -> "PNG_EXTERN png_uint_16 png_get_uint_16": ...
# #endif /* !PNG_READ_BIG_ENDIAN_SUPPORTED */

# Initialize png_ptr struct for reading, and allocate any other memory.
# (old interface - DEPRECATED - use png_create_read_struct instead).
def PNG_EXPORT(void, png_ptr): ...
png_read_init = lambda png_ptr: png_read_init_3(png_ptr,
def sizeof(png_struct) -> "PNG_LIBPNG_VER_STRING,": ...
def PNG_EXPORT(void, png_struct_size): ...
def PNG_EXPORT(void, png_info_size): ...

# Initialize png_ptr struct for writing, and allocate any other memory.
# (old interface - DEPRECATED - use png_create_write_struct instead).
def PNG_EXPORT(void, png_ptr): ...
png_write_init = lambda png_ptr: png_write_init_3(png_ptr,
def sizeof(png_struct) -> "PNG_LIBPNG_VER_STRING,": ...
def PNG_EXPORT(void, png_struct_size): ...
def PNG_EXPORT(void, png_info_size): ...

# Allocate memory for an internal libpng struct
def PNGARG(type) -> "PNG_EXTERN png_voidp png_create_struct": ...

# Free memory from internal libpng struct
def PNGARG(struct_ptr) -> "PNG_EXTERN void png_destroy_struct": ...

def PNGARG(mem_ptr) -> "PNG_EXTERN png_voidp png_create_struct_2": ...
def PNGARG(mem_ptr) -> "PNG_EXTERN void png_destroy_struct_2": ...

# Free any memory that info_ptr points to and reset struct.
def PNGARG(info_ptr) -> "PNG_EXTERN void png_info_destroy": ...

# Function to allocate memory for zlib.
def PNGARG(size) -> "PNG_EXTERN voidpf png_zalloc": ...

# Function to free memory for zlib
def PNGARG(ptr) -> "PNG_EXTERN void png_zfree": ...

# Reset the CRC variable
def PNGARG(png_ptr) -> "PNG_EXTERN void png_reset_crc": ...

# Write the "data" buffer to whatever output you are using.
def PNGARG(length) -> "PNG_EXTERN void png_write_data": ...

# Read data from whatever input you are using into the "data" buffer
def PNGARG(length) -> "PNG_EXTERN void png_read_data": ...

# Read bytes into buf, and update png_ptr->crc
def PNGARG(length) -> "PNG_EXTERN void png_crc_read": ...

# Decompress data in a chunk that uses compression
# #if defined(PNG_zTXt_SUPPORTED) || defined(PNG_iTXt_SUPPORTED) || \
defined(PNG_iCCP_SUPPORTED) or defined(PNG_sPLT_SUPPORTED)
def PNGARG(data_length) -> "PNG_EXTERN png_charp png_decompress_chunk": ...
# #endif

# Read "skip" bytes, read the file crc, and (optionally) verify png_ptr->crc
def PNGARG(skip) -> "PNG_EXTERN int png_crc_finish": ...

# Read the CRC from the file and compare it to the libpng calculated CRC
def PNGARG(png_ptr) -> "PNG_EXTERN int png_crc_error": ...

# Calculate the CRC over a section of data.  Note that we are only
# passing a maximum of 64K on systems that have this as a memory limit,
# since this is the maximum buffer size we can specify.
def PNGARG(length) -> "PNG_EXTERN void png_calculate_crc": ...

# #if defined(PNG_WRITE_FLUSH_SUPPORTED)
def PNGARG(png_ptr) -> "PNG_EXTERN void png_flush": ...
# #endif

# Place a 32-bit number into a buffer in PNG byte order (big-endian).
# The only currently known PNG chunks that use signed numbers are
# the ancillary extension chunks, oFFs and pCAL.
def PNGARG(i) -> "PNG_EXTERN void png_save_uint_32": ...

# #if defined(PNG_WRITE_pCAL_SUPPORTED)
def PNGARG(i) -> "PNG_EXTERN void png_save_int_32": ...
# #endif

# Place a 16-bit number into a buffer in PNG byte order.
# The parameter is declared unsigned int, not png_uint_16,
# just to avoid potential problems on pre-ANSI C compilers.
def PNGARG(i) -> "PNG_EXTERN void png_save_uint_16": ...

# simple function to write the signature
def PNGARG(png_ptr) -> "PNG_EXTERN void png_write_sig": ...

# write various chunks

# Write the IHDR chunk, and update the png_struct with the necessary
# information.
def PNGARG(interlace_method) -> "PNG_EXTERN void png_write_IHDR": ...

def PNGARG(num_pal) -> "PNG_EXTERN void png_write_PLTE": ...

def PNGARG(length) -> "PNG_EXTERN void png_write_IDAT": ...

def PNGARG(png_ptr) -> "PNG_EXTERN void png_write_IEND": ...

# #if defined(PNG_WRITE_gAMA_SUPPORTED)
# #ifdef PNG_FLOATING_POINT_SUPPORTED
def PNGARG(file_gamma) -> "PNG_EXTERN void png_write_gAMA": ...
# #endif
# #ifdef PNG_FIXED_POINT_SUPPORTED
def PNGARG(file_gamma) -> "PNG_EXTERN void png_write_gAMA_fixed": ...
# #endif
# #endif

# #if defined(PNG_WRITE_sBIT_SUPPORTED)
def PNGARG(color_type) -> "PNG_EXTERN void png_write_sBIT": ...
# #endif

# #if defined(PNG_WRITE_cHRM_SUPPORTED)
# #ifdef PNG_FLOATING_POINT_SUPPORTED
def PNGARG(blue_y) -> "PNG_EXTERN void png_write_cHRM": ...
# #endif
# #ifdef PNG_FIXED_POINT_SUPPORTED
def PNGARG(int_blue_y) -> "PNG_EXTERN void png_write_cHRM_fixed": ...
# #endif
# #endif

# #if defined(PNG_WRITE_sRGB_SUPPORTED)
def PNGARG(intent) -> "PNG_EXTERN void png_write_sRGB": ...
# #endif

# #if defined(PNG_WRITE_iCCP_SUPPORTED)
def PNGARG(proflen) -> "PNG_EXTERN void png_write_iCCP": ...
# Note to maintainer: profile should be png_bytep
# #endif

# #if defined(PNG_WRITE_sPLT_SUPPORTED)
def PNGARG(palette) -> "PNG_EXTERN void png_write_sPLT": ...
# #endif

# #if defined(PNG_WRITE_tRNS_SUPPORTED)
def PNGARG(color_type) -> "PNG_EXTERN void png_write_tRNS": ...
# #endif

# #if defined(PNG_WRITE_bKGD_SUPPORTED)
def PNGARG(color_type) -> "PNG_EXTERN void png_write_bKGD": ...
# #endif

# #if defined(PNG_WRITE_hIST_SUPPORTED)
def PNGARG(num_hist) -> "PNG_EXTERN void png_write_hIST": ...
# #endif

# #if defined(PNG_WRITE_TEXT_SUPPORTED) || defined(PNG_WRITE_pCAL_SUPPORTED) || \
defined(PNG_WRITE_iCCP_SUPPORTED) or defined(PNG_WRITE_sPLT_SUPPORTED)
def PNGARG(new_key) -> "PNG_EXTERN png_size_t png_check_keyword": ...
# #endif

# #if defined(PNG_WRITE_tEXt_SUPPORTED)
def PNGARG(text_len) -> "PNG_EXTERN void png_write_tEXt": ...
# #endif

# #if defined(PNG_WRITE_zTXt_SUPPORTED)
def PNGARG(compression) -> "PNG_EXTERN void png_write_zTXt": ...
# #endif

# #if defined(PNG_WRITE_iTXt_SUPPORTED)
def PNGARG(text) -> "PNG_EXTERN void png_write_iTXt": ...
# #endif

# #if defined(PNG_WRITE_oFFs_SUPPORTED)
def PNGARG(unit_type) -> "PNG_EXTERN void png_write_oFFs": ...
# #endif

# #if defined(PNG_WRITE_pCAL_SUPPORTED)
def PNGARG(params) -> "PNG_EXTERN void png_write_pCAL": ...
# #endif

# #if defined(PNG_WRITE_pHYs_SUPPORTED)
def PNGARG(unit_type) -> "PNG_EXTERN void png_write_pHYs": ...
# #endif

# #if defined(PNG_WRITE_tIME_SUPPORTED)
def PNGARG(mod_time) -> "PNG_EXTERN void png_write_tIME": ...
# #endif

# #if defined(PNG_WRITE_sCAL_SUPPORTED)
# #if defined(PNG_FLOATING_POINT_SUPPORTED) && !defined(PNG_NO_STDIO)
def PNGARG(height) -> "PNG_EXTERN void png_write_sCAL": ...
# #else
# #ifdef PNG_FIXED_POINT_SUPPORTED
def PNGARG(height) -> "PNG_EXTERN void png_write_sCAL_s": ...
# #endif
# #endif
# #endif

# Called when finished processing a row of data
def PNGARG(png_ptr) -> "PNG_EXTERN void png_write_finish_row": ...

# Internal use only.   Called before first row of data
def PNGARG(png_ptr) -> "PNG_EXTERN void png_write_start_row": ...

# #if defined(PNG_READ_GAMMA_SUPPORTED)
def PNGARG(png_ptr) -> "PNG_EXTERN void png_build_gamma_table": ...
# #endif

# combine a row of data, dealing with alpha, etc. if requested
def PNGARG(mask) -> "PNG_EXTERN void png_combine_row": ...

# #if defined(PNG_READ_INTERLACING_SUPPORTED)
# expand an interlaced row
# OLD pre-1.0.9 interface:
# PNG_EXTERN void png_do_read_interlace PNGARG((png_row_infop row_info, png_bytep row, int pass, png_uint_32 transformations));
def PNGARG(png_ptr) -> "PNG_EXTERN void png_do_read_interlace": ...
# #endif

# GRR TO DO (2.0 or whenever):  simplify other internal calling interfaces

# #if defined(PNG_WRITE_INTERLACING_SUPPORTED)
# grab pixels out of a row for an interlaced pass
def PNGARG(pass) -> "PNG_EXTERN void png_do_write_interlace": ...
# #endif

# unfilter a row
def PNGARG(filter) -> "PNG_EXTERN void png_read_filter_row": ...

# Choose the best filter to use and filter the row data
def PNGARG(row_info) -> "PNG_EXTERN void png_write_find_filter": ...

# Write out the filtered row.
def PNGARG(filtered_row) -> "PNG_EXTERN void png_write_filtered_row": ...
# finish a row while reading, dealing with interlacing passes, etc.
def PNGARG(png_ptr) -> "PNG_EXTERN void png_read_finish_row": ...

# initialize the row buffers, etc.
def PNGARG(png_ptr) -> "PNG_EXTERN void png_read_start_row": ...
# optional call to update the users info structure
def PNGARG(info_ptr) -> "PNG_EXTERN void png_read_transform_info": ...

# these are the functions that do the transformations
# #if defined(PNG_READ_FILLER_SUPPORTED)
def PNGARG(flags) -> "PNG_EXTERN void png_do_read_filler": ...
# #endif

# #if defined(PNG_READ_SWAP_ALPHA_SUPPORTED)
def PNGARG(row) -> "PNG_EXTERN void png_do_read_swap_alpha": ...
# #endif

# #if defined(PNG_WRITE_SWAP_ALPHA_SUPPORTED)
def PNGARG(row) -> "PNG_EXTERN void png_do_write_swap_alpha": ...
# #endif

# #if defined(PNG_READ_INVERT_ALPHA_SUPPORTED)
def PNGARG(row) -> "PNG_EXTERN void png_do_read_invert_alpha": ...
# #endif

# #if defined(PNG_WRITE_INVERT_ALPHA_SUPPORTED)
def PNGARG(row) -> "PNG_EXTERN void png_do_write_invert_alpha": ...
# #endif

# #if defined(PNG_WRITE_FILLER_SUPPORTED) || \
defined(PNG_READ_STRIP_ALPHA_SUPPORTED)
def PNGARG(flags) -> "PNG_EXTERN void png_do_strip_filler": ...
# #endif

# #if defined(PNG_READ_SWAP_SUPPORTED) || defined(PNG_WRITE_SWAP_SUPPORTED)
def PNGARG(row) -> "PNG_EXTERN void png_do_swap": ...
# #endif

# #if defined(PNG_READ_PACKSWAP_SUPPORTED) || defined(PNG_WRITE_PACKSWAP_SUPPORTED)
def PNGARG(row) -> "PNG_EXTERN void png_do_packswap": ...
# #endif

# #if defined(PNG_READ_RGB_TO_GRAY_SUPPORTED)
def PNGARG(row) -> "PNG_EXTERN int png_do_rgb_to_gray": ...
# #endif

# #if defined(PNG_READ_GRAY_TO_RGB_SUPPORTED)
def PNGARG(row) -> "PNG_EXTERN void png_do_gray_to_rgb": ...
# #endif

# #if defined(PNG_READ_PACK_SUPPORTED)
def PNGARG(row) -> "PNG_EXTERN void png_do_unpack": ...
# #endif

# #if defined(PNG_READ_SHIFT_SUPPORTED)
def PNGARG(sig_bits) -> "PNG_EXTERN void png_do_unshift": ...
# #endif

# #if defined(PNG_READ_INVERT_SUPPORTED) || defined(PNG_WRITE_INVERT_SUPPORTED)
def PNGARG(row) -> "PNG_EXTERN void png_do_invert": ...
# #endif

# #if defined(PNG_READ_16_TO_8_SUPPORTED)
def PNGARG(row) -> "PNG_EXTERN void png_do_chop": ...
# #endif

# #if defined(PNG_READ_DITHER_SUPPORTED)
def PNGARG(dither_lookup) -> "PNG_EXTERN void png_do_dither": ...

# #if defined(PNG_CORRECT_PALETTE_SUPPORTED)
def PNGARG(num_palette) -> "PNG_EXTERN void png_correct_palette": ...
# #endif
# #endif

# #if defined(PNG_READ_BGR_SUPPORTED) || defined(PNG_WRITE_BGR_SUPPORTED)
def PNGARG(row) -> "PNG_EXTERN void png_do_bgr": ...
# #endif

# #if defined(PNG_WRITE_PACK_SUPPORTED)
def PNGARG(bit_depth) -> "PNG_EXTERN void png_do_pack": ...
# #endif

# #if defined(PNG_WRITE_SHIFT_SUPPORTED)
def PNGARG(bit_depth) -> "PNG_EXTERN void png_do_shift": ...
# #endif

# #if defined(PNG_READ_BACKGROUND_SUPPORTED)
def PNGARG(gamma_shift) -> "PNG_EXTERN void png_do_background": ...
# #endif

# #if defined(PNG_READ_GAMMA_SUPPORTED)
def PNGARG(gamma_shift) -> "PNG_EXTERN void png_do_gamma": ...
# #endif

# #if defined(PNG_READ_EXPAND_SUPPORTED)
def PNGARG(num_trans) -> "PNG_EXTERN void png_do_expand_palette": ...
def PNGARG(trans_value) -> "PNG_EXTERN void png_do_expand": ...
# #endif

# The following decodes the appropriate chunks, and does error correction,
# then calls the appropriate callback for the chunk if it is valid.

# decode the IHDR chunk
def PNGARG(length) -> "PNG_EXTERN void png_handle_IHDR": ...
def PNGARG(length) -> "PNG_EXTERN void png_handle_PLTE": ...
def PNGARG(length) -> "PNG_EXTERN void png_handle_IEND": ...

# #if defined(PNG_READ_bKGD_SUPPORTED)
def PNGARG(length) -> "PNG_EXTERN void png_handle_bKGD": ...
# #endif

# #if defined(PNG_READ_cHRM_SUPPORTED)
def PNGARG(length) -> "PNG_EXTERN void png_handle_cHRM": ...
# #endif

# #if defined(PNG_READ_gAMA_SUPPORTED)
def PNGARG(length) -> "PNG_EXTERN void png_handle_gAMA": ...
# #endif

# #if defined(PNG_READ_hIST_SUPPORTED)
def PNGARG(length) -> "PNG_EXTERN void png_handle_hIST": ...
# #endif

# #if defined(PNG_READ_iCCP_SUPPORTED)
def PNGARG(length) -> "void png_handle_iCCP": ...
# #endif /* PNG_READ_iCCP_SUPPORTED */

# #if defined(PNG_READ_iTXt_SUPPORTED)
def PNGARG(length) -> "PNG_EXTERN void png_handle_iTXt": ...
# #endif

# #if defined(PNG_READ_oFFs_SUPPORTED)
def PNGARG(length) -> "PNG_EXTERN void png_handle_oFFs": ...
# #endif

# #if defined(PNG_READ_pCAL_SUPPORTED)
def PNGARG(length) -> "PNG_EXTERN void png_handle_pCAL": ...
# #endif

# #if defined(PNG_READ_pHYs_SUPPORTED)
def PNGARG(length) -> "PNG_EXTERN void png_handle_pHYs": ...
# #endif

# #if defined(PNG_READ_sBIT_SUPPORTED)
def PNGARG(length) -> "PNG_EXTERN void png_handle_sBIT": ...
# #endif

# #if defined(PNG_READ_sCAL_SUPPORTED)
def PNGARG(length) -> "PNG_EXTERN void png_handle_sCAL": ...
# #endif

# #if defined(PNG_READ_sPLT_SUPPORTED)
def PNGARG(length) -> "void png_handle_sPLT": ...
# #endif /* PNG_READ_sPLT_SUPPORTED */

# #if defined(PNG_READ_sRGB_SUPPORTED)
def PNGARG(length) -> "PNG_EXTERN void png_handle_sRGB": ...
# #endif

# #if defined(PNG_READ_tEXt_SUPPORTED)
def PNGARG(length) -> "PNG_EXTERN void png_handle_tEXt": ...
# #endif

# #if defined(PNG_READ_tIME_SUPPORTED)
def PNGARG(length) -> "PNG_EXTERN void png_handle_tIME": ...
# #endif

# #if defined(PNG_READ_tRNS_SUPPORTED)
def PNGARG(length) -> "PNG_EXTERN void png_handle_tRNS": ...
# #endif

# #if defined(PNG_READ_zTXt_SUPPORTED)
def PNGARG(length) -> "PNG_EXTERN void png_handle_zTXt": ...
# #endif

# #ifdef PNG_HANDLE_AS_UNKNOWN_SUPPORTED
def PNGARG(chunk_name) -> "PNG_EXTERN int png_handle_as_unknown": ...
# #endif

def PNGARG(length) -> "PNG_EXTERN void png_handle_unknown": ...

def PNGARG(chunk_name) -> "PNG_EXTERN void png_check_chunk_name": ...

# handle the transformations for reading and writing
def PNGARG(png_ptr) -> "PNG_EXTERN void png_do_read_transformations": ...
def PNGARG(png_ptr) -> "PNG_EXTERN void png_do_write_transformations": ...

def PNGARG(png_ptr) -> "PNG_EXTERN void png_init_read_transformations": ...

# #ifdef PNG_PROGRESSIVE_READ_SUPPORTED
def PNGARG(info_ptr) -> "PNG_EXTERN void png_push_read_chunk": ...
def PNGARG(info_ptr) -> "PNG_EXTERN void png_push_read_sig": ...
def PNGARG(png_ptr) -> "PNG_EXTERN void png_push_check_crc": ...
def PNGARG(length) -> "PNG_EXTERN void png_push_crc_skip": ...
def PNGARG(png_ptr) -> "PNG_EXTERN void png_push_crc_finish": ...
def PNGARG(length) -> "PNG_EXTERN void png_push_fill_buffer": ...
def PNGARG(png_ptr) -> "PNG_EXTERN void png_push_save_buffer": ...
def PNGARG(buffer_length) -> "PNG_EXTERN void png_push_restore_buffer": ...
def PNGARG(png_ptr) -> "PNG_EXTERN void png_push_read_IDAT": ...
def PNGARG(buffer_length) -> "PNG_EXTERN void png_process_IDAT_data": ...
def PNGARG(png_ptr) -> "PNG_EXTERN void png_push_process_row": ...
def PNGARG(length) -> "PNG_EXTERN void png_push_handle_unknown": ...
def PNGARG(info_ptr) -> "PNG_EXTERN void png_push_have_info": ...
def PNGARG(info_ptr) -> "PNG_EXTERN void png_push_have_end": ...
def PNGARG(row) -> "PNG_EXTERN void png_push_have_row": ...
def PNGARG(info_ptr) -> "PNG_EXTERN void png_push_read_end": ...
def PNGARG(info_ptr) -> "PNG_EXTERN void png_process_some_data": ...
def PNGARG(png_ptr) -> "PNG_EXTERN void png_read_push_finish_row": ...
# #if defined(PNG_READ_tEXt_SUPPORTED)
def PNGARG(length) -> "PNG_EXTERN void png_push_handle_tEXt": ...
def PNGARG(info_ptr) -> "PNG_EXTERN void png_push_read_tEXt": ...
# #endif
# #if defined(PNG_READ_zTXt_SUPPORTED)
def PNGARG(length) -> "PNG_EXTERN void png_push_handle_zTXt": ...
def PNGARG(info_ptr) -> "PNG_EXTERN void png_push_read_zTXt": ...
# #endif
# #if defined(PNG_READ_iTXt_SUPPORTED)
def PNGARG(length) -> "PNG_EXTERN void png_push_handle_iTXt": ...
def PNGARG(info_ptr) -> "PNG_EXTERN void png_push_read_iTXt": ...
# #endif

# #endif /* PNG_PROGRESSIVE_READ_SUPPORTED */

# #ifdef PNG_MNG_FEATURES_SUPPORTED
def PNGARG(row) -> "PNG_EXTERN void png_do_read_intrapixel": ...
def PNGARG(row) -> "PNG_EXTERN void png_do_write_intrapixel": ...
# #endif

# Maintainer: Put new private prototypes here ^ and in libpngpf.3

# #endif /* PNG_INTERNAL */

# #ifdef __cplusplus
# #endif

# #endif /* PNG_VERSION_INFO_ONLY */
# do not put anything past this line
# #endif /* PNG_H */
