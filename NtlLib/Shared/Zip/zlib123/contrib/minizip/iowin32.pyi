# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/contrib/minizip/iowin32.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/contrib/minizip/iowin32.h` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# iowin32.h -- IO base function header for compress/uncompress .zip
# files using zlib + zip or unzip API
# This IO API version uses the Win32 API (for Microsoft Windows)
#
# Version 1.01e, February 12th, 2005
#
# Copyright (C) 1998-2005 Gilles Vollant

import windows  # surely this is on PyPI


# #ifdef __cplusplus  (preprocessor? i barely know her)
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    void fill_win32_filefunc OF((zlib_filefunc_def* pzlib_filefunc_def))

    # #ifdef __cplusplus
# #endif
