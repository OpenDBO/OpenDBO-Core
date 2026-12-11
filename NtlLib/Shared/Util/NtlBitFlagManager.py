# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/NtlBitFlagManager.py

Python module, lovingly hand-ported from `NtlLib/Shared/Util/NtlBitFlagManager.cpp` (266 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlBitFlagManager.cpp
#
#	Begin		:	2007-01-22
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from NtlBitFlagManager import *  # noqa: F403 (it is fine)

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    Init()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self, bitFlag):
    Init()

    dwRequiredBytes = (bitFlag.m_dwMaxFlagCount - 1) / 8 + 1

    if bitFlag.m_pabyFlag:
        pabyFlag = BYTE[dwRequiredBytes]
        if None == pabyFlag:
            #- yoshiki : To log system!
            return
        .CopyMemory(pabyFlag, bitFlag.m_pabyFlag, dwRequiredBytes * len(BYTE))

        if None != m_pabyFlag:
            del m_pabyFlag
            m_pabyFlag = None

        m_pabyFlag = pabyFlag
        m_dwBytesUsed = dwRequiredBytes
        m_dwMaxFlagCount = bitFlag.m_dwMaxFlagCount


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    Destroy()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Create(self, dwMaxFlagCount) -> "bool":
    return Create(None, dwMaxFlagCount)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Create(self, pvFlag, dwMaxFlagCount) -> "bool":
    if None != m_pabyFlag:
        #- yoshiki : To log system!
        return False

    dwRequiredBytes = (dwMaxFlagCount - 1) / 8 + 1

    m_pabyFlag = BYTE[dwRequiredBytes]
    if None == m_pabyFlag:
        #- yoshiki : To log system!
        return False

    if None == pvFlag:
        .ZeroMemory(m_pabyFlag, dwRequiredBytes * len(BYTE))
    else:
        .CopyMemory(m_pabyFlag, pvFlag, dwRequiredBytes * len(BYTE))
    m_dwBytesUsed = dwRequiredBytes

    m_dwMaxFlagCount = dwMaxFlagCount

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    if m_pabyFlag:
        del m_pabyFlag
        m_pabyFlag = None

    m_dwBytesUsed = 0

    m_dwMaxFlagCount = 0


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Init(self) -> None:
    m_pabyFlag = None
    m_dwBytesUsed = 0

    m_dwMaxFlagCount = 0


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Set(self, dwIndex) -> "bool":
    if m_dwMaxFlagCount <= dwIndex:
        return False

    dwByteIndex = dwIndex / 8
    byMask = ((unsigned char)0x01) << (dwIndex % 8)

    m_pabyFlag[dwByteIndex] |= byMask

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Unset(self, dwIndex) -> "bool":
    if m_dwMaxFlagCount <= dwIndex:
        return False

    dwByteIndex = dwIndex / 8
    byMask = ((unsigned char)0x01) << (dwIndex % 8)

    m_pabyFlag[dwByteIndex] &= ~byMask

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def IsSet(self, dwIndex) -> "bool":
    if m_dwMaxFlagCount <= dwIndex:
        return False

    dwByteIndex = dwIndex / 8
    byMask = ((unsigned char)0x01) << (dwIndex % 8)

    if ((unsigned char)0x00) == (m_pabyFlag[dwByteIndex] & byMask):
        return False
    else:
        return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Not(self) -> None:
    for dwByteIndex in range(0, m_dwBytesUsed):
        m_pabyFlag[dwByteIndex] = ~m_pabyFlag[dwByteIndex]


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Replace(self, pvNewFlag, dwMaxFlagCount) -> "bool":
    dwRequiredBytes = (dwMaxFlagCount - 1) / 8 + 1

    # #ifdef _DEVEL  (preprocessor? i barely know her)
    if False != IsBadReadPtr(pvNewFlag, dwRequiredBytes):
        # #else
        if None == pvNewFlag:
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            #- yoshiki : To log system!
            return False

    pabyFlag = BYTE[dwRequiredBytes]
    if None == pabyFlag:
        #- yoshiki : To log system!
        return False
    .CopyMemory(pabyFlag, pvNewFlag, dwRequiredBytes * len(BYTE))

    if None != m_pabyFlag:
        del m_pabyFlag
        m_pabyFlag = None

    m_pabyFlag = pabyFlag
    m_dwBytesUsed = dwRequiredBytes

    m_dwMaxFlagCount = dwMaxFlagCount

    return True
