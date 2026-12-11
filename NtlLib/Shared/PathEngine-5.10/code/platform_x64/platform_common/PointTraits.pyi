# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/PointTraits.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/PointTraits.h` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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

# #ifndef POINT_TRAITS_INCLUDED  (preprocessor? i barely know her)
POINT_TRAITS_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
from platform_common.PointMultiplication import *  # noqa: F403 (it is fine)
from platform_support.Int128 import *  # noqa: F403 (it is fine)

class cPointTraits:
    # public:  (we are all consenting adults here)

    T = tSigned32
    tDistance = __int64
    tMultipliedDistance = cInt128
    tMultiplier = cLongMultiplier

    self.T: "static" = None
    def getMaximumSupported(self):
        return 16777215  # 2 to the 24 - 1, this limit is required for multiplying out vector fractions
    self.void: "static" = None
    def checkRange(self, range):
        assertR(range >= 0 and range <= getMaximumSupported())
    self.void: "static" = None
    def checkInRange(self, range, value):
        assertR(value >= -range and value <= range)
    self.void: "static" = None
    def addRange(self, source, dest):
        tDistance sum(source)
        sum += dest
        assertR(sum <= tDistance(getMaximumSupported()))
        dest = T(sum)
    self.void: "static" = None
    def multiplyRange(self, dest, multiplier):
        product: "tDistance" = None
        tMultiplier.multiply(dest, multiplier, product)
        assertR(product <= tDistance(getMaximumSupported()))
        dest = T(product)
    self.void: "static" = None
    def multiplyRange(self, dest, multiplier):
        product = dest
        product *= multiplier
        assertR(product <= getMaximumSupported())
        dest = T(product)
    self.void: "static" = None
    def divideRange(self, dest, divisor):
        dest = dest / divisor
    self.void: "static" = None
    def checkRangeMultiply(self, lhs, rhs):
        product: "tDistance" = None
        tMultiplier.multiply(lhs, rhs, product)
        assertR(product <= tDistance(getMaximumSupported()))

# #endif
