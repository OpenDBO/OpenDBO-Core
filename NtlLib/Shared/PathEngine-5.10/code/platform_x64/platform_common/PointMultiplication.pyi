# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/PointMultiplication.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/PointMultiplication.h` (146 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# Thomas Young, PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef POINT_MULTIPLICATION_INCLUDED  (preprocessor? i barely know her)
POINT_MULTIPLICATION_INCLUDED = True

from platform_support.Int128 import *  # noqa: F403 (it is fine)

class cLongMultiplier:
    T = tSigned32
    tDistance = __int64
    tMultipliedDistance = cInt128

    # public:  (we are all consenting adults here)

    def topBit(self, value) -> "tSigned32":
        assertD(value != LONG_MIN)
        if value<0:
            value=-value
        result = 0
        while value:
            value/=2
            result += 1
        return result
    def topBit(self, valueConst) -> "tSigned32":
        value = valueConst
        assertD(value != LLONG_MIN)
        if value<0:
            value=-value
        result = 0
        while value:
            value/=2
            result += 1
        return result
    def topBit(self, value) -> "tSigned32":
        return value.topBit()

    def multiply(self, a1, a2, result) -> None:
        result = tSigned64(a1) * a2
    def multiply(self, a1, a2, result) -> None:
        result.initialiseAsProduct(a1, a2)
    def multiply(self, a1, a2, result) -> None:
        result.initialiseAsProduct(a1, tDistance(a2))
    def divide(self, dividend, divisor, quotientResult) -> "bool":
        return dividend.divideTo32BitQuotient(divisor, quotientResult)
    def divide(self, dividend, divisor, quotientResult) -> "bool":
        quotientResult = T(dividend / divisor)
        if tSigned64(quotientResult) * divisor != dividend:
            return True
        return False

    def compare(self, a1, a2) -> "tSigned32":
        if a2 < a1:
            return -1
        if a2 > a1:
            return 1
        return 0
    def compare(self, a1, a2) -> "tSigned32":
        return a1.compare(a2)

    def isZero(self, value) -> "bool":
        return value == 0
    def isZero(self, value) -> "bool":
        return value.isZero()
    def isNegative(self, value) -> "bool":
        return value < 0
    def isNegative(self, value) -> "bool":
        return value.isNegative()
    def negate(self, value) -> None:
        value = -value
    def negate(self, value) -> None:
        value.negate()
    def absoluteValueOf(self, value) -> "tDistance":
        result = value
        if isNegative(result):
            negate(result)
        return result

    def asT(self, value) -> "T":
        return T(value)
    def asFloat(self, value) -> "float":
        return float(value)
    def asDouble(self, value) -> "double":
        return double(value)

# #endif
