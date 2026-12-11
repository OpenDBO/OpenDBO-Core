# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/platform_PC/platform_support/LargeIntegers.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/platform_PC/platform_support/LargeIntegers.h` (1022 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef LARGE_INTEGERS_INCLUDED  (preprocessor? i barely know her)
LARGE_INTEGERS_INCLUDED = True

LARGE_INTEGERS_TYPE_1 = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
from platform_common.AssemblyMath import *  # noqa: F403 (it is fine)
from platform_support.LargeIntegers_Header import *  # noqa: F403 (it is fine)

class nLargeIntegers:  # namespace (namespaces are just classes if you squint)

    MAXN = 14

    int: "inline" = None
    compareMagnitudes(const int N, const int N2, const tUnsigned32* lhsDigits, const tUnsigned32* rhsDigits)
        i = N2
        while i -= 1>=N:
            if rhsDigits[i]:
                return 1
        i=N
        while i -= 1>=N2:
            if lhsDigits[i]:
                return -1
        while i:
            if lhsDigits[i]>rhsDigits[i]:
                return -1
            if lhsDigits[i]<rhsDigits[i]:
                return 1
            i -= 1
        if lhsDigits[0]>rhsDigits[0]:
            return -1
        if lhsDigits[0]<rhsDigits[0]:
            return 1
        return 0

    bool: "inline" = None
    magnitudeGreaterThan(const int N, const int N2, const tUnsigned32* lhsDigits, const tUnsigned32* rhsDigits)
        return compareMagnitudes(N, N2, lhsDigits, rhsDigits) == -1


    void: "inline" = None
    addMagnitude(const int N, const int N2, tUnsigned32* lhsDigits, const tUnsigned32* rhsDigits)
        carry: "tUnsigned32" = None
        i: "int" = None
        nAssemblyMath.add(rhsDigits[0],lhsDigits[0],carry)
        for i in range(1, N and i<N2):
            nAssemblyMath.adc(rhsDigits[i],lhsDigits[i],carry)
        while True:  # was: for(; i<N; i++)  TODO(snake): figure out what this loop does
            # propagate carry to end if necessary
            nAssemblyMath.adc(0,lhsDigits[i],carry)
        assertD(carry==0)
        while True:  # was: for(; i<N2; i++)  TODO(snake): figure out what this loop does
            assertD(rhsDigits[i]==0)  # this would cause overflow

    void: "inline" = None
    subtractMagnitude(const int N, const int N2, tUnsigned32* lhsDigits, const tUnsigned32* rhsDigits)
        borrow: "tUnsigned32" = None
        nAssemblyMath.sub(rhsDigits[0],lhsDigits[0],borrow)
        i: "int" = None
        for i in range(1, N and i<N2):
            nAssemblyMath.sbb(rhsDigits[i],lhsDigits[i],borrow)
        while True:  # was: for(; i<N; i++)  TODO(snake): figure out what this loop does
            # propagate borrow to end if necessary
            nAssemblyMath.sbb(0,lhsDigits[i],borrow)
        assertD(borrow==0)
        while True:  # was: for(; i<N2; i++)  TODO(snake): figure out what this loop does
            assertD(rhsDigits[i]==0)  # this would cause underflow

    bool: "inline" = None
    sign(const int N, const tUnsigned32* lhsDigits)
        return lhsDigits[N] != 0

    void: "inline" = None
    constructFromLong(const int N, tUnsigned32* lhsDigits, tSigned32 value)
        if value>=0:
            lhsDigits[0]=value
            lhsDigits[N]=False
        else:
            assertD(tUnsigned32(value)!=0x80000000)
            lhsDigits[0]=-value
            lhsDigits[N]=True
        i: "int" = None
        for i in range(1, N):
            lhsDigits[i]=0


    void: "inline" = None
    constructFrom(const int N, const int N2, tUnsigned32* lhsDigits, const tUnsigned32* rhsDigits)
        lhsDigits[N]=rhsDigits[N2]
        i: "int" = None
        for i in range(0, N and i<N2):
            lhsDigits[i]=rhsDigits[i]
        while True:  # was: for(; i<N; i++)  TODO(snake): figure out what this loop does
            lhsDigits[i]=0
        while True:  # was: for(; i<N2; i++)  TODO(snake): figure out what this loop does
            assertD(rhsDigits[i]==0)  # value of rhs is too large to be represented

    void: "inline" = None
    clear(const int N, tUnsigned32* lhsDigits)
        i: "int" = None
        for i in range(0, N):
            lhsDigits[i]=0
        lhsDigits[N]=False

    bool: "inline" = None
    isNegative(const int N, const tUnsigned32* lhsDigits)
        return lhsDigits[N] != 0
    bool: "inline" = None
    isZero(const int N, const tUnsigned32* lhsDigits)
        i: "int" = None
        for i in range(0, N):
            if lhsDigits[i]:
                return False
        return True
    tSigned32: "inline" = None
    asLong(const int N, const tUnsigned32* lhsDigits)
        i: "int" = None
        for i in range(1, N):
            assertD(lhsDigits[i]==0)  # too large to be represented in a tSigned32
        assertD(lhsDigits[0]<=0x7fffffff)
        # note that this doesn't support -0x80000000
        if lhsDigits[N]:
            return -tSigned32(lhsDigits[0])
        return tSigned32(lhsDigits[0])
    float: "inline" = None
    asFloat(const int N, const tUnsigned32* lhsDigits)
        i = N-1
        while lhsDigits[i]==0:
            if i==0:
                return 0.0
            i -= 1
        f = float(lhsDigits[i])
        if i:
            i -= 1
            f*=0x10000
            f*=0x10000
            f+=lhsDigits[i]
        while i:
            i -= 1
            f*=0x10000
            f*=0x10000
        if lhsDigits[N]:
            f=-f
        return f
    double: "inline" = None
    asDouble(const int N, const tUnsigned32* lhsDigits)
        i = N-1
        while lhsDigits[i]==0:
            if i==0:
                return 0.0
            i -= 1
        f = float(lhsDigits[i])
        if i:
            i -= 1
            f*=0x10000
            f*=0x10000
            f+=lhsDigits[i]
        if i:
            i -= 1
            f*=0x10000
            f*=0x10000
            f+=lhsDigits[i]
        while i:
            i -= 1
            f*=0x10000
            f*=0x10000
        if lhsDigits[N]:
            f=-f
        return f
    void: "inline" = None
    doNegate(const int N, tUnsigned32* lhsDigits)
        lhsDigits[N]=not sign(N, lhsDigits)
        if sign(N, lhsDigits) and isZero(N, lhsDigits):
            lhsDigits[N]=False

    void: "inline" = None
    negated(const int N, const tUnsigned32* lhsDigits, tUnsigned32* resultDigits)
        i: "int" = None
        for i in range(0, N):
            resultDigits[i]=lhsDigits[i]
        resultDigits[N]=not lhsDigits[N]

    bool: "inline" = None
    equal(const int N, const int N2, const tUnsigned32* lhsDigits, const tUnsigned32* rhsDigits)
        if lhsDigits[N]!=rhsDigits[N2]:
            return False
        i: "int" = None
        for i in range(0, N and i<N2):
            if lhsDigits[i]!=rhsDigits[i]:
                return False
        while True:  # was: for(; i<N; i++)  TODO(snake): figure out what this loop does
            if lhsDigits[i]:
                return False
        while True:  # was: for(; i<N2; i++)  TODO(snake): figure out what this loop does
            if rhsDigits[i]:
                return False
        return True

    bool: "inline" = None
    lessThan(const int N, const int N2, const tUnsigned32* lhsDigits, const tUnsigned32* rhsDigits)
        result: "bool" = None
        if sign(N, lhsDigits)!=sign(N2, rhsDigits):
            result=(sign(N, lhsDigits)==True)
        else:
            if sign(N, lhsDigits)==True:
                result=magnitudeGreaterThan(N, N2, lhsDigits, rhsDigits)
        else:
            result=magnitudeGreaterThan(N2, N, rhsDigits, lhsDigits)
        return result

    int: "inline" = None
    compare(const int N, const int N2, const tUnsigned32* lhsDigits, const tUnsigned32* rhsDigits)
        result: "int" = None
        if sign(N, lhsDigits)!=sign(N2, rhsDigits):
            if sign(N, lhsDigits):
                result = 1
            else:
                result = -1
        else:
            if sign(N, lhsDigits):
                result=compareMagnitudes(N2, N, rhsDigits, lhsDigits)
        else:
            result=compareMagnitudes(N, N2, lhsDigits, rhsDigits)
        return result

    void: "inline" = None
    multiplyByLong(const int N, tUnsigned32* lhsDigits, tSigned32 rhs)
        if rhs<0:
            assertD(tUnsigned32(rhs)!=0x80000000)
            rhs=-rhs
            lhsDigits[N]=not sign(N, lhsDigits)
        _rhs = tUnsigned32(rhs)
        overflow: "tUnsigned32" = None
        nAssemblyMath.mul(lhsDigits[N-1],_rhs,overflow,lhsDigits[N-1])
        assertD(overflow==0)
        i = N-1
        while i -= 1:
            nAssemblyMath.mul(lhsDigits[i],_rhs,overflow,lhsDigits[i])
            carry: "tUnsigned32" = None
            j = i+1
            nAssemblyMath.add(overflow,lhsDigits[j],carry)
            while j += 1<N:
                # propagate carry
                nAssemblyMath.adc(0,lhsDigits[j],carry)
            assertD(carry==0)
        if sign(N, lhsDigits) and isZero(N, lhsDigits):
            lhsDigits[N]=False

    void: "inline" = None
    multiplyBy(const int N, const int N2, tUnsigned32* lhsDigits, const tUnsigned32* rhsDigits)
        #    tUnsigned32 dest[N];
        dest = [None] * MAXN  # was tUnsigned32[MAXN]
        tUnsigned32 overflow,carry
        i: "int" = None

        # multiply by rhsDigits[0]
        i=N-1
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            nAssemblyMath.mul(rhsDigits[0],lhsDigits[i],overflow,dest[i])
            if i==N-1:
                assertD(overflow==0)
            else:
                j = i+1
                nAssemblyMath.add(overflow,dest[j],carry)
                while j += 1<N:
                    nAssemblyMath.adc(0,dest[j],carry)
                assertD(carry==0)
        while i -= 1:

            # multiply and add products for remaining lhsDigitss
            for i in range(1, N2):
                if rhsDigits[i]==0:
                    continue

                j = N-1

                # skip lhsDigits that would cause overflow
                while j+i>=N:
                    assertD(lhsDigits[j]==0)
                    j -= 1

                while j>=0:
                    k = j+i

                    product: "tUnsigned32" = None
                    nAssemblyMath.mul(rhsDigits[i],lhsDigits[j],overflow,product)

                    nAssemblyMath.add(product,dest[k],carry)
                    k += 1
                    if k==N:
                        assertD(overflow==0)
                    else:
                        nAssemblyMath.adc(overflow,dest[k],carry)
                        while k += 1!=N:
                            nAssemblyMath.adc(0,dest[k],carry)
                    assertD(carry==0)

                    j -= 1

        # finally copy dest into lhsDigits
        for i in range(0, N):
            lhsDigits[i] = dest[i]

        if rhsDigits[N2]:
            lhsDigits[N]=not lhsDigits[N]

    void: "inline" = None
    addTo(const int N, const int N2, tUnsigned32* lhsDigits, const tUnsigned32* rhsDigits)
        if rhsDigits[N2]!=lhsDigits[N]:
            # subtract
            if magnitudeGreaterThan(N2, N, rhsDigits, lhsDigits):
                # subtract this from rhs and store result in this
                #            tUnsigned32 resultDigits[N2 + 1];
                resultDigits = [None] * MAXN + 1  # was tUnsigned32[MAXN + 1]
                i: "tSigned32" = None
                for i in range(0, N2 + 1):
                    resultDigits[i] = rhsDigits[i]
                subtractMagnitude(N2, N, resultDigits, lhsDigits)
                resultDigits[N2]=not lhsDigits[N]
                constructFrom(N, N2, lhsDigits, resultDigits)
            else:
                # subtract rhs from this
                subtractMagnitude(N, N2, lhsDigits, rhsDigits)
                if lhsDigits[N] and isZero(N, lhsDigits):
                    lhsDigits[N]=False
        else:
            addMagnitude(N, N2, lhsDigits, rhsDigits)
    void: "inline" = None
    subtractFrom(const int N, const int N2, tUnsigned32* lhsDigits, const tUnsigned32* rhsDigits)
        if rhsDigits[N2]==lhsDigits[N]:
            # subtract
            if magnitudeGreaterThan(N2, N, rhsDigits, lhsDigits):
                # subtract this from rhs and store result in this
                #            tUnsigned32 resultDigits[N2 + 1];
                resultDigits = [None] * MAXN + 1  # was tUnsigned32[MAXN + 1]
                i: "tSigned32" = None
                for i in range(0, N2 + 1):
                    resultDigits[i] = rhsDigits[i]
                subtractMagnitude(N2, N, resultDigits, lhsDigits)
                resultDigits[N2]=not lhsDigits[N]
                constructFrom(N, N2, lhsDigits, resultDigits)
            else:
                # subtract rhs from this
                subtractMagnitude(N, N2, lhsDigits, rhsDigits)
                if lhsDigits[N] and isZero(N, lhsDigits):
                    lhsDigits[N]=False
        else:
            addMagnitude(N, N2, lhsDigits, rhsDigits)
    #cLargeInteger<N>::operator/(const cLargeInteger &rhs)
    #{
    #    tUnsigned32 h=lhsDigits[1];
    #    tUnsigned32 l=lhsDigits[0];
    #    tUnsigned32 h2=rhsDigits[1];
    #    tUnsigned32 l2=rhsDigits[0];
    #
    #    // shift both down until divisor fits into 32 bits
    #    while(h2)
    #    {
    #        l2>>=1;
    #        if(h2&1)
    #            l2+=0x80000000;
    #        h2>>=1;
    #
    #        l>>=1;
    #        if(h&1)
    #            l+=0x80000000;
    #        h>>=1;
    #    }
    #
    #    tUnsigned32 remainder;
    #    nAssemblyMath::div(h,l,l2,l,remainder);
    #    assertD(l<=0x7fffffff);
    #    if(sign != rhs.sign)
    #        return -static_cast<tSigned32>(l);
    #    return l;
    #}


    #inline void
    #multiply(tSigned32 a1, tSigned32 a2, cLargeInteger2& result)
    #{
    #    tUnsigned32 low;
    #    tUnsigned32 high;
    #    nAssemblyMath::imul(a1, a2, high, low);
    #    result.digits[2] = false;
    #    if(high & 0x80000000)
    #    {
    #        result.digits[2] = true;
    #        low = ~low;
    #        high = ~high;
    #        tUnsigned32 carry;
    #        const tUnsigned32 to_add = 1;
    #        nAssemblyMath::add(to_add, low, carry);
    #        nAssemblyMath::adc(carry, high, carry);
    #        assertD(!carry);
    #    }
    #    result.digits[0] = low;
    #    result.digits[1] = high;
    #}
    void: "inline" = None
    multiply(tSigned32 a1, tSigned32 a2, cLargeInteger2& result)
        _asm
            mov eax,a1
            a2: "imul" = None
            #        mov ebx,result
            #        mov ebx,[ebx]result.digits
            mov ebx,result
            mov dword ptr [ebx]cLargeInteger2.digits,eax
            mov dword ptr [ebx]cLargeInteger2.digits + 4,edx
            mov dword ptr [ebx]cLargeInteger2.digits + 8,0
            test edx,80000000h
            asmlabel_not_negative: "je" = None
            mov dword ptr [ebx]cLargeInteger2.digits + 8,1
            not dword ptr [ebx]cLargeInteger2.digits
            not dword ptr [ebx]cLargeInteger2.digits + 4
            add dword ptr [ebx]cLargeInteger2.digits,1
            adc dword ptr [ebx]cLargeInteger2.digits + 4,0
            asmlabel_not_negative:
                pass  # TODO(snake): port the rest of this

    #inline void
    #multiply(const cLargeInteger2& source1, const cLargeInteger2& source2, cLargeInteger4& dest)
    #{
    #    tUnsigned32 carry;
    #    tUnsigned32 high, low;
    #
    #    if(source1.digits[1] == 0 && source2.digits[1] == 0)
    #    {
    #        nAssemblyMath::mul(source1.digits[0], source2.digits[0], dest.digits[1], dest.digits[0]);
    #        dest.digits[2] = 0;
    #        dest.digits[3] = 0;
    #    }
    #    else
    #    {
    #    // multiply by source2.digits[1]
    #
    #        nAssemblyMath::mul(source1.digits[1], source2.digits[1], dest.digits[3], dest.digits[2]);
    #
    #        nAssemblyMath::mul(source1.digits[0], source2.digits[1], high, dest.digits[1]);
    #        nAssemblyMath::add(high, dest.digits[2], carry);
    #        if(carry)
    #        {
    #            nAssemblyMath::add(carry, dest.digits[3], carry);
    #            assertD(!carry); //.... remove this at some point because this is called very often
    #        }
    #
    #    // multiply by source2.digits[0]
    #
    #        nAssemblyMath::mul(source1.digits[1], source2.digits[0], high, low);
    #        nAssemblyMath::add(low, dest.digits[1], carry);
    #        nAssemblyMath::adc(high, dest.digits[2], carry);
    #        if(carry)
    #        {
    #            nAssemblyMath::add(carry, dest.digits[3], carry);
    #            assertD(!carry); //.... remove this at some point because this is called very often
    #        }
    #
    #        nAssemblyMath::mul(source1.digits[0], source2.digits[0], high, dest.digits[0]);
    #        nAssemblyMath::add(high, dest.digits[1], carry);
    #        if(carry)
    #        {
    #            nAssemblyMath::add(carry, dest.digits[2], carry);
    #            if(carry)
    #            {
    #                nAssemblyMath::add(carry, dest.digits[3], carry);
    #                assertD(!carry);
    #            }
    #        }
    #    }
    #    dest.digits[4] = (source1.digits[2] != source2.digits[2]);
    #}
    void: "inline" = None
    multiply(const cLargeInteger2& source1, const cLargeInteger2& source2, cLargeInteger4& dest)
        tSource = cLargeInteger2
        tResult = cLargeInteger4
        _asm
            mov ebx,source1
            mov ecx,source2
            mov eax,dword ptr [ebx]tSource.digits + 4
            or eax,dword ptr [ecx]tSource.digits + 4
            label_not_single_lhsDigits: "jne" = None

            mov eax,dword ptr [ebx]tSource.digits
            mul dword ptr [ecx]tSource.digits

            mov esi,dest
            mov dword ptr [esi]tResult.digits + 4,edx
            mov dword ptr [esi]tResult.digits,eax
            mov dword ptr [esi]tResult.digits + 8,0
            mov dword ptr [esi]tResult.digits + 12,0

            mov eax,dword ptr [ebx ]tSource.digits + 8
            xor eax,dword ptr [ecx]tSource.digits + 8
            mov dword ptr [esi]tResult.digits + 16,eax
        return

        label_not_single_lhsDigits:
            pass  # TODO(snake): port the rest of this

        carry: "tUnsigned32" = None
        tUnsigned32 high, low

        # multiply by source2Digits[1]

        nAssemblyMath.mul(source1.digits[1], source2.digits[1], dest.digits[3], dest.digits[2])

        nAssemblyMath.mul(source1.digits[0], source2.digits[1], high, dest.digits[1])
        nAssemblyMath.add(high, dest.digits[2], carry)
        if carry:
            nAssemblyMath.add(carry, dest.digits[3], carry)
            assertD(not carry)  #.... remove this at some point because this is called very often

        # multiply by source2.digits[0]

        nAssemblyMath.mul(source1.digits[1], source2.digits[0], high, low)
        nAssemblyMath.add(low, dest.digits[1], carry)
        nAssemblyMath.adc(high, dest.digits[2], carry)
        if carry:
            nAssemblyMath.add(carry, dest.digits[3], carry)
            assertD(not carry)  #.... remove this at some point because this is called very often

        nAssemblyMath.mul(source1.digits[0], source2.digits[0], high, dest.digits[0])
        nAssemblyMath.add(high, dest.digits[1], carry)
        if carry:
            nAssemblyMath.add(carry, dest.digits[2], carry)
            if carry:
                nAssemblyMath.add(carry, dest.digits[3], carry)
                assertD(not carry)
        dest.digits[4] = (source1.digits[2] != source2.digits[2])

    void: "inline" = None
    multiply(const cLargeInteger2& source1, tSigned32 source2, cLargeInteger4& dest)
        carry: "tUnsigned32" = None
        high: "tUnsigned32" = None

        dest.digits[4] = source1.digits[2]

        if source2 & 0x80000000:
            source2 = -source2
            dest.digits[4] = not dest.digits[4]
        s2 = tUnsigned32(source2)

        dest.digits[3] = 0

        nAssemblyMath.mul(source1.digits[1], s2, dest.digits[2], dest.digits[1])
        nAssemblyMath.mul(source1.digits[0], s2, high, dest.digits[0])
        nAssemblyMath.add(high, dest.digits[1], carry)
        if carry:
            nAssemblyMath.add(carry, dest.digits[2], carry)
            # note that this cant carry because s2 is not a full tUnsigned32
            assertD(not carry)  #.... remove this at some point because this is called very often

    # returns true if there is a remainder, otherwise false
    bool: "inline" = None
    divide(const int N, const int N2, const tUnsigned32* dividendDigits, const tUnsigned32* divisorDigits, tSigned32& quotient_result)
        mask = 0x80000000

        # get indices for highest non zero lhsDigits
        dividend_top = N-1
        while dividend_top>=0 and dividendDigits[dividend_top]==0:
            dividend_top -= 1

        divisor_top = N2-1
        while divisor_top>=0 and divisorDigits[divisor_top]==0:
            divisor_top -= 1

        # check for either side being zero
        assertD(divisor_top>=0)  # cannot divide by zero
        if dividend_top<0:
            # dividend is 0
            quotient_result=0
            return False

        # check for divisor greater than or equal to dividend
        #.... optimise - use top lhsDigits already calculated
        if True:  # scoped block (python does not have those, so here is an if)
            compare_result = compareMagnitudes(N2, N, divisorDigits, dividendDigits)
            if compare_result==-1:  # divisor is greater than dividend
                quotient_result=0
                return True
            if compare_result==0:  # divisor is same as dividend
                quotient_result=1
                if divisorDigits[N2] != dividendDigits[N]:
                    quotient_result=-1
                return False

        assertD(divisor_top==dividend_top or divisor_top==dividend_top-1)

        # extract top two digits of divisor
        tUnsigned32 divide_by,below
        divide_by=divisorDigits[divisor_top]
        below=0
        if divisor_top:
            below=divisorDigits[divisor_top-1]

        # shift up into a single digit
        shift = 0
        while (divide_by&mask)==0:
            divide_by*=2
            if below&mask:
                divide_by += 1
            below*=2
            shift += 1

        # extract top three digits of dividend
        tUnsigned32 h,l,b
        h=0
        if divisor_top==dividend_top-1:
            h=dividendDigits[dividend_top]
        l=dividendDigits[divisor_top]
        b=0
        if divisor_top:
            b=dividendDigits[divisor_top-1]

        # shift up by same amount
        if True:  # scoped block (python does not have those, so here is an if)
            i: "int" = None
            for i in range(0, shift):
                assertD((h&mask)==0)
                h*=2
                if l&mask:
                    h += 1
                l*=2
                if b&mask:
                    l += 1
                b*=2
        assertD(h or l>=divide_by)

        # perform the division

        tUnsigned32 q_top,rem_top
        assertD(h<divide_by)  # this would overflow
        nAssemblyMath.div(h,l,divide_by,q_top,rem_top)

        # this partial quotient may be too high

        #    //... work out mathematically the maximum possible error in this partial quotient
        #    //... if a full unsigned quotient was allowed then this would be >1
        #    //... but since quotient must fit in a tSigned32, perhaps this is 1
        #    //... then we can mutliply and compare on the fly
        #
        #    //.. could also
        #    // extract tail of divisor
        #    // mutiply by q_top
        #    // compare with rem_top + tail of dividend
        #
        #    cLargeInteger<N2+1> multipliedOut = cLargeInteger<N2+1>(divisor);
        #    cLargeInteger<1> _q_top;
        #    _q_topDigits[0] = q_top;
        #    _q_topSign = false;
        #    multipliedOut *= _q_top;

        multipliedOutDigits = [None] * MAXN  # was tUnsigned32[MAXN]
        constructFrom(N2 + 1, N2, multipliedOutDigits, divisorDigits)
        qTopDigits = [None] * 2  # was tUnsigned32[2]
        qTopDigits[0] = q_top
        qTopDigits[1] = 0
        multiplyBy(N2 + 1, 1, multipliedOutDigits, qTopDigits)

        compare_result = compareMagnitudes(N, N2 + 1, dividendDigits, multipliedOutDigits)
        while compare_result>0:
            subtractFrom(N2 + 1, N2, multipliedOutDigits, divisorDigits)
            assertD(q_top)
            q_top -= 1
            compare_result = compareMagnitudes(N, N2 + 1, dividendDigits, multipliedOutDigits)

        # cast to tSigned32 and sort out sign

        assertD(q_top < 0x80000000)  # overflow tSigned32 representation - note negative max is not allowed
        quotient_result = tSigned32(q_top)

        if isNegative(N2, divisorDigits):
            quotient_result = -quotient_result
        if isNegative(N, dividendDigits):
            quotient_result = -quotient_result

        # return true if there was a remainder
        return compare_result<0

