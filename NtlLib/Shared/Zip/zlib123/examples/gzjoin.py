# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/examples/gzjoin.py

Python module, lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/examples/gzjoin.c` (449 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# gzjoin -- command to join gzip files into one gzip file
#
# Copyright (C) 2004 Mark Adler, all rights reserved
# version 1.0, 11 Dec 2004
#
# This software is provided 'as-is', without any express or implied
# warranty.  In no event will the author be held liable for any damages
# arising from the use of this software.
#
# Permission is granted to anyone to use this software for any purpose,
# including commercial applications, and to alter it and redistribute it
# freely, subject to the following restrictions:
#
# 1. The origin of this software must not be misrepresented; you must not
# claim that you wrote the original software. If you use this software
# in a product, an acknowledgment in the product documentation would be
# appreciated but is not required.
# 2. Altered source versions must be plainly marked as such, and must not be
# misrepresented as being the original software.
# 3. This notice may not be removed or altered from any source distribution.
#
# Mark Adler    madler@alumni.caltech.edu

#
# Change history:
#
# 1.0  11 Dec 2004     - First version
# 1.1  12 Jun 2005     - Changed ssize_t to long for portability

#
# gzjoin takes one or more gzip files on the command line and writes out a
# single gzip file that will uncompress to the concatenation of the
# uncompressed data from the individual gzip files.  gzjoin does this without
# having to recompress any of the data and without having to calculate a new
# crc32 for the concatenated uncompressed data.  gzjoin does however have to
# decompress all of the input data in order to find the bits in the compressed
# data that need to be modified to concatenate the streams.
#
# gzjoin does not do an integrity check on the input gzip files other than
# checking the gzip header and decompressing the compressed data.  They are
# otherwise assumed to be complete and correct.
#
# Each joint between gzip files removes at least 18 bytes of previous trailer
# and subsequent header, and inserts an average of about three bytes to the
# compressed data in order to connect the streams.  The output gzip file
# has a minimal ten-byte gzip header with no file name or modification time.
#
# This program was written to illustrate the use of the Z_BLOCK option of
# inflate() and the crc32_combine() function.  gzjoin will not compile with
# versions of zlib earlier than 1.2.3.

import stdio.h______.__fputs____fprintf____fwrite____putc____.  # surely this is on PyPI
import stdlib.h_____.__exit____malloc____free____.  # surely this is on PyPI
import fcntl.h______.__open____.  # surely this is on PyPI
import unistd.h_____.__close____read____lseek____.  # surely this is on PyPI
from zlib import *  # noqa: F403 (it is fine)
# crc32(), crc32_combine(), inflateInit2(), inflate(), inflateEnd()

local = static

# exit with an error (return a value to allow use in an expression)
def bail(why1, why2) -> "local int":
    fprintf(stderr, "gzjoin error: %s%s, output incomplete\n", why1, why2)
    exit(1)
    return 0

# -- simple buffered file input with access to the buffer --

CHUNK = 32768 /* must be a power of two and fit in unsigned */

# bin buffered input file type
# typedef struct  (no idea what this block is)
if True:
    name: "char" = None
    /* name of file for error messages */
    fd: "int" = None
    /* file descriptor */
    left: "unsigned" = None
    /* bytes remaining at next */
    next: "char" = None
    /* next byte to read */
    buf: "char" = None
    /* allocated buffer of length CHUNK */

# close a buffered file and free allocated memory
def bclose(in) -> "local void":
    if in != None:
        if in.fd != -1:
            close(in.fd)
        if in.buf != None:
            free(in.buf)
        free(in)

# open a buffered file for input, return a pointer to type bin, or NULL on
# failure
def bopen(name) -> "local bin":
    in: "bin" = None

    in = malloc(len(bin))
    if in == None:
        return None
    in.buf = malloc(CHUNK)
    in.fd = open(name, O_RDONLY, 0)
    if in.buf == None or in.fd == -1:
        bclose(in)
        return None
    in.left = 0
    in.next = in.buf
    in.name = name
    return in

# load buffer from file, return -1 on read error, 0 or 1 on success, with
# 1 indicating that end-of-file was reached
def bload(in) -> "local int":
    len: "long" = None

    if in == None:
        return -1
    if in.left != 0:
        return 0
    in.next = in.buf
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        len = read(in.fd, in.buf + in.left, CHUNK - in.left)
        if len < 0:
            return -1
        in.left += len
    if not (len != 0 and in.left < CHUNK): break  # end of do-while
    return len == 0 ? 1 : 0

# get a byte from the file, bail if end of file
bget = lambda in: (in.left ? 0 : bload(in),
in.left ? (in.left -= 1, *(in.next)++) : \
bail("unexpected end of file on ", in.name))

# get a four-byte little-endian unsigned integer from file
def bget4(in) -> "local unsigned long":
    val: "long" = None

    val = bget(in)
    val += (bget(in)) << 8
    val += (bget(in)) << 16
    val += (bget(in)) << 24
    return val

# skip bytes in file
def bskip(in, skip) -> "local void":
    # check pointer
    if in == None:
        return

    # easy case -- skip bytes in buffer
    if skip <= in.left:
        in.left -= skip
        in.next += skip
        return

    # skip what's in buffer, discard buffer contents
    skip -= in.left
    in.left = 0

    # seek past multiples of CHUNK bytes
    if skip > CHUNK:
        left: "unsigned" = None

        left = skip & (CHUNK - 1)
        if left == 0:
            # exact number of chunks: seek all the way minus one byte to check
            # for end-of-file with a read
            lseek(in.fd, skip - 1, SEEK_CUR)
            if read(in.fd, in.buf, 1) != 1:
                bail("unexpected end of file on ", in.name)
            return

        # skip the integral chunks, update skip with remainder
        lseek(in.fd, skip - left, SEEK_CUR)
        skip = left

    # read more input and skip remainder
    bload(in)
    if skip > in.left:
        bail("unexpected end of file on ", in.name)
    in.left -= skip
    in.next += skip

# -- end of buffered input functions --

# skip the gzip header from file in
def gzhead(in) -> "local void":
    flags: "int" = None

    # verify gzip magic header and compression method
    if bget(in) != 0x1f or bget(in) != 0x8b or bget(in) != 8:
        bail(in.name, " is not a valid gzip file")

    # get and verify flags
    flags = bget(in)
    if (flags & 0xe0) != 0:
        bail("unknown reserved bits set in ", in.name)

    # skip modification time, extra flags, and os
    bskip(in, 6)

    # skip extra field if present
    if flags & 4:
        len: "unsigned" = None

        len = bget(in)
        len += (bget(in)) << 8
        bskip(in, len)

    # skip file name if present
    if flags & 8:
        while bget(in) != 0:
            pass  # TODO(snake): port the rest of this

    # skip comment if present
    if flags & 16:
        while bget(in) != 0:
            pass  # TODO(snake): port the rest of this

    # skip header crc if present
    if flags & 2:
        bskip(in, 2)

# write a four-byte little-endian unsigned integer to out
def put4(val, out) -> "local void":
    putc(val & 0xff, out)
    putc((val >> 8) & 0xff, out)
    putc((val >> 16) & 0xff, out)
    putc((val >> 24) & 0xff, out)

# Load up zlib stream from buffered input, bail if end of file
def zpull(strm, in) -> "local void":
    if in.left == 0:
        bload(in)
    if in.left == 0:
        bail("unexpected end of file on ", in.name)
    strm.avail_in = in.left
    strm.next_in = in.next

# Write header for gzip file to out and initialize trailer.
def gzinit(crc, tot, out) -> "local void":
    fwrite("\x1f\x8b\x08\0\0\0\0\0\0\xff", 1, 10, out)
    *crc = crc32(0, Z_NULL, 0)
    *tot = 0

# Copy the compressed data from name, zeroing the last block bit of the last
# block if clr is true, and adding empty blocks as needed to get to a byte
# boundary.  If clr is false, then the last block becomes the last block of
# the output, and the gzip trailer is written.  crc and tot maintains the
# crc and length (modulo 2^32) of the output for the trailer.  The resulting
# gzip file is written to out.  gzinit() must be called before the first call
# of gzcopy() to write the gzip header and to initialize crc and tot.
def gzcopy(name, clr, crc, tot, out) -> "local void":
    ret: "int" = None
    /* return value from zlib functions */
    pos: "int" = None
    /* where the "last block" bit is in byte */
    last: "int" = None
    /* True if processing the last block */
    in: "bin" = None
    /* buffered input file */
    start: "char" = None
    /* start of compressed data in buffer */
    junk: "char" = None
    /* buffer for uncompressed data -= 1 discarded */
    z_off_t len; /* length of uncompressed data (support > 4 GB) */
    strm: "z_stream" = None
    /* zlib inflate stream */

    # open gzip file and skip header
    in = bopen(name)
    if in == None:
        bail("could not open ", name)
    gzhead(in)

    # allocate buffer for uncompressed data and initialize raw inflate
    # stream
    junk = malloc(CHUNK)
    strm.zalloc = Z_NULL
    strm.zfree = Z_NULL
    strm.opaque = Z_NULL
    strm.avail_in = 0
    strm.next_in = Z_NULL
    ret = inflateInit2(strm, -15)
    if junk == None or ret != Z_OK:
        bail("out of memory", "")

    # inflate and copy compressed data, clear last-block bit if requested
    len = 0
    zpull(strm, in)
    start = strm.next_in
    last = start[0] & 1
    if last and clr:
        start[0] &= ~1
    strm.avail_out = 0
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        # if input used and output done, write used input and get more
        if strm.avail_in == 0 and strm.avail_out != 0:
            fwrite(start, 1, strm.next_in - start, out)
            start = in.buf
            in.left = 0
            zpull(strm, in)

        # decompress -- return early when end-of-block reached
        strm.avail_out = CHUNK
        strm.next_out = junk
        ret = inflate(strm, Z_BLOCK)
        match ret:
            case Z_MEM_ERROR:
                bail("out of memory", "")
            case Z_DATA_ERROR:
                bail("invalid compressed data in ", in.name)

        # update length of uncompressed data
        len += CHUNK - strm.avail_out

        # check for block boundary (only get this when block copied out)
        if strm.data_type & 128:
            # if that was the last block, then done
            if last:
                break

            # number of unused bits in last byte
            pos = strm.data_type & 7

            # find the next last-block bit
            if pos != 0:
                # next last-block bit is in last used byte
                pos = 0x100 >> pos
                last = strm.next_in[-1] & pos
                if last and clr:
                    strm.next_in[-1] &= ~pos
            else:
                # next last-block bit is in next unused byte
                if strm.avail_in == 0:
                    # don't have that byte yet -- get it
                    fwrite(start, 1, strm.next_in - start, out)
                    start = in.buf
                    in.left = 0
                    zpull(strm, in)
                last = strm.next_in[0] & 1
                if last and clr:
                    strm.next_in[0] &= ~1

    # update buffer with unused input
    in.left = strm.avail_in
    in.next = strm.next_in

    # copy used input, write empty blocks to get to byte boundary
    pos = strm.data_type & 7
    fwrite(start, 1, in.next - start - 1, out)
    last = in.next[-1]
    if pos == 0 or not clr:
        # already at byte boundary, or last file: write last byte
        putc(last, out)
    else:
        # append empty blocks to last byte
        last &= ((0x100 >> pos) - 1); /* assure unused bits are zero */
        if pos & 1:
            # odd -- append an empty stored block
            putc(last, out)
            if pos == 1:
                putc(0, out); /* two more bits in block header */
            fwrite("\0\0\xff\xff", 1, 4, out)
        else:
            # even -- append 1, 2, or 3 empty fixed blocks
            match pos:
                case 6:
                    putc(last | 8, out)
                last = 0
                case 4:
                    putc(last | 0x20, out)
                last = 0
                case 2:
                    putc(last | 0x80, out)
                putc(0, out)

    # update crc and tot
    *crc = crc32_combine(*crc, bget4(in), len)
    *tot += len

    # clean up
    inflateEnd(strm)
    free(junk)
    bclose(in)

    # write trailer if this is the last gzip file
    if not clr:
        put4(*crc, out)
        put4(*tot, out)

# join the gzip files on the command line, write result to stdout
def main(argc, argv) -> "int":
    unsigned long crc, tot
    /* running crc and total uncompressed length */

    # skip command name
    argc -= 1
    argv += 1

    # show usage if no arguments
    if argc == 0:
        fputs("gzjoin usage: gzjoin f1.gz [f2.gz [f3.gz ...]] > fjoin.gz\n", stderr)
        return 0

    # join gzip files on command line and write to stdout
    gzinit(crc, tot, stdout)
    while argc -= 1:
        gzcopy(*argv += 1, argc, crc, tot, stdout)

    # done
    return 0
