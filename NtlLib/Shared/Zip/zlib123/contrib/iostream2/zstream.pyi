# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/contrib/iostream2/zstream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/contrib/iostream2/zstream.h` (308 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Copyright (c) 1997
# Christian Michelsen Research AS
# Advanced Computing
# Fantoftvegen 38, 5036 BERGEN, Norway
# http://www.cmr.no
#
# Permission to use, copy, modify, distribute and sell this software
# and its documentation for any purpose is hereby granted without fee,
# provided that the above copyright notice appear in all copies and
# that both that copyright notice and this permission notice appear
# in supporting documentation.  Christian Michelsen Research AS makes no
# representations about the suitability of this software for any
# purpose.  It is provided "as is" without express or implied warranty.
#

# #ifndef ZSTREAM__H  (preprocessor? i barely know her)
ZSTREAM__H = True

#
# zstream.h - C++ interface to the 'zlib' general purpose compression library
# $Id: zstream.h 1.1 1997-06-25 12:00:56+02 tyge Exp tyge $

import strstream  # surely this is on PyPI
import string  # surely this is on PyPI
import stdio  # surely this is on PyPI
from zlib import *  # noqa: F403 (it is fine)

# #if defined(_WIN32)
import fcntl  # surely this is on PyPI
import io  # surely this is on PyPI
SET_BINARY_MODE = lambda file: setmode(fileno(file), O_BINARY)
# #else
SET_BINARY_MODE = lambda file: None
# #endif

class zstringlen:
    # public:  (we are all consenting adults here)
    def __init__(self, izstream): ...
    def __init__(self, ozstream, char): ...
    def value(self) -> "size_t":
        return val.word
    # private:  (we are all consenting adults here)
    @dataclass  # was a struct
    class Val:
        self.byte: "char" = None
        self.word: "size_t" = None

#  ----------------------------- izstream -----------------------------

class izstream:
    # public:  (we are all consenting adults here)
    def __init__(self, m_fp):
        pass
    def __init__(self, m_fp):
        open(fp)
    def __init__(self, m_fp):
        open(name)
    def __del__(self):
        close()

    # Opens a gzip (.gz) file for reading.
    # open() can be used to read a file which is not in gzip format;
    # in this case read() will directly read from the file without
    # decompression. errno can be checked to distinguish two error
    # cases (if errno is zero, the zlib error is Z_MEM_ERROR).
    def open(self, name) -> None:
        if m_fp:
            close()
        m_fp = .gzopen(name, "rb")

    def open(self, fp) -> None:
        SET_BINARY_MODE(fp)
        if m_fp:
            close()
        m_fp = .gzdopen(fileno(fp), "rb")

    # Flushes all pending input if necessary, closes the compressed file
    # and deallocates all the (de)compression state. The return value is
    # the zlib error number (see function error() below).
    def close(self) -> "int":
        r = .gzclose(m_fp)
        m_fp = 0
        return r

    # Binary read the given number of bytes from the compressed file.
    def read(self, buf, len) -> "int":
        return .gzread(m_fp, buf, len)

    # Returns the error message for the last error which occurred on the
    # given compressed file. errnum is set to zlib error number. If an
    # error occurred in the file system and not in the compression library,
    # errnum is set to Z_ERRNO and the application may consult errno
    # to get the exact error code.
    def error(self, errnum) -> "char":
        return .gzerror(m_fp, errnum)

    def fp(self) -> "gzFile":
        return m_fp

    # private:  (we are all consenting adults here)
    self.m_fp: "gzFile" = None

#
# Binary read the given (array of) object(s) from the compressed file.
# If the input file was not in gzip format, read() copies the objects number
# of bytes into the buffer.
# returns the number of uncompressed bytes actually read
# (0 for end of file, -1 for error).
# template <class T, class Items>  (duck typing has entered the chat)
def read(zs, x, items) -> "int":
    return .gzread(zs.fp(), x, items*len(T))

#
# Binary input with the '>' operator.
# template <class T>  (duck typing has entered the chat)
def __operator__3e__(zs, x) -> "izstream":
    .gzread(zs.fp(), x, len(T))
    return zs


def __init__(self, zs):
    zs > val.byte
    if val.byte == 255:
        zs > val.word
    else:
        val.word = val.byte

#
# Read length of string + the string with the '>' operator.
def __operator__3e__(zs, x) -> "izstream":
    zstringlen len(zs)
    .gzread(zs.fp(), x, len.value())
    x[len.value()] = '\0'
    return zs

def read_string(zs) -> "char":
    zstringlen len(zs)
    x = char[len.value()+1]
    .gzread(zs.fp(), x, len.value())
    x[len.value()] = '\0'
    return x

