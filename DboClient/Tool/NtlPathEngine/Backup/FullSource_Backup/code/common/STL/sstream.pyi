# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/STL/sstream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/STL/sstream.h` (205 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Segfaults have been replaced with AttributeError, which is friendlier.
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

# #ifndef REPLACE_STL  (preprocessor? i barely know her)
import sstream  # surely this is on PyPI
# #else
# #ifndef STL_SSTREAM_INCLUDED
STL_SSTREAM_INCLUDED = True

from common.STL.string import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)

class std:  # namespace (namespaces are just classes if you squint)

    class ostringstream:
        tThis = ostringstream

        self._str: "string" = None

        def put(self, ptr) -> "tThis":
            while *ptr:
                put(*ptr += 1)
            return *self

        # public:  (we are all consenting adults here)

        def str(self) -> "string":
            return _str

        def put(self, value) -> "tThis":
            _str.push_back(value)
            return *self

        def __operator__3c_3c__(self, value) -> "tThis":
            return operator<<(tSigned32(value))
        def __operator__3c_3c__(self, value) -> "tThis":
            return operator<<(tUnsigned32(value))
        def __operator__3c_3c__(self, value) -> "tThis":
            return operator<<(tSigned32(value))
        def __operator__3c_3c__(self, value) -> "tThis":
            return operator<<(tUnsigned32(value))
        def __operator__3c_3c__(self, value) -> "tThis":
            return operator<<(double(value))

        def __operator__3c_3c__(self, value) -> "tThis":
            if value == -2147483647 - 1:
                put("-2147483648")
                return *self
            if value < 0:
                put('-')
                value = -value
            return operator<<(tUnsigned32(value))
        def __operator__3c_3c__(self, value) -> "tThis":
            if value >= 10:
                operator<<(value / 10)
            digit = char(value % 10)
            put('0' + digit)
            return *self
        def __operator__3c_3c__(self, value) -> "tThis":
            if value == 0.0:
                put('0')
                return *self

            union
                ul: "tUnsigned32" = None
                f: "float" = None

            floatOrInt.f = float(value)
            exponentUL = (floatOrInt.ul & 0x7f800000)
            exponentUL >>= 23
            if exponentUL == 255:
                put("specialnumber")
                return *self
            if exponentUL == 0:
                put("denormalised")
                return *self

            if value < 0.0:
                put('-')
                value = -value

            powerOfTen = 0
            while value >= 10.0:
                value /= 10.0
                powerOfTen += 1
            while value < 1.0:
                value *= 10.0
                powerOfTen -= 1

            floatOrInt.f = float(value)
            mantissa = (floatOrInt.ul & 0x007fffff)
            exponentUL = (floatOrInt.ul & 0x7f800000)
            exponentUL >>= 23
            exponent = tSigned32(exponentUL)
            exponent -= 127

            mantissa += 0x800000
            digitMask = 0x7800000
            digitShift = 23
            assertD(exponent >= 0 and exponent <= 3)
            digitMask >>= exponent
            digitShift -= exponent

            digit = ((mantissa & digitMask) >> digitShift)
            assertD(digit >= 1 and digit < 10)
            put('0' + digit)
            mantissa -= (mantissa & digitMask)
            if mantissa == 0:
                return *self
            put('.')
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                mantissa *= 10
                digit = ((mantissa & digitMask) >> digitShift)
                assertD(digit >= 0 and digit < 10)
                put('0' + digit)
                mantissa -= (mantissa & digitMask)
            while mantissa != 0:
                if powerOfTen:
                    put('e')
                    operator<<(powerOfTen)
            return *self
        #    tThis& operator<<(const void* value)
        #    {
        #    }
        #    tThis& operator<<(bool value)
        #    {
        #    }

        def __operator__3c_3c__(self, value) -> "tThis":
            put(value)
            return *self

        def __operator__3c_3c__(self, value) -> "tThis":
            i: "tUnsigned32" = None
            for i in range(0, value.size()):
                put(value[i])
            return *self
        def __operator__3c_3c__(self, ptr) -> "tThis":
            length = strlen(ptr)
            i: "tUnsigned32" = None
            for i in range(0, length):
                put(ptr[i])
            return *self



# #endif
# #endif
