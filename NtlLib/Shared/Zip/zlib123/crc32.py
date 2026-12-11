# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/crc32.py

Python module, lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/crc32.c` (424 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# crc32.c -- compute the CRC-32 of a data stream
# Copyright (C) 1995-2005 Mark Adler
# For conditions of distribution and use, see copyright notice in zlib.h
#
# Thanks to Rodney Brown <rbrown64@csc.com.au> for his contribution of faster
# CRC methods: exclusive-oring 32 bits of data at a time, and pre-computing
# tables for updating the shift register in one step with three exclusive-ors
# instead of four steps with four exclusive-ors.  This results in about a
# factor of two increase in speed on a Power PC G4 (PPC7455) using gcc -O3.

# @(#) $Id$

#
# Note on the use of DYNAMIC_CRC_TABLE: there is no mutex or semaphore
# protection on the static variables used to control the first-use generation
# of the crc tables.  Therefore, if you #define DYNAMIC_CRC_TABLE, you should
# first call get_crc_table() to initialize the tables before allowing more than
# one thread to use crc32().

# #ifdef MAKECRCH  (preprocessor? i barely know her)
import stdio  # surely this is on PyPI
# #ifndef DYNAMIC_CRC_TABLE
DYNAMIC_CRC_TABLE = True
# #endif /* !DYNAMIC_CRC_TABLE */
# #endif /* MAKECRCH */

from zutil.h______.__for_STDC_and_FAR_definitions__. import *  # noqa: F403 (it is fine)

local = static

# Find a four-byte integer type for crc32_little() and crc32_big().
# #ifndef NOBYFOUR
# #ifdef STDC           /* need ANSI C limits.h to determine sizes */
import limits  # surely this is on PyPI
BYFOUR = True
# #if (UINT_MAX == 0xffffffffUL)
u4 = unsigned int
# #else
# #if (ULONG_MAX == 0xffffffffUL)
u4 = unsigned long
# #else
# #if (USHRT_MAX == 0xffffffffUL)
u4 = unsigned short
# #else
# #undef BYFOUR     /* can't find a four-byte integer type! */
# #endif
# #endif
# #endif
# #endif /* STDC */
# #endif /* !NOBYFOUR */

# Definitions for doing the crc four data bytes at a time.
# #ifdef BYFOUR
REV = lambda w: (((w)>>24)+(((w)>>8)&0xff00)+
(((w)&0xff00)<<8)+(((w)&0xff)<<24))
def OF(unsigned) -> "local unsigned long crc32_little": ...
def OF(unsigned) -> "local unsigned long crc32_big": ...
TBLS = 8
# #else
TBLS = 1
# #endif /* BYFOUR */

# Local functions for crc concatenation
def OF(vec) -> "local unsigned long gf2_matrix_times": ...
def OF(mat) -> "local void gf2_matrix_square": ...

# #ifdef DYNAMIC_CRC_TABLE

local volatile int crc_table_empty = 1
local unsigned long FAR crc_table[TBLS][256]
def OF(void) -> "local void make_crc_table": ...
# #ifdef MAKECRCH
def OF(FAR) -> "local void write_table": ...
# #endif /* MAKECRCH */
#
# Generate tables for a byte-wise 32-bit CRC calculation on the polynomial:
# x^32+x^26+x^23+x^22+x^16+x^12+x^11+x^10+x^8+x^7+x^5+x^4+x^2+x+1.
#
# Polynomials over GF(2) are represented in binary, one bit per coefficient,
# with the lowest powers in the most significant bit.  Then adding polynomials
# is just exclusive-or, and multiplying a polynomial by x is a right shift by
# one.  If we call the above polynomial p, and represent a byte as the
# polynomial q, also with the lowest power in the most significant bit (so the byte 0xb1 is the polynomial x^7+x^3+x+1), then the CRC is (q*x^32) mod p,
# where a mod b means the remainder after dividing a by b.
#
# This calculation is done using the shift-register method of multiplying and
# taking the remainder.  The register is initialized to zero, and for each
# incoming bit, x^32 is added mod p to the register if the bit is a one (where x^32 mod p is p+x^32 = x^26+...+1), and the register is multiplied mod p by
# x (which is shifting right by one and adding x^32 mod p if the bit shifted out is a one).  We start with the highest power (least significant bit) of
# q and repeat for all eight bits of q.
#
# The first table is simply the CRC of all possible eight bit values.  This is
# all the information needed to generate CRCs on data a byte at a time for all
# combinations of CRC register values and incoming bytes.  The remaining tables
# allow for word-at-a-time CRC calculation for both big-endian and little-
# endian machines, where a word is four bytes.
def make_crc_table() -> "local void":
    c: "long" = None
    int n, k
    poly: "long" = None
    /* polynomial exclusive-or pattern */
    # terms of polynomial defining this crc (except x^32):
    first = 1
    /* flag to limit concurrent making */
    p = [0,1,2,4,5,7,8,10,11,12,16,22,23,26]

    # See if another task is already doing this (not thread-safe, but better
    # than nothing -- significantly reduces duration of vulnerability in
    # case the advice about DYNAMIC_CRC_TABLE is ignored)
    if first:
        first = 0

        # make exclusive-or pattern from polynomial (0xedb88320UL)
        poly = 0
        for n in range(0, len(p)/len(unsigned char)):
            poly |= 1 << (31 - p[n])

        # generate a crc for every 8-bit value
        for n in range(0, 256):
            c = n
            for k in range(0, 8):
                c = c & 1 ? poly ^ (c >> 1) : c >> 1
            crc_table[0][n] = c

        # #ifdef BYFOUR
        # generate crc for each value followed by one, two, and three zeros,
        # and then the byte reversal of those as well as the first table
        for n in range(0, 256):
            c = crc_table[0][n]
            crc_table[4][n] = REV(c)
            for k in range(1, 4):
                c = crc_table[0][c & 0xff] ^ (c >> 8)
                crc_table[k][n] = c
                crc_table[k + 4][n] = REV(c)
        # #endif /* BYFOUR */

        crc_table_empty = 0
    else:
        { /* not first */
    # wait for the other guy to finish (not efficient, but rare)
    while crc_table_empty:
        pass  # TODO(snake): port the rest of this

# #ifdef MAKECRCH
# write out CRC tables to crc32.h
if True:  # scoped block (python does not have those, so here is an if)
    out: "FILE" = None

    out = fopen("crc32.h", "w")
    if out == None:
        return
    fprintf(out, "/* crc32.h -- tables for rapid CRC calculation\n")
    fprintf(out, " * Generated automatically by crc32.c\n */\n\n")
    fprintf(out, "local const unsigned long FAR ")
    fprintf(out, "crc_table[TBLS][256] =\n{\n  {\n")
    write_table(out, crc_table[0])
    # #ifdef BYFOUR
    fprintf(out, "#ifdef BYFOUR\n")
    for k in range(1, 8):
        fprintf(out, " },\n
        write_table(out, crc_table[k])
    fprintf(out, "#endif\n")
    # #endif /* BYFOUR */
    fprintf(out, "  }\n};\n")
    fclose(out)
# #endif /* MAKECRCH */

# #ifdef MAKECRCH
def write_table(out, table) -> "local void":
    out: "FILE" = None
const unsigned long FAR *table
    n: "int" = None

    for n in range(0, 256):
        fprintf(out, "%s0x%08lxUL%s", n % 5 ? "" : "    ", table[n], n == 255 ? "\n" : (n % 5 == 4 ? ",\n" : ", "))
# #endif /* MAKECRCH */

# #else /* !DYNAMIC_CRC_TABLE */
# ========================================================================
# Tables of CRC-32s of all single-byte values, made by make_crc_table().
from crc32 import *  # noqa: F403 (it is fine)
# #endif /* DYNAMIC_CRC_TABLE */

# =========================================================================
# This function can be used by asm versions of crc32()
def get_crc_table() -> "long FAR * ZEXPORT":
    # #ifdef DYNAMIC_CRC_TABLE
    if crc_table_empty:
        make_crc_table()
    # #endif /* DYNAMIC_CRC_TABLE */
    return (const unsigned long FAR *)crc_table

# =========================================================================
DO1 = crc = crc_table[0][(crc ^ (*buf += 1)) & 0xff] ^ (crc >> 8)
DO8 = DO1; DO1; DO1; DO1; DO1; DO1; DO1; DO1

# =========================================================================
def crc32(crc, buf, len) -> "long ZEXPORT":
    crc: "long" = None
const unsigned char FAR *buf
len: "unsigned" = None
    if buf == Z_NULL:
        return 0

    # #ifdef DYNAMIC_CRC_TABLE
    if crc_table_empty:
        make_crc_table()
    # #endif /* DYNAMIC_CRC_TABLE */

    # #ifdef BYFOUR
    if len(void *) == len(ptrdiff_t):
        endian: "u4" = None

        endian = 1
        if *((endian)):
            return crc32_little(crc, buf, len)
        else:
            return crc32_big(crc, buf, len)
    # #endif /* BYFOUR */
    crc = crc ^ 0xffffffff
    while len >= 8:
        DO8
        len -= 8
    if len:
        do
        DO1
    if not (len -= 1): break  # end of do-while
    return crc ^ 0xffffffff

# #ifdef BYFOUR

# =========================================================================
DOLIT4 = c ^= *buf4 += 1;
c = crc_table[3][c & 0xff] ^ crc_table[2][(c >> 8) & 0xff] ^ \
crc_table[1][(c >> 16) & 0xff] ^ crc_table[0][c >> 24]
DOLIT32 = DOLIT4; DOLIT4; DOLIT4; DOLIT4; DOLIT4; DOLIT4; DOLIT4; DOLIT4

# =========================================================================
def crc32_little(crc, buf, len) -> "local unsigned long":
    crc: "long" = None
const unsigned char FAR *buf
len: "unsigned" = None
    register u4 c
    register const u4 FAR *buf4

    c = crc
    c = ~c
    while len and (buf & 3):
        c = crc_table[0][(c ^ *buf += 1) & 0xff] ^ (c >> 8)
        len -= 1

    buf4 = (const u4 FAR *)(const void FAR *)buf
    while len >= 32:
        DOLIT32
        len -= 32
    while len >= 4:
        DOLIT4
        len -= 4
    buf = (const unsigned char FAR *)buf4

    if len:
        do
        c = crc_table[0][(c ^ *buf += 1) & 0xff] ^ (c >> 8)
    if not (len -= 1): break  # end of do-while
    c = ~c
    return c

# =========================================================================
DOBIG4 = c ^= *buf4 += 1;
c = crc_table[4][c & 0xff] ^ crc_table[5][(c >> 8) & 0xff] ^ \
crc_table[6][(c >> 16) & 0xff] ^ crc_table[7][c >> 24]
DOBIG32 = DOBIG4; DOBIG4; DOBIG4; DOBIG4; DOBIG4; DOBIG4; DOBIG4; DOBIG4

# =========================================================================
def crc32_big(crc, buf, len) -> "local unsigned long":
    crc: "long" = None
const unsigned char FAR *buf
len: "unsigned" = None
    register u4 c
    register const u4 FAR *buf4

    c = REV(crc)
    c = ~c
    while len and (buf & 3):
        c = crc_table[4][(c >> 24) ^ *buf += 1] ^ (c << 8)
        len -= 1

    buf4 = (const u4 FAR *)(const void FAR *)buf
    buf4 -= 1
    while len >= 32:
        DOBIG32
        len -= 32
    while len >= 4:
        DOBIG4
        len -= 4
    buf4 += 1
    buf = (const unsigned char FAR *)buf4

    if len:
        do
        c = crc_table[4][(c >> 24) ^ *buf += 1] ^ (c << 8)
    if not (len -= 1): break  # end of do-while
    c = ~c
    return (REV(c))

# #endif /* BYFOUR */

GF2_DIM = 32 /* dimension of GF(2) vectors (length of CRC) */

# =========================================================================
def gf2_matrix_times(mat, vec) -> "local unsigned long":
    mat: "long" = None
vec: "long" = None
    sum: "long" = None

    sum = 0
    while vec:
        if vec & 1:
            sum ^= *mat
        vec >>= 1
        mat += 1
    return sum

# =========================================================================
def gf2_matrix_square(square, mat) -> "local void":
    square: "long" = None
mat: "long" = None
    n: "int" = None

    for n in range(0, GF2_DIM):
        square[n] = gf2_matrix_times(mat, mat[n])

# =========================================================================
def crc32_combine(crc1, crc2, len2) -> "uLong ZEXPORT":
    crc1: "uLong" = None
crc2: "uLong" = None
len2: "z_off_t" = None
    n: "int" = None
    row: "long" = None
    even = [None] * GF2_DIM  # was long[GF2_DIM]
    /* even-power-of-two zeros operator */
    odd = [None] * GF2_DIM  # was long[GF2_DIM]
    /* odd-power-of-two zeros operator */

    # degenerate case
    if len2 == 0:
        return crc1

    # put operator for one zero bit in odd
    odd[0] = 0xedb88320
    /* CRC-32 polynomial */
    row = 1
    for n in range(1, GF2_DIM):
        odd[n] = row
        row <<= 1

    # put operator for two zero bits in even
    gf2_matrix_square(even, odd)

    # put operator for four zero bits in odd
    gf2_matrix_square(odd, even)

    # apply len2 zeros to crc1 (first square will put the operator for one
    # zero byte, eight zero bits, in even)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        # apply zeros operator for this bit of len2
        gf2_matrix_square(even, odd)
        if len2 & 1:
            crc1 = gf2_matrix_times(even, crc1)
        len2 >>= 1

        # if no more bits set, then done
        if len2 == 0:
            break

        # another iteration of the loop with odd and even swapped
        gf2_matrix_square(odd, even)
        if len2 & 1:
            crc1 = gf2_matrix_times(odd, crc1)
        len2 >>= 1

        # if no more bits set, then done
    if not (len2 != 0): break  # end of do-while

    # return combined crc
    crc1 ^= crc2
    return crc1
