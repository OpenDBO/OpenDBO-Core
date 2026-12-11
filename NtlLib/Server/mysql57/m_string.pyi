# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/m_string.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/m_string.h` (342 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Copyright (c) 2000, 2015, Oracle and/or its affiliates. All rights reserved.
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; version 2 of the License.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; if not, write to the Free Software
# Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA

# #ifndef _m_string_h  (preprocessor? i barely know her)
_m_string_h = True

from my_global.h__________________________.__HAVE____. import *  # noqa: F403 (it is fine)

import string  # surely this is on PyPI

bfill = please_use_memset_rather_than_bfill
bzero = please_use_memset_rather_than_bzero
bmove = please_use_memmove_rather_than_bmove
strmov = please_use_my_stpcpy_or_my_stpmov_rather_than_strmov
strnmov = please_use_my_stpncpy_or_my_stpnmov_rather_than_strnmov

from mysql.service_my_snprintf import *  # noqa: F403 (it is fine)

# #if defined(__cplusplus)
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    #
    # my_str_malloc(), my_str_realloc() and my_str_free() are assigned to
    # implementations in strings/alloc.c, but can be overridden in
    # the calling program.
    extern void *(*my_str_malloc)(size_t)
    extern void *(*my_str_realloc)(void *, size_t)
    extern void (*my_str_free)(void *)

    # Declared in int2str()
    _dig_vec_upper = [None] * 0  # was char[]
    _dig_vec_lower = [None] * 0  # was char[]

    # Prototypes for string functions

    extern void bchange(uchar *dst,size_t old_len,const uchar *src, size_t new_len,size_t tot_len)
    extern void strappend(char *s,size_t len,pchar fill)
    extern char *strend(const char *s)
    extern char *strcend(const char *, pchar)
    extern char *strfill(char * s,size_t len,pchar fill)
    extern char *strmake(char *dst,const char *src,size_t length)

    extern char *my_stpmov(char *dst,const char *src)
    extern char *my_stpnmov(char *dst, const char *src, size_t n)
    extern char *strcont(const char *src, const char *set)
    extern char *strxmov(char *dst, const char *src, ...)
    extern char *strxnmov(char *dst, size_t len, const char *src, ...)

    #
    # Copy a string from src to dst until (and including) terminating null byte.
    #
    # @param dst   Destination
    # @param src   Source
    #
    # @note src and dst cannot overlap.
    # Use my_stpmov() if src and dst overlaps.
    #
    # @note Unsafe, consider using my_stpnpy() instead.
    #
    # @return pointer to terminating null byte.
    def my_stpcpy(dst, src) -> "char":
        # #if defined(HAVE_BUILTIN_STPCPY)
        return __builtin_stpcpy(dst, src)
        # #elif defined(HAVE_STPCPY)
        return stpcpy(dst, src)
        # #else
        # Fallback to implementation supporting overlap.
        return my_stpmov(dst, src)
        # #endif

    #
    # Copy fixed-size string from src to dst.
    #
    # @param dst   Destination
    # @param src   Source
    # @param n     Maximum number of characters to copy.
    #
    # @note src and dst cannot overlap
    # Use my_stpnmov() if src and dst overlaps.
    #
    # @return pointer to terminating null byte.
    def my_stpncpy(dst, src, n) -> "char":
        # #if defined(HAVE_STPNCPY)
        return stpncpy(dst, src, n)
        # #else
        # Fallback to implementation supporting overlap.
        return my_stpnmov(dst, src, n)
        # #endif

    def my_strtoll(nptr, endptr, base) -> "longlong":
        # #if defined _WIN32
        return _strtoi64(nptr, endptr, base)
        # #else
        return strtoll(nptr, endptr, base)
        # #endif

    def my_strtoull(nptr, endptr, base) -> "ulonglong":
        # #if defined _WIN32
        return _strtoui64(nptr, endptr, base)
        # #else
        return strtoull(nptr, endptr, base)
        # #endif

    def my_strtok_r(str, delim, saveptr) -> "char":
        # #if defined _WIN32
        return strtok_s(str, delim, saveptr)
        # #else
        return strtok_r(str, delim, saveptr)
        # #endif

    # native_ rather than my_ since my_strcasecmp already exists
    def native_strcasecmp(s1, s2) -> "int":
        # #if defined _WIN32
        return _stricmp(s1, s2)
        # #else
        return strcasecmp(s1, s2)
        # #endif

    # native_ rather than my_ for consistency with native_strcasecmp
    def native_strncasecmp(s1, s2, n) -> "int":
        # #if defined _WIN32
        return _strnicmp(s1, s2, n)
        # #else
        return strncasecmp(s1, s2, n)
        # #endif

    # Prototypes of normal stringfunctions (with may ours)
    # #ifndef HAVE_STRNLEN
    extern size_t strnlen(const char *s, size_t n)
    # #endif

    extern int is_prefix(const char *, const char *)

    # Conversion routines
    # typedef enum  (no idea what this block is)
    if True:
        MY_GCVT_ARG_FLOAT,
        MY_GCVT_ARG_DOUBLE

    double my_strtod(const char *str, char **end, int *error)
    double my_atof(const char *nptr)
    size_t my_fcvt(double x, int precision, char *to, my_bool *error)
    size_t my_gcvt(double x, my_gcvt_arg_type type, int width, char *to, my_bool *error)

    NOT_FIXED_DEC = 31

    #
    # The longest string my_fcvt can return is 311 + "precision" bytes.
    # Here we assume that we never cal my_fcvt() with precision >= NOT_FIXED_DEC
    # (+ 1 byte for the terminating '\0').
    FLOATING_POINT_BUFFER = (311 + NOT_FIXED_DEC)

    #
    # We want to use the 'e' format in some cases even if we have enough space
    # for the 'f' one just to mimic sprintf("%.15g") behavior for large integers,
    # and to improve it for numbers < 10^(-4).
    # That is, for |x| < 1 we require |x| >= 10^(-15), and for |x| > 1 we require
    # it to be integer and be <= 10^DBL_DIG for the 'f' format to be used.
    # We don't lose precision, but make cases like "1e200" or "0.00001" look nicer.
    MAX_DECPT_FOR_F_FORMAT = DBL_DIG

    #
    # The maximum possible field width for my_gcvt() conversion.
    # (DBL_DIG + 2) significant digits + sign + "." + ("e-NNN" or MAX_DECPT_FOR_F_FORMAT zeros for cases when |x|<1 and the 'f' format is used).
    MY_GCVT_MAX_FIELD_WIDTH = (DBL_DIG + 4 + MY_MAX(5, MAX_DECPT_FOR_F_FORMAT))

    extern char *llstr(longlong value,char *buff)
    extern char *ullstr(longlong value,char *buff)

    extern char *int2str(long val, char *dst, int radix, int upcase)
    extern char *int10_to_str(long val,char *dst,int radix)
    extern char *str2int(const char *src,int radix,long lower,long upper, long *val)
    longlong my_strtoll10(const char *nptr, char **endptr, int *error)
    # #if SIZEOF_LONG == SIZEOF_LONG_LONG
    ll2str = lambda A,B,C,D: int2str((A),(B),(C),(D))
    longlong10_to_str = lambda A,B,C: int10_to_str((A),(B),(C))
    # #undef strtoll
    strtoll = lambda A,B,C: strtol((A),(B),(C))
    strtoull = lambda A,B,C: strtoul((A),(B),(C))
    # #else
    extern char *ll2str(longlong val,char *dst,int radix, int upcase)
    extern char *longlong10_to_str(longlong val,char *dst,int radix)
    # #endif
    longlong2str = lambda A,B,C: ll2str((A),(B),(C),1)

    # #if defined(__cplusplus)
