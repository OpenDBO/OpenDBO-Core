# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/CharmTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/CharmTable.cpp` (228 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from CharmTable import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)

#- yoshiki : Let's consider of implementing NtlAssert series.
##include "NtlAssert.h"

const WCHAR* CCharmTable.m_pwszSheetList[] =
    NTL_W("Table_Data_KOR"),
    None

def __init__(self):
    Init()

def __del__(self):
    Destroy()

def Create(self, dwCodePage) -> "bool":
    return CTable.Create(dwCodePage)

def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this

def Init(self) -> None:
    pass  # TODO(snake): port the rest of this

def AllocNewTable(self, pwszSheetName, dwCodePage) -> None:
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pNewCharm = sCHARM_TBLDAT
        if None == pNewCharm:
            return None

        cpInfo: "CPINFO" = None
        if False == GetCPInfo(dwCodePage, cpInfo):
            del pNewCharm
            return None

        m_dwCodePage = dwCodePage
        return pNewCharm

    return None

def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pCharm = pvTable
        if False != IsBadReadPtr(pCharm, len(*pCharm)):
            return False

        del pCharm

        return True

    return False

def AddTable(self, pvTable, bReload, bUpdate) -> "bool":
    UNREFERENCED_PARAMETER(bReload)
    UNREFERENCED_PARAMETER(bUpdate)

    pTbldat = pvTable

    if False == m_mapTableList.insert( std.pair<TBLIDX, sTBLDAT*>(pTbldat.tblidx, pTbldat) ).second:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat.tblidx )
        _ASSERTE( 0 )
        return False


    return True

def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool":
    pCharm = pvTable

    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        if 0 == wcscmp(pstrDataName.c_str(), NTL_W("Tblidx")):
            CheckNegativeInvalid( pstrDataName.c_str() , bstrData )
            pCharm.tblidx = READ_DWORD(bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Drop_Rate")):
            pCharm.wDrop_Rate = READ_WORD(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("EXP")):
            pCharm.wEXP = READ_WORD(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("RP_Sharing")):
            pCharm.wRP_Sharing = READ_WORD(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Cool_Time")):
            pCharm.wCool_Time = READ_WORD(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Keep_Time")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pCharm.wKeep_Time = READ_WORD(bstrData, pstrDataName.c_str())
            pCharm.dwKeep_Time_In_Millisecs = pCharm.wKeep_Time * 1000
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Need_Zenny")):
            pCharm.dwNeed_Zenny = READ_DWORD(bstrData, 0)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Dice_Min")):
            pCharm.byDice_Min = READ_BYTE(bstrData, pstrDataName.c_str(), 0)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Dice_Max")):
            pCharm.byDice_Max = READ_BYTE(bstrData, pstrDataName.c_str(), 0xFF)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Charm_Type_Bit_Flag")):
            pCharm.byCharm_Type_Bit_Flag = READ_BYTE(bstrData, pstrDataName.c_str(), 0)
        else:
            CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
            return False
    else:
        return False

    return True


def FindData(self, tblidx) -> "sTBLDAT":
    if 0 == tblidx:
        return None

    iter: "TABLEIT" = None
    iter = m_mapTableList.find(tblidx)
    if End() == iter:
        return None

    return (iter.second)

def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool":
    if False == bReload:
        Reset()

    byMargin = 1
    serializer >> byMargin

    bLoop = True
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        pTableData = sCHARM_TBLDAT
        if None == pTableData:
            #- yoshiki : To log system!
            Destroy()
            return False

        if False == pTableData.LoadFromBinary(serializer):
            del pTableData
            bLoop = False
            break

        #	printf("pTableData->tblidx %d \n", pTableData->tblidx);
        #  [4/26/2008 zeroera] : 설명 : 실패하더라도 Load의 종료여부는 File Loading에서 결정한다
        if False == AddTable(pTableData, bReload, bUpdate):
            del pTableData

    if not (False != bLoop): break  # end of do-while

    return True

def SaveToBinary(self, serializer) -> "bool":
    serializer.Refresh()

    byMargin = 1
    serializer << byMargin

    iter: "TABLE.iterator" = None
    while True:  # was: for(iter = Begin() ; End() != iter ; iter++)  TODO(snake): figure out what this loop does
        pTableData = (iter.second)

        pTableData.SaveToBinary(serializer)

    return True
