# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/VehicleTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/VehicleTable.cpp` (245 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	VehicleTable.cpp
#
#	Begin		:	2008-11-04
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from VehicleTable import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlBattle import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)

const WCHAR* CVehicleTable.m_pwszSheetList[] =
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
        pNewItem = sVEHICLE_TBLDAT
        if None == pNewItem:
            return None

        cpInfo: "CPINFO" = None
        if False == GetCPInfo(dwCodePage, cpInfo):
            del pNewItem
            return None

        m_dwCodePage = dwCodePage
        return pNewItem

    return None

def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pItem = pvTable
        if False != IsBadReadPtr(pItem, len(*pItem)):
            return False

        del pItem
        return True

    return False

def AddTable(self, pvTable, bReload, bUpdate) -> "bool":
    UNREFERENCED_PARAMETER(bUpdate)

    pTbldat = pvTable
    pExistTbldat = None

    if True == bReload:
        pExistTbldat = FindData( pTbldat.tblidx )
        if pExistTbldat:
            CopyMemory( pTbldat, pExistTbldat, pTbldat.GetDataSize() )
            return True

    if False == m_mapTableList.insert( dict.value_type(pTbldat.tblidx, pTbldat)).second:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat.tblidx )
        _ASSERTE( 0 )
        return False

    return True

def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool":

    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pItem = pvTable

        if 0 == wcscmp(pstrDataName.c_str(), NTL_W("Tblidx")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.tblidx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Model_Name")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            READ_STRING( bstrData, pItem.szModelName, _countof(pItem.szModelName) )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("SRP_Type")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.bySRPType = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Speed")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.bySpeed = READ_BYTE( bstrData, pstrDataName.c_str() )
        #else if (0 == wcscmp(pstrDataName->c_str(), L"Fuel_Efficiency"))
        #{
        #	CheckNegativeInvalid( pstrDataName->c_str(), bstrData );
        #	pItem->byFuelEfficiency = READ_BYTE( bstrData, pstrDataName->c_str() );
        #}
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Vehicle_Type")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.byVehicleType = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Run_Height")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.wRunHeight = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Personnel")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.byPersonnel = READ_BYTE( bstrData, pstrDataName.c_str() )
        #else if ( 0 == wcscmp(pstrDataName->c_str(), L"Name") )
        #{
        #	CheckNegativeInvalid( pstrDataName->c_str(), bstrData );
        #	pItem->dwName = READ_DWORD( bstrData );
        #}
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
        pTableData = sVEHICLE_TBLDAT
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
