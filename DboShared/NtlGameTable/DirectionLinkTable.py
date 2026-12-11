# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/DirectionLinkTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/DirectionLinkTable.cpp` (329 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	DirectionLinkTable.cpp
#
#	Begin		:	2007-06-01
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from DirectionLinkTable import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)
from NtlBitFlag import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
const WCHAR* CDirectionLinkTable.m_pwszSheetList[] =
    NTL_W("Table_Data_KOR"),
    None


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    Init()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    Destroy()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Init(self) -> None:
    pass  # TODO(snake): port the rest of this


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Create(self, dwCodePage) -> "bool":
    if False == CTable.Create(dwCodePage):
        return False

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def AllocNewTable(self, pwszSheetName, dwCodePage) -> None:
    if 0 == wcscmp( pwszSheetName, NTL_W("Table_Data_KOR") ):
        pNewObj = sDIRECTION_LINK_TBLDAT
        if None == pNewObj:
            return None

        cpInfo: "CPINFO" = None
        if not GetCPInfo( dwCodePage, cpInfo ):
            del pNewObj
            return None

        m_dwCodePage = dwCodePage
        return pNewObj

    return None


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool":
    if 0 == wcscmp( pwszSheetName, NTL_W("Table_Data_KOR") ):
        pObj = pvTable
        if IsBadReadPtr( pObj, len(*pObj) ):
            return False

        del pObj

        return True

    return False


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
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

    if False == CheckData( pTbldat):
        _ASSERTE( 0 )
        return False

    if False == m_mapTableList.insert( dict.value_type(pTbldat.tblidx, pTbldat)).second:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat.tblidx )
        _ASSERTE( 0 )
        return False


    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool":
    szTemp = [ 0x00, ]

    if 0 == wcscmp( pwszSheetName, NTL_W("Table_Data_KOR") ):
        pTbldat = pvTable

        if 0 == wcscmp( pstrDataName.data(), NTL_W("Tblidx") ):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pTbldat.tblidx = READ_TBLIDX( bstrData )
        elif 0 == wcscmp(pstrDataName.data(), NTL_W("Function_Name")):
            READ_STRING( bstrData, pTbldat.szFunctionName, _countof(pTbldat.szFunctionName) )
        elif 0 == wcscmp(pstrDataName.data(), NTL_W("Note")):
            READ_STRING( bstrData, pTbldat.szNote, _countof(pTbldat.szNote) )
        elif 0 == wcscmp( pstrDataName.data(), NTL_W("Type") ):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pTbldat.byType = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp( pstrDataName.data(), NTL_W("Animation_ID") ):
            pTbldat.dwAnimationID = READ_DWORD( bstrData )
        elif 0 == wcscmp( pstrDataName.data(), NTL_W("Direction_Func_Flag") ):
            pTbldat.byFuncFlag = READ_BITFLAG( bstrData )
        else:
            _ASSERT( 0 )
            return False
    else:
        _ASSERT( 0 )
        return False

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def FindData(self, tblidx) -> "sTBLDAT":
    iter = m_mapTableList.find( tblidx )
    if m_mapTableList.end() == iter:
        return None

    return (iter.second)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool":
    if False == bReload:
        Reset()

    byMargin = 1
    serializer >> byMargin

    bLoop = True
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        pTableData = sDIRECTION_LINK_TBLDAT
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


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SaveToBinary(self, serializer) -> "bool":
    serializer.Refresh()

    byMargin = 1
    serializer << byMargin

    iter: "TABLE.iterator" = None
    while True:  # was: for(iter = Begin() ; End() != iter ; iter++)  TODO(snake): figure out what this loop does
        pTableData = (iter.second)

        pTableData.SaveToBinary(serializer)

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CheckData(self, pTbldat) -> "bool":
    if BIT_FLAG_TEST( pTbldat.byFuncFlag, DIRECTION_FUNC_FLAG_TIMEOUT ) and BIT_FLAG_TEST( pTbldat.byFuncFlag, DIRECTION_FUNC_FLAG_KEEPUP ):
        _ASSERT( 0 )
        CTable.CallErrorCallbackFunction( NTL_W("file[%s] index[%u] : The value error.( byFuncFlag can't set DIRECTION_FUNC_FLAG_TIMEOUT and DIRECTION_FUNC_FLAG_KEEPUP simultaneously)"), m_wszXmlFileName, pTbldat.tblidx )
        return False

    return True
