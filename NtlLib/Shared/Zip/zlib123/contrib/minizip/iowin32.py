# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/contrib/minizip/iowin32.py

Python module, lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/contrib/minizip/iowin32.c` (271 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# iowin32.c -- IO base function header for compress/uncompress .zip
# files using zlib + zip or unzip API
# This IO API version uses the Win32 API (for Microsoft Windows)
#
# Version 1.01e, February 12th, 2005
#
# Copyright (C) 1998-2005 Gilles Vollant

import stdlib  # surely this is on PyPI

from zlib import *  # noqa: F403 (it is fine)
from ioapi import *  # noqa: F403 (it is fine)
from iowin32 import *  # noqa: F403 (it is fine)

# #ifndef INVALID_HANDLE_VALUE  (preprocessor? i barely know her)
INVALID_HANDLE_VALUE = (0xFFFFFFFF)
# #endif

# #ifndef INVALID_SET_FILE_POINTER
INVALID_SET_FILE_POINTER = ((DWORD)-1)
# #endif

def OF(mode) -> "voidpf ZCALLBACK win32_open_file_func": ...

def OF(size) -> "uLong ZCALLBACK win32_read_file_func": ...

def OF(size) -> "uLong ZCALLBACK win32_write_file_func": ...

def OF(stream) -> "long ZCALLBACK win32_tell_file_func": ...

def OF(origin) -> "long ZCALLBACK win32_seek_file_func": ...

def OF(stream) -> "int ZCALLBACK win32_close_file_func": ...

def OF(stream) -> "int ZCALLBACK win32_error_file_func": ...

# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    hf: "HANDLE" = None
    error: "int" = None

def win32_open_file_func(opaque, filename, mode) -> "voidpf ZCALLBACK":
    opaque: "voidpf" = None
filename: "char" = None
mode: "int" = None
    mode_fopen = None
    DWORD dwDesiredAccess,dwCreationDisposition,dwShareMode,dwFlagsAndAttributes
    hFile = 0
    ret = None

    dwDesiredAccess = dwShareMode = dwFlagsAndAttributes = 0

    if (mode & ZLIB_FILEFUNC_MODE_READWRITEFILTER)==ZLIB_FILEFUNC_MODE_READ:
        dwDesiredAccess = GENERIC_READ
        dwCreationDisposition = OPEN_EXISTING
        dwShareMode = FILE_SHARE_READ
    else:
        if mode & ZLIB_FILEFUNC_MODE_EXISTING:
            dwDesiredAccess = GENERIC_WRITE | GENERIC_READ
            dwCreationDisposition = OPEN_EXISTING
    else:
        if mode & ZLIB_FILEFUNC_MODE_CREATE:
            dwDesiredAccess = GENERIC_WRITE | GENERIC_READ
            dwCreationDisposition = CREATE_ALWAYS

    if (filename!=None) and (dwDesiredAccess != 0):
        hFile = CreateFile(filename, dwDesiredAccess, dwShareMode, None, dwCreationDisposition, dwFlagsAndAttributes, None)

    if hFile == INVALID_HANDLE_VALUE:
        hFile = None

    if hFile != None:
        w32fiow: "WIN32FILE_IOWIN" = None
        w32fiow.hf = hFile
        w32fiow.error = 0
        ret = malloc(len(WIN32FILE_IOWIN))
        if ret==None:
            CloseHandle(hFile)
        else:
            *(ret) = w32fiow
    return ret


def win32_read_file_func(opaque, stream, buf, size) -> "uLong ZCALLBACK":
    opaque: "voidpf" = None
stream: "voidpf" = None
buf: "void" = None
size: "uLong" = None
    ret = 0
    hFile = None
    if stream!=None:
        hFile = (stream) . hf
    if hFile != None:
        if not ReadFile(hFile, buf, size, ret, None):
            dwErr = GetLastError()
            if dwErr == ERROR_HANDLE_EOF:
                dwErr = 0
            (stream) . error=dwErr

    return ret


def win32_write_file_func(opaque, stream, buf, size) -> "uLong ZCALLBACK":
    opaque: "voidpf" = None
stream: "voidpf" = None
buf: "void" = None
size: "uLong" = None
    ret = 0
    hFile = None
    if stream!=None:
        hFile = (stream) . hf

    if hFile !=None:
        if not WriteFile(hFile, buf, size, ret, None):
            dwErr = GetLastError()
            if dwErr == ERROR_HANDLE_EOF:
                dwErr = 0
            (stream) . error=dwErr

    return ret

def win32_tell_file_func(opaque, stream) -> "long ZCALLBACK":
    opaque: "voidpf" = None
stream: "voidpf" = None
    ret = -1
    hFile = None
    if stream!=None:
        hFile = (stream) . hf
    if hFile != None:
        dwSet = SetFilePointer(hFile, 0, None, FILE_CURRENT)
        if dwSet == INVALID_SET_FILE_POINTER:
            dwErr = GetLastError()
            (stream) . error=dwErr
            ret = -1
        else:
            ret=dwSet
    return ret

def win32_seek_file_func(opaque, stream, offset, origin) -> "long ZCALLBACK":
    opaque: "voidpf" = None
stream: "voidpf" = None
offset: "uLong" = None
origin: "int" = None
    dwMoveMethod = 0xFFFFFFFF
    hFile = None

    ret = -1
    if stream!=None:
        hFile = (stream) . hf
    match origin:
        case ZLIB_FILEFUNC_SEEK_CUR:
            dwMoveMethod = FILE_CURRENT
        break
        case ZLIB_FILEFUNC_SEEK_END:
            dwMoveMethod = FILE_END
        break
        case ZLIB_FILEFUNC_SEEK_SET:
            dwMoveMethod = FILE_BEGIN
        break
        case _:
            return -1

    if hFile != None:
        dwSet = SetFilePointer(hFile, offset, None, dwMoveMethod)
        if dwSet == INVALID_SET_FILE_POINTER:
            dwErr = GetLastError()
            (stream) . error=dwErr
            ret = -1
        else:
            ret=0
    return ret

def win32_close_file_func(opaque, stream) -> "int ZCALLBACK":
    opaque: "voidpf" = None
stream: "voidpf" = None
    ret = -1

    if stream!=None:
        hFile: "HANDLE" = None
        hFile = (stream) . hf
        if hFile != None:
            CloseHandle(hFile)
            ret=0
        free(stream)
    return ret

def win32_error_file_func(opaque, stream) -> "int ZCALLBACK":
    opaque: "voidpf" = None
stream: "voidpf" = None
    ret = -1
    if stream!=None:
        ret = (stream) . error
    return ret

def fill_win32_filefunc(pzlib_filefunc_def) -> None:
    pzlib_filefunc_def: "zlib_filefunc_def" = None
    pzlib_filefunc_def.zopen_file = win32_open_file_func
    pzlib_filefunc_def.zread_file = win32_read_file_func
    pzlib_filefunc_def.zwrite_file = win32_write_file_func
    pzlib_filefunc_def.ztell_file = win32_tell_file_func
    pzlib_filefunc_def.zseek_file = win32_seek_file_func
    pzlib_filefunc_def.zclose_file = win32_close_file_func
    pzlib_filefunc_def.zerror_file = win32_error_file_func
    pzlib_filefunc_def.opaque=None
