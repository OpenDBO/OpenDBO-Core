# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/WorldMapTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/WorldMapTable.cpp` (289 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from WorldMapTable import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

from NtlSerializer import *  # noqa: F403 (it is fine)

#- yoshiki : Let's consider of implementing NtlAssert series.
##include "NtlAssert.h"

const WCHAR* CWorldMapTable.m_pwszSheetList[] =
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
        pWorld = sWORLD_MAP_TBLDAT
        if None == pWorld:
            return None

        cpInfo: "CPINFO" = None
        if False == GetCPInfo(dwCodePage, cpInfo):
            del pWorld
            return None

        m_dwCodePage = dwCodePage
        return pWorld

    return None

def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pWorld = pvTable
        if False != IsBadReadPtr(pWorld, len(*pWorld)):
            return False

        del pWorld

        return True

    return False

def AddTable(self, pvTable, bReload, bUpdate) -> "bool":
    UNREFERENCED_PARAMETER(bUpdate)

    pTbldat = pvTable
    pExistTbldat = None

    if bReload:
        pExistTbldat = FindData( pTbldat.tblidx )
        if pExistTbldat:
            CopyMemory( pTbldat, pExistTbldat, pTbldat.GetDataSize() )
            # 데이타의 해제를 위한 false 반환
            return True

    if False == m_mapTableList.insert(std.pair<TBLIDX, sTBLDAT*>(pTbldat.tblidx, pTbldat)).second:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat.tblidx )
        _ASSERTE( 0 )
        return False


    return True

def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pWorld = pvTable

        if 0 == wcscmp(pstrDataName.c_str(), NTL_W("Tblidx")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.tblidx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("World_Tblidx")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.World_Tblidx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Zone_Tblidx")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.Zone_Tblidx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Worldmap_Name")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.Worldmap_Name = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Name_Text")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            READ_STRINGW(bstrData, pWorld.wszNameText, _countof(pWorld.wszNameText))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Validity_Able")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.bValidityAble = READ_BOOL( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Map_Type")):
            pWorld.byMapType = READ_BYTE(bstrData, pstrDataName.c_str(), 0)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Standard_Loc_X")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.vStandardLoc.x = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Standard_Loc_Z")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.vStandardLoc.z = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Worldmap_Scale")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.fWorldmapScale = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Link_Map_Idx")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.dwLinkMapIdx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Combobox_Type")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.dwComboBoxType = READ_DWORD( bstrData )
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Warfog_"), wcslen(NTL_W("Warfog_")) ):
            bFound = False
            szBuffer = [ 0x00, ]

            for i in range(0, DBO_WORLD_MAP_TABLE_COUNT_WORLD_WARFOG):
                swprintf( szBuffer, 1024, NTL_W("Warfog_%d"), i + 1 )

                if 0 == wcscmp( pstrDataName.c_str(), szBuffer ):
                    pWorld.wWarfog[i] = READ_WORD(bstrData, pstrDataName.c_str())
                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False


            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Recomm_Min_Level")):
                pWorld.byRecomm_Min_Level = READ_BYTE(bstrData, pstrDataName.c_str(), 0)
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Recomm_Max_Level")):
                pWorld.byRecomm_Max_Level = READ_BYTE(bstrData, pstrDataName.c_str(), 0)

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
        pTableData = sWORLD_MAP_TBLDAT
        if None == pTableData:
            #- yoshiki : To log system!
            Destroy()
            return False

        if False == pTableData.LoadFromBinary(serializer):
            del pTableData
            bLoop = False
            break

        #	printf("pTableData->tblidx %u \n", pTableData->tblidx);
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
