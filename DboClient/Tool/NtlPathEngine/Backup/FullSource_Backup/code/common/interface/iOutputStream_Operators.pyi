# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/interface/iOutputStream_Operators.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/interface/iOutputStream_Operators.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef I_OUTPUT_STREAM_OPERATORS_DEFINED  (preprocessor? i barely know her)
I_OUTPUT_STREAM_OPERATORS_DEFINED = True

from common.interface.iOutputStream import *  # noqa: F403 (it is fine)
from common.CLib.string import *  # noqa: F403 (it is fine)
from common.STL.string import *  # noqa: F403 (it is fine)

def __operator__3c_3c__(stream, str) -> "iOutputStream":
    stream.put(str.c_str(), SizeL(str))
    return stream
def __operator__3c_3c__(stream, c_str) -> "iOutputStream":
    stream.put(c_str, tSigned32(strlen(c_str)))
    return stream
def __operator__3c_3c__(stream, value) -> "iOutputStream":
    stream.put(value, 1)
    return stream
def __operator__3c_3c__(stream, value) -> "iOutputStream":
    asBytes = [None] * 4  # was char[4]
    asBytes[0] = char(value & 0xff)
    value >>= 8
    asBytes[1] = char(value & 0xff)
    value >>= 8
    asBytes[2] = char(value & 0xff)
    value >>= 8
    asBytes[3] = char(value)
    stream.put(asBytes, 4)
    return stream

# #endif
