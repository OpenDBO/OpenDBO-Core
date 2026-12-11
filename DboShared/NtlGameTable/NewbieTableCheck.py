# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/NewbieTableCheck.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/NewbieTableCheck.cpp` (220 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#***********************************************************************************
#
#	File		:	NewbieTableCheck.cpp
#
#	Begin		:	2006-03-27
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Doo  Sup, Chung   ( john@ntl-inc.com )
#
#	Desc		:
#
#************************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NewbieTableCheck import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)
const WCHAR* CNewbieTableCheck.m_pwszSheetList[] =
    NTL_W("Table_Data_KOR"),
    None
def __init__(self):
    Init()

def __del__(self):
    Destroy()

def Create(self, pwszFileName, dwCodePage) -> "bool":
    return CCheckTable.Create(pwszFileName, dwCodePage)

def Create(self, pszFileName, dwCodePage) -> "bool":
    return CCheckTable.Create(pszFileName, dwCodePage)

def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this

def Init(self) -> None:
    pass  # TODO(snake): port the rest of this

def AllocNewTable(self, pwszSheetName, dwCodePage) -> None:
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pNewSpawn = sNEWBIE_CHECK_TBLDAT
        if None == pNewSpawn:
            return None

        cpInfo: "CPINFO" = None
        if False == GetCPInfo(dwCodePage, cpInfo):
            del pNewSpawn
            return None

        m_dwCodePage = dwCodePage
        return pNewSpawn

    return None

def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pNewbie = pvTable
        if False != IsBadReadPtr(pNewbie, len(*pNewbie)):
            return False

        del pNewbie

        return True

    return False

def AddTable(self, pvTable, pwszSheetName) -> "bool":
    if 0 != wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        _ASSERTE( 0 )
        return False


    pNewbie = pvTable

    if False == m_mapTableList.insert(std.pair<NtlWString , sTBLDATCHECK*>((pNewbie.wstrField_Name), pNewbie)).second:
        _ASSERTE( 0 )
        return False


    return True

def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pNewbie = pvTable

        if 0 == wcscmp(pstrDataName.c_str(), NTL_W("Field_Name")):
            pNewbie.wstrField_Name = (bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Only_N")):
            pNewbie.byOnly_N = (_wtoi(bstrData))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Invalid_Check")):
            pNewbie.byInvalid_Check = (_wtoi(bstrData))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("N_From_N")):
            pNewbie.byN_From_N = (_wtoi(bstrData))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Min")):
            pNewbie.nMin = (_wtoi(bstrData))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Max")):
            pNewbie.nMax = (_wtoi(bstrData))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("N_Above")):
            pNewbie.byN_Above = (_wtoi(bstrData))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Above")):
            pNewbie.nAbove = (_wtoi(bstrData))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("N_Below")):
            pNewbie.byN_Below = (_wtoi(bstrData))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Below")):
            pNewbie.nBelow = (_wtoi(bstrData))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("String_Below")):
            pNewbie.byString_Below = (_wtoi(bstrData))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("String")):
            pNewbie.nString = (_wtoi(bstrData))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("In_Tblidx")):
            pNewbie.byIn_Tblidx = (_wtoi(bstrData))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Table")):
            pNewbie.wstrTable = (bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Look_Up_Level")):
            pNewbie.byLook_Up_Level = (_wtoi(bstrData))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Table_Level")):
            pNewbie.wstrTable_Level = (bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Look_Up_Field")):
            pNewbie.byLook_Up_Field = (_wtoi(bstrData))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Field")):
            pNewbie.wstrField = (bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Table_Field")):
            pNewbie.wstrTable_Field = (bstrData)
        else:
            CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
            return False
    else:
        return False

    return True


def FindData(self, wstrField) -> "sTBLDATCHECK":
    iter: "CHTABLEIT" = None
    iter = m_mapTableList.find(wstrField)
    if End() == iter:
        return None

    return (iter.second)
