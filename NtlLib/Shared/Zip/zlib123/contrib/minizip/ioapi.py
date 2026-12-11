# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/contrib/minizip/ioapi.py

Python module, lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/contrib/minizip/ioapi.c` (178 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ioapi.c -- IO base function header for compress/uncompress .zip
# files using zlib + zip or unzip API
#
# Version 1.01e, February 12th, 2005
#
# Copyright (C) 1998-2005 Gilles Vollant

import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from zlib import *  # noqa: F403 (it is fine)
from ioapi import *  # noqa: F403 (it is fine)



# I've found an old Unix (a SunOS 4.1.3_U1) without all SEEK_* defined....

# #ifndef SEEK_CUR  (preprocessor? i barely know her)
SEEK_CUR = 1
# #endif

# #ifndef SEEK_END
SEEK_END = 2
# #endif

# #ifndef SEEK_SET
SEEK_SET = 0
# #endif

def OF(mode) -> "voidpf ZCALLBACK fopen_file_func": ...

def OF(size) -> "uLong ZCALLBACK fread_file_func": ...

def OF(size) -> "uLong ZCALLBACK fwrite_file_func": ...

def OF(stream) -> "long ZCALLBACK ftell_file_func": ...

def OF(origin) -> "long ZCALLBACK fseek_file_func": ...

def OF(stream) -> "int ZCALLBACK fclose_file_func": ...

def OF(stream) -> "int ZCALLBACK ferror_file_func": ...


def fopen_file_func(opaque, filename, mode) -> "voidpf ZCALLBACK":
    opaque: "voidpf" = None
filename: "char" = None
mode: "int" = None
    file = None
    mode_fopen = None
    if (mode & ZLIB_FILEFUNC_MODE_READWRITEFILTER)==ZLIB_FILEFUNC_MODE_READ:
        mode_fopen = "rb"
    else:
        if mode & ZLIB_FILEFUNC_MODE_EXISTING:
            mode_fopen = "r+b"
    else:
        if mode & ZLIB_FILEFUNC_MODE_CREATE:
            mode_fopen = "wb"

    if (filename!=None) and (mode_fopen != None):
        file = fopen(filename, mode_fopen)
    return file


def fread_file_func(opaque, stream, buf, size) -> "uLong ZCALLBACK":
    opaque: "voidpf" = None
stream: "voidpf" = None
buf: "void" = None
size: "uLong" = None
    ret: "uLong" = None
    ret = fread(buf, 1, size, stream)
    return ret


def fwrite_file_func(opaque, stream, buf, size) -> "uLong ZCALLBACK":
    opaque: "voidpf" = None
stream: "voidpf" = None
buf: "void" = None
size: "uLong" = None
    ret: "uLong" = None
    ret = fwrite(buf, 1, size, stream)
    return ret

def ftell_file_func(opaque, stream) -> "long ZCALLBACK":
    opaque: "voidpf" = None
stream: "voidpf" = None
    ret: "long" = None
    ret = ftell(stream)
    return ret

def fseek_file_func(opaque, stream, offset, origin) -> "long ZCALLBACK":
    opaque: "voidpf" = None
stream: "voidpf" = None
offset: "uLong" = None
origin: "int" = None
    fseek_origin = 0
    ret: "long" = None
    match origin:
        case ZLIB_FILEFUNC_SEEK_CUR:
            fseek_origin = SEEK_CUR
        break
        case ZLIB_FILEFUNC_SEEK_END:
            fseek_origin = SEEK_END
        break
        case ZLIB_FILEFUNC_SEEK_SET:
            fseek_origin = SEEK_SET
        break
        case _:
            return -1
    ret = 0
    fseek(stream, offset, fseek_origin)
    return ret

def fclose_file_func(opaque, stream) -> "int ZCALLBACK":
    opaque: "voidpf" = None
stream: "voidpf" = None
    ret: "int" = None
    ret = fclose(stream)
    return ret

def ferror_file_func(opaque, stream) -> "int ZCALLBACK":
    opaque: "voidpf" = None
stream: "voidpf" = None
    ret: "int" = None
    ret = ferror(stream)
    return ret

def fill_fopen_filefunc(pzlib_filefunc_def) -> None:
    pzlib_filefunc_def: "zlib_filefunc_def" = None
    pzlib_filefunc_def.zopen_file = fopen_file_func
    pzlib_filefunc_def.zread_file = fread_file_func
    pzlib_filefunc_def.zwrite_file = fwrite_file_func
    pzlib_filefunc_def.ztell_file = ftell_file_func
    pzlib_filefunc_def.zseek_file = fseek_file_func
    pzlib_filefunc_def.zclose_file = fclose_file_func
    pzlib_filefunc_def.zerror_file = ferror_file_func
    pzlib_filefunc_def.opaque = None
