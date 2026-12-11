# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/ItemRecipeTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/ItemRecipeTable.cpp` (361 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	ItemRecipeTable.cpp
#
#	Begin		:	2008-11-4
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Doo Sup, Chung ( john@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from ItemRecipeTable import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlBattle import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)

#- yoshiki : Let's consider of implementing NtlAssert series.
##include "NtlAssert.h"

const WCHAR* CItemRecipeTable.m_pwszSheetList[] =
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
        pNewItem = sITEM_RECIPE_TBLDAT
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

    if bReload:
        pExistTbldat = FindData( pTbldat.tblidx )
        if pExistTbldat:
            CopyMemory( pTbldat, pExistTbldat, pTbldat.GetDataSize() )
            # Return false to release data
            return True

    if bUpdate:  #for tables inside localize folder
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
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Validity_Able")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.bValidityAble = READ_BOOL( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Name")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.dwName = READ_DWORD(bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Recipe_Type")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.byRecipeType = READ_BYTE(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Need_Mix_Level")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.byNeedMixLevel = READ_BYTE(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Need_Mix_Zenny")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.dwNeedMixZenny = READ_DWORD(bstrData)
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Create_Item_Tblidx_"), wcslen(NTL_W("Create_Item_Tblidx_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, DBO_MAX_COUNT_RECIPE_CREATE_ITEM):
                swprintf( szBuffer, 1024, NTL_W("Create_Item_Tblidx_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    if 0 == i:
                        CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
                    pItem.asCreateItemTblidx[ i ].itemTblidx = READ_DWORD( bstrData )

                    bFound = True
                    break


            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Create_Item_Rate_"), wcslen(NTL_W("Create_Item_Rate_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, DBO_MAX_COUNT_RECIPE_CREATE_ITEM):
                swprintf( szBuffer, 1024, NTL_W("Create_Item_Rate_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    if 0 == i:
                        CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
                    pItem.asCreateItemTblidx[ i ].itemRate = READ_BYTE( bstrData , pstrDataName.c_str())

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Material_Tblidx_"), wcslen(NTL_W("Material_Tblidx_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM):
                swprintf( szBuffer, 1024, NTL_W("Material_Tblidx_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    if i == 0:
                        CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
                    pItem.asMaterial[ i ].materialTblidx = READ_DWORD( bstrData )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Material_Quantity_"), wcslen(NTL_W("Material_Quantity_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM):
                swprintf( szBuffer, 1024, NTL_W("Material_Quantity_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    if i == 0:
                        CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
                    pItem.asMaterial[ i ].byMaterialCount = READ_BYTE( bstrData, pstrDataName.c_str())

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
        pTableData = sITEM_RECIPE_TBLDAT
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
