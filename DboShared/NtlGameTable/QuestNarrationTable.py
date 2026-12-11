# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/QuestNarrationTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/QuestNarrationTable.cpp` (399 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	QuestNarrationTable.cpp
#
#	Begin		:	2008-08-21
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Chung, DooSup (mailto:john@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************


from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from QuestNarrationTable import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)

const WCHAR* CQuestNarrationTable.m_pwszSheetList[] =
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
    if 0 == wcscmp( pwszSheetName, NTL_W("Table_Data_KOR") ):
        pNewObj = sQUEST_NARRATION_TBLDAT
        if None == pNewObj:
            return None

        cpInfo: "CPINFO" = None
        if not GetCPInfo( dwCodePage, cpInfo ):
            del pNewObj
            return None

        m_dwCodePage = dwCodePage
        return pNewObj

    return None

def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool":
    if 0 == wcscmp( pwszSheetName, NTL_W("Table_Data_KOR") ):
        pObj = pvTable
        if IsBadReadPtr( pObj, len(*pObj) ):
            return False

        del pObj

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
    if 0 == wcscmp( pwszSheetName, NTL_W("Table_Data_KOR") ):
        pTbldat = pvTable

        if 0 == wcscmp( pstrDataName.c_str(), NTL_W("Tblidx") ):
            pTbldat.tblidx = READ_TBLIDX( bstrData )
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Type") ):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pTbldat.bType = READ_BOOL( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Number") ):
            pTbldat.byNumber = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Time") ):
            pTbldat.byTime = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("UIShowHideDirection_"), wcslen(NTL_W("UIShowHideDirection_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, DBO_MAX_COUNT_OF_NARRATION):
                swprintf( szBuffer, 1024, NTL_W("UIShowHideDirection_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pTbldat.asData[i].byUIShowHideDirection = READ_BYTE( bstrData, pstrDataName.c_str() )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("OwnerType_"), wcslen(NTL_W("OwnerType_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, DBO_MAX_COUNT_OF_NARRATION):
                swprintf( szBuffer, 1024, NTL_W("OwnerType_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pTbldat.asData[i].byOwnerType = READ_BYTE( bstrData, pstrDataName.c_str() )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Owner_"), wcslen(NTL_W("Owner_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, DBO_MAX_COUNT_OF_NARRATION):
                swprintf( szBuffer, 1024, NTL_W("Owner_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pTbldat.asData[i].dwOwner = READ_DWORD( bstrData )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Condition_"), wcslen(NTL_W("Condition_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, DBO_MAX_COUNT_OF_NARRATION):
                swprintf( szBuffer, 1024, NTL_W("Condition_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pTbldat.asData[i].byCondition = READ_BYTE( bstrData, pstrDataName.c_str() )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Direction_"), wcslen(NTL_W("Direction_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, DBO_MAX_COUNT_OF_NARRATION):
                swprintf( szBuffer, 1024, NTL_W("Direction_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pTbldat.asData[i].byDirection = READ_BYTE( bstrData, pstrDataName.c_str() )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Dialog_"), wcslen(NTL_W("Dialog_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, DBO_MAX_COUNT_OF_NARRATION):
                swprintf( szBuffer, 1024, NTL_W("Dialog_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pTbldat.asData[i].dwDialog = READ_DWORD( bstrData )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("UiType_"), wcslen(NTL_W("UiType_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, DBO_MAX_COUNT_OF_NARRATION):
                swprintf( szBuffer, 1024, NTL_W("UiType_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pTbldat.asData[i].byUiType = READ_BYTE( bstrData, pstrDataName.c_str() )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("UIDirection_"), wcslen(NTL_W("UIDirection_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, DBO_MAX_COUNT_OF_NARRATION):
                swprintf( szBuffer, 1024, NTL_W("UIDirection_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pTbldat.asData[i].byUIDirection = READ_BYTE( bstrData, pstrDataName.c_str() )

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

    iter = m_mapTableList.find( tblidx )
    if m_mapTableList.end() == iter:
        return None

    return (iter.second)

def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool":
    if False == bReload:
        Reset()

    byMargin = 1
    serializer >> byMargin

    bLoop = True
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        pTableData = sQUEST_NARRATION_TBLDAT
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
