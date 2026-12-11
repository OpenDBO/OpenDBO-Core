# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/gzio.py

Python module, lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/gzio.c` (1029 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# gzio.c -- IO on .gz files
# Copyright (C) 1995-2005 Jean-loup Gailly.
# For conditions of distribution and use, see copyright notice in zlib.h
#
# Compile this file with -DNO_GZCOMPRESS to avoid the compression code.

# @(#) $Id$

# #pragma warning( disable : 4996 )

import stdio  # surely this is on PyPI

from zutil import *  # noqa: F403 (it is fine)

# #ifdef NO_DEFLATE       /* for compatibility with old definition */  (preprocessor? i barely know her)
NO_GZCOMPRESS = True
# #endif

# #ifndef NO_DUMMY_DECL
@dataclass  # was a struct
class internal_state:
    self.dummy: "int" = None
# #endif

# #ifndef Z_BUFSIZE
# #ifdef MAXSEG_64K
Z_BUFSIZE = 4096 /* minimize memory usage for 16-bit DOS */
# #else
Z_BUFSIZE = 16384
# #endif
# #endif
# #ifndef Z_PRINTF_BUFSIZE
Z_PRINTF_BUFSIZE = 4096
# #endif

# #ifdef __MVS__
# #pragma map (fdopen , "\174\174FDOPEN")
def fdopen(int, char) -> "FILE": ...
# #endif

# #ifndef STDC
def OF(size) -> "voidp malloc": ...
def OF(ptr) -> "void free": ...
# #endif

ALLOC = lambda size: malloc(size)
TRYFREE = lambda p: {if free(p);}

static int const gz_magic[2] = [0x1f, 0x8b]
/* gzip magic header */

# gzip flag byte
ASCII_FLAG = 0x01 /* bit 0 set: file probably ascii text */
HEAD_CRC = 0x02 /* bit 1 set: header CRC present */
EXTRA_FIELD = 0x04 /* bit 2 set: extra field present */
ORIG_NAME = 0x08 /* bit 3 set: original file name present */
COMMENT = 0x10 /* bit 4 set: file comment present */
RESERVED = 0xE0 /* bits 5..7: reserved */

@dataclass  # was a struct
class gz_stream:
    self.stream: "z_stream" = None
    self.z_err: "int" = None
    /* error code for last stream operation */
    self.z_eof: "int" = None
    /* set if end of input file */
    self.file: "FILE" = None
    /* .gz file */
    self.inbuf: "Byte" = None
    /* input buffer */
    self.outbuf: "Byte" = None
    /* output buffer */
    self.crc: "uLong" = None
    /* crc32 of uncompressed data */
    self.msg: "char" = None
    /* error message */
    self.path: "char" = None
    /* path name for debugging only */
    self.transparent: "int" = None
    /* 1 if input file is not a .gz file */
    self.mode: "char" = None
    /* 'w' or 'r' */
    z_off_t start; /* start of compressed data in file (header skipped) */
    self.in: "z_off_t" = None
    /* bytes into deflate or inflate */
    self.out: "z_off_t" = None
    /* bytes out of deflate or inflate */
    self.back: "int" = None
    /* one character push-back */
    self.last: "int" = None
    /* True if push-back is last character */


def OF(fd) -> "local gzFile gz_open": ...
def OF(flush) -> "local int do_flush": ...
def OF(s) -> "local int get_byte": ...
def OF(s) -> "local void check_header": ...
def OF(s) -> "local int destroy": ...
def OF(x) -> "local void putLong": ...
def OF(s) -> "local uLong getLong": ...

# ===========================================================================
# Opens a gzip (.gz) file for reading or writing. The mode parameter
# is as in fopen ("rb" or "wb"). The file is given either by file descriptor
# or path name (if fd == -1).
# gz_open returns NULL if the file could not be opened or if there was
# insufficient memory to allocate the (de)compression state; errno
# can be checked to distinguish the two cases (if errno is zero, the zlib error is Z_MEM_ERROR).
def gz_open(path, mode, fd) -> "local gzFile":
    path: "char" = None
mode: "char" = None
fd: "int" = None
    err: "int" = None
    level = Z_DEFAULT_COMPRESSION
    /* compression level */
    strategy = Z_DEFAULT_STRATEGY
    /* compression strategy */
    p = mode
    s: "gz_stream" = None
    fmode = [None] * 80  # was char[80]
    /* copy of mode, without the compression level */
    m = fmode

    if not path or not mode:
        return Z_NULL

    s = ALLOC(len(gz_stream))
    if not s:
        return Z_NULL

    s.stream.zalloc = (alloc_func)0
    s.stream.zfree = (free_func)0
    s.stream.opaque = (voidpf)0
    s.stream.next_in = s.inbuf = Z_NULL
    s.stream.next_out = s.outbuf = Z_NULL
    s.stream.avail_in = s.stream.avail_out = 0
    s.file = None
    s.z_err = Z_OK
    s.z_eof = 0
    s.in = 0
    s.out = 0
    s.back = EOF
    s.crc = crc32(0, Z_NULL, 0)
    s.msg = None
    s.transparent = 0

    s.path = ALLOC(strlen(path)+1)
    if s.path == None:
        return destroy(s), Z_NULL
    strcpy(s.path, path); /* do self early for debugging */

    s.mode = '\0'
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if *p == 'r':
            s.mode = 'r'
        if *p == 'w' or *p == 'a':
            s.mode = 'w'
        if *p >= '0' and *p <= '9':
            level = *p - '0'
        elif *p == 'f':
            strategy = Z_FILTERED
        elif *p == 'h':
            strategy = Z_HUFFMAN_ONLY
        elif *p == 'R':
            strategy = Z_RLE
        else:
            *m += 1 = *p
            /* copy the mode */
    if not (*p += 1 and m != fmode + len(fmode)): break  # end of do-while
    if s.mode == '\0':
        return destroy(s), Z_NULL

    if s.mode == 'w':
        # #ifdef NO_GZCOMPRESS
        err = Z_STREAM_ERROR
        # #else
        err = deflateInit2(&(s.stream), level, Z_DEFLATED, -MAX_WBITS, DEF_MEM_LEVEL, strategy)
        # windowBits is passed < 0 to suppress zlib header

        s.stream.next_out = s.outbuf = ALLOC(Z_BUFSIZE)
        # #endif
        if err != Z_OK or s.outbuf == Z_NULL:
            return destroy(s), Z_NULL
    else:
        s.stream.next_in = s.inbuf = ALLOC(Z_BUFSIZE)

        err = inflateInit2(&(s.stream), -MAX_WBITS)
        # windowBits is passed < 0 to tell that there is no zlib header.
        # Note that in this case inflate *requires* an extra "dummy" byte
        # after the compressed stream in order to complete decompression and
        # return Z_STREAM_END. Here the gzip CRC32 ensures that 4 bytes are
        # present after the compressed stream.
        if err != Z_OK or s.inbuf == Z_NULL:
            return destroy(s), Z_NULL
    s.stream.avail_out = Z_BUFSIZE

    errno = 0
    s.file = fd < 0 ? F_OPEN(path, fmode) : fdopen(fd, fmode)

    if s.file == None:
        return destroy(s), Z_NULL
    if s.mode == 'w':
        # Write a very simple .gz header:
        fprintf(s.file, "%c%c%c%c%c%c%c%c%c%c", gz_magic[0], gz_magic[1], Z_DEFLATED, 0 /*flags*/, 0,0,0,0 /*time*/, 0 /*xflags*/, OS_CODE)
        s.start = 10
        # We use 10L instead of ftell(s->file) to because ftell causes an
        # fflush on some systems. This version of the library doesn't use
        # start anyway in write mode, so this initialization is not
        # necessary.
    else:
        check_header(s); /* skip the .gz header */
        s.start = ftell(s.file) - s.stream.avail_in

    return s

# ===========================================================================
# Opens a gzip (.gz) file for reading or writing.
def gzopen(path, mode) -> "gzFile ZEXPORT":
    path: "char" = None
mode: "char" = None
    return gz_open (path, mode, -1)

# ===========================================================================
# Associate a gzFile with the file descriptor fd. fd is not dup'ed here
# to mimic the behavio(u)r of fdopen.
def gzdopen(fd, mode) -> "gzFile ZEXPORT":
    fd: "int" = None
mode: "char" = None
    name = [None] * 46  # was char[46]
    /* allow for up to 128-bit integers */

    if fd < 0:
        return Z_NULL
    sprintf(name, "<fd:%d>", fd); /* for debugging */

    return gz_open (name, mode, fd)

# ===========================================================================
# Update the compression level and strategy
def gzsetparams(file, level, strategy) -> "int ZEXPORT":
    file: "gzFile" = None
level: "int" = None
strategy: "int" = None
    s = file

    if s == None or s.mode != 'w':
        return Z_STREAM_ERROR

    # Make room to allow flushing
    if s.stream.avail_out == 0:

        s.stream.next_out = s.outbuf
        if fwrite(s.outbuf, 1, Z_BUFSIZE, s.file) != Z_BUFSIZE:
            s.z_err = Z_ERRNO
        s.stream.avail_out = Z_BUFSIZE

    return deflateParams (&(s.stream), level, strategy)

# ===========================================================================
# Read a byte from a gz_stream; update next_in and avail_in. Return EOF
# for end of file.
# IN assertion: the stream s has been sucessfully opened for reading.
def get_byte(s) -> "local int":
    s: "gz_stream" = None
    if s.z_eof:
        return EOF
    if s.stream.avail_in == 0:
        errno = 0
        s.stream.avail_in = fread(s.inbuf, 1, Z_BUFSIZE, s.file)
        if s.stream.avail_in == 0:
            s.z_eof = 1
            if ferror(s.file):
                s.z_err = Z_ERRNO
            return EOF
        s.stream.next_in = s.inbuf
    s.stream.avail_in -= 1
    return *(s.stream.next_in)++

# ===========================================================================
# Check the gzip header of a gz_stream opened for reading. Set the stream
# mode to transparent if the gzip magic header is not present; set s->err
# to Z_DATA_ERROR if the magic header is present but the rest of the header
# is incorrect.
# IN assertion: the stream s has already been created sucessfully;
# s->stream.avail_in is zero for the first time, but may be non-zero
# for concatenated .gz files.
def check_header(s) -> "local void":
    s: "gz_stream" = None
    method: "int" = None
    /* method byte */
    flags: "int" = None
    /* flags byte */
    len: "uInt" = None
    c: "int" = None

    # Assure two bytes in the buffer so we can peek ahead -- handle case
    # where first byte of header is at the end of the buffer after the last
    # gzip segment
    len = s.stream.avail_in
    if len < 2:
        if len:
            s.inbuf[0] = s.stream.next_in[0]
        errno = 0
        len = fread(s.inbuf + len, 1, Z_BUFSIZE >> len, s.file)
        if len == 0 and ferror(s.file):
            s.z_err = Z_ERRNO
        s.stream.avail_in += len
        s.stream.next_in = s.inbuf
        if s.stream.avail_in < 2:
            s.transparent = s.stream.avail_in
            return

    # Peek ahead to check the gzip magic header
    if s.stream.next_in[0] != gz_magic[0] or s.stream.next_in[1] != gz_magic[1]:
        s.transparent = 1
        return
    s.stream.avail_in -= 2
    s.stream.next_in += 2

    # Check the rest of the gzip header
    method = get_byte(s)
    flags = get_byte(s)
    if method != Z_DEFLATED or (flags & RESERVED) != 0:
        s.z_err = Z_DATA_ERROR
        return

    # Discard time, xflags and OS code:
    for len in range(0, 6):
        get_byte(s)

    if (flags & EXTRA_FIELD) != 0:
        { /* skip the extra field */
    len = get_byte(s)
    len += (get_byte(s))<<8
    # len is garbage if EOF but the loop below will quit anyway
    while len -= 1 != 0 and get_byte(s) != EOF:
        pass  # TODO(snake): port the rest of this
    if (flags & ORIG_NAME) != 0:
        { /* skip the original file name */
while (c = get_byte(s)) != 0 and c != EOF:
    if (flags & COMMENT) != 0:
        { /* skip the .gz file comment */
while (c = get_byte(s)) != 0 and c != EOF:
    if (flags & HEAD_CRC) != 0:
        { /* skip the header crc */
for len in range(0, 2):
    get_byte(s)
s.z_err = s.z_eof ? Z_DATA_ERROR : Z_OK

# ===========================================================================
# Cleanup then free the given gz_stream. Return a zlib error code.
# Try freeing in the reverse order of allocations.
def destroy(s) -> "local int":
    s: "gz_stream" = None
    err = Z_OK

    if not s:
        return Z_STREAM_ERROR

    TRYFREE(s.msg)

    if s.stream.state != None:
        if s.mode == 'w':
            # #ifdef NO_GZCOMPRESS
            err = Z_STREAM_ERROR
            # #else
            err = deflateEnd(&(s.stream))
            # #endif
        elif s.mode == 'r':
            err = inflateEnd(&(s.stream))
    if s.file != None and fclose(s.file):
        # #ifdef ESPIPE
        if errno != ESPIPE:
            /* fclose is broken for pipes in HP/UX */
        # #endif
        err = Z_ERRNO
    if s.z_err < 0:
        err = s.z_err

    TRYFREE(s.inbuf)
    TRYFREE(s.outbuf)
    TRYFREE(s.path)
    TRYFREE(s)
    return err

# ===========================================================================
# Reads the given number of uncompressed bytes from the compressed file.
# gzread returns the number of bytes actually read (0 for end of file).
def gzread(file, buf, len) -> "int ZEXPORT":
    file: "gzFile" = None
buf: "voidp" = None
len: "unsigned" = None
    s = file
    start = buf; /* starting point for crc computation */
    Byte *next_out; /* == stream.next_out but not forced far (for MSDOS) */

    if s == None or s.mode != 'r':
        return Z_STREAM_ERROR

    if s.z_err == Z_DATA_ERROR or s.z_err == Z_ERRNO:
        return -1
    if s.z_err == Z_STREAM_END:
        return 0
        /* EOF */

    next_out = buf
    s.stream.next_out = buf
    s.stream.avail_out = len

    if s.stream.avail_out and s.back != EOF:
        *next_out += 1 = s.back
        s.stream.next_out += 1
        s.stream.avail_out -= 1
        s.back = EOF
        s.out += 1
        start += 1
        if s.last:
            s.z_err = Z_STREAM_END
            return 1

    while s.stream.avail_out != 0:

        if s.transparent:
            # Copy first the lookahead bytes:
            n = s.stream.avail_in
            if n > s.stream.avail_out:
                n = s.stream.avail_out
            if n > 0:
                zmemcpy(s.stream.next_out, s.stream.next_in, n)
                next_out += n
                s.stream.next_out = next_out
                s.stream.next_in += n
                s.stream.avail_out -= n
                s.stream.avail_in -= n
            if s.stream.avail_out > 0:
                s.stream.avail_out -=
                fread(next_out, 1, s.stream.avail_out, s.file)
            len -= s.stream.avail_out
            s.in += len
            s.out += len
            if len == 0:
                s.z_eof = 1
            return len
        if s.stream.avail_in == 0 and not s.z_eof:

            errno = 0
            s.stream.avail_in = fread(s.inbuf, 1, Z_BUFSIZE, s.file)
            if s.stream.avail_in == 0:
                s.z_eof = 1
                if ferror(s.file):
                    s.z_err = Z_ERRNO
                    break
            s.stream.next_in = s.inbuf
        s.in += s.stream.avail_in
        s.out += s.stream.avail_out
        s.z_err = inflate(&(s.stream), Z_NO_FLUSH)
        s.in -= s.stream.avail_in
        s.out -= s.stream.avail_out

        if s.z_err == Z_STREAM_END:
            # Check CRC and original size
            s.crc = crc32(s.crc, start, (s.stream.next_out - start))
            start = s.stream.next_out

            if getLong(s) != s.crc:
                s.z_err = Z_DATA_ERROR
            else:
                getLong(s)
                # The uncompressed length returned by above getlong() may be
                # different from s->out in case of concatenated .gz files.
                # Check for such files:
                check_header(s)
                if s.z_err == Z_OK:
                    inflateReset(&(s.stream))
                    s.crc = crc32(0, Z_NULL, 0)
        if s.z_err != Z_OK or s.z_eof:
            break
    s.crc = crc32(s.crc, start, (s.stream.next_out - start))

    if len == s.stream.avail_out and (s.z_err == Z_DATA_ERROR or s.z_err == Z_ERRNO):
        return -1
    return (len - s.stream.avail_out)


# ===========================================================================
# Reads one byte from the compressed file. gzgetc returns this byte
# or -1 in case of end of file or error.
def gzgetc(file) -> "int ZEXPORT":
    file: "gzFile" = None
    c: "char" = None

    return gzread(file, c, 1) == 1 ? c : -1


# ===========================================================================
# Push one byte back onto the stream.
def gzungetc(c, file) -> "int ZEXPORT":
    c: "int" = None
file: "gzFile" = None
    s = file

    if s == None or s.mode != 'r' or c == EOF or s.back != EOF:
        return EOF
    s.back = c
    s.out -= 1
    s.last = (s.z_err == Z_STREAM_END)
    if s.last:
        s.z_err = Z_OK
    s.z_eof = 0
    return c


# ===========================================================================
# Reads bytes from the compressed file until len-1 characters are
# read, or a newline character is read and transferred to buf, or an
# end-of-file condition is encountered.  The string is then terminated
# with a null character.
# gzgets returns buf, or Z_NULL in case of error.
#
# The current implementation is not optimized at all.
def gzgets(file, buf, len) -> "char * ZEXPORT":
    file: "gzFile" = None
buf: "char" = None
len: "int" = None
    b = buf
    if buf == Z_NULL or len <= 0:
        return Z_NULL

    while len -= 1 > 0 and gzread(file, buf, 1) == 1 and *buf += 1 != '\n':
        *buf = '\0'
    return b == buf and len > 0 ? Z_NULL : b


# #ifndef NO_GZCOMPRESS
# ===========================================================================
# Writes the given number of uncompressed bytes into the compressed file.
# gzwrite returns the number of bytes actually written (0 in case of error).
def gzwrite(file, buf, len) -> "int ZEXPORT":
    file: "gzFile" = None
buf: "voidpc" = None
len: "unsigned" = None
    s = file

    if s == None or s.mode != 'w':
        return Z_STREAM_ERROR

    s.stream.next_in = buf
    s.stream.avail_in = len

    while s.stream.avail_in != 0:

        if s.stream.avail_out == 0:

            s.stream.next_out = s.outbuf
            if fwrite(s.outbuf, 1, Z_BUFSIZE, s.file) != Z_BUFSIZE:
                s.z_err = Z_ERRNO
                break
            s.stream.avail_out = Z_BUFSIZE
        s.in += s.stream.avail_in
        s.out += s.stream.avail_out
        s.z_err = deflate(&(s.stream), Z_NO_FLUSH)
        s.in -= s.stream.avail_in
        s.out -= s.stream.avail_out
        if s.z_err != Z_OK:
            break
    s.crc = crc32(s.crc, buf, len)

    return (len - s.stream.avail_in)


# ===========================================================================
# Converts, formats, and writes the args to the compressed file under
# control of the format string, as in fprintf. gzprintf returns the number of
# uncompressed bytes actually written (0 in case of error).
# #ifdef STDC
import stdarg  # surely this is on PyPI

def gzprintf(file, format, args) -> "int ZEXPORTVA":
    buf = [None] * Z_PRINTF_BUFSIZE  # was char[Z_PRINTF_BUFSIZE]
    va: "va_list" = None
    len: "int" = None

    buf[len(buf) - 1] = 0
    va_start(va, format)
    # #ifdef NO_vsnprintf
    # #ifdef HAS_vsprintf_void
    vsprintf(buf, format, va)
    va_end(va)
    for len in range(0, len(buf)):
        if buf[len] == 0:
            break
    # #else
    len = vsprintf(buf, format, va)
    va_end(va)
    # #endif
    # #else
    # #ifdef HAS_vsnprintf_void
    vsnprintf(buf, len(buf), format, va)
    va_end(va)
    len = strlen(buf)
    # #else
    len = vsnprintf(buf, len(buf), format, va)
    va_end(va)
    # #endif
    # #endif
    if len <= 0 or len >= len(buf) or buf[len(buf) - 1] != 0:
        return 0
    return gzwrite(file, buf, len)
# #else /* not ANSI C */

def gzprintf(file, format, a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19, a20) -> "int ZEXPORTVA":
    file: "gzFile" = None
format: "char" = None
int a1, a2, a3, a4, a5, a6, a7, a8, a9, a10,
a11, a12, a13, a14, a15, a16, a17, a18, a19, a20
    buf = [None] * Z_PRINTF_BUFSIZE  # was char[Z_PRINTF_BUFSIZE]
    len: "int" = None

    buf[len(buf) - 1] = 0
    # #ifdef NO_snprintf
    # #ifdef HAS_sprintf_void
    sprintf(buf, format, a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19, a20)
    for len in range(0, len(buf)):
        if buf[len] == 0:
            break
    # #else
    len = sprintf(buf, format, a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19, a20)
    # #endif
    # #else
    # #ifdef HAS_snprintf_void
    snprintf(buf, len(buf), format, a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19, a20)
    len = strlen(buf)
    # #else
    len = snprintf(buf, len(buf), format, a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19, a20)
    # #endif
    # #endif
    if len <= 0 or len >= len(buf) or buf[len(buf) - 1] != 0:
        return 0
    return gzwrite(file, buf, len)
# #endif

# ===========================================================================
# Writes c, converted to an unsigned char, into the compressed file.
# gzputc returns the value that was written, or -1 in case of error.
def gzputc(file, c) -> "int ZEXPORT":
    file: "gzFile" = None
c: "int" = None
    cc = c; /* required for big endian systems */

    return gzwrite(file, cc, 1) == 1 ? cc : -1


# ===========================================================================
# Writes the given null-terminated string to the compressed file, excluding
# the terminating null character.
# gzputs returns the number of characters written, or -1 in case of error.
def gzputs(file, s) -> "int ZEXPORT":
    file: "gzFile" = None
s: "char" = None
    return gzwrite(file, s, strlen(s))


# ===========================================================================
# Flushes all pending output into the compressed file. The parameter
# flush is as in the deflate() function.
def do_flush(file, flush) -> "local int":
    file: "gzFile" = None
flush: "int" = None
    len: "uInt" = None
    done = 0
    s = file

    if s == None or s.mode != 'w':
        return Z_STREAM_ERROR

    s.stream.avail_in = 0
    /* should be zero already anyway */

    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        len = Z_BUFSIZE - s.stream.avail_out

        if len != 0:
            if fwrite(s.outbuf, 1, len, s.file) != len:
                s.z_err = Z_ERRNO
                return Z_ERRNO
            s.stream.next_out = s.outbuf
            s.stream.avail_out = Z_BUFSIZE
        if done:
            break
        s.out += s.stream.avail_out
        s.z_err = deflate(&(s.stream), flush)
        s.out -= s.stream.avail_out

        # Ignore the second of two consecutive flushes:
        if len == 0 and s.z_err == Z_BUF_ERROR:
            s.z_err = Z_OK

        # deflate has finished flushing only when it hasn't used up
        # all the available space in the output buffer:
        done = (s.stream.avail_out != 0 or s.z_err == Z_STREAM_END)

        if s.z_err != Z_OK and s.z_err != Z_STREAM_END:
            break
    return s.z_err == Z_STREAM_END ? Z_OK : s.z_err

def gzflush(file, flush) -> "int ZEXPORT":
    file: "gzFile" = None
flush: "int" = None
    s = file
    err = do_flush (file, flush)

    if err:
        return err
    fflush(s.file)
    return s.z_err == Z_STREAM_END ? Z_OK : s.z_err
# #endif /* NO_GZCOMPRESS */

# ===========================================================================
# Sets the starting position for the next gzread or gzwrite on the given
# compressed file. The offset represents a number of bytes in the
# gzseek returns the resulting offset location as measured in bytes from
# the beginning of the uncompressed stream, or -1 in case of error.
# SEEK_END is not implemented, returns error.
# In this version of the library, gzseek can be extremely slow.
def gzseek(file, offset, whence) -> "z_off_t ZEXPORT":
    file: "gzFile" = None
offset: "z_off_t" = None
whence: "int" = None
    s = file

    if s == None or whence == SEEK_END or s.z_err == Z_ERRNO or s.z_err == Z_DATA_ERROR:
        return -1

    if s.mode == 'w':
        # #ifdef NO_GZCOMPRESS
        return -1
        # #else
        if whence == SEEK_SET:
            offset -= s.in
        if offset < 0:
            return -1

        # At this point, offset is the number of zero bytes to write.
        if s.inbuf == Z_NULL:
            s.inbuf = ALLOC(Z_BUFSIZE); /* for seeking */
            if s.inbuf == Z_NULL:
                return -1
            zmemzero(s.inbuf, Z_BUFSIZE)
        while offset > 0:
            size = Z_BUFSIZE
            if offset < Z_BUFSIZE:
                size = offset

            size = gzwrite(file, s.inbuf, size)
            if size == 0:
                return -1

            offset -= size
        return s.in
        # #endif
    # Rest of function is for reading only

    # compute absolute position
    if whence == SEEK_CUR:
        offset += s.out
    if offset < 0:
        return -1

    if s.transparent:
        # map to fseek
        s.back = EOF
        s.stream.avail_in = 0
        s.stream.next_in = s.inbuf
        if fseek(s.file, offset, SEEK_SET) < 0:
            return -1

        s.in = s.out = offset
        return offset

    # For a negative seek, rewind and use positive seek
    if offset >= s.out:
        offset -= s.out
    elif gzrewind(file) < 0:
        return -1
    # offset is now the number of bytes to skip.

    if offset != 0 and s.outbuf == Z_NULL:
        s.outbuf = ALLOC(Z_BUFSIZE)
        if s.outbuf == Z_NULL:
            return -1
    if offset and s.back != EOF:
        s.back = EOF
        s.out += 1
        offset -= 1
        if s.last:
            s.z_err = Z_STREAM_END
    while offset > 0:
        size = Z_BUFSIZE
        if offset < Z_BUFSIZE:
            size = offset

        size = gzread(file, s.outbuf, size)
        if size <= 0:
            return -1
        offset -= size
    return s.out

# ===========================================================================
# Rewinds input file.
def gzrewind(file) -> "int ZEXPORT":
    file: "gzFile" = None
    s = file

    if s == None or s.mode != 'r':
        return -1

    s.z_err = Z_OK
    s.z_eof = 0
    s.back = EOF
    s.stream.avail_in = 0
    s.stream.next_in = s.inbuf
    s.crc = crc32(0, Z_NULL, 0)
    if not s.transparent:
        inflateReset(s.stream)
    s.in = 0
    s.out = 0
    return fseek(s.file, s.start, SEEK_SET)

# ===========================================================================
# Returns the starting position for the next gzread or gzwrite on the
# given compressed file. This position represents a number of bytes in the
# uncompressed data stream.
def gztell(file) -> "z_off_t ZEXPORT":
    file: "gzFile" = None
    return gzseek(file, 0, SEEK_CUR)

# ===========================================================================
# Returns 1 when EOF has previously been detected reading the given
# input stream, otherwise zero.
def gzeof(file) -> "int ZEXPORT":
    file: "gzFile" = None
    s = file

    # With concatenated compressed files that can have embedded
    # crc trailers, z_eof is no longer the only/best indicator of EOF
    # on a gz_stream. Handle end-of-stream error explicitly here.
    if s == None or s.mode != 'r':
        return 0
    if s.z_eof:
        return 1
    return s.z_err == Z_STREAM_END

# ===========================================================================
# Returns 1 if reading and doing so transparently, otherwise zero.
def gzdirect(file) -> "int ZEXPORT":
    file: "gzFile" = None
    s = file

    if s == None or s.mode != 'r':
        return 0
    return s.transparent

# ===========================================================================
# Outputs a long in LSB order to the given file
def putLong(file, x) -> "local void":
    file: "FILE" = None
x: "uLong" = None
    n: "int" = None
    for n in range(0, 4):
        fputc((x & 0xff), file)
        x >>= 8

# ===========================================================================
# Reads a long in LSB order from the given gz_stream. Sets z_err in case
# of error.
def getLong(s) -> "local uLong":
    s: "gz_stream" = None
    x = get_byte(s)
    c: "int" = None

    x += (get_byte(s))<<8
    x += (get_byte(s))<<16
    c = get_byte(s)
    if c == EOF:
        s.z_err = Z_DATA_ERROR
    x += (c)<<24
    return x

# ===========================================================================
# Flushes all pending output if necessary, closes the compressed file
# and deallocates all the (de)compression state.
def gzclose(file) -> "int ZEXPORT":
    file: "gzFile" = None
    s = file

    if s == None:
        return Z_STREAM_ERROR

    if s.mode == 'w':
        # #ifdef NO_GZCOMPRESS
        return Z_STREAM_ERROR
        # #else
        if do_flush (file, Z_FINISH) != Z_OK:
            return destroy(file)

        putLong (s.file, s.crc)
        putLong (s.file, (s.in & 0xffffffff))
        # #endif
    return destroy(file)

# #ifdef STDC
zstrerror = lambda errnum: strerror(errnum)
# #else
zstrerror = lambda errnum: ""
# #endif

# ===========================================================================
# Returns the error message for the last error which occurred on the
# given compressed file. errnum is set to zlib error number. If an
# error occurred in the file system and not in the compression library,
# errnum is set to Z_ERRNO and the application may consult errno
# to get the exact error code.
def gzerror(file, errnum) -> "char * ZEXPORT":
    file: "gzFile" = None
errnum: "int" = None
    m: "char" = None
    s = file

    if s == None:
        *errnum = Z_STREAM_ERROR
        return ERR_MSG(Z_STREAM_ERROR)
    *errnum = s.z_err
    if *errnum == Z_OK:
        return (const char*)""

    m = (*errnum == Z_ERRNO ? zstrerror(errno) : s.stream.msg)

    if m == None or *m == '\0':
        m = ERR_MSG(s.z_err)

    TRYFREE(s.msg)
    s.msg = ALLOC(strlen(s.path) + strlen(m) + 3)
    if s.msg == Z_NULL:
        return ERR_MSG(Z_MEM_ERROR)
    strcpy(s.msg, s.path)
    strcat(s.msg, ": ")
    strcat(s.msg, m)
    return s.msg

# ===========================================================================
# Clear the error and end-of-file flags, and do the same for the real file.
def gzclearerr(file) -> "void ZEXPORT":
    file: "gzFile" = None
    s = file

    if s == None:
        return
    if s.z_err != Z_STREAM_END:
        s.z_err = Z_OK
    s.z_eof = 0
    clearerr(s.file)
