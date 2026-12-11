# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/RankBattleTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/RankBattleTable.cpp` (438 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	RankBattleTable.cpp
#
#	Begin		:	2007-06-07
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Ju-hyoung   ( niam@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from RankBattleTable import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)

from NtlWorld import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
const WCHAR* CRankBattleTable.m_pwszSheetList[] =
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
        pNewObj = sRANKBATTLE_TBLDAT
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
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Name")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )

            READ_STRINGW( bstrData, pTbldat.wszName, _countof(pTbldat.wszName) )
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Rule_Type") ):
            byMatchRule = READ_BYTE( bstrData, pstrDataName.c_str() )
            if 1 == byMatchRule:
                pTbldat.byRuleType = GAMERULE_RANKBATTLE
            elif 100 == byMatchRule:
                pTbldat.byRuleType = GAMERULE_MINORMATCH
            elif 101 == byMatchRule:
                pTbldat.byRuleType = GAMERULE_MAJORMATCH
            elif 102 == byMatchRule:
                pTbldat.byRuleType = GAMERULE_FINALMATCH
            else:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : invalid \"Rule_Type\"[%u] (Field Name = %s)"), m_wszXmlFileName, byMatchRule, pstrDataName.c_str())
                return False
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Battle_Mode") ):
            pTbldat.byBattleMode = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Map_Index") ):
            pTbldat.worldTblidx = READ_TBLIDX( bstrData )
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Need_Item") ):
            pTbldat.needItemTblidx = READ_TBLIDX( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Need_Zenny")):
            pTbldat.dwZenny = READ_DWORD( bstrData )
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Min_Level") ):
            pTbldat.byMinLevel = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Max_Level") ):
            pTbldat.byMaxLevel = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("Battle_Count") ):
            pTbldat.byBattleCount = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("WaitTime")):
            pTbldat.dwWaitTime = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("DirectionTime")):
            pTbldat.dwDirectionTime = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("MatchReadyTime")):
            pTbldat.dwMatchReadyTime = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("StageReadyTime")):
            pTbldat.dwStageReadyTime = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("StageRunTime")):
            pTbldat.dwStageRunTime = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("StageFinishTime")):
            pTbldat.dwStageFinishTime = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("MatchFinishTime")):
            pTbldat.dwMatchFinishTime = READ_DWORD( bstrData )
        elif 0 == wcscmp( pstrDataName.c_str(), NTL_W("BossDirection_Time") ):
            pTbldat.dwBossDirectionTime = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("BossKill_Time")):
            pTbldat.dwBossKillTime = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("BossEndingTime")):
            pTbldat.dwBossEndingTime = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("EndTime")):
            pTbldat.dwEndTime = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("KO_Score")):
            pTbldat.chScoreKO = READ_CHAR( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("OutofArea_Score")):
            pTbldat.chScoreOutOfArea= READ_CHAR( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Pointwin_Score")):
            pTbldat.chScorePointWin = READ_CHAR( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Draw_Score")):
            pTbldat.chScoreDraw = READ_CHAR( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Lost_Score")):
            pTbldat.chScoreLose = READ_CHAR( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Excellent_Result")):
            pTbldat.chResultExcellent = READ_CHAR( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Greate_Result")):
            pTbldat.chResultGreate = READ_CHAR( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Good_Result")):
            pTbldat.chResultGood = READ_CHAR( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Draw_Result")):
            pTbldat.chResultDraw = READ_CHAR( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Lost_Result")):
            pTbldat.chResultLose = READ_CHAR( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("PerfectWinner_Score")):
            pTbldat.chBonusPerfectWinner = READ_CHAR( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("NormalWinner_Score")):
            pTbldat.chBonusNormalWinner = READ_CHAR( bstrData, pstrDataName.c_str() )

        #new
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Day_Entry_Num")):
            pTbldat.byDayEntryNum = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("OutSide_Able")):
            pTbldat.bOutSizeAble = READ_BOOL( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Info_Index")):
            pTbldat.dwInfoIndex = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("StageMinClearTime")):
            pTbldat.dwStateMinClearTime = READ_DWORD( bstrData )

        else:
            CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
            return False
    else:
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
        pTableData = sRANKBATTLE_TBLDAT
        if None == pTableData:
            #- yoshiki : To log system!
            Destroy()
            return False

        if False == pTableData.LoadFromBinary(serializer):
            del pTableData
            bLoop = False
            break

        #	printf("CRankBattleTable: pTableData->tblidx %d\n", pTableData->tblidx);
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
