# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/compress.py

Python module, lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/compress.c` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# compress.c -- compress a memory buffer
# Copyright (C) 1995-2003 Jean-loup Gailly.
# For conditions of distribution and use, see copyright notice in zlib.h

# @(#) $Id$

ZLIB_INTERNAL = True
from zlib import *  # noqa: F403 (it is fine)

# ===========================================================================
# Compresses the source buffer into the destination buffer. The level
# parameter has the same meaning as in deflateInit.  sourceLen is the byte
# length of the source buffer. Upon entry, destLen is the total size of the
# destination buffer, which must be at least 0.1% larger than sourceLen plus
# 12 bytes. Upon exit, destLen is the actual size of the compressed buffer.
#
# compress2 returns Z_OK if success, Z_MEM_ERROR if there was not enough
# memory, Z_BUF_ERROR if there was not enough room in the output buffer,
# Z_STREAM_ERROR if the level parameter is invalid.
def compress2(dest, destLen, source, sourceLen, level) -> "int ZEXPORT":
    dest: "Bytef" = None
destLen: "uLongf" = None
source: "Bytef" = None
sourceLen: "uLong" = None
level: "int" = None
    stream: "z_stream" = None
    err: "int" = None

    stream.next_in = source
    stream.avail_in = sourceLen
    # #ifdef MAXSEG_64K  (preprocessor? i barely know her)
    # Check for source > 64K on 16-bit machine:
    if stream.avail_in != sourceLen:
        return Z_BUF_ERROR
    # #endif
    stream.next_out = dest
    stream.avail_out = (uInt)*destLen
    if stream.avail_out != *destLen:
        return Z_BUF_ERROR

    stream.zalloc = (alloc_func)0
    stream.zfree = (free_func)0
    stream.opaque = (voidpf)0

    err = deflateInit(stream, level)
    if err != Z_OK:
        return err

    err = deflate(stream, Z_FINISH)
    if err != Z_STREAM_END:
        deflateEnd(stream)
        return err == Z_OK ? Z_BUF_ERROR : err
    *destLen = stream.total_out

    err = deflateEnd(stream)
    return err

# ===========================================================================
def compress(dest, destLen, source, sourceLen) -> "int ZEXPORT":
    dest: "Bytef" = None
destLen: "uLongf" = None
source: "Bytef" = None
sourceLen: "uLong" = None
    return compress2(dest, destLen, source, sourceLen, Z_DEFAULT_COMPRESSION)

# ===========================================================================
# If the default memLevel or windowBits for deflateInit() is changed, then
# this function needs to be updated.
def compressBound(sourceLen) -> "uLong ZEXPORT":
    sourceLen: "uLong" = None
    return sourceLen + (sourceLen >> 12) + (sourceLen >> 14) + 11
