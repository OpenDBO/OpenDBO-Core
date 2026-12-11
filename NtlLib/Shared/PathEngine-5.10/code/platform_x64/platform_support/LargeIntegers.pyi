# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_support/LargeIntegers.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_support/LargeIntegers.h` (140 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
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

# #ifndef LARGE_INTEGERS_INCLUDED  (preprocessor? i barely know her)
LARGE_INTEGERS_INCLUDED = True

LARGE_INTEGERS_TYPE_2 = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
import intrin  # surely this is on PyPI
import limits  # surely this is on PyPI

# #pragma intrinsic(_umul128)

class nLargeIntegers:  # namespace (namespaces are just classes if you squint)

    void: "inline" = None
    multiplyTo128Bits( tSigned64 lhs, tSigned64 rhs, bool& isNegative, tUnsigned64& resultHigh, tUnsigned64& resultLow )
        isNegative = False
        if lhs < 0:
            assertD(lhs != LLONG_MIN)
            lhs = -lhs
            isNegative = True
        lhsU = tUnsigned64(lhs)
        if rhs < 0:
            assertD(rhs != LLONG_MIN)
            rhs = -rhs
            isNegative = not isNegative
        rhsU = tUnsigned64(rhs)
        resultLow = _umul128(lhsU, rhsU, resultHigh)

    # dividend and divisor must be such that quotientResult fits in a tSigned32
    # note, also, the limit on the range of divisor
    void: "inline" = None
    divideFrom128Bits(bool dividendIsNegative, tUnsigned64 dividendHigh, tUnsigned64 dividendLow, tSigned64 divisor, tSigned32& quotientResult, bool& hasRemainder)
        assertD(divisor != 0)
        assertD(dividendHigh >= 0)

        # normalise to make everything unsigned

        negateResult = dividendIsNegative
        if divisor < 0:
            assertD(divisor != LLONG_MIN)
            negateResult = not negateResult
            divisor = -divisor

        assertD(divisor <= LLONG_MAX / 2)

        #// check for dividend zero or divisor greater than or equal to dividend
        #
        #    if(dividendHigh == 0)
        #    {
        #        if(dividendLow == 0)
        #        {
        #            quotientResult = 0;
        #            hasRemainder = false;
        #            return;
        #        }
        #        // remember that dividendLow is actually a full unsigned 64 but value
        #        // dividendLow < 0 would indicate, therefore, that the top bit is set
        #        if(dividendLow > 0 && divisor >= dividendLow)
        #        {
        #            if(divider == dividendLow)
        #            {
        #                quotientResult = 1;
        #                hasRemainder = false;
        #                if(negateResult)
        #                {
        #                    quotientResult = -1;
        #                }
        #                return;
        #            }
        #            // divisor > dividendLow
        #            quotientResult = 0;
        #            hasRemainder = true;
        #            return;
        #        }
        #    }

        # repeatedly shift up into a single digit with high bit set (or at end of divisor)

        highMask = LLONG_MAX / 2 + 1
        lowMask = LLONG_MIN

        quotientResult_I64 = 0

        toDivide = dividendHigh
        below = dividendLow
        bitPosition = 64
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            while (toDivide & highMask) == 0 and bitPosition > 0:
                toDivide *= 2
                if below & lowMask:
                    toDivide += 1
                below *= 2
                bitPosition -= 1
            partialQuotient = toDivide / divisor
            quotientResult_I64 += partialQuotient << bitPosition
            remultiplied = partialQuotient * divisor
            toDivide -= remultiplied
        while bitPosition > 0:
            hasRemainder = toDivide != 0
        assertD(quotientResult_I64 <= 0x7ffffffff)
        quotientResult = tSigned32(quotientResult_I64)
        if negateResult:
            quotientResult = -quotientResult


# #endif
