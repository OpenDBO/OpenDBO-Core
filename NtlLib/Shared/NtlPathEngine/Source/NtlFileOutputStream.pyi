# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlFileOutputStream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlFileOutputStream.h` (19 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_FILE_OUTPUT_STREAM_H_  (preprocessor? i barely know her)
_NTL_FILE_OUTPUT_STREAM_H_ = True

from ...PathEngine.i_pathengine import *  # noqa: F403 (it is fine)

class CNtlFileOutputStream(iOutputStream):
    self.m_fp: "FILE" = None

    # public:  (we are all consenting adults here)
    def __init__(self, name): ...
    def __del__(self): ...

    # Implement
    def put(self, data, dataSize) -> None: ...

# #endif
