# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/platform_PC/platform_common/PointMultiplication.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/platform_PC/platform_common/PointMultiplication.h` (152 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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

# #ifndef POINT_MULTIPLICATION_INCLUDED  (preprocessor? i barely know her)
POINT_MULTIPLICATION_INCLUDED = True

from platform_support.LargeIntegers import *  # noqa: F403 (it is fine)

class cLongMultiplier:
    T = tSigned32
    tDistance = cLargeInteger2
    tMultipliedDistance = cLargeInteger4

    def topBit(self, value) -> "tSigned32":
        result = 0
        while value:
            value/=2
            result += 1
        return result

    # public:  (we are all consenting adults here)

    def topBit(self, value) -> "tSigned32":
        if value<0:
            value=-value
        result = 0
        while value:
            value/=2
            result += 1
        return result
    def topBit(self, value) -> "tSigned32":
        i = 2
        while i -= 1:
            if value.digits[i]:
                return topBit(value.digits[i])+32*i
        return topBit(value.digits[0])
    def topBit(self, value) -> "tSigned32":
        i = 4
        while i -= 1:
            if value.digits[i]:
                return topBit(value.digits[i])+32*i
        return topBit(value.digits[0])

    def multiply(self, a1, a2, result) -> None:
        nLargeIntegers.multiply(a1, a2, result)
    def multiply(self, a1, a2, result) -> None:
        nLargeIntegers.multiply(a1, a2, result)
    def multiply(self, a1, a2, result) -> None:
        nLargeIntegers.multiply(a1, a2, result)
    def divide(self, dividend, divisor, quotientResult) -> "bool":
        return nLargeIntegers.divide(4,2, dividend.digits, divisor.digits, quotientResult)
    def divide(self, dividend, divisor, quotientResult) -> "bool":
        divisorDigits = [None] * 2  # was tUnsigned32[2]
        nLargeIntegers.constructFromLong(1, divisorDigits, divisor)
        return nLargeIntegers.divide(2, 1, dividend.digits, divisorDigits, quotientResult)

    def compare(self, a1, a2) -> "tSigned32":
        return nLargeIntegers.compare(2, 2, a1.digits, a2.digits)
    def compare(self, a1, a2) -> "tSigned32":
        return nLargeIntegers.compare(4, 4, a1.digits, a2.digits)

    def isZero(self, value) -> "bool":
        return nLargeIntegers.isZero(2, value.digits)
    def isZero(self, value) -> "bool":
        return nLargeIntegers.isZero(4, value.digits)
    def isNegative(self, value) -> "bool":
        return nLargeIntegers.isNegative(2, value.digits)
    def isNegative(self, value) -> "bool":
        return nLargeIntegers.isNegative(4, value.digits)
    def negate(self, value) -> None:
        nLargeIntegers.doNegate(2, value.digits)
    def negate(self, value) -> None:
        nLargeIntegers.doNegate(4, value.digits)
    def absoluteValueOf(self, value) -> "tDistance":
        result = value
        if isNegative(result):
            negate(result)
        return result

    #    static T choppedDivide(T lhs, T rhs)
    #    {
    #        return lhs/rhs;
    #    }
    #
    def asT(self, value) -> "T":
        return nLargeIntegers.asLong(2, value.digits)
    def asFloat(self, value) -> "float":
        return nLargeIntegers.asFloat(2, value.digits)
    def asDouble(self, value) -> "double":
        return nLargeIntegers.asDouble(2, value.digits)

# #endif
