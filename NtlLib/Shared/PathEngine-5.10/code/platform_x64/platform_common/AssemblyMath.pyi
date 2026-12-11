# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/AssemblyMath.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/AssemblyMath.h` (127 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2000-2005
# Thomas Young, PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

class nAssemblyMath:  # namespace (namespaces are just classes if you squint)

    def add(source, dest, carry) -> None:
        result = dest + source
        carry = 0
        if result < dest:
            carry = 1
        dest = result
    def adc(source, dest, carry) -> None:
        result = dest + carry
        carry = 0
        if result < dest:
            carry = 1
        result += source
        if result < source:
            carry = 1
        dest = result
    def sub(source, dest, borrow) -> None:
        result = dest - source
        borrow = 0
        if result > dest:
            borrow = 1
        dest = result
    def sbb(source, dest, borrow) -> None:
        result = dest - source
        if result > dest:
            result -= borrow
            borrow = 1
        elif result == 0:
            result -= borrow
        else:
            result -= borrow
            borrow = 0
        dest = result

    void: "inline" = None
    mul(tUnsigned32 source1, tUnsigned32 source2, tUnsigned32& destHigh, tUnsigned32& destLow)
        result = source1
        result *= source2
        destLow = tUnsigned32(result)
        result >>= 32
        destHigh = tUnsigned32(result)
    void: "inline" = None
    imul(tSigned32 source1, tSigned32 source2, tUnsigned32& destHigh, tUnsigned32& destLow)
        result = source1
        result *= source2
        destLow = tUnsigned32(result)
        result >>= 32
        destHigh = tUnsigned32(result)
    void: "inline" = None
    div(tUnsigned32 sourceHigh, tUnsigned32 sourceLow, tUnsigned32 divisor, tUnsigned32& dest, tUnsigned32& remainder )
        asI64: "tUnsigned64" = None
        asI64 = sourceHigh
        asI64 <<= 32
        asI64 += sourceLow
        result = asI64 / divisor
        remultiplied = result * divisor
        remainder = tUnsigned32(asI64 - remultiplied)
        dest = tUnsigned32(result)
    def indexForTopBit(v) -> "int":
        static const int MultiplyDeBruijnBitPosition[32] =
            0, 1, 28, 2, 29, 14, 24, 3, 30, 22, 20, 15, 25, 17, 4, 8,
            31, 27, 13, 23, 21, 19, 16, 7, 26, 12, 18, 6, 11, 5, 10, 9
        v |= v >> 1  # first round down to power of 2
        v |= v >> 2
        v |= v >> 4
        v |= v >> 8
        v |= v >> 16
        v = (v >> 1) + 1
        return MultiplyDeBruijnBitPosition[(v * 0x077CB531) >> 27]
