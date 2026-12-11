# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/contrib/minizip/ioapi.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/contrib/minizip/ioapi.h` (76 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ioapi.h -- IO base function header for compress/uncompress .zip
# files using zlib + zip or unzip API
#
# Version 1.01e, February 12th, 2005
#
# Copyright (C) 1998-2005 Gilles Vollant

# #ifndef _ZLIBIOAPI_H  (preprocessor? i barely know her)
_ZLIBIOAPI_H = True


ZLIB_FILEFUNC_SEEK_CUR = (1)
ZLIB_FILEFUNC_SEEK_END = (2)
ZLIB_FILEFUNC_SEEK_SET = (0)

ZLIB_FILEFUNC_MODE_READ = (1)
ZLIB_FILEFUNC_MODE_WRITE = (2)
ZLIB_FILEFUNC_MODE_READWRITEFILTER = (3)

ZLIB_FILEFUNC_MODE_EXISTING = (4)
ZLIB_FILEFUNC_MODE_CREATE = (8)


# #ifndef ZCALLBACK

# #if (defined(WIN32) || defined (WINDOWS) || defined (_WINDOWS)) && defined(CALLBACK) && defined (USEWINDOWS_CALLBACK)
ZCALLBACK = CALLBACK
# #else
ZCALLBACK = True
# #endif
# #endif

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    # typedef voidpf (ZCALLBACK *open_file_func) OF((voidpf opaque, const char* filename, int mode))
    # typedef uLong  (ZCALLBACK *read_file_func) OF((voidpf opaque, voidpf stream, void* buf, uLong size))
    # typedef uLong  (ZCALLBACK *write_file_func) OF((voidpf opaque, voidpf stream, const void* buf, uLong size))
    # typedef long   (ZCALLBACK *tell_file_func) OF((voidpf opaque, voidpf stream))
    # typedef long   (ZCALLBACK *seek_file_func) OF((voidpf opaque, voidpf stream, uLong offset, int origin))
    # typedef int    (ZCALLBACK *close_file_func) OF((voidpf opaque, voidpf stream))
    # typedef int    (ZCALLBACK *testerror_file_func) OF((voidpf opaque, voidpf stream))

    @dataclass  # was a struct
    class zlib_filefunc_def_s:
        self.zopen_file: "open_file_func" = None
        self.zread_file: "read_file_func" = None
        self.zwrite_file: "write_file_func" = None
        self.ztell_file: "tell_file_func" = None
        self.zseek_file: "seek_file_func" = None
        self.zclose_file: "close_file_func" = None
        self.zerror_file: "testerror_file_func" = None
        self.opaque: "voidpf" = None



    void fill_fopen_filefunc OF((zlib_filefunc_def* pzlib_filefunc_def))

    ZREAD = lambda filefunc,filestream,buf,size: ((*((filefunc).zread_file))((filefunc).opaque,filestream,buf,size))
    ZWRITE = lambda filefunc,filestream,buf,size: ((*((filefunc).zwrite_file))((filefunc).opaque,filestream,buf,size))
    ZTELL = lambda filefunc,filestream: ((*((filefunc).ztell_file))((filefunc).opaque,filestream))
    ZSEEK = lambda filefunc,filestream,pos,mode: ((*((filefunc).zseek_file))((filefunc).opaque,filestream,pos,mode))
    ZCLOSE = lambda filefunc,filestream: ((*((filefunc).zclose_file))((filefunc).opaque,filestream))
    ZERROR = lambda filefunc,filestream: ((*((filefunc).zerror_file))((filefunc).opaque,filestream))


    # #ifdef __cplusplus
# #endif

# #endif
