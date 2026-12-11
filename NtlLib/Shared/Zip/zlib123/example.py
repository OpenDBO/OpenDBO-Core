# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/example.py

Python module, lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/example.c` (566 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# example.c -- usage example of the zlib compression library
# Copyright (C) 1995-2004 Jean-loup Gailly.
# For conditions of distribution and use, see copyright notice in zlib.h

# @(#) $Id$

import stdio  # surely this is on PyPI
from zlib import *  # noqa: F403 (it is fine)

# #ifdef STDC  (preprocessor? i barely know her)
import string  # surely this is on PyPI
import stdlib  # surely this is on PyPI
# #endif

# #if defined(VMS) || defined(RISCOS)
TESTFILE = "foo-gz"
# #else
TESTFILE = "foo.gz"
# #endif

CHECK_ERR = lambda err, msg: {
if err != Z_OK:
    { \
fprintf(stderr, "%s error: %d\n", msg, err); \
exit(1); \
\

hello = "hello, hello!"
# "hello world" would be more standard, but the repeated "hello"
# stresses the compression code better, sorry...

dictionary = "hello"
dictId: "uLong" = None
/* Adler32 value of the dictionary */

def OF(uncomprLen) -> "void test_compress": ...
def OF(uncomprLen) -> "void test_gzio": ...
def OF(comprLen) -> "void test_deflate": ...
def OF(uncomprLen) -> "void test_inflate": ...
def OF(uncomprLen) -> "void test_large_deflate": ...
def OF(uncomprLen) -> "void test_large_inflate": ...
def OF(comprLen) -> "void test_flush": ...
def OF(uncomprLen) -> "void test_sync": ...
def OF(comprLen) -> "void test_dict_deflate": ...
def OF(uncomprLen) -> "void test_dict_inflate": ...
def OF(argv) -> "int main": ...

# ===========================================================================
# Test compress() and uncompress()
def test_compress(compr, comprLen, uncompr, uncomprLen) -> None:
    Byte *compr, *uncompr
uLong comprLen, uncomprLen
    err: "int" = None
    len = strlen(hello)+1

    err = compress(compr, comprLen, hello, len)
    CHECK_ERR(err, "compress")

    strcpy(uncompr, "garbage")

    err = uncompress(uncompr, uncomprLen, compr, comprLen)
    CHECK_ERR(err, "uncompress")

    if strcmp(uncompr, hello):
        fprintf(stderr, "bad uncompress\n")
        exit(1)
    else:
        print("uncompress(): %s\n", uncompr)

# ===========================================================================
# Test read/write of .gz files
def test_gzio(fname, uncompr, uncomprLen) -> None:
    fname: "char" = None
    /* compressed file name */
uncompr: "Byte" = None
uncomprLen: "uLong" = None
    # #ifdef NO_GZCOMPRESS
    fprintf(stderr, "NO_GZCOMPRESS -- gz* functions cannot compress\n")
    # #else
    err: "int" = None
    len = strlen(hello)+1
    file: "gzFile" = None
    pos: "z_off_t" = None

    file = gzopen(fname, "wb")
    if file == None:
        fprintf(stderr, "gzopen error\n")
        exit(1)
    gzputc(file, 'h')
    if gzputs(file, "ello") != 4:
        fprintf(stderr, "gzputs err: %s\n", gzerror(file, err))
        exit(1)
    if gzprintf(file, ", %s!", "hello") != 8:
        fprintf(stderr, "gzprintf err: %s\n", gzerror(file, err))
        exit(1)
    gzseek(file, 1, SEEK_CUR); /* add one zero byte */
    gzclose(file)

    file = gzopen(fname, "rb")
    if file == None:
        fprintf(stderr, "gzopen error\n")
        exit(1)
    strcpy(uncompr, "garbage")

    if gzread(file, uncompr, uncomprLen) != len:
        fprintf(stderr, "gzread err: %s\n", gzerror(file, err))
        exit(1)
    if strcmp(uncompr, hello):
        fprintf(stderr, "bad gzread: %s\n", uncompr)
        exit(1)
    else:
        print("gzread(): %s\n", uncompr)

    pos = gzseek(file, -8, SEEK_CUR)
    if pos != 6 or gztell(file) != pos:
        fprintf(stderr, "gzseek error, pos=%ld, gztell=%ld\n", pos, gztell(file))
        exit(1)

    if gzgetc(file) != ' ':
        fprintf(stderr, "gzgetc error\n")
        exit(1)

    if gzungetc(' ', file) != ' ':
        fprintf(stderr, "gzungetc error\n")
        exit(1)

    gzgets(file, uncompr, uncomprLen)
    if strlen(uncompr) != 7:
        { /* " hello!" */
    fprintf(stderr, "gzgets err after gzseek: %s\n", gzerror(file, err))
    exit(1)
if strcmp(uncompr, hello + 6):
    fprintf(stderr, "bad gzgets after gzseek\n")
    exit(1)
else:
    print("gzgets() after gzseek: %s\n", uncompr)

gzclose(file)
# #endif

# ===========================================================================
# Test deflate() with small buffers
def test_deflate(compr, comprLen) -> None:
    compr: "Byte" = None
comprLen: "uLong" = None
    c_stream: "z_stream" = None
    /* compression stream */
    err: "int" = None
    len = strlen(hello)+1

    c_stream.zalloc = (alloc_func)0
    c_stream.zfree = (free_func)0
    c_stream.opaque = (voidpf)0

    err = deflateInit(c_stream, Z_DEFAULT_COMPRESSION)
    CHECK_ERR(err, "deflateInit")

    c_stream.next_in = hello
    c_stream.next_out = compr

    while c_stream.total_in != len and c_stream.total_out < comprLen:
        c_stream.avail_in = c_stream.avail_out = 1
        /* force small buffers */
        err = deflate(c_stream, Z_NO_FLUSH)
        CHECK_ERR(err, "deflate")
    # Finish the stream, still forcing small buffers:
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        c_stream.avail_out = 1
        err = deflate(c_stream, Z_FINISH)
        if err == Z_STREAM_END:
            break
        CHECK_ERR(err, "deflate")

    err = deflateEnd(c_stream)
    CHECK_ERR(err, "deflateEnd")

# ===========================================================================
# Test inflate() with small buffers
def test_inflate(compr, comprLen, uncompr, uncomprLen) -> None:
    Byte *compr, *uncompr
uLong comprLen, uncomprLen
    err: "int" = None
    d_stream: "z_stream" = None
    /* decompression stream */

    strcpy(uncompr, "garbage")

    d_stream.zalloc = (alloc_func)0
    d_stream.zfree = (free_func)0
    d_stream.opaque = (voidpf)0

    d_stream.next_in = compr
    d_stream.avail_in = 0
    d_stream.next_out = uncompr

    err = inflateInit(d_stream)
    CHECK_ERR(err, "inflateInit")

    while d_stream.total_out < uncomprLen and d_stream.total_in < comprLen:
        d_stream.avail_in = d_stream.avail_out = 1
        /* force small buffers */
        err = inflate(d_stream, Z_NO_FLUSH)
        if err == Z_STREAM_END:
            break
        CHECK_ERR(err, "inflate")

    err = inflateEnd(d_stream)
    CHECK_ERR(err, "inflateEnd")

    if strcmp(uncompr, hello):
        fprintf(stderr, "bad inflate\n")
        exit(1)
    else:
        print("inflate(): %s\n", uncompr)

# ===========================================================================
# Test deflate() with large buffers and dynamic change of compression level
def test_large_deflate(compr, comprLen, uncompr, uncomprLen) -> None:
    Byte *compr, *uncompr
uLong comprLen, uncomprLen
    c_stream: "z_stream" = None
    /* compression stream */
    err: "int" = None

    c_stream.zalloc = (alloc_func)0
    c_stream.zfree = (free_func)0
    c_stream.opaque = (voidpf)0

    err = deflateInit(c_stream, Z_BEST_SPEED)
    CHECK_ERR(err, "deflateInit")

    c_stream.next_out = compr
    c_stream.avail_out = comprLen

    # At this point, uncompr is still mostly zeroes, so it should compress
    # very well:
    c_stream.next_in = uncompr
    c_stream.avail_in = uncomprLen
    err = deflate(c_stream, Z_NO_FLUSH)
    CHECK_ERR(err, "deflate")
    if c_stream.avail_in != 0:
        fprintf(stderr, "deflate not greedy\n")
        exit(1)

    # Feed in already compressed data and switch to no compression:
    deflateParams(c_stream, Z_NO_COMPRESSION, Z_DEFAULT_STRATEGY)
    c_stream.next_in = compr
    c_stream.avail_in = comprLen/2
    err = deflate(c_stream, Z_NO_FLUSH)
    CHECK_ERR(err, "deflate")

    # Switch back to compressing mode:
    deflateParams(c_stream, Z_BEST_COMPRESSION, Z_FILTERED)
    c_stream.next_in = uncompr
    c_stream.avail_in = uncomprLen
    err = deflate(c_stream, Z_NO_FLUSH)
    CHECK_ERR(err, "deflate")

    err = deflate(c_stream, Z_FINISH)
    if err != Z_STREAM_END:
        fprintf(stderr, "deflate should report Z_STREAM_END\n")
        exit(1)
    err = deflateEnd(c_stream)
    CHECK_ERR(err, "deflateEnd")

# ===========================================================================
# Test inflate() with large buffers
def test_large_inflate(compr, comprLen, uncompr, uncomprLen) -> None:
    Byte *compr, *uncompr
uLong comprLen, uncomprLen
    err: "int" = None
    d_stream: "z_stream" = None
    /* decompression stream */

    strcpy(uncompr, "garbage")

    d_stream.zalloc = (alloc_func)0
    d_stream.zfree = (free_func)0
    d_stream.opaque = (voidpf)0

    d_stream.next_in = compr
    d_stream.avail_in = comprLen

    err = inflateInit(d_stream)
    CHECK_ERR(err, "inflateInit")

    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        d_stream.next_out = uncompr
        /* discard the output */
        d_stream.avail_out = uncomprLen
        err = inflate(d_stream, Z_NO_FLUSH)
        if err == Z_STREAM_END:
            break
        CHECK_ERR(err, "large inflate")

    err = inflateEnd(d_stream)
    CHECK_ERR(err, "inflateEnd")

    if d_stream.total_out != 2*uncomprLen + comprLen/2:
        fprintf(stderr, "bad large inflate: %ld\n", d_stream.total_out)
        exit(1)
    else:
        print("large_inflate(): OK\n")

# ===========================================================================
# Test deflate() with full flush
def test_flush(compr, comprLen) -> None:
    compr: "Byte" = None
comprLen: "uLong" = None
    c_stream: "z_stream" = None
    /* compression stream */
    err: "int" = None
    len = strlen(hello)+1

    c_stream.zalloc = (alloc_func)0
    c_stream.zfree = (free_func)0
    c_stream.opaque = (voidpf)0

    err = deflateInit(c_stream, Z_DEFAULT_COMPRESSION)
    CHECK_ERR(err, "deflateInit")

    c_stream.next_in = hello
    c_stream.next_out = compr
    c_stream.avail_in = 3
    c_stream.avail_out = (uInt)*comprLen
    err = deflate(c_stream, Z_FULL_FLUSH)
    CHECK_ERR(err, "deflate")

    compr[3]++
    /* force an error in first compressed block */
    c_stream.avail_in = len - 3

    err = deflate(c_stream, Z_FINISH)
    if err != Z_STREAM_END:
        CHECK_ERR(err, "deflate")
    err = deflateEnd(c_stream)
    CHECK_ERR(err, "deflateEnd")

    *comprLen = c_stream.total_out

# ===========================================================================
# Test inflateSync()
def test_sync(compr, comprLen, uncompr, uncomprLen) -> None:
    Byte *compr, *uncompr
uLong comprLen, uncomprLen
    err: "int" = None
    d_stream: "z_stream" = None
    /* decompression stream */

    strcpy(uncompr, "garbage")

    d_stream.zalloc = (alloc_func)0
    d_stream.zfree = (free_func)0
    d_stream.opaque = (voidpf)0

    d_stream.next_in = compr
    d_stream.avail_in = 2
    /* just read the zlib header */

    err = inflateInit(d_stream)
    CHECK_ERR(err, "inflateInit")

    d_stream.next_out = uncompr
    d_stream.avail_out = uncomprLen

    inflate(d_stream, Z_NO_FLUSH)
    CHECK_ERR(err, "inflate")

    d_stream.avail_in = comprLen-2; /* read all compressed data */
    err = inflateSync(d_stream); /* but skip the damaged part */
    CHECK_ERR(err, "inflateSync")

    err = inflate(d_stream, Z_FINISH)
    if err != Z_DATA_ERROR:
        fprintf(stderr, "inflate should report DATA_ERROR\n")
        # Because of incorrect adler32
        exit(1)
    err = inflateEnd(d_stream)
    CHECK_ERR(err, "inflateEnd")

    print("after inflateSync(): hel%s\n", uncompr)

# ===========================================================================
# Test deflate() with preset dictionary
def test_dict_deflate(compr, comprLen) -> None:
    compr: "Byte" = None
comprLen: "uLong" = None
    c_stream: "z_stream" = None
    /* compression stream */
    err: "int" = None

    c_stream.zalloc = (alloc_func)0
    c_stream.zfree = (free_func)0
    c_stream.opaque = (voidpf)0

    err = deflateInit(c_stream, Z_BEST_COMPRESSION)
    CHECK_ERR(err, "deflateInit")

    err = deflateSetDictionary(c_stream, dictionary, len(dictionary))
    CHECK_ERR(err, "deflateSetDictionary")

    dictId = c_stream.adler
    c_stream.next_out = compr
    c_stream.avail_out = comprLen

    c_stream.next_in = hello
    c_stream.avail_in = strlen(hello)+1

    err = deflate(c_stream, Z_FINISH)
    if err != Z_STREAM_END:
        fprintf(stderr, "deflate should report Z_STREAM_END\n")
        exit(1)
    err = deflateEnd(c_stream)
    CHECK_ERR(err, "deflateEnd")

# ===========================================================================
# Test inflate() with a preset dictionary
def test_dict_inflate(compr, comprLen, uncompr, uncomprLen) -> None:
    Byte *compr, *uncompr
uLong comprLen, uncomprLen
    err: "int" = None
    d_stream: "z_stream" = None
    /* decompression stream */

    strcpy(uncompr, "garbage")

    d_stream.zalloc = (alloc_func)0
    d_stream.zfree = (free_func)0
    d_stream.opaque = (voidpf)0

    d_stream.next_in = compr
    d_stream.avail_in = comprLen

    err = inflateInit(d_stream)
    CHECK_ERR(err, "inflateInit")

    d_stream.next_out = uncompr
    d_stream.avail_out = uncomprLen

    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        err = inflate(d_stream, Z_NO_FLUSH)
        if err == Z_STREAM_END:
            break
        if err == Z_NEED_DICT:
            if d_stream.adler != dictId:
                fprintf(stderr, "unexpected dictionary")
                exit(1)
            err = inflateSetDictionary(d_stream, dictionary, len(dictionary))
        CHECK_ERR(err, "inflate with dict")

    err = inflateEnd(d_stream)
    CHECK_ERR(err, "inflateEnd")

    if strcmp(uncompr, hello):
        fprintf(stderr, "bad inflate with dict\n")
        exit(1)
    else:
        print("inflate with dictionary: %s\n", uncompr)

# ===========================================================================
# Usage:  example [output.gz  [input.gz]]

def main(argc, argv) -> "int":
    argc: "int" = None
argv = [None] * 0  # was char[]
    Byte *compr, *uncompr
    comprLen = 10000*len(int); /* don't overflow on MSDOS */
    uncomprLen = comprLen
    myVersion = ZLIB_VERSION

    if zlibVersion()[0] != myVersion[0]:
        fprintf(stderr, "incompatible zlib version\n")
        exit(1)

    elif strcmp(zlibVersion(), ZLIB_VERSION) != 0:
        fprintf(stderr, "warning: different zlib version\n")

    print("zlib version %s = 0x%04x, compile flags = 0x%lx\n", ZLIB_VERSION, ZLIB_VERNUM, zlibCompileFlags())

    compr = calloc(comprLen, 1)
    uncompr = calloc(uncomprLen, 1)
    # compr and uncompr are cleared to avoid reading uninitialized
    # data and to ensure that uncompr compresses well.
    if compr == Z_NULL or uncompr == Z_NULL:
        print("out of memory\n")
        exit(1)
    test_compress(compr, comprLen, uncompr, uncomprLen)

    test_gzio((argc > 1 ? argv[1] : TESTFILE), uncompr, uncomprLen)

    test_deflate(compr, comprLen)
    test_inflate(compr, comprLen, uncompr, uncomprLen)

    test_large_deflate(compr, comprLen, uncompr, uncomprLen)
    test_large_inflate(compr, comprLen, uncompr, uncomprLen)

    test_flush(compr, comprLen)
    test_sync(compr, comprLen, uncompr, uncomprLen)
    comprLen = uncomprLen

    test_dict_deflate(compr, comprLen)
    test_dict_inflate(compr, comprLen, uncompr, uncomprLen)

    free(compr)
    free(uncompr)

    return 0
