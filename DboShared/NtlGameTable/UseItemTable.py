# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/UseItemTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/UseItemTable.cpp` (425 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	UseItemTable.cpp
#
#	Begin		:	2006-03-09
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
from NtlSkill import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

from UseItemTable import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)

from NtlSerializer import *  # noqa: F403 (it is fine)

#- yoshiki : Let's consider of implementing NtlAssert series.
##include "NtlAssert.h"

const WCHAR* CUseItemTable.m_pwszSheetList[] =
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
        pNewItem = sUSE_ITEM_TBLDAT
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

    if bReload:
        pExistTbldat = FindData( pTbldat.tblidx )
        if pExistTbldat:
            CopyMemory( pTbldat, pExistTbldat, pTbldat.GetDataSize() )
            # 데이타의 해제를 위한 false 반환
            return True

    #if( bUpdate) //for tables inside localize folder
    #{
    #	pExistTbldat = (sUSE_ITEM_TBLDAT*) FindData( pTbldat->tblidx );
    #	if( pExistTbldat )
    #	{ //if exist then remove
    #		m_mapTableList.erase( pTbldat->tblidx );
    #	}
    #}

    if False == m_mapTableList.insert(std.pair<TBLIDX, sTBLDAT*>(pTbldat.tblidx, pTbldat)).second:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat.tblidx )
        _ASSERTE( 0 )
        return False


    return True

def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pItem = pvTable

        if 0 == wcscmp(pstrDataName.c_str(), NTL_W("Tblidx")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.tblidx = READ_DWORD(bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Use_Item_Active_Type")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.byUse_Item_Active_Type = READ_BYTE(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Buff_Group")):
            pItem.byBuff_Group = READ_BYTE(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Buff_Keep_Type")):
            pItem.byBuffKeepType = READ_BYTE(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Cool_Time_Bit_Flag")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.dwCool_Time_Bit_Flag = HexToDec(bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Function_Bit_Flag")):
            pItem.wFunction_Bit_Flag = READ_BITFLAG(bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Use_Restriction_Rule_Bit_Flag")):
            pItem.dwUse_Restriction_Rule_Bit_Flag = READ_BITFLAG(bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Use_Allow_Rule_Bit_Flag")):
            pItem.dwUse_Allow_Rule_Bit_Flag = READ_BITFLAG(bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Appoint_Target")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.byAppoint_Target = READ_BYTE(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Apply_Target")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.byApply_Target = READ_BYTE(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Apply_Target_Index")):
            pItem.dwApply_Target_Index = READ_DWORD(bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Apply_Target_Max")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.byApply_Target_Max = READ_BYTE(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Apply_Range")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.byApply_Range = READ_BYTE(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Apply_Area_Size_1")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.byApply_Area_Size_1 = READ_BYTE(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Apply_Area_Size_2")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.byApply_Area_Size_2 = READ_BYTE(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Need_State_Bit_Flag")):
            wDummy = 0
            pItem.wNeed_State_Bit_Flag = ~wDummy
            pItem.wNeed_State_Bit_Flag = READ_BITFLAG(bstrData, ~wDummy)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("System_Effect_1")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.aSystem_Effect[0] = READ_DWORD(bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("System_Effect_Type_1")):
            pItem.abySystem_Effect_Type[0] = READ_BYTE(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("System_Effect_Value_1")):
            pItem.aSystem_Effect_Value[0] = READ_DOUBLE(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("System_Effect_2")):
            pItem.aSystem_Effect[1] = READ_DWORD(bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("System_Effect_Type_2")):
            pItem.abySystem_Effect_Type[1] = READ_BYTE(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("System_Effect_Value_2")):
            pItem.aSystem_Effect_Value[1] = READ_DOUBLE(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Require_LP")):
            pItem.dwRequire_LP = READ_WORD(bstrData, pstrDataName.c_str(), 0)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Require_EP")):
            pItem.wRequire_EP = READ_WORD(bstrData, pstrDataName.c_str(), 0)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Require_RP_Ball")):
            pItem.byRequire_RP_Ball = READ_BYTE(bstrData, pstrDataName.c_str(), 0)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Casting_Time")):
            pItem.fCasting_Time = READ_FLOAT(bstrData, pstrDataName.c_str(), 0.0)
            pItem.dwCastingTimeInMilliSecs = (pItem.fCasting_Time * 1000.0)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Cool_Time")):
            pItem.dwCool_Time = READ_WORD(bstrData, pstrDataName.c_str(), 0)
            pItem.dwCoolTimeInMilliSecs = pItem.dwCool_Time * 1000
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Keep_Time")):
            pItem.dwKeep_Time = READ_DWORD(bstrData)
            pItem.dwKeepTimeInMilliSecs = pItem.dwKeep_Time * 1000
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Keep_Effect")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pItem.bKeep_Effect = READ_BOOL(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Use_Range_Min")):
            pItem.byUse_Range_Min = READ_BYTE(bstrData, pstrDataName.c_str(), 0)
            pItem.fUse_Range_Min = (pItem.byUse_Range_Min)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Use_Range_Max")):
            pItem.byUse_Range_Max = READ_BYTE(bstrData, pstrDataName.c_str(), 0)
            pItem.fUse_Range_Max = (pItem.byUse_Range_Max)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Use_Info_Text")):
            pItem.Use_Info_Text = READ_DWORD(bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Casting_Effect")):
            READ_STRING(bstrData, pItem.szCasting_Effect, _countof(pItem.szCasting_Effect))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Action_Effect")):
            READ_STRING(bstrData, pItem.szAction_Effect, _countof(pItem.szAction_Effect))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Casting_Animation_Start")):
            pItem.wCasting_Animation_Start = READ_WORD(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Casting_Animation_Loop")):
            pItem.wCasting_Animation_Loop = READ_WORD(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Action_Animation_Index")):
            pItem.wAction_Animation_Index = READ_WORD(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Action_Loop_Animation_Index")):
            pItem.wAction_Loop_Animation_Index = READ_WORD(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Action_End_Animation_Index")):
            pItem.wAction_End_Animation_Index = READ_WORD(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Casting_Effect_Position")):
            pItem.byCastingEffectPosition = READ_BYTE(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Action_Effect_Position")):
            pItem.byActionEffectPosition = READ_BYTE(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("UseWorld_Index")):
            pItem.useWorldTblidx = READ_DWORD(bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("UseLoc_X")):
            pItem.fUseLoc_X = READ_FLOAT(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("UseLoc_Z")):
            pItem.fUseLoc_Z = READ_FLOAT(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("UseLoc_Radius")):
            pItem.fUseLoc_Radius = READ_FLOAT(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("RequiredQuestID")):
            pItem.RequiredQuestID = (READ_WORD(bstrData, pstrDataName.c_str()))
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
        pTableData = sUSE_ITEM_TBLDAT
        if None == pTableData:
            #- yoshiki : To log system!
            Destroy()
            return False

        if False == pTableData.LoadFromBinary(serializer):
            del pTableData
            bLoop = False
            break


        #	printf("pTableData->tblidx %d  %d %d\n", pTableData->tblidx, pTableData->abySystem_Effect_Type[0], pTableData->abySystem_Effect_Type[1]);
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
