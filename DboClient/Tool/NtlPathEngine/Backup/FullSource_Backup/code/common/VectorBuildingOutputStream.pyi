# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/VectorBuildingOutputStream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/VectorBuildingOutputStream.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef VECTOR_BUILDING_OUTPUT_STREAM  (preprocessor? i barely know her)
VECTOR_BUILDING_OUTPUT_STREAM = True

from i_pathengine import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

class cVectorBuildingOutputStream(iOutputStream):
    # public:  (we are all consenting adults here)

    self._buffer: "list" = None

    # iOutputStream

    def put(self, data, dataSize) -> None:
        sizeBefore = _buffer.size()
        sizeAfter = _buffer.size() + dataSize
        _buffer.resize(sizeAfter)
        i: "size_t" = None
        for i in range(sizeBefore, sizeAfter):
            _buffer[i] = *data += 1

# #endif
