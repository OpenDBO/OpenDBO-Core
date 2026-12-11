# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/SystemEffectTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/SystemEffectTable.cpp` (328 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSkill import *  # noqa: F403 (it is fine)

from SystemEffectTable import *  # noqa: F403 (it is fine)

from NtlSerializer import *  # noqa: F403 (it is fine)

#- yoshiki : Let's consider of implementing NtlAssert series.
##include "NtlAssert.h"

const WCHAR* CSystemEffectTable.m_pwszSheetList[] =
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
    memset( m_aEffectCodeMatchTable, 0xFF, len(TBLIDX) * MAX_SYSTEM_EFFECT_CODE )

def AllocNewTable(self, pwszSheetName, dwCodePage) -> None:
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pNewSystemEffect = sSYSTEM_EFFECT_TBLDAT
        if None == pNewSystemEffect:
            return None

        cpInfo: "CPINFO" = None
        if False == GetCPInfo(dwCodePage, cpInfo):
            del pNewSystemEffect
            return None

        m_dwCodePage = dwCodePage
        return pNewSystemEffect

    return None

def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pSystemEffect = pvTable
        if False != IsBadReadPtr(pSystemEffect, len(*pSystemEffect)):
            return False

        del pSystemEffect

        return True

    return False
from NtlStringHandler import *  # noqa: F403 (it is fine)
def AddTable(self, pvTable, bReload, bUpdate) -> "bool":
    UNREFERENCED_PARAMETER(bReload)
    UNREFERENCED_PARAMETER(bUpdate)

    pTbldat = pvTable

    #  [8/31/2006 zeroera] : 추가 : System Effect Code MatchUp Table
    if True:  # scoped block (python does not have those, so here is an if)
        buffer = [ 0x00, ]
        WideCharToMultiByte( .GetACP(), 0, pTbldat.wszName, -1, buffer, 256, None, None )

        bFound = False
        for i in range(0, MAX_SYSTEM_EFFECT_CODE):
            pBuffer = NtlGetSystemEffectString( i )
            if 0 == strcmp( buffer, pBuffer ):
                if INVALID_TBLIDX != m_aEffectCodeMatchTable[ i ]:
                    CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Duplicated system effect found!(System Effect Name = %s)"), m_wszXmlFileName, pTbldat.wszName)
                    _ASSERTE( not "Effect Code Already Registered" )
                    return False
                else:
                    m_aEffectCodeMatchTable[ i ] = pTbldat.tblidx
                    pTbldat.effectCode = i

                    bFound = True
                    break

        if False == bFound:
            print("[File] : %ls\n[Error] : Unknown system effect found!(System Effect Name = %s id %d)", m_wszXmlFileName, Ntl_WC2MB(pTbldat.wszName), pTbldat.tblidx)
            _ASSERTE( not "Cant Find System Effect Code" )
            return False


    if False == m_mapTableList.insert( std.pair<TBLIDX, sTBLDAT*>(pTbldat.tblidx, pTbldat) ).second:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat.tblidx )
        _ASSERTE( 0 )
        return False


    return True

def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pSystemEffect = pvTable

        if 0 == wcscmp(pstrDataName.c_str(), NTL_W("Tblidx")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pSystemEffect.tblidx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Name")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )

            READ_STRINGW(bstrData, pSystemEffect.wszName, _countof(pSystemEffect.wszName))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Effect_Type")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pSystemEffect.byEffect_Type = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Active_Effect_Type")):
            pSystemEffect.byActive_Effect_Type = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Effect_Info_Text")):
            pSystemEffect.Effect_Info_Text = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Keep_Effect_Name")):
            pSystemEffect.Keep_Effect_Name = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Target_Effect_Position")):
            pSystemEffect.byTarget_Effect_Position = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Success_Effect_Name")):
            READ_STRING(bstrData, pSystemEffect.szSuccess_Effect_Name, _countof(pSystemEffect.szSuccess_Effect_Name))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Success_Projectile_Type")):
            pSystemEffect.bySuccess_Projectile_Type = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Success_Effect_Position")):
            pSystemEffect.bySuccess_Effect_Position = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Success_End_Effect_Name")):
            READ_STRING(bstrData, pSystemEffect.szSuccess_End_Effect_Name, _countof(pSystemEffect.szSuccess_End_Effect_Name))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("End_Effect_Position")):
            pSystemEffect.byEnd_Effect_Position = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Keep_Animation_Index")):
            pSystemEffect.wKeep_Animation_Index = READ_WORD( bstrData, pstrDataName.c_str() )
        else:
            CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
            return False
    else:
        return False

    return True


def FindData(self, tblidx) -> "sTBLDAT":
    if 0 == tblidx:
        return None

    iter = m_mapTableList.find(tblidx)
    if End() == iter:
        return None

    return (iter.second)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetEffectCodeWithTblidx(self, tblidx) -> "eSYSTEM_EFFECT_CODE":
    pEffectTableData = (FindData(tblidx))
    if None == pEffectTableData:
        return INVALID_SYSTEM_EFFECT_CODE

    return pEffectTableData.effectCode


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def FindDataWithEffectCode(self, dwEffectCode) -> "sSYSTEM_EFFECT_TBLDAT":
    tblidx = GetEffectTblidx( dwEffectCode )
    if INVALID_TBLIDX != tblidx:
        return FindData( tblidx )

    return None


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetEffectTblidx(self, dwEffectCode) -> "TBLIDX":
    if dwEffectCode >= MAX_SYSTEM_EFFECT_CODE:
        return INVALID_TBLIDX

    return m_aEffectCodeMatchTable[ dwEffectCode ]

def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool":
    if False == bReload:
        Reset()

    byMargin = 1
    serializer >> byMargin

    bLoop = True
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        pTableData = sSYSTEM_EFFECT_TBLDAT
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
