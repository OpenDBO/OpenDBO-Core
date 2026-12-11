# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/platform_PC/platform_common/FileOutputStream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/platform_PC/platform_common/FileOutputStream.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef FILE_OUTPUT_STREAM_INCLUDED  (preprocessor? i barely know her)
FILE_OUTPUT_STREAM_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

import stdio  # surely this is on PyPI

class cFileOutputStream(iOutputStream):
    self._file: "FILE" = None

    # public:  (we are all consenting adults here)

    def __init__(self, name):
        _file = fopen(name, "wb")
        assertR(_file)
    def __del__(self):
        errorOccurred = fclose(_file)
        assertR(not errorOccurred)
    def put(self, data, dataSize) -> None:
        written = fwrite(data, 1, dataSize, _file)
        assertR(written == dataSize)
        flushResult = fflush(_file)
        assertR(flushResult == 0)

# #endif
