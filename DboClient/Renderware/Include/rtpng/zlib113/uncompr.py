# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpng/zlib113/uncompr.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtpng/zlib113/uncompr.c` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# uncompr.c -- decompress a memory buffer
# Copyright (C) 1995-1998 Jean-loup Gailly.
# For conditions of distribution and use, see copyright notice in zlib.h

# @(#) $Id: //RenderWare/RW37Active/rwsdk/tool/png/zlib113/uncompr.c#1 $

from zlib import *  # noqa: F403 (it is fine)

# ===========================================================================
# Decompresses the source buffer into the destination buffer.  sourceLen is
# the byte length of the source buffer. Upon entry, destLen is the total
# size of the destination buffer, which must be large enough to hold the
# entire uncompressed data. (The size of the uncompressed data must have been saved previously by the compressor and transmitted to the decompressor by some mechanism outside the scope of this compression library.)
# Upon exit, destLen is the actual size of the compressed buffer.
# This function can be used to decompress a whole file at once if the
# input file is mmap'ed.
#
# uncompress returns Z_OK if success, Z_MEM_ERROR if there was not
# enough memory, Z_BUF_ERROR if there was not enough room in the output
# buffer, or Z_DATA_ERROR if the input data was corrupted.
def uncompress(dest, destLen, source, sourceLen) -> "int ZEXPORT":
    dest: "Bytef" = None
destLen: "uLongf" = None
source: "Bytef" = None
sourceLen: "uLong" = None
    stream: "z_stream" = None
    err: "int" = None

    stream.next_in = source
    stream.avail_in = sourceLen
    # Check for source > 64K on 16-bit machine:
    if stream.avail_in != sourceLen:
        return Z_BUF_ERROR

    stream.next_out = dest
    stream.avail_out = (uInt)*destLen
    if stream.avail_out != *destLen:
        return Z_BUF_ERROR

    stream.zalloc = (alloc_func)0
    stream.zfree = (free_func)0

    err = inflateInit(stream)
    if err != Z_OK:
        return err

    err = inflate(stream, Z_FINISH)
    if err != Z_STREAM_END:
        inflateEnd(stream)
        return err == Z_OK ? Z_BUF_ERROR : err
    *destLen = stream.total_out

    err = inflateEnd(stream)
    return err
