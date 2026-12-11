# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/examples/zpipe.py

Python module, lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/examples/zpipe.c` (192 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# zpipe.c: example of proper use of zlib's inflate() and deflate()
# Not copyrighted -- provided to the public domain
# Version 1.2  9 November 2004  Mark Adler

# Version history:
# 1.0  30 Oct 2004  First version
# 1.1   8 Nov 2004  Add void casting for unused return values
# Use switch statement for inflate() return values
# 1.2   9 Nov 2004  Add assertions to document zlib guarantees
# 1.3   6 Apr 2005  Remove incorrect assertion in inf()

import stdio  # surely this is on PyPI
import string  # surely this is on PyPI
import assert  # surely this is on PyPI
from zlib import *  # noqa: F403 (it is fine)

CHUNK = 16384

# Compress from file source to file dest until EOF on source.
# def() returns Z_OK on success, Z_MEM_ERROR if memory could not be
# allocated for processing, Z_STREAM_ERROR if an invalid compression
# level is supplied, Z_VERSION_ERROR if the version of zlib.h and the
# version of the library linked do not match, or Z_ERRNO if there is
# an error reading or writing the files.
def def(source, dest, level) -> "int":
    int ret, flush
    have: "unsigned" = None
    strm: "z_stream" = None
    in = [None] * CHUNK  # was char[CHUNK]
    out = [None] * CHUNK  # was char[CHUNK]

    # allocate deflate state
    strm.zalloc = Z_NULL
    strm.zfree = Z_NULL
    strm.opaque = Z_NULL
    ret = deflateInit(strm, level)
    if ret != Z_OK:
        return ret

    # compress until end of file
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        strm.avail_in = fread(in, 1, CHUNK, source)
        if ferror(source):
            deflateEnd(strm)
            return Z_ERRNO
        flush = feof(source) ? Z_FINISH : Z_NO_FLUSH
        strm.next_in = in

        # run deflate() on input until output buffer not full, finish
        # compression if all of source has been read in
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            strm.avail_out = CHUNK
            strm.next_out = out
            ret = deflate(strm, flush); /* no bad return value */
            assert(ret != Z_STREAM_ERROR); /* state not clobbered */
            have = CHUNK - strm.avail_out
            if fwrite(out, 1, have, dest) != have or ferror(dest):
                deflateEnd(strm)
                return Z_ERRNO
        if not (strm.avail_out == 0): break  # end of do-while
        assert(strm.avail_in == 0); /* all input will be used */

        # done when last data in file processed
    if not (flush != Z_FINISH): break  # end of do-while
    assert(ret == Z_STREAM_END); /* stream will be complete */

    # clean up and return
    deflateEnd(strm)
    return Z_OK

# Decompress from file source to file dest until stream ends or EOF.
# inf() returns Z_OK on success, Z_MEM_ERROR if memory could not be
# allocated for processing, Z_DATA_ERROR if the deflate data is
# invalid or incomplete, Z_VERSION_ERROR if the version of zlib.h and
# the version of the library linked do not match, or Z_ERRNO if there
# is an error reading or writing the files.
def inf(source, dest) -> "int":
    ret: "int" = None
    have: "unsigned" = None
    strm: "z_stream" = None
    in = [None] * CHUNK  # was char[CHUNK]
    out = [None] * CHUNK  # was char[CHUNK]

    # allocate inflate state
    strm.zalloc = Z_NULL
    strm.zfree = Z_NULL
    strm.opaque = Z_NULL
    strm.avail_in = 0
    strm.next_in = Z_NULL
    ret = inflateInit(strm)
    if ret != Z_OK:
        return ret

    # decompress until deflate stream ends or end of file
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        strm.avail_in = fread(in, 1, CHUNK, source)
        if ferror(source):
            inflateEnd(strm)
            return Z_ERRNO
        if strm.avail_in == 0:
            break
        strm.next_in = in

        # run inflate() on input until output buffer not full
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            strm.avail_out = CHUNK
            strm.next_out = out
            ret = inflate(strm, Z_NO_FLUSH)
            assert(ret != Z_STREAM_ERROR); /* state not clobbered */
            match ret:
                case Z_NEED_DICT:
                    ret = Z_DATA_ERROR
                    /* and fall through */
                case Z_DATA_ERROR:
                    case Z_MEM_ERROR:
                        inflateEnd(strm)
                return ret
            have = CHUNK - strm.avail_out
            if fwrite(out, 1, have, dest) != have or ferror(dest):
                inflateEnd(strm)
                return Z_ERRNO
        if not (strm.avail_out == 0): break  # end of do-while

        # done when inflate() says it's done
    if not (ret != Z_STREAM_END): break  # end of do-while

    # clean up and return
    inflateEnd(strm)
    return ret == Z_STREAM_END ? Z_OK : Z_DATA_ERROR

# report a zlib or i/o error
def zerr(ret) -> None:
    fputs("zpipe: ", stderr)
    match ret:
        case Z_ERRNO:
            if ferror(stdin):
                fputs("error reading stdin\n", stderr)
        if ferror(stdout):
            fputs("error writing stdout\n", stderr)
        break
        case Z_STREAM_ERROR:
            fputs("invalid compression level\n", stderr)
        break
        case Z_DATA_ERROR:
            fputs("invalid or incomplete deflate data\n", stderr)
        break
        case Z_MEM_ERROR:
            fputs("out of memory\n", stderr)
        break
        case Z_VERSION_ERROR:
            fputs("zlib version mismatch!\n", stderr)

# compress or decompress from stdin to stdout
def main(argc, argv) -> "int":
    ret: "int" = None

    # do compression if no arguments
    if argc == 1:
        ret = def(stdin, stdout, Z_DEFAULT_COMPRESSION)
        if ret != Z_OK:
            zerr(ret)
        return ret

    # do decompression if -d specified
    elif argc == 2 and strcmp(argv[1], "-d") == 0:
        ret = inf(stdin, stdout)
        if ret != Z_OK:
            zerr(ret)
        return ret

    # otherwise, report usage
    else:
        fputs("zpipe usage: zpipe [-d] < source > dest\n", stderr)
        return 1
