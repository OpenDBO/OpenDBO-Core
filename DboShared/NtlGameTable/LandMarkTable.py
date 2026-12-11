# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/LandMarkTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/LandMarkTable.cpp` (252 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from LandMarkTable import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

from NtlSerializer import *  # noqa: F403 (it is fine)

#- yoshiki : Let's consider of implementing NtlAssert series.
##include "NtlAssert.h"

const WCHAR* CLandMarkTable.m_pwszSheetList[] =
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
        pLand = sLAND_MARK_TBLDAT
        if None == pLand:
            return None

        cpInfo: "CPINFO" = None
        if False == GetCPInfo(dwCodePage, cpInfo):
            del pLand
            return None

        m_dwCodePage = dwCodePage
        return pLand

    return None

def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pLand = pvTable
        if False != IsBadReadPtr(pLand, len(*pLand)):
            return False

        del pLand

        return True

    return False

def AddTable(self, pvTable, bReload, bUpdate) -> "bool":
    UNREFERENCED_PARAMETER(bReload)
    UNREFERENCED_PARAMETER(bUpdate)

    pTbldat = pvTable

    if False == m_mapTableList.insert(std.pair<TBLIDX, sTBLDAT*>(pTbldat.tblidx, pTbldat)).second:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat.tblidx )
        _ASSERTE( 0 )
        return False


    return True

def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool":

    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pLand = pvTable

        if 0 == wcscmp(pstrDataName.c_str(), NTL_W("Tblidx")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pLand.tblidx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Landmark_Name")):
            pLand.LandmarkName = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Landmark_Type")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pLand.byLandmarkType = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Name_Text")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            READ_STRINGW(bstrData, pLand.wszNameText, _countof(pLand.wszNameText))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Validity_Able")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pLand.bValidityAble = READ_BOOL( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Landmark_BitFlag")):
            pLand.byLandmarkBitflag = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Landmark_Display_BitFlag")):
            pLand.byLandmarkDisplayBitFlag = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Landmark_Loc_X")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pLand.LandmarkLoc.x = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Landmark_Loc_Z")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pLand.LandmarkLoc.z = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Link_Map_Idx")):
            pLand.LinkMapIdx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Zone_Map_Idx")):
            pLand.ZoneMapIdx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Link_Warfog_Idx")):
            pLand.wLinkWarfogIdx = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Icon_Name")):
            READ_STRINGW(bstrData, pLand.wszIconName, _countof(pLand.wszIconName))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Icon_Size")):
            pLand.byIconSize = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Note")):
            pLand.Note = READ_DWORD( bstrData )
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
        pTableData = sLAND_MARK_TBLDAT
        if None == pTableData:
            #- yoshiki : To log system!
            Destroy()
            return False

        if False == pTableData.LoadFromBinary(serializer):
            del pTableData
            bLoop = False
            break

        #	printf("pTableData->tblidx %d \n", pTableData->tblidx);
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