# nLargeIntegers


inline
def __init__(self, value):
    nLargeIntegers.constructFromLong(2, digits, value)
inline
def __init__(self, value):
    nLargeIntegers.constructFromLong(4, digits, value)
inline
def __init__(self, value):
    digits[0] = value.digits[0]
    digits[1] = value.digits[1]
    digits[2] = 0
    digits[3] = 0
    digits[4] = value.digits[2]

cLargeInteger2: "inline" = None
operator-(const cLargeInteger2& lhs)
    cLargeInteger2 result(lhs)
    nLargeIntegers.doNegate(2, result.digits)
    return result

void: "inline" = None
operator+=(cLargeInteger2& lhs, tSigned32 rhs)
    rhsDigits = [None] * 2  # was tUnsigned32[2]
    nLargeIntegers.constructFromLong(1, rhsDigits, rhs)
    nLargeIntegers.addTo(2, 1, lhs.digits, rhsDigits)
void: "inline" = None
operator+=(cLargeInteger2& lhs, const cLargeInteger2& rhs)
    nLargeIntegers.addTo(2, 2, lhs.digits, rhs.digits)
void: "inline" = None
operator+=(cLargeInteger4& lhs, const cLargeInteger2& rhs)
    nLargeIntegers.addTo(4, 2, lhs.digits, rhs.digits)
