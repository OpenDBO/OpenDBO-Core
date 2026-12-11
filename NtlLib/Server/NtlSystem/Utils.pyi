# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/Utils.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/Utils.h` (157 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	Utils.h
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

# pragma once: Python only imports a module once, so this is now a feature


from NtlLog import *  # noqa: F403 (it is fine)



# --------------------------------------------------------------------------------
#
# --------------------------------------------------------------------------------
SAFE_SET_VALUE = lambda  p, v : if( p ) { *p = v; }
def SafeSetValue(p, v) -> None:
    if p:
        *p = v

# --------------------------------------------------------------------------------




# This can handle time in millisecs which can be represented in the range of DWORD type.
# DWORD 범위 내에서 나타낼 수 있는 millisec 단위의 시간을 처리할 수 있다.
# by YOSHIKI(2008-10-15)
@dataclass  # was a struct
class sNTL_TIME_LENGTH:
    self.wDays: "WORD" = None
    self.byHours: "BYTE" = None
    self.byMins: "BYTE" = None
    self.bySecs: "BYTE" = None
    self.wMillisecs: "WORD" = None


# --------------------------------------------------------------------------------
#
# --------------------------------------------------------------------------------
def CreateAuthKey(pvAuthKey, byLength) -> "bool": ...

def GenerateUIntIdFromString(cptr) -> "int": ...

#-----------------------------------------------------------------------------------

def ConvertTimeLength(dwMillisecs, pTimeLength) -> "bool": ...

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def UnsignedSafeIncrease(a, b) -> "T":
    return ( b >= (~a) ) ? (~0) : a + b


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def UnsignedSafeDecrease(a, b) -> "T":
    return ( b > a ) ? 0 : a - b


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def UnsignedSafeIncrease(a, b) -> "T":
    if b >= 0:
        if b >= (~a):
            return (~0)
        else:
            return (a + b)
    else:
        if (-b) >= a:
            return 0
        else:
            return (a - (-b))


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def check_cast(ptr) -> "DESTTYPE":
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    if ptr:
        newPtr = DESTTYPE(ptr)
        if None == newPtr:
            NTL_LOG_ASSERT("NULL == newPtr, ptr = %016x", ptr)
    # #endif

    return DESTTYPE(ptr)

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
#extern long round( const double x );


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def NtlRound(fValue) -> "float": ...


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def NtlRoundUp(fValue) -> "float": ...


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def raising(a) -> "long": ...
