# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_support/Int128.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_support/Int128.h` (274 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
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

# #ifndef INT128_INCLUDED  (preprocessor? i barely know her)
INT128_INCLUDED = True

from platform_support.LargeIntegers import *  # noqa: F403 (it is fine)

class cInt128:
    def compareMagnitudes(self, rhs) -> "int":
        if _high != rhs._high:
            if _high < rhs._high:
                return 1
            if _high > rhs._high:
                return -1
            return 0
        if _low < rhs._low:
            return 1
        if _low > rhs._low:
            return -1
        return 0

    # used to support representing coordinates of intersections as high precision fractions
    def addMagnitude(self, rhs) -> None:
        _low += rhs._low
        if _low < rhs._low:
            _high += 1
        _high += rhs._high

    # used to support representing coordinates of intersections as high precision fractions
    def subtractMagnitude(self, rhs) -> None:
        _high -= rhs._high
        before = _low
        _low -= rhs._low
        if _low > before:
            _high -= 1
    # used to support representing coordinates of intersections as high precision fractions
    def subtractMagnitudeFrom(self, rhs) -> None:
        _high = rhs._high - _high
        _low = rhs._low - _low
        if _low > rhs._low:
            _high -= 1

    self._isNegative: "bool" = None
    self._high: "tUnsigned64" = None
    self._low: "tUnsigned64" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass  # TODO(snake): port the rest of this

    def __init__(self, value):
        _high = 0
        if value < 0:
            assertD(value != LONG_MIN)
            _isNegative = True
            _low = -value
        else:
            _isNegative = False
            _low = value
    def __init__(self, value):
        _high = 0
        if value < 0:
            assertD(value != LLONG_MIN)
            _isNegative = True
            _low = -value
        else:
            _isNegative = False
            _low = value

    void
    def initialiseAsProduct(self, lhs, rhs):
        nLargeIntegers.multiplyTo128Bits(lhs, rhs, _isNegative, _high, _low)

    bool
    def divideTo32BitQuotient(self, divisor, quotientResult):
        hasRemainder: "bool" = None
        nLargeIntegers.divideFrom128Bits( _isNegative, _high, _low, divisor, quotientResult, hasRemainder )
        return hasRemainder

    # used to support representing coordinates of intersections as high precision fractions
    void operator*=(tSigned64 rhs)
        if _high == 0 and _low == 0:
            # note that this conditional prevents zero values getting marked as negative
            return
        if rhs < 0:
            rhs = -rhs
            _isNegative = not _isNegative
        rhsU = tUnsigned64(rhs)
        addToHigh = __umulh(rhsU, _low)
        _high *= rhsU
        _high += addToHigh
        _low *= rhsU
        #... check for overflow

    # used to support representing coordinates of intersections as high precision fractions
    void operator+=(const cInt128& rhs)
        if _isNegative == rhs._isNegative:
            addMagnitude(rhs)
        else:
            comparison = compareMagnitudes(rhs)
            if comparison == 0:
                _high = 0
                _low = 0
                _isNegative = False
                return
            if comparison == -1:
                subtractMagnitude(rhs)
            else:
                subtractMagnitudeFrom(rhs)
                _isNegative = rhs._isNegative

    void operator-=(const cInt128& rhs)
        _isNegative = not _isNegative
        (*self) += rhs
        _isNegative = not _isNegative

    def negate(self) -> None:
        if _high or _low:
            _isNegative = not _isNegative

    def isNegative(self) -> "bool":
        return _isNegative
    def isZero(self) -> "bool":
        return _high == 0 and _low == 0

    def topBit(self) -> "tSigned32":
        if _high:
            value = _high
            result = 64
            while value:
                value /= 2
                result += 1
            return result
        value = _low
        result = 0
        while value:
            value /= 2
            result += 1
        return result

    def compare(self, rhs) -> "int":
        if _isNegative != rhs._isNegative:
            if _isNegative:
                return 1
            return -1
        if _isNegative:
            return -compareMagnitudes(rhs)
        return compareMagnitudes(rhs)

    def __operator__3c__(self, rhs) -> "bool":
        return compare(rhs) == 1
    def __operator__3e__(self, rhs) -> "bool":
        return compare(rhs) == -1

    # this depends on _isNegative not being set in the case of zero values
    self.operator = =(const cInt128& rhs) const
        assertF(_high != 0 or _low != 0 or not _isNegative)  # zero values are not negative
        return
        _isNegative == rhs._isNegative
        and _high == rhs._high
        and _low == rhs._low
    bool operator!=(const cInt128& rhs) const
        return not ((*self) == rhs)

# #endif