void: "inline" = None
operator+=(cLargeInteger4& lhs, const cLargeInteger4& rhs)
    nLargeIntegers.addTo(4, 4, lhs.digits, rhs.digits)

void: "inline" = None
operator-=(cLargeInteger2& lhs, tSigned32 rhs)
    rhsDigits = [None] * 2  # was tUnsigned32[2]
    nLargeIntegers.constructFromLong(1, rhsDigits, rhs)
    nLargeIntegers.subtractFrom(2, 1, lhs.digits, rhsDigits)
void: "inline" = None
operator-=(cLargeInteger2& lhs, const cLargeInteger2& rhs)
    nLargeIntegers.subtractFrom(2, 2, lhs.digits, rhs.digits)
void: "inline" = None
operator-=(cLargeInteger4& lhs, const cLargeInteger2& rhs)
    nLargeIntegers.subtractFrom(4, 2, lhs.digits, rhs.digits)
void: "inline" = None
operator-=(cLargeInteger4& lhs, const cLargeInteger4& rhs)
    nLargeIntegers.subtractFrom(4, 4, lhs.digits, rhs.digits)

cLargeInteger2: "inline" = None
operator-(const cLargeInteger2& lhs, const cLargeInteger2& rhs)
    cLargeInteger2 result(lhs)
    result -= rhs
    return result
