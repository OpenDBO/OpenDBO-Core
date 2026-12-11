# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/md5.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/md5.c` (569 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*
* RFC 1321 compliant MD5 implementation
*
* Based on XySSL: Copyright (C) 2006-2008 Christophe Devine
*
* Copyright (C) 2009 Paul Bakker <polarssl_maintainer at polarssl dot org>
*
* This program is free software
you can redistribute it and/or modify
* it under the terms of the GNU General Public License as published by
* the Free Software Foundation
either version 2 of the License, or
* (at your option) any later version.
*
* This program is distributed in the hope that it will be useful,
* but WITHOUT ANY WARRANTY
without even the implied warranty of
* MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
* GNU General Public License for more details.
*
* You should have received a copy of the GNU General Public License along
* with self program
if not, write to the Free Software Foundation, Inc.,
* 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.
*/
#
# The MD5 algorithm was designed by Ron Rivest in 1991.
#
# http://www.ietf.org/rfc/rfc1321.txt

##include "polarssl/config.h"

##if defined(POLARSSL_MD5_C)
# #pragma warning (disable : 4996)

from md5 import *  # noqa: F403 (it is fine)

import string  # surely this is on PyPI
import stdio  # surely this is on PyPI

#
# 32-bit integer manipulation macros (little endian)
# #ifndef GET_ULONG_LE  (preprocessor? i barely know her)
GET_ULONG_LE = lambda n,b,i: None
{ \
(n) = ( (b)[(i) ] ) \
| ( (b)[(i) + 1] << 8 ) \
| ( (b)[(i) + 2] << 16 ) \
| ( (b)[(i) + 3] << 24 ); \
# #endif

# #ifndef PUT_ULONG_LE
PUT_ULONG_LE = lambda n,b,i: None
{ \
(b)[(i) ] = ( (n) ); \
(b)[(i) + 1] = ( (n) >> 8 ); \
(b)[(i) + 2] = ( (n) >> 16 ); \
(b)[(i) + 3] = ( (n) >> 24 ); \
# #endif

#
# MD5 context setup
def md5_starts(ctx) -> None:
    ctx.total[0] = 0
    ctx.total[1] = 0

    ctx.state[0] = 0x67452301
    ctx.state[1] = 0xEFCDAB89
    ctx.state[2] = 0x98BADCFE
    ctx.state[3] = 0x10325476

def md5_process(ctx, data) -> None:
    unsigned long X[16], A, B, C, D

    GET_ULONG_LE( X[ 0], data, 0 )
    GET_ULONG_LE( X[ 1], data, 4 )
    GET_ULONG_LE( X[ 2], data, 8 )
    GET_ULONG_LE( X[ 3], data, 12 )
    GET_ULONG_LE( X[ 4], data, 16 )
    GET_ULONG_LE( X[ 5], data, 20 )
    GET_ULONG_LE( X[ 6], data, 24 )
    GET_ULONG_LE( X[ 7], data, 28 )
    GET_ULONG_LE( X[ 8], data, 32 )
    GET_ULONG_LE( X[ 9], data, 36 )
    GET_ULONG_LE( X[10], data, 40 )
    GET_ULONG_LE( X[11], data, 44 )
    GET_ULONG_LE( X[12], data, 48 )
    GET_ULONG_LE( X[13], data, 52 )
    GET_ULONG_LE( X[14], data, 56 )
    GET_ULONG_LE( X[15], data, 60 )

    S = lambda x,n: ((x << n) | ((x & 0xFFFFFFFF) >> (32 - n)))

    P = lambda a,b,c,d,k,s,t: None
    { \
    a += F(b,c,d) + X[k] + t; a = S(a,s) + b; \

A = ctx.state[0]
B = ctx.state[1]
C = ctx.state[2]
D = ctx.state[3]

F = lambda x,y,z: (z ^ (x & (y ^ z)))

def P(arg0, arg1, arg2, arg3, xD76AA478): ...
def P(arg0, arg1, arg2, arg3, xE8C7B756): ...
def P(arg0, arg1, arg2, arg3, x242070DB): ...
def P(arg0, arg1, arg2, arg3, xC1BDCEEE): ...
def P(arg0, arg1, arg2, arg3, xF57C0FAF): ...
def P(arg0, arg1, arg2, arg3, x4787C62A): ...
def P(arg0, arg1, arg2, arg3, xA8304613): ...
def P(arg0, arg1, arg2, arg3, xFD469501): ...
def P(arg0, arg1, arg2, arg3, x698098D8): ...
def P(arg0, arg1, arg2, arg3, x8B44F7AF): ...
def P(arg0, arg1, arg2, arg3, xFFFF5BB1): ...
def P(arg0, arg1, arg2, arg3, x895CD7BE): ...
def P(arg0, arg1, arg2, arg3, x6B901122): ...
def P(arg0, arg1, arg2, arg3, xFD987193): ...
def P(arg0, arg1, arg2, arg3, xA679438E): ...
def P(arg0, arg1, arg2, arg3, x49B40821): ...

# #undef F

F = lambda x,y,z: (y ^ (z & (x ^ y)))

def P(arg0, arg1, arg2, arg3, xF61E2562): ...
def P(arg0, arg1, arg2, arg3, xC040B340): ...
def P(arg0, arg1, arg2, arg3, x265E5A51): ...
def P(arg0, arg1, arg2, arg3, xE9B6C7AA): ...
def P(arg0, arg1, arg2, arg3, xD62F105D): ...
def P(arg0, arg1, arg2, arg3, x02441453): ...
def P(arg0, arg1, arg2, arg3, xD8A1E681): ...
def P(arg0, arg1, arg2, arg3, xE7D3FBC8): ...
def P(arg0, arg1, arg2, arg3, x21E1CDE6): ...
def P(arg0, arg1, arg2, arg3, xC33707D6): ...
def P(arg0, arg1, arg2, arg3, xF4D50D87): ...
def P(arg0, arg1, arg2, arg3, x455A14ED): ...
def P(arg0, arg1, arg2, arg3, xA9E3E905): ...
def P(arg0, arg1, arg2, arg3, xFCEFA3F8): ...
def P(arg0, arg1, arg2, arg3, x676F02D9): ...
def P(arg0, arg1, arg2, arg3, x8D2A4C8A): ...

# #undef F

F = lambda x,y,z: (x ^ y ^ z)

def P(arg0, arg1, arg2, arg3, xFFFA3942): ...
def P(arg0, arg1, arg2, arg3, x8771F681): ...
def P(arg0, arg1, arg2, arg3, x6D9D6122): ...
def P(arg0, arg1, arg2, arg3, xFDE5380C): ...
def P(arg0, arg1, arg2, arg3, xA4BEEA44): ...
def P(arg0, arg1, arg2, arg3, x4BDECFA9): ...
def P(arg0, arg1, arg2, arg3, xF6BB4B60): ...
def P(arg0, arg1, arg2, arg3, xBEBFBC70): ...
def P(arg0, arg1, arg2, arg3, x289B7EC6): ...
def P(arg0, arg1, arg2, arg3, xEAA127FA): ...
def P(arg0, arg1, arg2, arg3, xD4EF3085): ...
def P(arg0, arg1, arg2, arg3, x04881D05): ...
def P(arg0, arg1, arg2, arg3, xD9D4D039): ...
def P(arg0, arg1, arg2, arg3, xE6DB99E5): ...
def P(arg0, arg1, arg2, arg3, x1FA27CF8): ...
def P(arg0, arg1, arg2, arg3, xC4AC5665): ...

# #undef F

F = lambda x,y,z: (y ^ (x | ~z))

def P(arg0, arg1, arg2, arg3, xF4292244): ...
def P(arg0, arg1, arg2, arg3, x432AFF97): ...
def P(arg0, arg1, arg2, arg3, xAB9423A7): ...
def P(arg0, arg1, arg2, arg3, xFC93A039): ...
def P(arg0, arg1, arg2, arg3, x655B59C3): ...
def P(arg0, arg1, arg2, arg3, x8F0CCC92): ...
def P(arg0, arg1, arg2, arg3, xFFEFF47D): ...
def P(arg0, arg1, arg2, arg3, x85845DD1): ...
def P(arg0, arg1, arg2, arg3, x6FA87E4F): ...
def P(arg0, arg1, arg2, arg3, xFE2CE6E0): ...
def P(arg0, arg1, arg2, arg3, xA3014314): ...
def P(arg0, arg1, arg2, arg3, x4E0811A1): ...
def P(arg0, arg1, arg2, arg3, xF7537E82): ...
def P(arg0, arg1, arg2, arg3, xBD3AF235): ...
def P(arg0, arg1, arg2, arg3, x2AD7D2BB): ...
def P(arg0, arg1, arg2, arg3, xEB86D391): ...

# #undef F

ctx.state[0] += A
ctx.state[1] += B
ctx.state[2] += C
ctx.state[3] += D

#
# MD5 process buffer
def md5_update(ctx, input, ilen) -> None:
    fill: "int" = None
    left: "long" = None

    if ilen <= 0:
        return

    left = ctx.total[0] & 0x3F
    fill = 64 - left

    ctx.total[0] += ilen
    ctx.total[0] &= 0xFFFFFFFF

    if ctx.total[0] < ilen:
        ctx.total[1]++

    if left and ilen >= fill:
        memcpy( (ctx.buffer + left), input, fill )
        md5_process( ctx, ctx.buffer )
        input += fill
        ilen -= fill
        left = 0

    while ilen >= 64:
        md5_process( ctx, input )
        input += 64
        ilen -= 64

    if ilen > 0:
        memcpy( (ctx.buffer + left), input, ilen )

static const unsigned char md5_padding[64] =
    0x80, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0

#
# MD5 final digest
def md5_finish(ctx, output) -> None:
    unsigned long last, padn
    unsigned long high, low
    msglen = [None] * 8  # was char[8]

    high = ( ctx.total[0] >> 29 )
    | ( ctx.total[1] << 3 )
    low = ( ctx.total[0] << 3 )

    PUT_ULONG_LE( low, msglen, 0 )
    PUT_ULONG_LE( high, msglen, 4 )

    last = ctx.total[0] & 0x3F
    padn = ( last < 56 ) ? ( 56 - last ) : ( 120 - last )

    md5_update( ctx, md5_padding, padn )
    md5_update( ctx, msglen, 8 )

    PUT_ULONG_LE( ctx.state[0], output, 0 )
    PUT_ULONG_LE( ctx.state[1], output, 4 )
    PUT_ULONG_LE( ctx.state[2], output, 8 )
    PUT_ULONG_LE( ctx.state[3], output, 12 )

#
# output = MD5( input buffer )
def md5(input, ilen, output) -> None:
    ctx: "md5_context" = None

    md5_starts( ctx )
    md5_update( ctx, input, ilen )
    md5_finish( ctx, output )

    memset( ctx, 0, len( md5_context ) )

#
# output = MD5( file contents )
def md5_file(path, output) -> "int":
    f: "FILE" = None
    n: "size_t" = None
    ctx: "md5_context" = None
    buf = [None] * 1024  # was char[1024]

    if ( f = fopen( path, "rb" ) ) == None:
        return ( 1 )

    md5_starts( ctx )

    while ( n = fread( buf, 1, len( buf ), f ) ) > 0:
        md5_update( ctx, buf, n )

    md5_finish( ctx, output )

    memset( ctx, 0, len( md5_context ) )

    if ferror( f ) != 0:
        fclose( f )
        return ( 2 )

    fclose( f )
    return ( 0 )

#
# MD5 HMAC context setup
def md5_hmac_starts(ctx, key, keylen) -> None:
    i: "int" = None
    sum = [None] * 16  # was char[16]

    if keylen > 64:
        md5( key, keylen, sum )
        keylen = 16
        key = sum

    memset( ctx.ipad, 0x36, 64 )
    memset( ctx.opad, 0x5C, 64 )

    for i in range(0, keylen):
        ctx.ipad[i] = ( ctx.ipad[i] ^ key[i] )
        ctx.opad[i] = ( ctx.opad[i] ^ key[i] )

    md5_starts( ctx )
    md5_update( ctx, ctx.ipad, 64 )

    memset( sum, 0, len( sum ) )

#
# MD5 HMAC process buffer
def md5_hmac_update(ctx, input, ilen) -> None:
    md5_update( ctx, input, ilen )

#
# MD5 HMAC final digest
def md5_hmac_finish(ctx, output) -> None:
    tmpbuf = [None] * 16  # was char[16]

    md5_finish( ctx, tmpbuf )
    md5_starts( ctx )
    md5_update( ctx, ctx.opad, 64 )
    md5_update( ctx, tmpbuf, 16 )
    md5_finish( ctx, output )

    memset( tmpbuf, 0, len( tmpbuf ) )

#
# output = HMAC-MD5( hmac key, input buffer )
def md5_hmac(key, keylen, input, ilen, output) -> None:
    ctx: "md5_context" = None

    md5_hmac_starts( ctx, key, keylen )
    md5_hmac_update( ctx, input, ilen )
    md5_hmac_finish( ctx, output )

    memset( ctx, 0, len( md5_context ) )

# #if defined(POLARSSL_SELF_TEST)
#
# RFC 1321 test vectors
static unsigned char md5_test_buf[7][81] =
    { "12345678901234567890123456789012345678901234567890123456789012" \
    "345678901234567890" }

static const int md5_test_buflen[7] =
    0, 1, 3, 14, 26, 62, 80

static const unsigned char md5_test_sum[7][16] =
    { 0xD4, 0x1D, 0x8C, 0xD9, 0x8F, 0x00, 0xB2, 0x04,
    0xE9, 0x80, 0x09, 0x98, 0xEC, 0xF8, 0x42, 0x7E },
    { 0x0C, 0xC1, 0x75, 0xB9, 0xC0, 0xF1, 0xB6, 0xA8,
    0x31, 0xC3, 0x99, 0xE2, 0x69, 0x77, 0x26, 0x61 },
    { 0x90, 0x01, 0x50, 0x98, 0x3C, 0xD2, 0x4F, 0xB0,
    0xD6, 0x96, 0x3F, 0x7D, 0x28, 0xE1, 0x7F, 0x72 },
    { 0xF9, 0x6B, 0x69, 0x7D, 0x7C, 0xB7, 0x93, 0x8D,
    0x52, 0x5A, 0x2F, 0x31, 0xAA, 0xF1, 0x61, 0xD0 },
    { 0xC3, 0xFC, 0xD3, 0xD7, 0x61, 0x92, 0xE4, 0x00,
    0x7D, 0xFB, 0x49, 0x6C, 0xCA, 0x67, 0xE1, 0x3B },
    { 0xD1, 0x74, 0xAB, 0x98, 0xD2, 0x77, 0xD9, 0xF5,
    0xA5, 0x61, 0x1C, 0x2C, 0x9F, 0x41, 0x9D, 0x9F },
    { 0x57, 0xED, 0xF4, 0xA2, 0x2B, 0xE3, 0xC9, 0x55,
    0xAC, 0x49, 0xDA, 0x2E, 0x21, 0x07, 0xB6, 0x7A }

#
# RFC 2202 test vectors
static unsigned char md5_hmac_test_key[7][26] =
    { "\x01\x02\x03\x04\x05\x06\x07\x08\x09\x0A\x0B\x0C\x0D\x0E\x0F\x10"
    "\x11\x12\x13\x14\x15\x16\x17\x18\x19" },

static const int md5_hmac_test_keylen[7] =
    16, 4, 16, 25, 16, 80, 80

static unsigned char md5_hmac_test_buf[7][74] =
    { "\xDD\xDD\xDD\xDD\xDD\xDD\xDD\xDD\xDD\xDD"
    "\xDD\xDD\xDD\xDD\xDD\xDD\xDD\xDD\xDD\xDD"
    "\xDD\xDD\xDD\xDD\xDD\xDD\xDD\xDD\xDD\xDD"
    "\xDD\xDD\xDD\xDD\xDD\xDD\xDD\xDD\xDD\xDD"
    "\xDD\xDD\xDD\xDD\xDD\xDD\xDD\xDD\xDD\xDD" },
    { "\xCD\xCD\xCD\xCD\xCD\xCD\xCD\xCD\xCD\xCD"
    "\xCD\xCD\xCD\xCD\xCD\xCD\xCD\xCD\xCD\xCD"
    "\xCD\xCD\xCD\xCD\xCD\xCD\xCD\xCD\xCD\xCD"
    "\xCD\xCD\xCD\xCD\xCD\xCD\xCD\xCD\xCD\xCD"
    "\xCD\xCD\xCD\xCD\xCD\xCD\xCD\xCD\xCD\xCD" },
    { "Test Using Larger Than Block-Size Key and Larger"
    " Than One Block-Size Data" }

static const int md5_hmac_test_buflen[7] =
    8, 28, 50, 50, 20, 54, 73

static const unsigned char md5_hmac_test_sum[7][16] =
    { 0x92, 0x94, 0x72, 0x7A, 0x36, 0x38, 0xBB, 0x1C,
    0x13, 0xF4, 0x8E, 0xF8, 0x15, 0x8B, 0xFC, 0x9D },
    { 0x75, 0x0C, 0x78, 0x3E, 0x6A, 0xB0, 0xB5, 0x03,
    0xEA, 0xA8, 0x6E, 0x31, 0x0A, 0x5D, 0xB7, 0x38 },
    { 0x56, 0xBE, 0x34, 0x52, 0x1D, 0x14, 0x4C, 0x88,
    0xDB, 0xB8, 0xC7, 0x33, 0xF0, 0xE8, 0xB3, 0xF6 },
    { 0x69, 0x7E, 0xAF, 0x0A, 0xCA, 0x3A, 0x3A, 0xEA,
    0x3A, 0x75, 0x16, 0x47, 0x46, 0xFF, 0xAA, 0x79 },
    { 0x56, 0x46, 0x1E, 0xF2, 0x34, 0x2E, 0xDC, 0x00,
    0xF9, 0xBA, 0xB9, 0x95 },
    { 0x6B, 0x1A, 0xB7, 0xFE, 0x4B, 0xD7, 0xBF, 0x8F,
    0x0B, 0x62, 0xE6, 0xCE, 0x61, 0xB9, 0xD0, 0xCD },
    { 0x6F, 0x63, 0x0F, 0xAD, 0x67, 0xCD, 0xA0, 0xEE,
    0x1F, 0xB1, 0xF5, 0x62, 0xDB, 0x3A, 0xA5, 0x3E }

#
# Checkup routine
def md5_self_test(verbose) -> "int":
    int i, buflen
    buf = [None] * 1024  # was char[1024]
    md5sum = [None] * 16  # was char[16]
    ctx: "md5_context" = None

    for i in range(0, 7):
        if verbose != 0:
            print( "  MD5 test #%d: ", i + 1 )

        md5( md5_test_buf[i], md5_test_buflen[i], md5sum )

        if memcmp( md5sum, md5_test_sum[i], 16 ) != 0:
            if verbose != 0:
                print( "failed\n" )

            return ( 1 )

        if verbose != 0:
            print( "passed\n" )

    if verbose != 0:
        print( "\n" )

    for i in range(0, 7):
        if verbose != 0:
            print( "  HMAC-MD5 test #%d: ", i + 1 )

        if i == 5 or i == 6:
            memset( buf, '\xAA', buflen = 80 )
            md5_hmac_starts( ctx, buf, buflen )
        else:
            md5_hmac_starts( ctx, md5_hmac_test_key[i], md5_hmac_test_keylen[i] )

        md5_hmac_update( ctx, md5_hmac_test_buf[i], md5_hmac_test_buflen[i] )

        md5_hmac_finish( ctx, md5sum )

        buflen = ( i == 4 ) ? 12 : 16

        if memcmp( md5sum, md5_hmac_test_sum[i], buflen ) != 0:
            if verbose != 0:
                print( "failed\n" )

            return ( 1 )

        if verbose != 0:
            print( "passed\n" )

    if verbose != 0:
        print( "\n" )

    return ( 0 )

# #endif

##endif
