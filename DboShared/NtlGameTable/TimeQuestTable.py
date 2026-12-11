# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/TimeQuestTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/TimeQuestTable.cpp` (714 lines of C++)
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
#	File		:	TimeQuestTable.cpp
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
from TimeQuestTable import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
const WCHAR* CTimeQuestTable.m_pwszSheetList[] =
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
    return CTable.Create(dwCodePage)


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
        pNewObj = sTIMEQUEST_TBLDAT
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
    UNREFERENCED_PARAMETER(bReload)
    UNREFERENCED_PARAMETER(bUpdate)

    pTbldat = pvTable

    if False == m_mapTableList.insert( std.pair<TBLIDX, sTBLDAT*>(pTbldat.tblidx, pTbldat) ).second:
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

        if 0 == wcscmp( pstrDataName.c_str(), NTL_W("Tblidx") ):
            pTbldat.tblidx = READ_TBLIDX( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Type")):
            pTbldat.byTimeQuestType = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Difficultyflag") ):
            pTbldat.byDifficultyFlag = READ_BITFLAG( bstrData )
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("StartTime") ):
            pTbldat.dwStartTime = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Note")):
            pass  # TODO(snake): port the rest of this
            # 기획 전용 필드
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Name_"), wcslen(NTL_W("Name_")) ):
            if 0 == wcscmp(pstrDataName.c_str(), NTL_W("Name_Normal")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ]
                pTimeQuestDataSet.nameTblidx = READ_TBLIDX( bstrData )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Name_Hard")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ]
                pTimeQuestDataSet.nameTblidx = READ_TBLIDX( bstrData )
            else:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("QuestStringTblidx_"), wcslen(NTL_W("QuestStringTblidx_")) ):
            if 0 == wcscmp(pstrDataName.c_str(), NTL_W("QuestStringTblidx_Easy")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ]
                pTimeQuestDataSet.questStringTblidx = READ_TBLIDX( bstrData )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("QuestStringTblidx_Normal")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ]
                pTimeQuestDataSet.questStringTblidx = READ_TBLIDX( bstrData )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("QuestStringTblidx_Hard")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ]
                pTimeQuestDataSet.questStringTblidx = READ_TBLIDX( bstrData )
            else:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("WorldTblidx_"), wcslen(NTL_W("WorldTblidx_")) ):
            if 0 == wcscmp(pstrDataName.c_str(), NTL_W("WorldTblidx_Easy")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ]
                pTimeQuestDataSet.worldTblidx = READ_TBLIDX( bstrData )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("WorldTblidx_Normal")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ]
                pTimeQuestDataSet.worldTblidx = READ_TBLIDX( bstrData )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("WorldTblidx_Hard")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ]
                pTimeQuestDataSet.worldTblidx = READ_TBLIDX( bstrData )
            else:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("ScriptTblidx_"), wcslen(NTL_W("ScriptTblidx_")) ):
            if 0 == wcscmp(pstrDataName.c_str(), NTL_W("ScriptTblidx_Easy")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ]
                pTimeQuestDataSet.scriptTblidx = READ_TBLIDX( bstrData )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("ScriptTblidx_Normal")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ]
                pTimeQuestDataSet.scriptTblidx = READ_TBLIDX( bstrData )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("ScriptTblidx_Hard")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ]
                pTimeQuestDataSet.scriptTblidx = READ_TBLIDX( bstrData )
            else:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("LimitTime_"), wcslen(NTL_W("LimitTime_")) ):
            if 0 == wcscmp(pstrDataName.c_str(), NTL_W("LimitTime_Easy")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ]
                pTimeQuestDataSet.dwLimitTime = READ_DWORD( bstrData )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("LimitTime_Normal")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ]
                pTimeQuestDataSet.dwLimitTime = READ_DWORD( bstrData )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("LimitTime_Hard")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ]
                pTimeQuestDataSet.dwLimitTime = READ_DWORD( bstrData )
            else:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("MinMemberCount_"), wcslen(NTL_W("MinMemberCount_")) ):
            if 0 == wcscmp(pstrDataName.c_str(), NTL_W("MinMemberCount_Easy")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ]
                pTimeQuestDataSet.byMinMemberCount = READ_BYTE( bstrData, pstrDataName.c_str() )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("MinMemberCount_Normal")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ]
                pTimeQuestDataSet.byMinMemberCount = READ_BYTE( bstrData, pstrDataName.c_str() )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("MinMemberCount_Hard")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ]
                pTimeQuestDataSet.byMinMemberCount = READ_BYTE( bstrData, pstrDataName.c_str() )
            else:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("MaxMemberCount_"), wcslen(NTL_W("MaxMemberCount_")) ):
            if 0 == wcscmp(pstrDataName.c_str(), NTL_W("MaxMemberCount_Easy")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ]
                pTimeQuestDataSet.byMaxMemberCount = READ_BYTE( bstrData, pstrDataName.c_str() )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("MaxMemberCount_Normal")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ]
                pTimeQuestDataSet.byMaxMemberCount = READ_BYTE( bstrData, pstrDataName.c_str() )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("MaxMemberCount_Hard")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ]
                pTimeQuestDataSet.byMaxMemberCount = READ_BYTE( bstrData, pstrDataName.c_str() )
            else:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("MinMemberLevel_"), wcslen(NTL_W("MinMemberLevel_")) ):
            if 0 == wcscmp(pstrDataName.c_str(), NTL_W("MinMemberLevel_Easy")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ]
                pTimeQuestDataSet.byMinMemberLevel = READ_BYTE( bstrData, pstrDataName.c_str() )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("MinMemberLevel_Normal")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ]
                pTimeQuestDataSet.byMinMemberLevel = READ_BYTE( bstrData, pstrDataName.c_str() )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("MinMemberLevel_Hard")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ]
                pTimeQuestDataSet.byMinMemberLevel = READ_BYTE( bstrData, pstrDataName.c_str() )
            else:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("MaxMemberLevel_"), wcslen(NTL_W("MaxMemberLevel_")) ):
            if 0 == wcscmp(pstrDataName.c_str(), NTL_W("MaxMemberLevel_Easy")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ]
                pTimeQuestDataSet.byMaxMemberLevel = READ_BYTE( bstrData, pstrDataName.c_str() )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("MaxMemberLevel_Normal")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ]
                pTimeQuestDataSet.byMaxMemberLevel = READ_BYTE( bstrData, pstrDataName.c_str() )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("MaxMemberLevel_Hard")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ]
                pTimeQuestDataSet.byMaxMemberLevel = READ_BYTE( bstrData, pstrDataName.c_str() )
            else:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("NeedZenny_"), wcslen(NTL_W("NeedZenny_")) ):
            if 0 == wcscmp(pstrDataName.c_str(), NTL_W("NeedZenny_Easy")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ]
                pTimeQuestDataSet.dwNeedZenny = READ_DWORD( bstrData )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("NeedZenny_Normal")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ]
                pTimeQuestDataSet.dwNeedZenny = READ_DWORD( bstrData )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("NeedZenny_Hard")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ]
                pTimeQuestDataSet.dwNeedZenny = READ_DWORD( bstrData )
            else:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("NeedItem_"), wcslen(NTL_W("NeedItem_")) ):
            if 0 == wcscmp(pstrDataName.c_str(), NTL_W("NeedItem_Easy")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ]
                pTimeQuestDataSet.needItemTblidx = READ_TBLIDX( bstrData )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("NeedItem_Normal")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ]
                pTimeQuestDataSet.needItemTblidx = READ_TBLIDX( bstrData )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("NeedItem_Hard")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ]
                pTimeQuestDataSet.needItemTblidx = READ_TBLIDX( bstrData )
            else:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Start_Character_Direction") ):
            pTbldat.startCharacterDirection = READ_DWORD( bstrData )
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Start_Object_Index") ):
            pTbldat.startObjectIndex = READ_DWORD( bstrData )
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Leave_Object_Index") ):
            pTbldat.leaveObjectIndex = READ_DWORD( bstrData )
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Start_Trigger_Id") ):
            pTbldat.startTriggerId = READ_DWORD( bstrData )


        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Start_Trigger_Direction_State"), wcslen(NTL_W("Start_Trigger_Direction_State")) ):
            wszFieldName = [None] * 1024 + 1  # was WCHAR[1024 + 1]

            for i in range(0, 10):
                swprintf(wszFieldName, 1024, NTL_W("Start_Trigger_Direction_State%d"), i + 1)

                if 0 == wcscmp(pstrDataName.c_str(), wszFieldName):
                    pTbldat.abyStartTriggerDirectionState[i] = READ_BYTE(bstrData, pstrDataName.c_str())


        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Leave_Trigger_Id") ):
            pTbldat.leaveTriggerId = READ_DWORD( bstrData )
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Arrive_Character_Direction") ):
            pTbldat.arriveCharacterDirection = READ_DWORD( bstrData )
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Leave_Character_Direction") ):
            pTbldat.leaveCharacterDirection = READ_DWORD( bstrData )
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Arrive_Object_Index") ):
            pTbldat.arriveObjectIndex = READ_DWORD( bstrData )
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Arrive_Trigger_Id") ):
            pTbldat.arriveTriggerId = READ_DWORD( bstrData )

        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("NeedLimitCount_"), wcslen(NTL_W("NeedLimitCount_")) ):
            if 0 == wcscmp(pstrDataName.c_str(), NTL_W("NeedLimitCount_Easy")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ]
                pTimeQuestDataSet.byNeedLimitCount = READ_BYTE( bstrData, pstrDataName.c_str() )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("NeedLimitCount_Normal")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ]
                pTimeQuestDataSet.byNeedLimitCount = READ_BYTE( bstrData, pstrDataName.c_str() )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("NeedLimitCount_Hard")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ]
                pTimeQuestDataSet.byNeedLimitCount = READ_BYTE( bstrData, pstrDataName.c_str() )
            else:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False

        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("World_Count_"), wcslen(NTL_W("World_Count_")) ):
            if 0 == wcscmp(pstrDataName.c_str(), NTL_W("World_Count_Easy")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ]
                pTimeQuestDataSet.byWorldCount = READ_BYTE( bstrData, pstrDataName.c_str() )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("World_Count_Normal")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ]
                pTimeQuestDataSet.byWorldCount = READ_BYTE( bstrData, pstrDataName.c_str() )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("World_Count_Hard")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ]
                pTimeQuestDataSet.byWorldCount = READ_BYTE( bstrData, pstrDataName.c_str() )
            else:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("DayRecord_Reward_"), wcslen(NTL_W("DayRecord_Reward_")) ):
            if 0 == wcscmp(pstrDataName.c_str(), NTL_W("DayRecord_Reward_Easy")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ]
                pTimeQuestDataSet.dayRecordRewardTblidx = READ_TBLIDX( bstrData )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("DayRecord_Reward_Normal")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ]
                pTimeQuestDataSet.dayRecordRewardTblidx = READ_TBLIDX( bstrData )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("DayRecord_Reward_Hard")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ]
                pTimeQuestDataSet.dayRecordRewardTblidx = READ_TBLIDX( bstrData )
            else:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("BestRecord_Reward_"), wcslen(NTL_W("BestRecord_Reward_")) ):
            if 0 == wcscmp(pstrDataName.c_str(), NTL_W("BestRecord_Reward_Easy")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_EASY ]
                pTimeQuestDataSet.bestRecordRewardTblidx = READ_TBLIDX( bstrData )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("BestRecord_Reward_Normal")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_NORMAL ]
                pTimeQuestDataSet.bestRecordRewardTblidx = READ_TBLIDX( bstrData )
            elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("BestRecord_Reward_Hard")):
                pTimeQuestDataSet = &pTbldat.sTimeQuestDataset[ TIMEQUEST_DIFFICULTY_HARD ]
                pTimeQuestDataSet.bestRecordRewardTblidx = READ_TBLIDX( bstrData )
            else:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("DayRecord_MailIndex") ):
            pTbldat.dayRecordMailTblidx = READ_TBLIDX( bstrData )
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("BestRecord_MailIndex") ):
            pTbldat.bestRecordMailTblidx = READ_TBLIDX( bstrData )
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Reset_Time") ):
            pTbldat.byResetTime = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Prologue_Direction") ):
            READ_STRINGW(bstrData, pTbldat.wszPrologueDirection, _countof(pTbldat.wszPrologueDirection))
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Open_Cine") ):
            pTbldat.openCine = READ_TBLIDX( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Note")):
            pTbldat.Note = READ_DWORD(bstrData)
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Stage_BGM1") ):
            READ_STRINGW(bstrData, pTbldat.wszStageBgm1, _countof(pTbldat.wszStageBgm1))
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Stage_BGM2") ):
            READ_STRINGW(bstrData, pTbldat.wszStageBgm2, _countof(pTbldat.wszStageBgm2))
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Last_BGM") ):
            READ_STRINGW(bstrData, pTbldat.wszLastBgm, _countof(pTbldat.wszLastBgm))
        else:
            CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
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
        pTableData = sTIMEQUEST_TBLDAT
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