# #endif

#
# LEX_STRING -- a pair of a C-string and its length.
# (it's part of the plugin API as a MYSQL_LEX_STRING)
# Ditto LEX_CSTRING/MYSQL_LEX_CSTRING.

import mysql.mysql_lex_string  # surely this is on PyPI
LEX_STRING = struct st_mysql_lex_string
LEX_CSTRING = struct st_mysql_const_lex_string

STRING_WITH_LEN = lambda X: (X), ((len(X) - 1))
USTRING_WITH_LEN = lambda X: (X), ((len(X) - 1))
C_STRING_WITH_LEN = lambda X: ((X)), ((len(X) - 1))


#
# Skip trailing space.
#
# On most systems reading memory in larger chunks (ideally equal to the size of the chinks that the machine physically reads from memory) causes fewer memory
# access loops and hence increased performance.
# This is why the 'int' type is used : it's closest to that (according to how it's defined in C).
# So when we determine the amount of whitespace at the end of a string we do
# the following :
# 1. We divide the string into 3 zones :
# a) from the start of the string (__start) to the first multiple
# of sizeof(int)  (__start_words)
# b) from the end of the string (__end) to the last multiple of sizeof(int)
# (__end_words)
# c) a zone that is aligned to sizeof(int) and can be safely accessed
# through an int *
# 2. We start comparing backwards from (c) char-by-char. If all we find is
# space then we continue
# 3. If there are elements in zone (b) we compare them as unsigned ints to a
# int mask (SPACE_INT) consisting of all spaces
# 4. Finally we compare the remaining part (a) of the string char by char.
# This covers for the last non-space unsigned int from 3. (if any)
#
# This algorithm works well for relatively larger strings, but it will slow
# the things down for smaller strings (because of the additional calculations and checks compared to the naive method). Thus the barrier of length 20
# is added.
#
# @param     ptr   pointer to the input string
# @param     len   the length of the string
# @return          the last non-space character
# #if defined(__sparc) || defined(__sparcv9)
def skip_trailing_space(ptr, len) -> "uchar":
    # SPACE_INT is a word that contains only spaces
    # #if SIZEOF_INT == 4
    SPACE_INT = 0x20202020
    # #elif SIZEOF_INT == 8
    SPACE_INT = 0x2020202020202020
    # #else
    # #error define the appropriate constant for a word full of spaces
    # #endif

    end = ptr + len

    if len > 20:
        end_words = (intptr)
        ((end) / SIZEOF_INT * SIZEOF_INT)
        start_words = (intptr)
        (((ptr) + SIZEOF_INT - 1) / SIZEOF_INT * SIZEOF_INT)

        DBUG_ASSERT(end_words > ptr)
        while end > end_words and end[-1] == 0x20:
            end -= 1
        if end[-1] == 0x20 and start_words < end_words:
            while end > start_words and (end)[-1] == SPACE_INT:
                end -= SIZEOF_INT
    while end > ptr and end[-1] == 0x20:
        end -= 1
    return (end)
# #else
#
# Reads 8 bytes at a time, ignoring alignment.
# We use uint8korr, which is fast (it simply reads a *ulonglong)
# on all platforms, except sparc.
def skip_trailing_space(ptr, len) -> "uchar":
    end = ptr + len
    while end - ptr >= 8:
        if uint8korr(end-8) != 0x2020202020202020:
            break
        end-= 8
    while end > ptr and end[-1] == 0x20:
        end -= 1
    return (end)
# #endif

def lex_string_set(lex_str, c_str) -> None:
    lex_str.str= c_str
    lex_str.length= strlen(c_str)

def lex_cstring_set(lex_str, c_str) -> None:
    lex_str.str= c_str
    lex_str.length= strlen(c_str)

# #endif
