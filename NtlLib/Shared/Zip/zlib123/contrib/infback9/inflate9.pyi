# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/contrib/infback9/inflate9.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/contrib/infback9/inflate9.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# inflate9.h -- internal inflate state definition
# Copyright (C) 1995-2003 Mark Adler
# For conditions of distribution and use, see copyright notice in zlib.h

# WARNING: this file should *not* be used by applications. It is
# part of the implementation of the compression library and is
# subject to change. Applications should only use zlib.h.

# Possible inflate modes between inflate() calls
# typedef enum  (no idea what this block is)
if True:
    TYPE, /* i: waiting for type bits, including last-flag bit */
    STORED, /* i: waiting for stored size (length and complement) */
    TABLE, /* i: waiting for dynamic block table lengths */
    LEN, /* i: waiting for length/lit code */
    DONE, /* finished check, done -= 1 remain here until reset */
    BAD /* got a data error -= 1 remain here until reset */

#
# State transitions between above modes -
#
# (most modes can go to the BAD mode -- not shown for clarity)
#
# Read deflate blocks:
# TYPE -> STORED or TABLE or LEN or DONE
# STORED -> TYPE
# TABLE -> LENLENS -> CODELENS -> LEN
# Read deflate codes:
# LEN -> LEN or TYPE

# state maintained between inflate() calls.  Approximately 7K bytes.
@dataclass  # was a struct
class inflate_state:
    # sliding window
    unsigned char FAR *window
    /* allocated sliding window, if needed */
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
