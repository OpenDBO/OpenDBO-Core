# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/ObjectTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/ObjectTable.cpp` (409 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	ObjectTable.cpp
#
#	Begin		:	2006-09-20
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Jeong Ho, Rho ( lleo52@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************


from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from ObjectTable import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

from NtlSerializer import *  # noqa: F403 (it is fine)


const WCHAR* CObjectTable.m_pwszSheetList[] =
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
        pNewObj = sOBJECT_TBLDAT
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

    # direction 재설정
    if CNtlVector.ZERO == pTbldat.vDir:
        pTbldat.vDir = CNtlVector.UNIT_X
    else:
        if False == pTbldat.vDir.SafeNormalize():
            _ASSERTE( 0 )
            return False

    # radius 계산
    pTbldat.fRadius = ( ( pTbldat.vMax - pTbldat.vMin ) * 0.5).Length()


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


    # Object의 Sequence 설정
    pTbldat.dwSequence = m_dwObjectSequence += 1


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
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Name") ):
        pObj.dwName = READ_DWORD( bstrData )
    #		else if ( 0 == wcscmp( pstrDataName->c_str(), L"Note" ) )
    #		{
    #			pObj->dwNote = READ_DWORD( bstrData );
    #		}
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Loc_X") ):
        pObj.vLoc.x = READ_FLOAT( bstrData, pstrDataName.c_str() )
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Loc_Y") ):
        pObj.vLoc.y = READ_FLOAT( bstrData, pstrDataName.c_str() )
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Loc_Z") ):
        pObj.vLoc.z = READ_FLOAT( bstrData, pstrDataName.c_str() )
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Dir_X") ):
        pObj.vDir.x = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Dir_Y") ):
        pObj.vDir.y = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Dir_Z") ):
        pObj.vDir.z = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Func") ):
        pObj.dwFunction = READ_BITFLAG( bstrData, 0 )
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Min_X") ):
        pObj.vMin.x = READ_FLOAT( bstrData, pstrDataName.c_str() )
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Min_Y") ):
        pObj.vMin.y = READ_FLOAT( bstrData, pstrDataName.c_str() )
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Min_Z") ):
        pObj.vMin.z = READ_FLOAT( bstrData, pstrDataName.c_str() )
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Max_X") ):
        pObj.vMax.x = READ_FLOAT( bstrData, pstrDataName.c_str() )
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Max_Y") ):
        pObj.vMax.y = READ_FLOAT( bstrData, pstrDataName.c_str() )
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Max_Z") ):
        pObj.vMax.z = READ_FLOAT( bstrData, pstrDataName.c_str() )
    elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("StateType")):
        pObj.byStateType = READ_BYTE( bstrData, pstrDataName.c_str() )
    elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("DefMainState")):
        pObj.byDefMainState = READ_BYTE( bstrData, pstrDataName.c_str() )
    elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("DefSubState")):
        pObj.byDefSubState = READ_BYTE( bstrData, pstrDataName.c_str() )
    elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("State"), wcslen(NTL_W("State")) ):
        bFound = False
        szBuffer = [ 0x00, ]

        for i in range(0, DBO_MAX_OBJECT_STATE):
            swprintf( szBuffer, 1024, NTL_W("State%d"), i )

            if 0 == wcscmp( pstrDataName.c_str(), szBuffer ):
                READ_STATE( i )
                bFound = True
                break

        if False == bFound:
            CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
            return False
    elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Click_Sound"), wcslen(NTL_W("Click_Sound")) ):
        bFound = False

        szBuffer = [ 0x00, ]
        for i in range(0, DBO_MAX_OBJECT_STATE):
            swprintf( szBuffer, 1024, NTL_W("Click_Sound%d"), i )

            if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                READ_STRING(bstrData, pObj.achClickSound[ i ], _countof(pObj.achClickSound[ i ]))
                bFound = True
                break

        if False == bFound:
            CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
            return False
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Boundary_Distance") ):
        pObj.byBoundaryDistance = READ_BYTE( bstrData, pstrDataName.c_str() )
    elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("ModelName")):
        CheckNegativeInvalid( pstrDataName.c_str(), bstrData )

        READ_STRING(bstrData, pObj.szModelName, _countof(pObj.szModelName))
    elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Note")):
        pass  # TODO(snake): port the rest of this
        # 기획 전용 필드
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Contents_Tblidx") ):
        pObj.contentsTblidx = READ_DWORD( bstrData )
    elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Object_Direction_Index") ):
        pObj.objectDirectionIndex = READ_DWORD( bstrData )
    elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("MinQuestId")):
        pObj.minQuestId = READ_WORD( bstrData, pstrDataName.c_str() )
    elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("MaxQuestId")):
        pObj.maxQuestId = READ_WORD( bstrData, pstrDataName.c_str() )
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
        pTableData = sOBJECT_TBLDAT
        if None == pTableData:
            #- yoshiki : To log system!
            Destroy()
            return False

        if False == pTableData.LoadFromBinary(serializer):
            del pTableData
            bLoop = False
            break

        #	printf("pTableData->tblidx %d %d %d %d %d\n", pTableData->tblidx,pTableData->dwFunction ,pTableData->dwSequence, pTableData->objectDirectionIndex, pTableData->dwUnknown3);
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