# ----------------------------- ozstream -----------------------------

class ozstream:
    # public:  (we are all consenting adults here)
    def __init__(self, m_os):
        pass  # TODO(snake): port the rest of this
    def __init__(self, fp, level=Z_DEFAULT_COMPRESSION):
        super().__init__()  # was a C++ initializer list: m_fp(0), m_os(0)
        def open(self, fp, level): ...
ozstream(const char* name, int level = Z_DEFAULT_COMPRESSION)
super().__init__()  # was a C++ initializer list: m_fp(0), m_os(0)
open(name, level)
# ~ozstream()  (no idea what this block is)
if True:
    close()

# Opens a gzip (.gz) file for writing.
# The compression level parameter should be in 0..9
# errno can be checked to distinguish two error cases
# (if errno is zero, the zlib error is Z_MEM_ERROR).
def open(name, level=Z_DEFAULT_COMPRESSION) -> None:
    mode = "wb\0"
    if level != Z_DEFAULT_COMPRESSION:
        mode[2] = '0'+level
    if m_fp:
        close()
    m_fp = .gzopen(name, mode)

# open from a FILE pointer.
def open(fp, level=Z_DEFAULT_COMPRESSION) -> None:
    SET_BINARY_MODE(fp)
    mode = "wb\0"
    if level != Z_DEFAULT_COMPRESSION:
        mode[2] = '0'+level
    if m_fp:
        close()
    m_fp = .gzdopen(fileno(fp), mode)

# Flushes all pending output if necessary, closes the compressed file
# and deallocates all the (de)compression state. The return value is
# the zlib error number (see function error() below).
def close() -> "int":
    if m_os:
        .gzwrite(m_fp, m_os.str(), m_os.pcount())
        del m_os.str(); del m_os; m_os = 0
    r = .gzclose(m_fp); m_fp = 0; return r

# Binary write the given number of bytes into the compressed file.
def write(buf, len) -> "int":
    return .gzwrite(m_fp, buf, len)

# Flushes all pending output into the compressed file. The parameter
# _flush is as in the deflate() function. The return value is the zlib
# error number (see function gzerror below). flush() returns Z_OK if
# the flush_ parameter is Z_FINISH and all output could be flushed.
# flush() should be called only when strictly necessary because it can
# degrade compression.
def flush(_flush) -> "int":
    os_flush()
    return .gzflush(m_fp, _flush)

# Returns the error message for the last error which occurred on the
# given compressed file. errnum is set to zlib error number. If an
# error occurred in the file system and not in the compression library,
# errnum is set to Z_ERRNO and the application may consult errno
# to get the exact error code.
def error(errnum) -> "char":
    return .gzerror(m_fp, errnum)

def fp() -> "gzFile":
    return m_fp

def os() -> "ostream":
    if m_os == 0:
        m_os = ostrstream
    return *m_os

def os_flush() -> None:
    if m_os and m_os.pcount()>0:
        oss = ostrstream
        oss.fill(m_os.fill())
        oss.flags(m_os.flags())
        oss.precision(m_os.precision())
        oss.width(m_os.width())
        .gzwrite(m_fp, m_os.str(), m_os.pcount())
        del m_os.str(); del m_os; m_os = oss

# private:  (we are all consenting adults here)
m_fp: "gzFile" = None
m_os: "ostrstream" = None

#
# Binary write the given (array of) object(s) into the compressed file.
# returns the number of uncompressed bytes actually written
# (0 in case of error).
# template <class T, class Items>  (duck typing has entered the chat)
def write(zs, x, items) -> "int":
    return .gzwrite(zs.fp(), x, items*len(T))

#
# Binary output with the '<' operator.
# template <class T>  (duck typing has entered the chat)
def __operator__3c__(zs, x) -> "ozstream":
    .gzwrite(zs.fp(), (voidp) x, len(T))
    return zs

def __init__(self, zs, x):
    val.byte = 255; val.word = .strlen(x)
    if val.word < 255:
        zs < (val.byte = val.word)
    else:
        zs < val

#
# Write length of string + the string with the '<' operator.
def __operator__3c__(zs, x) -> "ozstream":
    zstringlen len(zs, x)
    .gzwrite(zs.fp(), x, len.value())
    return zs

# #ifdef _MSC_VER
def __operator__3c__(zs, x) -> "ozstream":
    return zs < x
# #endif

#
# Ascii write with the << operator;
# template <class T>  (duck typing has entered the chat)
def __operator__3c_3c__(zs, x) -> "ostream":
    zs.os_flush()
    return zs.os() << x

# #endif
