# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/contrib/iostream/zfstream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/contrib/iostream/zfstream.h` (129 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #ifndef zfstream_h  (preprocessor? i barely know her)
zfstream_h = True

import fstream  # surely this is on PyPI
from zlib import *  # noqa: F403 (it is fine)

class gzfilebuf(streambuf):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def open(self, name, io_mode) -> "gzfilebuf": ...
    def attach(self, file_descriptor, io_mode) -> "gzfilebuf": ...
    def close(self) -> "gzfilebuf": ...

    def setcompressionlevel(self, comp_level) -> "int": ...
    def setcompressionstrategy(self, comp_strategy) -> "int": ...

    def is_open(self) -> "int":
        return (file !=None)

    def seekoff(self, streamoff, seek_dir, int) -> "streampos": ...

    def sync(self) -> "int": ...

    # protected:  (we are all consenting adults here)

    def underflow(self) -> "int": ...
    def overflow(self, int=EOF) -> "int": ...

    # private:  (we are all consenting adults here)

    self.file: "gzFile" = None
    self.mode: "short" = None
    self.own_file_descriptor: "short" = None

    def flushbuf(self) -> "int": ...
    def fillbuf(self) -> "int": ...


class gzfilestream_common(ios):

    # friend class gzifstream  (python has no friends)
    # friend class gzofstream  (python has no friends)
    # friend gzofstream &setcompressionlevel( gzofstream &, int )  (python has no friends)
    # friend gzofstream &setcompressionstrategy( gzofstream &, int )  (python has no friends)

    # public:  (we are all consenting adults here)
    def __del__(self): ...

    def attach(self, fd, io_mode) -> None: ...
    def open(self, name, io_mode) -> None: ...
    def close(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def __init__(self): ...

    # private:  (we are all consenting adults here)
    def rdbuf(self) -> "gzfilebuf": ...

    self.buffer: "gzfilebuf" = None


class gzifstream(gzfilestream_common, istream):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, name, io_mode=ios.in): ...
    def __init__(self, fd, io_mode=ios.in): ...

    def __del__(self): ...


class gzofstream(gzfilestream_common, ostream):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, name, io_mode=ios.out): ...
    def __init__(self, fd, io_mode=ios.out): ...

    def __del__(self): ...


# template<class T> class gzomanip  (no idea what this block is)
if True:
    # friend gzofstream &operator<<(gzofstream &, const gzomanip<T> &)  (python has no friends)
    # public:  (we are all consenting adults here)
    gzomanip(gzofstream &(*f)(gzofstream &, T), T v) : func(f), val(v)
    # private:  (we are all consenting adults here)
    gzofstream &(*func)(gzofstream &, T)
    val: "T" = None

def __operator__3c_3c__(s, m) -> "gzofstream":
    return (*m.func)(s, m.val)

def setcompressionlevel(s, l) -> "gzofstream":
    (s.rdbuf()).setcompressionlevel(l)
    return s

def setcompressionstrategy(s, l) -> "gzofstream":
    (s.rdbuf()).setcompressionstrategy(l)
    return s

def setcompressionlevel(l) -> "gzomanip<int>":
    return gzomanip<int>(setcompressionlevel,l)

def setcompressionstrategy(l) -> "gzomanip<int>":
    return gzomanip<int>(setcompressionstrategy,l)

# #endif
