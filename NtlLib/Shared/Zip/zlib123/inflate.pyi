# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/inflate.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/inflate.h` (116 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# inflate.h -- internal inflate state definition
# Copyright (C) 1995-2004 Mark Adler
# For conditions of distribution and use, see copyright notice in zlib.h

# WARNING: this file should *not* be used by applications. It is
# part of the implementation of the compression library and is
# subject to change. Applications should only use zlib.h.

# define NO_GZIP when compiling if you want to disable gzip header and
# trailer decoding by inflate().  NO_GZIP would be used to avoid linking in
# the crc code when it is not needed.  For shared libraries, gzip decoding
# should be left enabled.
# #ifndef NO_GZIP  (preprocessor? i barely know her)
GUNZIP = True
# #endif

# Possible inflate modes between inflate() calls
# typedef enum  (no idea what this block is)
if True:
    HEAD, /* i: waiting for magic header */
    FLAGS, /* i: waiting for method and flags (gzip) */
    TIME, /* i: waiting for modification time (gzip) */
    OS, /* i: waiting for extra flags and operating system (gzip) */
    EXLEN, /* i: waiting for extra length (gzip) */
    EXTRA, /* i: waiting for extra bytes (gzip) */
    NAME, /* i: waiting for end of file name (gzip) */
    COMMENT, /* i: waiting for end of comment (gzip) */
    HCRC, /* i: waiting for header crc (gzip) */
    DICTID, /* i: waiting for dictionary check value */
    DICT, /* waiting for inflateSetDictionary() call */
    TYPE, /* i: waiting for type bits, including last-flag bit */
    TYPEDO, /* i: same, but skip check to exit inflate on block */
    STORED, /* i: waiting for stored size (length and complement) */
    COPY, /* i/o: waiting for input or output to copy stored block */
    TABLE, /* i: waiting for dynamic block table lengths */
    LENLENS, /* i: waiting for code length code lengths */
    CODELENS, /* i: waiting for length/lit and distance code lengths */
    LEN, /* i: waiting for length/lit code */
    LENEXT, /* i: waiting for length extra bits */
    DIST, /* i: waiting for distance code */
    DISTEXT, /* i: waiting for distance extra bits */
    MATCH, /* o: waiting for output space to copy string */
    LIT, /* o: waiting for output space to write literal */
    CHECK, /* i: waiting for 32-bit check value */
    LENGTH, /* i: waiting for 32-bit length (gzip) */
    DONE, /* finished check, done -= 1 remain here until reset */
    BAD, /* got a data error -= 1 remain here until reset */
    MEM, /* got an inflate() memory error -= 1 remain here until reset */
    SYNC /* looking for synchronization bytes to restart inflate() */

#
# State transitions between above modes -
#
# (most modes can go to the BAD or MEM mode -- not shown for clarity)
#
# Process header:
# HEAD -> (gzip) or (zlib)
# (gzip) -> FLAGS -> TIME -> OS -> EXLEN -> EXTRA -> NAME
# NAME -> COMMENT -> HCRC -> TYPE
# (zlib) -> DICTID or TYPE
# DICTID -> DICT -> TYPE
# Read deflate blocks:
# TYPE -> STORED or TABLE or LEN or CHECK
# STORED -> COPY -> TYPE
# TABLE -> LENLENS -> CODELENS -> LEN
# Read deflate codes:
# LEN -> LENEXT or LIT or TYPE
# LENEXT -> DIST -> DISTEXT -> MATCH -> LEN
# LIT -> LEN
# Process trailer:
# CHECK -> LENGTH -> DONE

# state maintained between inflate() calls.  Approximately 7K bytes.
@dataclass  # was a struct
class inflate_state:
    self.mode: "inflate_mode" = None
    /* current inflate mode */
    self.last: "int" = None
    /* True if processing last block */
    self.wrap: "int" = None
    /* bit 0 True for zlib, bit 1 True for gzip */
    self.havedict: "int" = None
    /* True if dictionary provided */
    int flags; /* gzip header method and flags (0 if zlib) */
    unsigned dmax; /* zlib header max distance (INFLATE_STRICT) */
    self.check: "long" = None
    /* protected copy of check value */
    self.total: "long" = None
    /* protected copy of output count */
    self.head: "gz_headerp" = None
    /* where to save gzip header information */
    # sliding window
    self.wbits: "unsigned" = None
    /* log base 2 of requested window size */
    self.wsize: "unsigned" = None
    /* window size or zero if not using window */
    self.whave: "unsigned" = None
    /* valid bytes in the window */
    self.write: "unsigned" = None
    /* window write index */
    unsigned char FAR *window
    /* allocated sliding window, if needed */
    # bit accumulator
    self.hold: "long" = None
    /* input bit accumulator */
    self.bits: "unsigned" = None
    /* number of bits in "in" */
    # for string and stored block copying
    self.length: "unsigned" = None
    /* literal or length of data to copy */
    self.offset: "unsigned" = None
    /* distance back to copy string from */
    # for table and code decoding
    self.extra: "unsigned" = None
    /* extra bits needed */
    # fixed and dynamic code tables
    code const FAR *lencode
    /* starting table for length/literal codes */
    code const FAR *distcode
    /* starting table for distance codes */
    self.lenbits: "unsigned" = None
    /* index bits for lencode */
    self.distbits: "unsigned" = None
    /* index bits for distcode */
    # dynamic table building
    self.ncode: "unsigned" = None
    /* number of code length code lengths */
    self.nlen: "unsigned" = None
    /* number of length code lengths */
    self.ndist: "unsigned" = None
    /* number of distance code lengths */
    self.have: "unsigned" = None
    /* number of code lengths in lens[] */
    code FAR *next
    /* next available space in codes[] */
    self.lens = [None] * 320  # was short[320]
    /* temporary storage for code lengths */
    self.work = [None] * 288  # was short[288]
    /* work area for code table building */
    self.codes = [None] * ENOUGH  # was code[ENOUGH]
    /* space for code tables */
