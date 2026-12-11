# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/platform_PC/platform_common/FloatPersistence.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/platform_PC/platform_common/FloatPersistence.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

# #ifndef PLATFORM_COMMON_FLOAT_PERSISTENCE_INCLUDED  (preprocessor? i barely know her)
PLATFORM_COMMON_FLOAT_PERSISTENCE_INCLUDED = True

##include "common/interface/Assert.h"
from common.STL.string import *  # noqa: F403 (it is fine)
from common.STL.sstream import *  # noqa: F403 (it is fine)
from common.CLib.stdlib import *  # noqa: F403 (it is fine)

def FloatFromPersistent(ptr) -> "float":
    if *ptr == 'x':
        asUL = strtoul(ptr + 1, 0, 16)
        return *float(asUL)
    asDouble = strtod(ptr, 0)
    return float(asDouble)
def FloatToPersistent(value) -> "str":
        oss: "std.ostringstream" = None
        oss.precision(8)
        oss << value
        if FloatFromPersistent(oss.str().c_str()) == value:
            return oss.str()
    asUL = tUnsigned32(value)
    oss: "std.ostringstream" = None
    oss.setf(std.ios_base.hex, std.ios_base.basefield)
    oss << 'x' << *asUL
    return oss.str()

# #endif
