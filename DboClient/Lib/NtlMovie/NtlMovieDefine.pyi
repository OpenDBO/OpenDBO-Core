# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlMovie/NtlMovieDefine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlMovie/NtlMovieDefine.h` (10 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_MOVIE_DEFINE_H_  (preprocessor? i barely know her)
_NTL_MOVIE_DEFINE_H_ = True


# typedef HRESULT (*LPCREATEBANDIVIDEO)( DWORD version, void** p )

NTL_MOVIE_HANDLE = void


# #endif
