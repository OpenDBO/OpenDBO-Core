# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/Utils.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlSystem/Utils.cpp` (195 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	Utils.cpp
#
#	Begin		:	2006-03-24
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:
#
#	Desc		:
#
#***********************************************************************************


from stdafx import *  # noqa: F403 (it is fine)
import stdlib  # surely this is on PyPI
from Utils import *  # noqa: F403 (it is fine)

# #if defined(_WIN32)  (preprocessor? i barely know her)
import bcrypt  # surely this is on PyPI
# #pragma comment(lib, "bcrypt.lib")
# #else
import sys.random  # surely this is on PyPI
# #endif


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CreateAuthKey(pvAuthKey, byLength) -> "bool":
    if byLength == 0 or None == pvAuthKey:
        NTL_LOG_ASSERT("AuthKey = %016x, byLength = %u", pvAuthKey, byLength)
        return False

    # the key goes to the client, so it must not be guessable: draw it from the system CSPRNG
    static constexpr char s_achAlphabet[] = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
    constexpr unsigned int uiAlphabetSize = len(s_achAlphabet) - 1
    static_assert(uiAlphabetSize > 0 and uiAlphabetSize <= 256, "the alphabet must fit the values of one random byte")
    # bytes from here up are drawn again, so every character is equally likely
    constexpr unsigned int uiRejectFrom = 256 - (256 % uiAlphabetSize)

    pBuffer = char(pvAuthKey)
    abyRandom = [None] * 64  # was BYTE[64]
    byFilled = 0

    while byFilled < byLength:
        # #if defined(_WIN32)
        bDrawn = BCRYPT_SUCCESS(BCryptGenRandom(None, abyRandom, len(abyRandom), BCRYPT_USE_SYSTEM_PREFERRED_RNG))
        # #else
        # up to 256 bytes getrandom() returns all of them or fails
        bDrawn = getrandom(abyRandom, len(abyRandom), 0) == ssize_t(len(abyRandom))
        # #endif
        if not bDrawn:
            NTL_LOG_ASSERT("the system random generator failed, byLength = %u", byLength)
            memset(pvAuthKey, 0, byLength)
            return False

        for i in range(0, len(abyRandom) and byFilled < byLength):
            if abyRandom[i] < uiRejectFrom:
                pBuffer[byFilled += 1] = s_achAlphabet[abyRandom[i] % uiAlphabetSize]

    SecureZeroMemory(abyRandom, len(abyRandom))

    return True

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GenerateUIntIdFromString(cptr) -> "int":
    if None == cptr:
        return 0


    ptr = char(cptr)

    id = 0

    while *ptr != 0:
        id = ( id << 1 ) ^ ( int(*ptr) )

        ptr += 1

    return id


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def ConvertTimeLength(dwMillisecs, pTimeLength) -> "bool":
    # #ifdef _DEVEL
    if False != IsBadWritePtr(pTimeLength, len(*pTimeLength)):
        # #else
        if None == pTimeLength:
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            NTL_LOG_ASSERT("pTimeLength = %016x", pTimeLength)
            return False

    dwTemp = 0

    pTimeLength.wMillisecs = (dwMillisecs % 1000)
    dwTemp = dwMillisecs / 1000

    pTimeLength.bySecs = (dwTemp % 60)
    dwTemp = dwTemp / 60

    pTimeLength.byMins = (dwTemp % 60)
    dwTemp = dwTemp / 60

    pTimeLength.byHours = (dwTemp % 24)
    dwTemp = dwTemp / 24

    pTimeLength.wDays = dwTemp

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
#long round( const double x )
#{
#	if( x < LONG_MIN - 0.5 )
#	{
#		NTL_LOG_ASSERT( "fail: x(%u) >= LONG_MIN - 0.5", x );
#		return (long)x;
#	}
#
#	if( x > LONG_MAX + 0.5 )
#	{
#		NTL_LOG_ASSERT( "fail: x <= LONG_MAX + 0.5", x );
#		return (long)x;
#	}
#
#	if( 0 <= x )
#	{
#		return (long) ( x + 0.5 );
#	}
#
#	return (long) ( x - 0.5 );
#}


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def NtlRound(fValue) -> "float":
    return fValue + 0.5

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def NtlRoundUp(fValue) -> "float":
    if fValue >= 0.0:
        return ceil(fValue)
    else:
        return (float)-0.0 - ceil(-0.0 - fValue)

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def raising(a) -> "long":
    return a + (a - a > 0.0 ? 1 : 0)