cLargeInteger2: "inline" = None
operator-(const cLargeInteger2& lhs, tSigned32 rhs)
    return lhs - cLargeInteger2(rhs)

void: "inline" = None
operator*=(cLargeInteger4& lhs, const cLargeInteger2& rhs)
    nLargeIntegers.multiplyBy(4, 2, lhs.digits, rhs.digits)
void: "inline" = None
operator*=(cLargeInteger2& lhs, tSigned32 rhs)
    nLargeIntegers.multiplyByLong(2, lhs.digits, rhs)

inline bool operator==(const cLargeInteger2& lhs, const cLargeInteger2& rhs)
    return nLargeIntegers.equal(2, 2, lhs.digits, rhs.digits)
inline bool operator==(const cLargeInteger4& lhs, const cLargeInteger2& rhs)
    return nLargeIntegers.equal(4, 2, lhs.digits, rhs.digits)
inline bool operator==(const cLargeInteger2& lhs, const cLargeInteger4& rhs)
    return nLargeIntegers.equal(2, 4, lhs.digits, rhs.digits)
inline bool operator==(const cLargeInteger4& lhs, const cLargeInteger4& rhs)
    return nLargeIntegers.equal(4, 4, lhs.digits, rhs.digits)

inline bool operator!=(const cLargeInteger2& lhs, const cLargeInteger2& rhs)
    return not nLargeIntegers.equal(2, 2, lhs.digits, rhs.digits)
