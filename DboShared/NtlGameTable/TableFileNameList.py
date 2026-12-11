# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/TableFileNameList.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/TableFileNameList.cpp` (151 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	TableFileNameList.cpp
#
#	Begin		:	2007-02-02
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from TableFileNameList import *  # noqa: F403 (it is fine)

from NtlStringHandler import *  # noqa: F403 (it is fine)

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
def __del__(self):
    Destroy()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Create(self) -> "bool":
    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Init(self) -> None:
    pass  # TODO(snake): port the rest of this


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetFileName(self, eTable) -> "char":
    if CTableContainer.TABLE_COUNT <= eTable:
        #- yoshiki : To log system!
        return None

    return (m_astrFileName[eTable].c_str())


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetFileNameW(self, eTable) -> "WCHAR":
    if CTableContainer.TABLE_COUNT <= eTable:
        #- yoshiki : To log system!
        return None

    return (m_awstrFileName[eTable].c_str())


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SetFileName(self, eTable, pszFileNameWithoutExtension) -> "bool":
    if CTableContainer.TABLE_COUNT <= eTable or None == pszFileNameWithoutExtension:
        #- yoshiki : To log system!
        return False

    pwszFileNameWithoutExtension = Ntl_MB2WC(pszFileNameWithoutExtension)
    if None == pwszFileNameWithoutExtension:
        return False

    m_astrFileName[eTable] = pszFileNameWithoutExtension
    m_awstrFileName[eTable] = pwszFileNameWithoutExtension

    Ntl_CleanUpHeapStringW(pwszFileNameWithoutExtension)

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SetFileName(self, eTable, pwszFileNameWithoutExtension) -> "bool":
    if CTableContainer.TABLE_COUNT <= eTable or None == pwszFileNameWithoutExtension:
        #- yoshiki : To log system!
        return False

    pszFileNameWithoutExtension = Ntl_WC2MB(pwszFileNameWithoutExtension)
    if None == pszFileNameWithoutExtension:
        return False

    m_astrFileName[eTable] = pszFileNameWithoutExtension
    m_awstrFileName[eTable] = pwszFileNameWithoutExtension

    Ntl_CleanUpHeapString(pszFileNameWithoutExtension)

    return True
