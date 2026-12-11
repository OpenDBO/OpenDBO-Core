# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/examples/gzlog.py

Python module, lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/examples/gzlog.c` (414 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# gzlog.c
# Copyright (C) 2004 Mark Adler
# For conditions of distribution and use, see copyright notice in gzlog.h
# version 1.0, 26 Nov 2004
#

import string.h_____________.__memcmp____.  # surely this is on PyPI
import stdlib.h_____________.__malloc____free____null__.  # surely this is on PyPI
import sys.types.h__________.__size_t__off_t__.  # surely this is on PyPI
import unistd.h_____________.__read____close____sleep____ftruncate_____.  # surely this is on PyPI
# lseek()
import fcntl.h______________.__open____.  # surely this is on PyPI
import sys.file.h___________.__flock____.  # surely this is on PyPI
from zlib.h_______________.__deflateInit2____deflate____deflateEnd____. import *  # noqa: F403 (it is fine)

from gzlog.h______________.__interface__. import *  # noqa: F403 (it is fine)
local = static

# log object structure
# typedef struct  (no idea what this block is)
if True:
    id: "int" = None
    /* object identifier */
    fd: "int" = None
    /* log file descriptor */
    extra: "off_t" = None
    /* offset of extra "ap" subfield */
    mark_off: "off_t" = None
    /* offset of marked data */
    last_off: "off_t" = None
    /* offset of last block */
    crc: "long" = None
    /* uncompressed crc */
    unsigned long len; /* uncompressed length (modulo 2^32) */
    stored: "unsigned" = None
    /* length of current stored block */

GZLOGID = 19334 /* gz_log object identifier */

LOCK_RETRY = 1 /* retry lock once a second */
LOCK_PATIENCE = 1200 /* try about twenty minutes before forcing */

# acquire a lock on a file
def lock(fd) -> "local int":
    patience: "int" = None

    # try to lock every LOCK_RETRY seconds for LOCK_PATIENCE seconds
    patience = LOCK_PATIENCE
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if flock(fd, LOCK_EX + LOCK_NB) == 0:
            return 0
        sleep(LOCK_RETRY)
        patience -= LOCK_RETRY
    if not (patience > 0): break  # end of do-while

    # we've run out of patience -- give up
    return -1

# release lock
def unlock(fd) -> "local void":
    flock(fd, LOCK_UN)

# release a log object
def log_clean(log) -> "local void":
    unlock(log.fd)
    close(log.fd)
    free(log)

# read an unsigned long from a byte buffer little-endian
def make_ulg(buf) -> "local unsigned long":
    n: "int" = None
    val: "long" = None

    val = (*buf += 1)
    while True:  # was: for(n = 8; n < 32; n += 8)  TODO(snake): figure out what this loop does
        val += (*buf += 1) << n
    return val

# read an off_t from a byte buffer little-endian
def make_off(buf) -> "local off_t":
    n: "int" = None
    val: "off_t" = None

    val = (*buf += 1)
    while True:  # was: for(n = 8; n < 64; n += 8)  TODO(snake): figure out what this loop does
        val += (*buf += 1) << n
    return val

# write an unsigned long little-endian to byte buffer
def dice_ulg(val, buf) -> "local void":
    n: "int" = None

    for n in range(0, 4):
        *buf += 1 = val & 0xff
        val >>= 8

# write an off_t little-endian to byte buffer
def dice_off(val, buf) -> "local void":
    n: "int" = None

    for n in range(0, 8):
        *buf += 1 = val & 0xff
        val >>= 8

# initial, empty gzip file for appending
local char empty_gz[] = [  # initializer list, now a list
    0x1f, 0x8b, /* magic gzip id */,
    8, /* compression method is deflate */,
    4, /* there is an extra field */,
    0, 0, 0, 0, /* no modification time provided */,
    0, 0xff, /* no extra flags, no OS */,
    20, 0, 'a', 'p', 16, 0, /* extra field with "ap" subfield */,
    32, 0, 0, 0, 0, 0, 0, 0, /* offset of uncompressed data */,
    32, 0, 0, 0, 0, 0, 0, 0, /* offset of last block */,
    1, 0, 0, 0xff, 0xff, /* empty stored block (last) */,
    0, 0, 0, 0, /* crc */,
    0, 0, 0, 0 /* uncompressed length */,
    ]

# initialize a log object with locking
def gzlog_open(path) -> None:
    xlen: "unsigned" = None
    temp = [None] * 20  # was char[20]
    sub_len: "unsigned" = None
    good: "int" = None
    log: "gz_log" = None

    # allocate log structure
    log = malloc(len(gz_log))
    if log == None:
        return None
    log.id = GZLOGID

    # open file, creating it if necessary, and locking it
    log.fd = open(path, O_RDWR | O_CREAT, 0600)
    if log.fd < 0:
        free(log)
        return None
    if lock(log.fd):
        close(log.fd)
        free(log)
        return None

    # if file is empty, write new gzip stream
    if lseek(log.fd, 0, SEEK_END) == 0:
        if write(log.fd, empty_gz, len(empty_gz)) != len(empty_gz):
            log_clean(log)
            return None

    # check gzip header
    lseek(log.fd, 0, SEEK_SET)
    if read(log.fd, temp, 12) != 12 or temp[0] != 0x1f or temp[1] != 0x8b or temp[2] != 8 or (temp[3] & 4) == 0:
        log_clean(log)
        return None

    # process extra field to find "ap" sub-field
    xlen = temp[10] + (temp[11] << 8)
    good = 0
    while xlen:
        if xlen < 4 or read(log.fd, temp, 4) != 4:
            break
        sub_len = temp[2]
        sub_len += temp[3] << 8
        xlen -= 4
        if memcmp(temp, "ap", 2) == 0 and sub_len == 16:
            good = 1
            break
        if xlen < sub_len:
            break
        lseek(log.fd, sub_len, SEEK_CUR)
        xlen -= sub_len
    if not good:
        log_clean(log)
        return None

    # read in "ap" sub-field
    log.extra = lseek(log.fd, 0, SEEK_CUR)
    if read(log.fd, temp, 16) != 16:
        log_clean(log)
        return None
    log.mark_off = make_off(temp)
    log.last_off = make_off(temp + 8)

    # get crc, length of gzip file
    lseek(log.fd, log.last_off, SEEK_SET)
    if read(log.fd, temp, 13) != 13 or memcmp(temp, "\001\000\000\377\377", 5) != 0:
        log_clean(log)
        return None
    log.crc = make_ulg(temp + 5)
    log.len = make_ulg(temp + 9)

    # set up to write over empty last block
    lseek(log.fd, log.last_off + 5, SEEK_SET)
    log.stored = 0
    return log

# maximum amount to put in a stored block before starting a new one
MAX_BLOCK = 16384

# write a block to a log object
def gzlog_write(obj, data, len) -> "int":
    some: "size_t" = None
    temp = [None] * 5  # was char[5]
    log: "gz_log" = None

    # check object
    log = obj
    if log == None or log.id != GZLOGID:
        return 1

    # write stored blocks until all of the input is written
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        some = MAX_BLOCK - log.stored
        if some > len:
            some = len
        if write(log.fd, data, some) != some:
            return 1
        log.crc = crc32(log.crc, data, some)
        log.len += some
        len -= some
        data += some
        log.stored += some

        # if the stored block is full, end it and start another
        if log.stored == MAX_BLOCK:
            lseek(log.fd, log.last_off, SEEK_SET)
            temp[0] = 0
            dice_ulg(log.stored + ((~log.stored) << 16), temp + 1)
            if write(log.fd, temp, 5) != 5:
                return 1
            log.last_off = lseek(log.fd, log.stored, SEEK_CUR)
            lseek(log.fd, 5, SEEK_CUR)
            log.stored = 0
    if not (len): break  # end of do-while
    return 0

# recompress the remaining stored deflate data in place
def recomp(log) -> "local int":
    strm: "z_stream" = None
    size_t len, max
    in: "char" = None
    out: "char" = None
    temp = [None] * 16  # was char[16]

    # allocate space and read it all in (it's around 1 MB)
    len = log.last_off - log.mark_off
    max = len + (len >> 12) + (len >> 14) + 11
    out = malloc(max)
    if out == None:
        return 1
    in = malloc(len)
    if in == None:
        free(out)
        return 1
    lseek(log.fd, log.mark_off, SEEK_SET)
    if read(log.fd, in, len) != len:
        free(in)
        free(out)
        return 1

    # recompress in memory, decoding stored data as we go
    # note: this assumes that unsigned is four bytes or more
    # consider not making that assumption
    strm.zalloc = Z_NULL
    strm.zfree = Z_NULL
    strm.opaque = Z_NULL
    if deflateInit2(strm, Z_BEST_COMPRESSION, Z_DEFLATED, -15, 8, Z_DEFAULT_STRATEGY) != Z_OK:
        free(in)
        free(out)
        return 1
    strm.next_in = in
    strm.avail_out = max
    strm.next_out = out
    while len >= 5:
        if strm.next_in[0] != 0:
            break
        strm.avail_in = strm.next_in[1] + (strm.next_in[2] << 8)
        strm.next_in += 5
        len -= 5
        if strm.avail_in != 0:
            if len < strm.avail_in:
                break
            len -= strm.avail_in
            deflate(strm, Z_NO_FLUSH)
            if strm.avail_in != 0 or strm.avail_out == 0:
                break
    deflate(strm, Z_SYNC_FLUSH)
    deflateEnd(strm)
    free(in)
    if len != 0 or strm.avail_out == 0:
        free(out)
        return 1

    # overwrite stored data with compressed data
    lseek(log.fd, log.mark_off, SEEK_SET)
    len = max - strm.avail_out
    if write(log.fd, out, len) != len:
        free(out)
        return 1
    free(out)

    # write last empty block, crc, and length
    log.mark_off = log.last_off = lseek(log.fd, 0, SEEK_CUR)
    temp[0] = 1
    dice_ulg(0xffff << 16, temp + 1)
    dice_ulg(log.crc, temp + 5)
    dice_ulg(log.len, temp + 9)
    if write(log.fd, temp, 13) != 13:
        return 1

    # truncate file to discard remaining stored data and old trailer
    ftruncate(log.fd, lseek(log.fd, 0, SEEK_CUR))

    # update extra field to point to new last empty block
    lseek(log.fd, log.extra, SEEK_SET)
    dice_off(log.mark_off, temp)
    dice_off(log.last_off, temp + 8)
    if write(log.fd, temp, 16) != 16:
        return 1
    return 0

# maximum accumulation of stored blocks before compressing
MAX_STORED = 1048576

# close log object
def gzlog_close(obj) -> "int":
    temp = [None] * 8  # was char[8]
    log: "gz_log" = None

    # check object
    log = obj
    if log == None or log.id != GZLOGID:
        return 1

    # go to start of most recent block being written
    lseek(log.fd, log.last_off, SEEK_SET)

    # if some stuff was put there, update block
    if log.stored:
        temp[0] = 0
        dice_ulg(log.stored + ((~log.stored) << 16), temp + 1)
        if write(log.fd, temp, 5) != 5:
            return 1
        log.last_off = lseek(log.fd, log.stored, SEEK_CUR)

    # write last block (empty)
    if write(log.fd, "\001\000\000\377\377", 5) != 5:
        return 1

    # write updated crc and uncompressed length
    dice_ulg(log.crc, temp)
    dice_ulg(log.len, temp + 4)
    if write(log.fd, temp, 8) != 8:
        return 1

    # put offset of that last block in gzip extra block
    lseek(log.fd, log.extra + 8, SEEK_SET)
    dice_off(log.last_off, temp)
    if write(log.fd, temp, 8) != 8:
        return 1

    # if more than 1 MB stored, then time to compress it
    if log.last_off - log.mark_off > MAX_STORED:
        if recomp(log):
            return 1

    # unlock and close file
    log_clean(log)
    return 0
