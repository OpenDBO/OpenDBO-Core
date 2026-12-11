# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/ItemOptionTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/ItemOptionTable.cpp` (363 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from ItemOptionTable import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSkill import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)

#- yoshiki : Let's consider of implementing NtlAssert series.
##include "NtlAssert.h"

const WCHAR* CItemOptionTable.m_pwszSheetList[] =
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
    #ZeroMemory(m_aOptionTbldat, sizeof(m_aOptionTbldat) );

def AllocNewTable(self, pwszSheetName, dwCodePage) -> None:
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pNewItem = sITEM_OPTION_TBLDAT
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
    pTbldat = pvTable
    pExistTbldat = None


    if False == pTbldat.bValidity_Able:
        return False

    if bReload:
        pExistTbldat = FindData( pTbldat.tblidx )
        if pExistTbldat:
            CopyMemory( pTbldat, pExistTbldat, pTbldat.GetDataSize() )

            return True

    if bUpdate:  #for tables inside localize folder
        #	printf("UPDATE TABLE %d ! \n", pTbldat->tblidx);
        pExistTbldat = FindData( pTbldat.tblidx )
        if pExistTbldat:
            m_mapTableList.erase( pTbldat.tblidx )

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
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Option_Name")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )

            READ_STRINGW(bstrData, pItem.wszOption_Name, _countof(pItem.wszOption_Name))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Validity_Able")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.bValidity_Able = READ_BOOL( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Option_Rank")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.byOption_Rank = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Item_Group")):
            pItem.byItem_Group = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Max_Quality")):
            pItem.byMaxQuality = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Quality")):
            pItem.byQuality = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Quality_Index")):
            pItem.byQualityIndex = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Cost")):
            pItem.dwCost = READ_DWORD( bstrData, 0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Level")):
            pItem.byLevel = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("System_Effect_"), wcslen(NTL_W("System_Effect_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, NTL_MAX_SYSTEM_EFFECT_COUNT):
                swprintf( szBuffer, 1024, NTL_W("System_Effect_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pItem.system_Effect[ i ] = READ_DWORD( bstrData )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Type_"), wcslen(NTL_W("Type_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, NTL_MAX_SYSTEM_EFFECT_COUNT):
                swprintf( szBuffer, 1024, NTL_W("Type_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pItem.bAppliedInPercent[ i ] = READ_BOOL( bstrData, pstrDataName.c_str() )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Value_"), wcslen(NTL_W("Value_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, NTL_MAX_SYSTEM_EFFECT_COUNT):
                swprintf( szBuffer, 1024, NTL_W("Value_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pItem.nValue[ i ] = READ_DWORD( bstrData )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Active_Effect")):
            pItem.activeEffect = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Active_Rate")):
            pItem.fActiveRate = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Note")):
            READ_STRING(bstrData, pItem.szNote, _countof(pItem.szNote))
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Scouter_Info_"), wcslen(NTL_W("Scouter_Info_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, NTL_MAX_SYSTEM_EFFECT_COUNT):
                swprintf( szBuffer, 1024, NTL_W("Scouter_Info_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pItem.byScouterInfo[ i ] = READ_BYTE( bstrData, pstrDataName.c_str(), INVALID_BYTE )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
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
    if False == bReload and bUpdate == False:
        Reset()

    byMargin = 1
    serializer >> byMargin

    bLoop = True
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        pTableData = sITEM_OPTION_TBLDAT
        if None == pTableData:
            #- yoshiki : To log system!
            Destroy()
            return False

        if False == pTableData.LoadFromBinary(serializer):
            del pTableData
            bLoop = False
            break

        #	printf("CItemOptionTable: pTableData->tblidx %d %d\n", pTableData->tblidx, pTableData->system_Effect[0]);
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
