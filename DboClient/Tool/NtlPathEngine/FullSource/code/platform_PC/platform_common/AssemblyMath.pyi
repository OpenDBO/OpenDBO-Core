# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/platform_PC/platform_common/AssemblyMath.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/platform_PC/platform_common/AssemblyMath.h` (424 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2000-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef ASSEMBLYMATH_INCLUDED  (preprocessor? i barely know her)
ASSEMBLYMATH_INCLUDED = True

# #if defined(_M_X64) || defined(_WIN64)
import intrin  # surely this is on PyPI
# #endif

class nAssemblyMath:  # namespace (namespaces are just classes if you squint)

    # #if defined(_M_X64) || defined(_WIN64)
    # x64 versions using intrinsics and standard C++
    def add(source, dest, carry) -> None:
        result = dest + source
        dest = result
        carry = (result >> 32)

    def adc(source, dest, carry) -> None:
        result = dest + carry + source
        dest = result
        carry = (result >> 32)

    def sub(source, dest, borrow) -> None:
        result = dest - source
        dest = result
        borrow = (result >> 32)

    def sbb(source, dest, borrow) -> None:
        result = dest - borrow - source
        dest = result
        borrow = (result >> 32)

    def mul(source1, source2, dest_high, dest_low) -> None:
        result = source1 * source2
        dest_low = result
        dest_high = (result >> 32)

    def imul(source1, source2, dest_high, dest_low) -> None:
        result = source1 * source2
        dest_low = result
        dest_high = (result >> 32)

    def div(dividend_high, dividend_low, divisor, quotient, remainder) -> None:
        dividend = (dividend_high << 32) | dividend_low
        quotient = (dividend / divisor)
        remainder = (dividend % divisor)

    def bitCount(input, output) -> "int":
        count = __popcnt(input)
        output = input
        return count

    def notindexForTopBit(input) -> "int":
        assertD(input != 0)
        return 31 - __lzcnt(input)
        index: "long" = None
        _BitScanReverse(index, input)
        return index

    # #endif // x64 versions with intrinsics

    # #else // x86 versions with inline asm

    def add(source, dest, carry) -> None:
        _dest = dest
        _carry: "tUnsigned32" = None
        _asm
            mov eax,_dest
            add eax,source
            mov _dest,eax
            mov _carry,0
            adc _carry,0
        dest=_dest
        carry=_carry
    #inline void add(tUnsigned32 source, tUnsigned32 &dest, tUnsigned32 &carry)
    #{
    #    tUnsigned32 _carry;
    #    _asm
    #    {
    #        mov ebx,dest
    #        mov eax,dword ptr [ebx]
    #        add eax,source
    #        mov dword ptr[ebx],eax
    #        mov _carry,0
    #        adc _carry,0
    #    }
    #    carry=_carry;
    #}
    def adc(source, dest, carry) -> None:
        _dest = dest
        _carry = carry
        _asm
            mov eax,_dest
            add eax,_carry
            mov _carry,0
            adc _carry,0
            add eax,source
            mov _dest,eax
            adc _carry,0
        dest=_dest
        carry=_carry
    def sub(source, dest, borrow) -> None:
        _dest = dest
        _borrow: "tUnsigned32" = None
        _asm
            mov eax,_dest
            sub eax,source
            mov _dest,eax
            mov _borrow,0
            sbb _borrow,0
            _borrow: "neg" = None
        dest=_dest
        borrow=_borrow
    def sbb(source, dest, borrow) -> None:
        _dest = dest
        _borrow = borrow
        _asm
            mov eax,_dest
            sub eax,_borrow
            mov _borrow,0
            sbb _borrow,0
            sub eax,source
            mov _dest,eax
            sbb _borrow,0
            _borrow: "neg" = None
        dest=_dest
        borrow=_borrow
    def mul(source1, source2, dest_high, dest_low) -> None:
        tUnsigned32 _dest_high,_dest_low
        _asm
            mov eax,source1
            source2: "mul" = None
            mov _dest_high,edx
            mov _dest_low,eax
        dest_high=_dest_high
        dest_low=_dest_low
    def imul(source1, source2, dest_high, dest_low) -> None:
        tUnsigned32 _dest_high,_dest_low
        _asm
            mov eax,source1
            source2: "imul" = None
            mov _dest_high,edx
            mov _dest_low,eax
        dest_high=_dest_high
        dest_low=_dest_low
    def div(dividend_high, dividend_low, divisor, quotient, remainder) -> None:
        tUnsigned32 _quotient,_remainder
        _asm
            mov eax,dividend_low
            mov edx,dividend_high
            divisor: "div" = None
            mov _quotient,eax
            mov _remainder,edx
        quotient=_quotient
        remainder=_remainder

    def bitCount(input, output) -> "int":
        returnvalue: "int" = None
        __asm
            mov eax, [input]
            mov ebx, 0x0000ffff

            mov esi, 0  # Bit counter
            cmp ebx, eax

            sbb edi, edi  # if upper bits set, edi = 0xffffffff
            mov edx, 16

            mov ecx, 0x00ff00ff
            and edx, edi

            xor ebx, edi
            add esi, edx

            and eax, ebx  # AND with input
            and ecx, ebx  # AND with NEXT comaprison mask

            cmp ecx, eax

            sbb edi, edi
            mov edx, 8

            and edx, edi
            and edi, ebx  # AND with previous mask

            mov ebx, 0x0f0f0f0f
            xor ecx, edi  # flip comparison mask if(val > comparison)

            and eax, ecx  # AND with input
            and ebx, ecx  # AND with next mask

            add esi, edx
            cmp ebx, eax

            sbb edi, edi
            mov edx, 4

            and edx, edi
            and edi, ecx  # AND with previous mask

            mov ecx, 0x33333333
            xor ebx, edi  # flip mask if val>compare

            and eax, ebx  # AND with input
            and ecx, ebx  # AND with next mask

            add esi, edx
            cmp ecx, eax

            sbb edi, edi
            mov edx, 2

            and edx, edi
            and edi, ebx

            mov ebx, 0x55555555
            xor ecx, edi

            and eax, ecx
            and ebx, ecx

            add esi, edx
            cmp ebx, eax

            sbb edi, edi
            mov edx, 1

            and edx, edi
            and edi, ecx

            xor ebx, edi
            mov ecx, [output]

            add esi, edx
            and eax, ebx

            mov [returnvalue], esi
            mov [ecx], eax
        return returnvalue

    def notindexForTopBit(input) -> "int":
        assertD(input != 0)
        dummy: "tUnsigned32" = None
        return bitCount(input,dummy)
        #
        # int returnvalue;
        # __asm
        # {
        # mov		eax, [input]
        # mov		ebx, 0x0000ffff
        #
        # mov		esi, 0			// Bit counter
        # cmp		ebx, eax
        #
        # sbb		edi, edi		// if upper bits set, edi = 0xffffffff
        # mov		edx, 16
        #
        # mov		ecx, 0x00ff00ff
        # and		edx, edi
        #
        # xor		ebx, edi
        # add		esi, edx
        #
        # and		eax, ebx		// AND with input
        # and		ecx, ebx		// AND with NEXT comaprison mask
        #
        # cmp		ecx, eax
        #
        # sbb		edi, edi
        # mov		edx, 8
        #
        # and		edx, edi
        # and		edi, ebx		// AND with previous mask
        #
        # mov		ebx, 0x0f0f0f0f
        # xor		ecx, edi		// flip comparison mask if(val > comparison)
        #
        # and		eax, ecx		// AND with input
        # and		ebx, ecx		// AND with next mask
        #
        # add		esi, edx
        # cmp		ebx, eax
        #
        # sbb		edi, edi
        # mov		edx, 4
        #
        # and		edx, edi
        # and		edi, ecx		// AND with previous mask
        #
        # mov		ecx, 0x33333333
        # xor		ebx, edi		// flip mask if val>compare
        #
        # and		eax, ebx		// AND with input
        # and		ecx, ebx		// AND with next mask
        #
        # add		esi, edx
        # cmp		ecx, eax
        #
        # sbb		edi, edi
        # mov		edx, 2
        #
        # and		edx, edi
        # and		edi, ebx
        #
        # mov		ebx, 0x55555555
        # xor		ecx, edi
        #
        # and		eax, ecx
        # and		ebx, ecx
        #
        # add		esi, edx
        # //		cmp		ebx, eax
        #
        # //		sbb		edi, edi
        # mov		edx, 1
        #
        # and		edx, edi
        # //		and		edi, ecx
        #
        # //		xor		ebx, edi
        # //		mov		ecx, [output]
        #
        # add		esi, edx
        # //		and		eax, ebx
        #
        # mov		[returnvalue], esi
        # //		mov		[ecx], eax
        # }
        # return returnvalue;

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


# #endif
