# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/DynamicObjectTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/DynamicObjectTable.cpp` (287 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	DynamicObjectTable.cpp
#
#	Begin		:	2008-12-08
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Chung,DooSup ( john@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************


from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from DynamicObjectTable import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

from NtlSerializer import *  # noqa: F403 (it is fine)

const WCHAR* CDynamicObjectTable.m_pwszSheetList[] =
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
    m_dwObjectSequence = 0

def AllocNewTable(self, pwszSheetName, dwCodePage) -> None:
    if 0 == wcscmp( pwszSheetName, NTL_W("Table_Data_KOR") ):
        pNewObj = sDYNAMIC_OBJECT_TBLDAT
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
    UNREFERENCED_PARAMETER(bUpdate)

    pTbldat = pvTable
    pExistTbldat = None


    if bReload:
        pExistTbldat = FindData( pTbldat.tblidx )
        if pExistTbldat:
            CopyMemory( pTbldat, pExistTbldat, pTbldat.GetDataSize() )
            # return false for release reloaded table data
            return True


    if False == m_mapTableList.insert( dict.value_type(pTbldat.tblidx, pTbldat)).second:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat.tblidx )
        _ASSERTE( 0 )
        return False

    return True

def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool":
    READ_STATE = lambda  idx : None
    if READ_STRING( bstrData, szTemp, 1024 ):
        \
    { \
    nCnt = 0
    \
    char *pToken, *pNextToken
    \
    \
    pToken = strtok_s( szTemp, ";", pNextToken ); \
    \
    while None != pToken:
        \
    { \
    dwTemp = _atoi64( pToken ); \
    \
    if dwTemp >= INVALID_BYTE:
        \
    { \
    _ASSERTE( not "BYTE 타입의 데이타 값이 최대값 을 초과했습니다." ); \
\
else:
    \
{ \
pObj.abyState[idx][nCnt] = dwTemp; \
\
\
nCnt += 1
\
\
pToken = strtok_s( None, ";", pNextToken ); \
\

szTemp = [None] * 1024  # was char[1024]

if 0 == wcscmp( pwszSheetName, NTL_W("Table_Data_KOR") ):
    pObj = pvTable

    if 0 == wcscmp( pstrDataName.c_str(), NTL_W("Tblidx") ):
        pObj.tblidx = READ_DWORD( bstrData )
    elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Validity_Able")):
        CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
        pObj.bValidityAble = READ_BOOL( bstrData, pstrDataName.c_str() )
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Type") ):
        pObj.byType = READ_BYTE( bstrData, pstrDataName.c_str() )
    elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Model_Name")):
        CheckNegativeInvalid( pstrDataName.c_str(), bstrData )

        READ_STRING(bstrData, pObj.szModelName, _countof(pObj.szModelName))
    elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("State_Type")):
        pObj.byStateType = READ_BYTE( bstrData, pstrDataName.c_str() )
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Spawn_Animation") ):
        pObj.spawnAnimation = READ_DWORD( bstrData )
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Idle_Animation") ):
        pObj.idleAnimation = READ_DWORD( bstrData )
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Despawn_Animation") ):
        pObj.despawnAnimation = READ_DWORD( bstrData )
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("State1_Animation") ):
        pObj.state1Animation = READ_DWORD( bstrData )
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("State2_Animation") ):
        pObj.state2Animation = READ_DWORD( bstrData )
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Boundary_Distance") ):
        pObj.byBoundaryDistance = READ_BYTE( bstrData, pstrDataName.c_str() )
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Despawn_Distance") ):
        pObj.byDespawnDistance = READ_BYTE( bstrData, pstrDataName.c_str() )
    elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Note")):
        pass  # TODO(snake): port the rest of this
        # 기획 전용 필드
    else:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
        return False
else:
    return False

return True


def FindData(self, tblidx) -> "sTBLDAT":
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
        pTableData = sDYNAMIC_OBJECT_TBLDAT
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
