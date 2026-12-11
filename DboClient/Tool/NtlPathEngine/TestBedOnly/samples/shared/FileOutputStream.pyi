# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/shared/FileOutputStream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/shared/FileOutputStream.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #ifndef FILE_OUTPUT_STREAM_INCLUDED  (preprocessor? i barely know her)
FILE_OUTPUT_STREAM_INCLUDED = True

from i_pathengine import *  # noqa: F403 (it is fine)
from error import *  # noqa: F403 (it is fine)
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
