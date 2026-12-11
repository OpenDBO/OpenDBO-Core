# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/AxisFraction.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/AxisFraction.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

# #ifndef CORE_AXIS_FRACTION_INCLUDED  (preprocessor? i barely know her)
CORE_AXIS_FRACTION_INCLUDED = True

from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine_Header import *  # noqa: F403 (it is fine)

class cAxisFraction:
    # public:  (we are all consenting adults here)

    def __init__(self):
        pass  # TODO(snake): port the rest of this
    def __init__(self, n, d):
        n(n),
    def d(self, d):
        pass  # TODO(snake): port the rest of this
    def __init__(self, axisLine, intersector): ...

    tPoint.tDistance n, d

    def __operator__3c__(self, rhs) -> "bool": ...
    def __operator__3e__(self, rhs) -> "bool": ...
    bool operator<=(const cAxisFraction& rhs) const
    bool operator>=(const cAxisFraction& rhs) const
    def compare(self, rhs) -> "int": ...

    def asDistance(self, axisLine) -> "double": ...

    def asFloat(self) -> "float": ...

    def multiplyLongByThis(self, toMultiply) -> "tSigned32": ...

# #endif