inline bool operator!=(const cLargeInteger4& lhs, const cLargeInteger2& rhs)
    return not nLargeIntegers.equal(4, 2, lhs.digits, rhs.digits)
inline bool operator!=(const cLargeInteger2& lhs, const cLargeInteger4& rhs)
    return not nLargeIntegers.equal(2, 4, lhs.digits, rhs.digits)
inline bool operator!=(const cLargeInteger4& lhs, const cLargeInteger4& rhs)
    return not nLargeIntegers.equal(4, 4, lhs.digits, rhs.digits)

def __operator__3c__(lhs, rhs) -> "bool":
    return nLargeIntegers.lessThan(2, 2, lhs.digits, rhs.digits)
def __operator__3c__(lhs, rhs) -> "bool":
    return nLargeIntegers.lessThan(4, 4, lhs.digits, rhs.digits)

inline bool operator<=(const cLargeInteger2& lhs, const cLargeInteger2& rhs)
    return nLargeIntegers.equal(2, 2, lhs.digits, rhs.digits)
    or nLargeIntegers.lessThan(2, 2, lhs.digits, rhs.digits)

def __operator__3e__(lhs, rhs) -> "bool":
    return nLargeIntegers.lessThan(2, 2, rhs.digits, lhs.digits)
def __operator__3e__(lhs, rhs) -> "bool":
    return nLargeIntegers.lessThan(4, 4, rhs.digits, lhs.digits)

inline bool operator>=(const cLargeInteger4& lhs, const cLargeInteger4& rhs)
    return not nLargeIntegers.lessThan(4, 4, lhs.digits, rhs.digits)

# #endif
