# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/BudokaiTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/BudokaiTable.cpp` (1168 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	BudokaiTable.cpp
#
#	Begin		:	2008-04-20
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
from BudokaiTable import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)


BUDOKAI_TBLDAT_START = lambda textname: None
if 0 == wcscmp( pTbldat.wstrName.c_str(), textname):
    \

    BUDOKAI_TBLDAT_END = lambda : None
\
else:

    BUDOKAI_SET_TBLDAT_END = lambda : None
    { \
CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Invalid Value. (Field Name = %s)"), \ m_wszXmlFileName, pTbldat.wstrName.c_str() ); \
return False
\



# BYTE
BUDOKAI_TBLDAT_SET_BYTE = lambda  table_loc, valuename, maxvalue: None
if False == ReadByte( valuename, pTbldat.wstrValue[table_loc], maxvalue):
    \
{ \
CTable.CallErrorCallbackFunction( \ NTL_W("[File] : %s\n[Error] : Invalid Value. (Field Name = %s, Value = %s)"), \ m_wszXmlFileName, pTbldat.wstrName.c_str(), pTbldat.wstrValue[table_loc].c_str() ); \
return False
\

# DWORD
BUDOKAI_TBLDAT_SET_DWORD = lambda  table_loc, valuename, maxvalue: None
if False == ReadDWORD( valuename, pTbldat.wstrValue[table_loc], maxvalue):
    \
{ \
CTable.CallErrorCallbackFunction( \ NTL_W("[File] : %s\n[Error] : Invalid Value. (Field Name = %s, Value = %s)"), \ m_wszXmlFileName, pTbldat.wstrName.c_str(), pTbldat.wstrValue[table_loc].c_str() ); \
return False
\

# TBLIDX
BUDOKAI_TBLDAT_SET_TBLIDX = lambda  table_loc, valuename, maxvalue: None
if False == ReadTBLIDX( valuename, pTbldat.wstrValue[table_loc], maxvalue):
    \
{ \
CTable.CallErrorCallbackFunction( \ NTL_W("[File] : %s\n[Error] : Invalid Value. (Field Name = %s, Value = %s)"), \ m_wszXmlFileName, pTbldat.wstrName.c_str(), pTbldat.wstrValue[table_loc].c_str() ); \
return False
\


BUDOKAI_TBLDAT_SET_FLOAT = lambda  table_loc, valuename, maxvalue: None
if False == ReadFLOAT( valuename, pTbldat.wstrValue[table_loc], maxvalue):
    \
{ \
CTable.CallErrorCallbackFunction( \ NTL_W("[File] : %s\n[Error] : Invalid Value. (Field Name = %s, Value = %s)"), \ m_wszXmlFileName, pTbldat.wstrName.c_str(), pTbldat.wstrValue[table_loc].c_str() ); \
return False
\


BUDOKAI_TBLDAT_SET_STR = lambda  table_loc, valuename: None
if False == ReadSTR( valuename, BUDOKAI_MAX_TBLDAT_FILE_LENGTH, pTbldat.wstrValue[table_loc] ):
    \
{ \
CTable.CallErrorCallbackFunction( \ NTL_W("[File] : %s\n[Error] : Invalid Value. (Field Name = %s, Value = %s)"), \ m_wszXmlFileName, pTbldat.wstrName.c_str(), pTbldat.wstrValue[table_loc].c_str() ); \
return False
\


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
const WCHAR* CBudokaiTable.m_pwszSheetList[] =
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
    .memset( m_sBudokaiTblInfo, 0xff, len(m_sBudokaiTblInfo))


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
        pNewObj = sBUDOKAI_TBLDAT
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

    #----------------------------------
    # Junior

    # 시작 주기
    def BUDOKAI_TBLDAT_START(Junior_OpenTerm):
        def BUDOKAI_TBLDAT_SET_BYTE(byJiniorOpenTerm, arg1):
            def BUDOKAI_TBLDAT_END():

                # 요일
                def BUDOKAI_TBLDAT_START(Junior_OpenDayOfWeek):
                    def BUDOKAI_TBLDAT_SET_BYTE(byJiniorOpenDayOfWeek):
                        def BUDOKAI_TBLDAT_END():

                            # 시간
                            def BUDOKAI_TBLDAT_START(Junior_OpenHour):
                                def BUDOKAI_TBLDAT_SET_BYTE(byJiniorOpenHour):
                                    def BUDOKAI_TBLDAT_END():

                                        # 분
                                        def BUDOKAI_TBLDAT_START(Junior_OpenMinute):
                                            def BUDOKAI_TBLDAT_SET_BYTE(byJiniorOpenMinute):
                                                def BUDOKAI_TBLDAT_END():


                                                    #----------------------------------
                                                    # Adult

                                                    # 시작 주기
                                                    def BUDOKAI_TBLDAT_START(OpenTerm):
                                                        def BUDOKAI_TBLDAT_SET_BYTE(byOpenTerm, arg1):
                                                            def BUDOKAI_TBLDAT_END():

                                                                # 요일
                                                                def BUDOKAI_TBLDAT_START(OpenDayOfWeek):
                                                                    def BUDOKAI_TBLDAT_SET_BYTE(byOpenDayOfWeek):
                                                                        def BUDOKAI_TBLDAT_END():

                                                                            # 시간
                                                                            def BUDOKAI_TBLDAT_START(OpenHour):
                                                                                def BUDOKAI_TBLDAT_SET_BYTE(byOpenHour):
                                                                                    def BUDOKAI_TBLDAT_END():

                                                                                        # 분
                                                                                        def BUDOKAI_TBLDAT_START(OpenMinute):
                                                                                            def BUDOKAI_TBLDAT_SET_BYTE(byOpenMinute):
                                                                                                def BUDOKAI_TBLDAT_END():


                                                                                                    # level 제한
                                                                                                    def BUDOKAI_TBLDAT_START(Junior_Level_Min):
                                                                                                        def BUDOKAI_TBLDAT_SET_BYTE(byJuniorLevelMin):
                                                                                                            def BUDOKAI_TBLDAT_END():

                                                                                                                def BUDOKAI_TBLDAT_START(Junior_Level_Max):
                                                                                                                    def BUDOKAI_TBLDAT_SET_BYTE(byJuniorLevelMax):
                                                                                                                        def BUDOKAI_TBLDAT_END():

                                                                                                                            def BUDOKAI_TBLDAT_START(Adult_Level_Min):
                                                                                                                                def BUDOKAI_TBLDAT_SET_BYTE(byAdultLevelMin):
                                                                                                                                    def BUDOKAI_TBLDAT_END():

                                                                                                                                        def BUDOKAI_TBLDAT_START(Adult_Level_Max):
                                                                                                                                            def BUDOKAI_TBLDAT_SET_BYTE(byAdultLevelMax):
                                                                                                                                                def BUDOKAI_TBLDAT_END():


                                                                                                                                                    # 각 경기 사이의 term
                                                                                                                                                    def BUDOKAI_TBLDAT_START(MatchIntervalTime):
                                                                                                                                                        def BUDOKAI_TBLDAT_SET_DWORD(dwMatchIntervalTime, arg1):
                                                                                                                                                            def BUDOKAI_TBLDAT_END():

                                                                                                                                                                # 천하제일무도회 재시작(서버시작으로 인한)시 기본 대기 시간
                                                                                                                                                                def BUDOKAI_TBLDAT_START(Budokai_Restart_Delay_Time):
                                                                                                                                                                    def BUDOKAI_TBLDAT_SET_DWORD(dwBudokaiRestartDelayTime, arg1):
                                                                                                                                                                        def BUDOKAI_TBLDAT_END():

                                                                                                                                                                            # 각 step별 대기 시간
                                                                                                                                                                            def BUDOKAI_TBLDAT_START(OpenNoticeTime):
                                                                                                                                                                                def BUDOKAI_TBLDAT_SET_DWORD(dwOpenNoticeTime, arg1):
                                                                                                                                                                                    def BUDOKAI_TBLDAT_END():

                                                                                                                                                                                        def BUDOKAI_TBLDAT_START(DojoRecommendTime):
                                                                                                                                                                                            def BUDOKAI_TBLDAT_SET_DWORD(dwDojoRecommendTime, arg1):
                                                                                                                                                                                                def BUDOKAI_TBLDAT_END():

                                                                                                                                                                                                    def BUDOKAI_TBLDAT_START(RegisterTime):
                                                                                                                                                                                                        def BUDOKAI_TBLDAT_SET_DWORD(dwRegisterTime, arg1):
                                                                                                                                                                                                            def BUDOKAI_TBLDAT_END():

                                                                                                                                                                                                                def BUDOKAI_TBLDAT_START(MinorMatch_WaitTime):
                                                                                                                                                                                                                    def BUDOKAI_TBLDAT_SET_DWORD(dwMinorMatch_WaitTime, arg1):
                                                                                                                                                                                                                        def BUDOKAI_TBLDAT_END():

                                                                                                                                                                                                                            def BUDOKAI_TBLDAT_START(MajorMatch_WaitTime):
                                                                                                                                                                                                                                def BUDOKAI_TBLDAT_SET_DWORD(dwMajorMatch_WaitTime, arg1):
                                                                                                                                                                                                                                    def BUDOKAI_TBLDAT_END():

                                                                                                                                                                                                                                        def BUDOKAI_TBLDAT_START(FinalMatch_WaitTime):
                                                                                                                                                                                                                                            def BUDOKAI_TBLDAT_SET_DWORD(dwFinalMatch_WaitTime, arg1):
                                                                                                                                                                                                                                                def BUDOKAI_TBLDAT_END():

                                                                                                                                                                                                                                                    def BUDOKAI_TBLDAT_START(Budokai_End_Time):
                                                                                                                                                                                                                                                        def BUDOKAI_TBLDAT_SET_DWORD(dwBudokaiEndTime, arg1):
                                                                                                                                                                                                                                                            def BUDOKAI_TBLDAT_END():


                                                                                                                                                                                                                                                                # 각 step별 알람 시간
                                                                                                                                                                                                                                                                def BUDOKAI_TBLDAT_START(MinorMatch_Last_Alram):
                                                                                                                                                                                                                                                                    def BUDOKAI_TBLDAT_SET_DWORD(dwMinorMatch_AlramTime, arg1):
                                                                                                                                                                                                                                                                        def BUDOKAI_TBLDAT_END():

                                                                                                                                                                                                                                                                            def BUDOKAI_TBLDAT_START(MajorMatch_Last_Alram):
                                                                                                                                                                                                                                                                                def BUDOKAI_TBLDAT_SET_DWORD(dwMajorMatch_AlramTime, arg1):
                                                                                                                                                                                                                                                                                    def BUDOKAI_TBLDAT_END():

                                                                                                                                                                                                                                                                                        def BUDOKAI_TBLDAT_START(FinalMatch_Last_Alram):
                                                                                                                                                                                                                                                                                            def BUDOKAI_TBLDAT_SET_DWORD(dwFinalMatch_AlramTime, arg1):
                                                                                                                                                                                                                                                                                                def BUDOKAI_TBLDAT_END():


                                                                                                                                                                                                                                                                                                    # FinalMatch 관련
                                                                                                                                                                                                                                                                                                    def BUDOKAI_TBLDAT_START(FinalMatch_DirectionTime):
                                                                                                                                                                                                                                                                                                        def BUDOKAI_TBLDAT_SET_DWORD(dwFinalMatchDirectionTime, arg1):
                                                                                                                                                                                                                                                                                                            def BUDOKAI_TBLDAT_END():

                                                                                                                                                                                                                                                                                                                def BUDOKAI_TBLDAT_START(FinalMatch_AwardingTime):
                                                                                                                                                                                                                                                                                                                    def BUDOKAI_TBLDAT_SET_DWORD(dwAwardingTime, arg1):
                                                                                                                                                                                                                                                                                                                        def BUDOKAI_TBLDAT_END():

                                                                                                                                                                                                                                                                                                                            def BUDOKAI_TBLDAT_START(Tenkaichi_EndingWaitTime):
                                                                                                                                                                                                                                                                                                                                def BUDOKAI_TBLDAT_SET_DWORD(dwEndingWaitTime, arg1):
                                                                                                                                                                                                                                                                                                                                    def BUDOKAI_TBLDAT_END():


                                                                                                                                                                                                                                                                                                                                        # WorldMap Index
                                                                                                                                                                                                                                                                                                                                        def BUDOKAI_TBLDAT_START(MinorMatch_MapIndex):
                                                                                                                                                                                                                                                                                                                                            def BUDOKAI_TBLDAT_SET_TBLIDX(minorMatch, arg1):
                                                                                                                                                                                                                                                                                                                                                def BUDOKAI_TBLDAT_END():

                                                                                                                                                                                                                                                                                                                                                    def BUDOKAI_TBLDAT_START(MajorMatch_MapIndex):
                                                                                                                                                                                                                                                                                                                                                        def BUDOKAI_TBLDAT_SET_TBLIDX(majorMatch, arg1):
                                                                                                                                                                                                                                                                                                                                                            def BUDOKAI_TBLDAT_END():

                                                                                                                                                                                                                                                                                                                                                                def BUDOKAI_TBLDAT_START(FinalMatch_MapIndex):
                                                                                                                                                                                                                                                                                                                                                                    def BUDOKAI_TBLDAT_SET_TBLIDX(finalMatch, arg1):
                                                                                                                                                                                                                                                                                                                                                                        def BUDOKAI_TBLDAT_END():


                                                                                                                                                                                                                                                                                                                                                                            def BUDOKAI_TBLDAT_START(Party_MinorMatch_MapIndex):
                                                                                                                                                                                                                                                                                                                                                                                def BUDOKAI_TBLDAT_SET_TBLIDX(minorMatch, arg1):
                                                                                                                                                                                                                                                                                                                                                                                    def BUDOKAI_TBLDAT_END():

                                                                                                                                                                                                                                                                                                                                                                                        def BUDOKAI_TBLDAT_START(Party_MajorMatch_MapIndex):
                                                                                                                                                                                                                                                                                                                                                                                            def BUDOKAI_TBLDAT_SET_TBLIDX(majorMatch, arg1):
                                                                                                                                                                                                                                                                                                                                                                                                def BUDOKAI_TBLDAT_END():

                                                                                                                                                                                                                                                                                                                                                                                                    def BUDOKAI_TBLDAT_START(Party_FinalMatch_MapIndex):
                                                                                                                                                                                                                                                                                                                                                                                                        def BUDOKAI_TBLDAT_SET_TBLIDX(finalMatch, arg1):
                                                                                                                                                                                                                                                                                                                                                                                                            def BUDOKAI_TBLDAT_END():


                                                                                                                                                                                                                                                                                                                                                                                                                # 소식지
                                                                                                                                                                                                                                                                                                                                                                                                                def BUDOKAI_TBLDAT_START(Open_Notice):
                                                                                                                                                                                                                                                                                                                                                                                                                    def BUDOKAI_TBLDAT_SET_STR(wszOpenNotice):
                                                                                                                                                                                                                                                                                                                                                                                                                        def BUDOKAI_TBLDAT_END():

                                                                                                                                                                                                                                                                                                                                                                                                                            def BUDOKAI_TBLDAT_START(Dojo_Recommend):
                                                                                                                                                                                                                                                                                                                                                                                                                                def BUDOKAI_TBLDAT_SET_STR(wszDojoRecommend):
                                                                                                                                                                                                                                                                                                                                                                                                                                    def BUDOKAI_TBLDAT_END():

                                                                                                                                                                                                                                                                                                                                                                                                                                        def BUDOKAI_TBLDAT_START(Request):
                                                                                                                                                                                                                                                                                                                                                                                                                                            def BUDOKAI_TBLDAT_SET_STR(wszRequest):
                                                                                                                                                                                                                                                                                                                                                                                                                                                def BUDOKAI_TBLDAT_END():

                                                                                                                                                                                                                                                                                                                                                                                                                                                    def BUDOKAI_TBLDAT_START(NewsRandom_1):
                                                                                                                                                                                                                                                                                                                                                                                                                                                        def BUDOKAI_TBLDAT_SET_STR(awszNews):
                                                                                                                                                                                                                                                                                                                                                                                                                                                            def BUDOKAI_TBLDAT_END():

                                                                                                                                                                                                                                                                                                                                                                                                                                                                def BUDOKAI_TBLDAT_START(NewsRandom_2):
                                                                                                                                                                                                                                                                                                                                                                                                                                                                    def BUDOKAI_TBLDAT_SET_STR(awszNews):
                                                                                                                                                                                                                                                                                                                                                                                                                                                                        def BUDOKAI_TBLDAT_END():

                                                                                                                                                                                                                                                                                                                                                                                                                                                                            def BUDOKAI_TBLDAT_START(NewsRandom_3):
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                def BUDOKAI_TBLDAT_SET_STR(awszNews):
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    def BUDOKAI_TBLDAT_END():

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        def BUDOKAI_TBLDAT_START(NewsRandom_4):
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            def BUDOKAI_TBLDAT_SET_STR(awszNews):
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                def BUDOKAI_TBLDAT_END():

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    def BUDOKAI_TBLDAT_START(NewsRandom_5):
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        def BUDOKAI_TBLDAT_SET_STR(awszNews):
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            def BUDOKAI_TBLDAT_END():

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                def BUDOKAI_TBLDAT_START(Award):
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    def BUDOKAI_TBLDAT_SET_STR(wszAward):
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        def BUDOKAI_TBLDAT_END():


                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            # location
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            def BUDOKAI_TBLDAT_START(Awarding_Location_Team):
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                dwIdx = INVALID_DWORD
    if False == ReadDWORD( dwIdx, pTbldat.wstrValue[0], BUDOKAI_MAX_AWARDING_LOCATION_COUNT):
        CTable.CallErrorCallbackFunction( NTL_W("[File] : %s\n[Error] : Invalid Value. (Field Name = %s, Value = %s)"), m_wszXmlFileName, pTbldat.wstrName.c_str(), pTbldat.wstrValue[0].c_str() )
        return False

    def BUDOKAI_TBLDAT_SET_FLOAT(x, arg1):
        def BUDOKAI_TBLDAT_SET_FLOAT(y, arg1):
            def BUDOKAI_TBLDAT_SET_FLOAT(z, arg1):
                def BUDOKAI_TBLDAT_SET_FLOAT(x, arg1):
                    m_sBudokaiTblInfo.aAwardingLoc[dwIdx].vDir.y = 0.0
    def BUDOKAI_TBLDAT_SET_FLOAT(z, arg1):

        def BUDOKAI_TBLDAT_END():



            #---------------------------------------------------------------------------------------
            # Junior Reward

            # MinorMatch Individual Reward ---------------------------------------------------------
            def BUDOKAI_TBLDAT_START(Junior_Minormatch_Reward_Personal):
                def BUDOKAI_TBLDAT_SET_DWORD(dwKillCountPoint, arg1):
                    def BUDOKAI_TBLDAT_SET_DWORD(dwBaseMudosaPoint, arg1):
                        def BUDOKAI_TBLDAT_SET_DWORD(dwWinnerMudosaPoint, arg1):
                            def BUDOKAI_TBLDAT_SET_TBLIDX(winnerItem, arg1):
                                def BUDOKAI_TBLDAT_SET_BYTE(byWinerItemStackCount, arg1):
                                    def BUDOKAI_TBLDAT_SET_TBLIDX(loserItem, arg1):
                                        def BUDOKAI_TBLDAT_SET_BYTE(byLoserItemStackCount, arg1):
                                            def BUDOKAI_TBLDAT_END():

                                                # MinorMatch Team Reward ---------------------------------------------------------
                                                def BUDOKAI_TBLDAT_START(Junior_Minormatch_Reward_Party):
                                                    def BUDOKAI_TBLDAT_SET_DWORD(dwKillCountPoint, arg1):
                                                        def BUDOKAI_TBLDAT_SET_DWORD(dwBaseMudosaPoint, arg1):
                                                            def BUDOKAI_TBLDAT_SET_DWORD(dwWinnerMudosaPoint, arg1):
                                                                def BUDOKAI_TBLDAT_SET_TBLIDX(winnerItem, arg1):
                                                                    def BUDOKAI_TBLDAT_SET_BYTE(byWinerItemStackCount, arg1):
                                                                        def BUDOKAI_TBLDAT_SET_TBLIDX(loserItem, arg1):
                                                                            def BUDOKAI_TBLDAT_SET_BYTE(byLoserItemStackCount, arg1):
                                                                                def BUDOKAI_TBLDAT_END():


                                                                                    # Junior MajorMatch Individual Reward ---------------------------------------------------------
                                                                                    def BUDOKAI_TBLDAT_START(Junior_Major_Reward_Personal):
                                                                                        dwMatchDepth = INVALID_DWORD
    if False == ReadDWORD( dwMatchDepth, pTbldat.wstrValue[0], 32):
        CTable.CallErrorCallbackFunction( NTL_W("[File] : %s\n[Error] : Invalid Value. (Field Name = %s, Value = %s)"), m_wszXmlFileName, pTbldat.wstrName.c_str(), pTbldat.wstrValue[0].c_str() )
        return False

    eMatchDepth = INVALID_BUDOKAI_MATCH_DEPTH
    match dwMatchDepth:
        case 2:
            eMatchDepth = BUDOKAI_MATCH_DEPTH_2
            break
        case 4:
            eMatchDepth = BUDOKAI_MATCH_DEPTH_4
            break
        case 8:
            eMatchDepth = BUDOKAI_MATCH_DEPTH_8
            break
        case 16:
            eMatchDepth = BUDOKAI_MATCH_DEPTH_16
            break
        case 32:
            eMatchDepth = BUDOKAI_MATCH_DEPTH_32
            break
        case _:
            CTable.CallErrorCallbackFunction( NTL_W("[File] : %s\n[Error] : Invalid Value. (Field Name = %s, Value = %s)"), m_wszXmlFileName, pTbldat.wstrName.c_str(), pTbldat.wstrValue[0].c_str() )
        return False

    def BUDOKAI_TBLDAT_SET_DWORD(dwBaseMudosaPoint, arg1):
        def BUDOKAI_TBLDAT_SET_DWORD(dwWinnerMudosaPoint, arg1):
            def BUDOKAI_TBLDAT_SET_TBLIDX(winnerItem, arg1):
                def BUDOKAI_TBLDAT_SET_BYTE(byWinerItemStackCount, arg1):
                    def BUDOKAI_TBLDAT_SET_TBLIDX(loserItem, arg1):
                        def BUDOKAI_TBLDAT_SET_BYTE(byLoserItemStackCount, arg1):
                            def BUDOKAI_TBLDAT_END():

                                # Junior MajorMatch Team Reward ---------------------------------------------------------
                                def BUDOKAI_TBLDAT_START(Junior_Major_Reward_Party):
                                    dwMatchDepth = INVALID_DWORD
    if False == ReadDWORD( dwMatchDepth, pTbldat.wstrValue[0], 16):
        CTable.CallErrorCallbackFunction( NTL_W("[File] : %s\n[Error] : Invalid Value. (Field Name = %s, Value = %s)"), m_wszXmlFileName, pTbldat.wstrName.c_str(), pTbldat.wstrValue[0].c_str() )
        return False

    eMatchDepth = INVALID_BUDOKAI_MATCH_DEPTH
    match dwMatchDepth:
        case 2:
            eMatchDepth = BUDOKAI_MATCH_DEPTH_2
            break
        case 4:
            eMatchDepth = BUDOKAI_MATCH_DEPTH_4
            break
        case 8:
            eMatchDepth = BUDOKAI_MATCH_DEPTH_8
            break
        case 16:
            eMatchDepth = BUDOKAI_MATCH_DEPTH_16
            break
        case _:
            CTable.CallErrorCallbackFunction( NTL_W("[File] : %s\n[Error] : Invalid Value. (Field Name = %s, Value = %s)"), m_wszXmlFileName, pTbldat.wstrName.c_str(), pTbldat.wstrValue[0].c_str() )
        return False

    def BUDOKAI_TBLDAT_SET_DWORD(dwBaseMudosaPoint, arg1):
        def BUDOKAI_TBLDAT_SET_DWORD(dwWinnerMudosaPoint, arg1):
            def BUDOKAI_TBLDAT_SET_TBLIDX(winnerItem, arg1):
                def BUDOKAI_TBLDAT_SET_BYTE(byWinerItemStackCount, arg1):
                    def BUDOKAI_TBLDAT_SET_TBLIDX(loserItem, arg1):
                        def BUDOKAI_TBLDAT_SET_BYTE(byLoserItemStackCount, arg1):
                            def BUDOKAI_TBLDAT_END():

                                # Awarding Individual Reward
                                def BUDOKAI_TBLDAT_START(Junior_Awarding_Reward_Personal):
                                    def BUDOKAI_TBLDAT_SET_DWORD(dwMudosaPoint, arg1):
                                        def BUDOKAI_TBLDAT_SET_TBLIDX(itemTblidx, arg1):
                                            def BUDOKAI_TBLDAT_SET_BYTE(byStackCount, arg1):
                                                def BUDOKAI_TBLDAT_SET_DWORD(dwMudosaPoint, arg1):
                                                    def BUDOKAI_TBLDAT_SET_TBLIDX(itemTblidx, arg1):
                                                        def BUDOKAI_TBLDAT_SET_BYTE(byStackCount, arg1):
                                                            def BUDOKAI_TBLDAT_SET_DWORD(dwMudosaPoint, arg1):
                                                                def BUDOKAI_TBLDAT_SET_TBLIDX(itemTblidx, arg1):
                                                                    def BUDOKAI_TBLDAT_SET_BYTE(byStackCount, arg1):
                                                                        def BUDOKAI_TBLDAT_END():

                                                                            # Awarding Team Reward
                                                                            def BUDOKAI_TBLDAT_START(Junior_Awarding_Reward_Party):
                                                                                def BUDOKAI_TBLDAT_SET_DWORD(dwMudosaPoint, arg1):
                                                                                    def BUDOKAI_TBLDAT_SET_TBLIDX(itemTblidx, arg1):
                                                                                        def BUDOKAI_TBLDAT_SET_BYTE(byStackCount, arg1):
                                                                                            def BUDOKAI_TBLDAT_SET_DWORD(dwMudosaPoint, arg1):
                                                                                                def BUDOKAI_TBLDAT_SET_TBLIDX(itemTblidx, arg1):
                                                                                                    def BUDOKAI_TBLDAT_SET_BYTE(byStackCount, arg1):
                                                                                                        def BUDOKAI_TBLDAT_SET_DWORD(dwMudosaPoint, arg1):
                                                                                                            def BUDOKAI_TBLDAT_SET_TBLIDX(itemTblidx, arg1):
                                                                                                                def BUDOKAI_TBLDAT_SET_BYTE(byStackCount, arg1):
                                                                                                                    def BUDOKAI_TBLDAT_END():


                                                                                                                        #---------------------------------------------------------------------------------------
                                                                                                                        # Adult Reward

                                                                                                                        # MinorMatch Individual Reward ---------------------------------------------------------
                                                                                                                        def BUDOKAI_TBLDAT_START(Minormatch_Reward_Personal):
                                                                                                                            def BUDOKAI_TBLDAT_SET_DWORD(dwKillCountPoint, arg1):
                                                                                                                                def BUDOKAI_TBLDAT_SET_DWORD(dwBaseMudosaPoint, arg1):
                                                                                                                                    def BUDOKAI_TBLDAT_SET_DWORD(dwWinnerMudosaPoint, arg1):
                                                                                                                                        def BUDOKAI_TBLDAT_SET_TBLIDX(winnerItem, arg1):
                                                                                                                                            def BUDOKAI_TBLDAT_SET_BYTE(byWinerItemStackCount, arg1):
                                                                                                                                                def BUDOKAI_TBLDAT_SET_TBLIDX(loserItem, arg1):
                                                                                                                                                    def BUDOKAI_TBLDAT_SET_BYTE(byLoserItemStackCount, arg1):
                                                                                                                                                        def BUDOKAI_TBLDAT_END():

                                                                                                                                                            # MinorMatch Team Reward ---------------------------------------------------------
                                                                                                                                                            def BUDOKAI_TBLDAT_START(Minormatch_Reward_Party):
                                                                                                                                                                def BUDOKAI_TBLDAT_SET_DWORD(dwKillCountPoint, arg1):
                                                                                                                                                                    def BUDOKAI_TBLDAT_SET_DWORD(dwBaseMudosaPoint, arg1):
                                                                                                                                                                        def BUDOKAI_TBLDAT_SET_DWORD(dwWinnerMudosaPoint, arg1):
                                                                                                                                                                            def BUDOKAI_TBLDAT_SET_TBLIDX(winnerItem, arg1):
                                                                                                                                                                                def BUDOKAI_TBLDAT_SET_BYTE(byWinerItemStackCount, arg1):
                                                                                                                                                                                    def BUDOKAI_TBLDAT_SET_TBLIDX(loserItem, arg1):
                                                                                                                                                                                        def BUDOKAI_TBLDAT_SET_BYTE(byLoserItemStackCount, arg1):
                                                                                                                                                                                            def BUDOKAI_TBLDAT_END():


                                                                                                                                                                                                # MajorMatch Individual Reward ---------------------------------------------------------
                                                                                                                                                                                                def BUDOKAI_TBLDAT_START(Major_Reward_Personal):
                                                                                                                                                                                                    dwMatchDepth = INVALID_DWORD
    if False == ReadDWORD( dwMatchDepth, pTbldat.wstrValue[0], 32 ):
        CTable.CallErrorCallbackFunction( NTL_W("[File] : %s\n[Error] : Invalid Value. (Field Name = %s, Value = %s)"), m_wszXmlFileName, pTbldat.wstrName.c_str(), pTbldat.wstrValue[0].c_str() )
        return False

    eMatchDepth = INVALID_BUDOKAI_MATCH_DEPTH
    match dwMatchDepth:
        case 2:
            eMatchDepth = BUDOKAI_MATCH_DEPTH_2
            break
        case 4:
            eMatchDepth = BUDOKAI_MATCH_DEPTH_4
            break
        case 8:
            eMatchDepth = BUDOKAI_MATCH_DEPTH_8
            break
        case 16:
            eMatchDepth = BUDOKAI_MATCH_DEPTH_16
            break
        case 32:
            eMatchDepth = BUDOKAI_MATCH_DEPTH_32
            break
        case _:
            CTable.CallErrorCallbackFunction( NTL_W("[File] : %s\n[Error] : Invalid Value. (Field Name = %s, Value = %s)"), m_wszXmlFileName, pTbldat.wstrName.c_str(), pTbldat.wstrValue[0].c_str() )
        return False

    def BUDOKAI_TBLDAT_SET_DWORD(dwBaseMudosaPoint, arg1):
        def BUDOKAI_TBLDAT_SET_DWORD(dwWinnerMudosaPoint, arg1):
            def BUDOKAI_TBLDAT_SET_TBLIDX(winnerItem, arg1):
                def BUDOKAI_TBLDAT_SET_BYTE(byWinerItemStackCount, arg1):
                    def BUDOKAI_TBLDAT_SET_TBLIDX(loserItem, arg1):
                        def BUDOKAI_TBLDAT_SET_BYTE(byLoserItemStackCount, arg1):
                            def BUDOKAI_TBLDAT_END():

                                # MajorMatch Team Reward ---------------------------------------------------------
                                def BUDOKAI_TBLDAT_START(Major_Reward_Party):
                                    dwMatchDepth = INVALID_DWORD
    if False == ReadDWORD( dwMatchDepth, pTbldat.wstrValue[0], 16):
        CTable.CallErrorCallbackFunction( NTL_W("[File] : %s\n[Error] : Invalid Value. (Field Name = %s, Value = %s)"), m_wszXmlFileName, pTbldat.wstrName.c_str(), pTbldat.wstrValue[0].c_str() )
        return False

    eMatchDepth = INVALID_BUDOKAI_MATCH_DEPTH
    match dwMatchDepth:
        case 2:
            eMatchDepth = BUDOKAI_MATCH_DEPTH_2
            break
        case 4:
            eMatchDepth = BUDOKAI_MATCH_DEPTH_4
            break
        case 8:
            eMatchDepth = BUDOKAI_MATCH_DEPTH_8
            break
        case 16:
            eMatchDepth = BUDOKAI_MATCH_DEPTH_16
            break
        case _:
            CTable.CallErrorCallbackFunction( NTL_W("[File] : %s\n[Error] : Invalid Value. (Field Name = %s, Value = %s)"), m_wszXmlFileName, pTbldat.wstrName.c_str(), pTbldat.wstrValue[0].c_str() )
        return False

    def BUDOKAI_TBLDAT_SET_DWORD(dwBaseMudosaPoint, arg1):
        def BUDOKAI_TBLDAT_SET_DWORD(dwWinnerMudosaPoint, arg1):
            def BUDOKAI_TBLDAT_SET_TBLIDX(winnerItem, arg1):
                def BUDOKAI_TBLDAT_SET_BYTE(byWinerItemStackCount, arg1):
                    def BUDOKAI_TBLDAT_SET_TBLIDX(loserItem, arg1):
                        def BUDOKAI_TBLDAT_SET_BYTE(byLoserItemStackCount, arg1):
                            def BUDOKAI_TBLDAT_END():

                                # Awarding Individual Reward
                                def BUDOKAI_TBLDAT_START(Awarding_Reward_Personal):
                                    def BUDOKAI_TBLDAT_SET_DWORD(dwMudosaPoint, arg1):
                                        def BUDOKAI_TBLDAT_SET_TBLIDX(itemTblidx, arg1):
                                            def BUDOKAI_TBLDAT_SET_BYTE(byStackCount, arg1):
                                                def BUDOKAI_TBLDAT_SET_DWORD(dwMudosaPoint, arg1):
                                                    def BUDOKAI_TBLDAT_SET_TBLIDX(itemTblidx, arg1):
                                                        def BUDOKAI_TBLDAT_SET_BYTE(byStackCount, arg1):
                                                            def BUDOKAI_TBLDAT_SET_DWORD(dwMudosaPoint, arg1):
                                                                def BUDOKAI_TBLDAT_SET_TBLIDX(itemTblidx, arg1):
                                                                    def BUDOKAI_TBLDAT_SET_BYTE(byStackCount, arg1):
                                                                        def BUDOKAI_TBLDAT_END():

                                                                            # Awarding Team Reward
                                                                            def BUDOKAI_TBLDAT_START(Awarding_Reward_Party):
                                                                                def BUDOKAI_TBLDAT_SET_DWORD(dwMudosaPoint, arg1):
                                                                                    def BUDOKAI_TBLDAT_SET_TBLIDX(itemTblidx, arg1):
                                                                                        def BUDOKAI_TBLDAT_SET_BYTE(byStackCount, arg1):
                                                                                            def BUDOKAI_TBLDAT_SET_DWORD(dwMudosaPoint, arg1):
                                                                                                def BUDOKAI_TBLDAT_SET_TBLIDX(itemTblidx, arg1):
                                                                                                    def BUDOKAI_TBLDAT_SET_BYTE(byStackCount, arg1):
                                                                                                        def BUDOKAI_TBLDAT_SET_DWORD(dwMudosaPoint, arg1):
                                                                                                            def BUDOKAI_TBLDAT_SET_TBLIDX(itemTblidx, arg1):
                                                                                                                def BUDOKAI_TBLDAT_SET_BYTE(byStackCount, arg1):
                                                                                                                    def BUDOKAI_TBLDAT_END():


                                                                                                                        # Major Match Player Location
                                                                                                                        def BUDOKAI_TBLDAT_START(Major_Location):
                                                                                                                            dwIdx = INVALID_DWORD
    if False == ReadDWORD( dwIdx, pTbldat.wstrValue[0], BUDOKAI_MAX_MAJOR_LOCATION_COUNT):
        CTable.CallErrorCallbackFunction( NTL_W("[File] : %s\n[Error] : Invalid Value. (Field Name = %s, Value = %s)"), m_wszXmlFileName, pTbldat.wstrName.c_str(), pTbldat.wstrValue[0].c_str() )
        return False

    def BUDOKAI_TBLDAT_SET_FLOAT(x, arg1):
        def BUDOKAI_TBLDAT_SET_FLOAT(y, arg1):
            def BUDOKAI_TBLDAT_SET_FLOAT(z, arg1):
                def BUDOKAI_TBLDAT_SET_FLOAT(x, arg1):
                    m_sBudokaiTblInfo.aMajorLoc[dwIdx].vDir.y = 0.0
    def BUDOKAI_TBLDAT_SET_FLOAT(z, arg1):

        def BUDOKAI_TBLDAT_END():


            # Major Match Player Location
            def BUDOKAI_TBLDAT_START(Final_Location):
                dwIdx = INVALID_DWORD
    if False == ReadDWORD( dwIdx, pTbldat.wstrValue[0], BUDOKAI_MAX_FINAL_LOCATION_COUNT):
        CTable.CallErrorCallbackFunction( NTL_W("[File] : %s\n[Error] : Invalid Value. (Field Name = %s, Value = %s)"), m_wszXmlFileName, pTbldat.wstrName.c_str(), pTbldat.wstrValue[0].c_str() )
        return False

    def BUDOKAI_TBLDAT_SET_FLOAT(x, arg1):
        def BUDOKAI_TBLDAT_SET_FLOAT(y, arg1):
            def BUDOKAI_TBLDAT_SET_FLOAT(z, arg1):
                def BUDOKAI_TBLDAT_SET_FLOAT(x, arg1):
                    m_sBudokaiTblInfo.aFinalLoc[dwIdx].vDir.y = 0.0
    def BUDOKAI_TBLDAT_SET_FLOAT(z, arg1):

        def BUDOKAI_TBLDAT_END():


            # end -----------------------------------------------------------------------
            def BUDOKAI_SET_TBLDAT_END():


                #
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
            READ_STR( pTbldat.wstrName, bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Value1")):
            READ_STR( pTbldat.wstrValue[0], bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Value2")):
            READ_STR( pTbldat.wstrValue[1], bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Value3")):
            READ_STR( pTbldat.wstrValue[2], bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Value4")):
            READ_STR( pTbldat.wstrValue[3], bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Value5")):
            READ_STR( pTbldat.wstrValue[4], bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Value6")):
            READ_STR( pTbldat.wstrValue[5], bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Value7")):
            READ_STR( pTbldat.wstrValue[6], bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Value8")):
            READ_STR( pTbldat.wstrValue[7], bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Value9")):
            READ_STR( pTbldat.wstrValue[8], bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Value10")):
            READ_STR( pTbldat.wstrValue[9], bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Note")):
            pass  # TODO(snake): port the rest of this
            #			READ_STR( pTbldat->wstrNote, bstrData);	// 메모리에 로드하지 않는다.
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

    while 0 < serializer.GetDataSize():
        pTbldat = sBUDOKAI_TBLDAT
        if None == pTbldat:
            #- yoshiki : To log system!
            Destroy()
            return False

        # tblidx
        if serializer.GetDataSize() < len(TBLIDX):
            del pTbldat
            Destroy()
            return False

        serializer >> pTbldat.tblidx

        # name
        if False == GetBinaryText(pTbldat.wstrName, serializer):
            del pTbldat
            Destroy()
            return False

        # value
        if False == GetBinaryText( pTbldat.wstrValue[0], serializer):
            del pTbldat
            Destroy()
            return False

        if False == GetBinaryText( pTbldat.wstrValue[1], serializer):
            del pTbldat
            Destroy()
            return False

        if False == GetBinaryText( pTbldat.wstrValue[2], serializer):
            del pTbldat
            Destroy()
            return False

        if False == GetBinaryText( pTbldat.wstrValue[3], serializer):
            del pTbldat
            Destroy()
            return False

        if False == GetBinaryText( pTbldat.wstrValue[4], serializer):
            del pTbldat
            Destroy()
            return False

        if False == GetBinaryText( pTbldat.wstrValue[5], serializer):
            del pTbldat
            Destroy()
            return False

        if False == GetBinaryText( pTbldat.wstrValue[6], serializer):
            del pTbldat
            Destroy()
            return False

        if False == GetBinaryText( pTbldat.wstrValue[7], serializer):
            del pTbldat
            Destroy()
            return False

        if False == GetBinaryText( pTbldat.wstrValue[8], serializer):
            del pTbldat
            Destroy()
            return False

        if False == GetBinaryText( pTbldat.wstrValue[9], serializer):
            del pTbldat
            Destroy()
            return False

        AddTable(pTbldat, bReload, bUpdate)



    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SaveToBinary(self, serializer) -> "bool":
    serializer.Refresh()

    # sBUDOKAI_TBLINFO
    #	serializer.In( &m_sBudokaiTblInfo, sizeof(m_sBudokaiTblInfo));

    byMargin = 1
    serializer << byMargin

    # sBUDOKAI_TBLDAT
    iter: "TABLE.iterator" = None
    while True:  # was: for(iter = Begin() ; End() != iter ; iter++)  TODO(snake): figure out what this loop does
        pTableData = (iter.second)

        # tblidx
        serializer << pTableData.tblidx

        # name
        serializer << ((pTableData.wstrName).size())
        serializer.In((pTableData.wstrName).c_str(), ((pTableData.wstrName).size() * len(WCHAR)))

        # value
        serializer << ((pTableData.wstrValue[0]).size())
        serializer.In((pTableData.wstrValue[0]).c_str(), ((pTableData.wstrValue[0]).size() * len(WCHAR)))

        serializer << ((pTableData.wstrValue[1]).size())
        serializer.In((pTableData.wstrValue[1]).c_str(), ((pTableData.wstrValue[1]).size() * len(WCHAR)))

        serializer << ((pTableData.wstrValue[2]).size())
        serializer.In((pTableData.wstrValue[2]).c_str(), ((pTableData.wstrValue[2]).size() * len(WCHAR)))

        serializer << ((pTableData.wstrValue[3]).size())
        serializer.In((pTableData.wstrValue[3]).c_str(), ((pTableData.wstrValue[3]).size() * len(WCHAR)))

        serializer << ((pTableData.wstrValue[4]).size())
        serializer.In((pTableData.wstrValue[4]).c_str(), ((pTableData.wstrValue[4]).size() * len(WCHAR)))

        serializer << ((pTableData.wstrValue[5]).size())
        serializer.In((pTableData.wstrValue[5]).c_str(), ((pTableData.wstrValue[5]).size() * len(WCHAR)))

        serializer << ((pTableData.wstrValue[6]).size())
        serializer.In((pTableData.wstrValue[6]).c_str(), ((pTableData.wstrValue[6]).size() * len(WCHAR)))

        serializer << ((pTableData.wstrValue[7]).size())
        serializer.In((pTableData.wstrValue[7]).c_str(), ((pTableData.wstrValue[7]).size() * len(WCHAR)))

        serializer << ((pTableData.wstrValue[8]).size())
        serializer.In((pTableData.wstrValue[8]).c_str(), ((pTableData.wstrValue[8]).size() * len(WCHAR)))

        serializer << ((pTableData.wstrValue[9]).size())
        serializer.In((pTableData.wstrValue[9]).c_str(), ((pTableData.wstrValue[9]).size() * len(WCHAR)))

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def ReadByte(self, rDest, wstrValue, byMaxValue) -> "bool":
    nTemp = INVALID_BYTE

    if 0 != wstrValue.size():
        nTemp = _wtoi64(wstrValue.c_str())

    if 0 > nTemp or byMaxValue < nTemp:
        rDest = INVALID_BYTE
        return False

    rDest = nTemp
    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def ReadDWORD(self, rDest, wstrValue, dwMaxValue) -> "bool":
    nTemp = INVALID_DWORD
    if 0 != wstrValue.size():
        nTemp = _wtoi64(wstrValue.c_str())

    if dwMaxValue < nTemp:
        rDest = INVALID_DWORD
        return False

    rDest = nTemp

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def ReadTBLIDX(self, rDest, wstrValue, dwMaxTblidx) -> "bool":
    nTemp = INVALID_TBLIDX
    if 0 != wstrValue.size():
        nTemp = _wtoi64(wstrValue.c_str())

    if dwMaxTblidx < nTemp:
        rDest = INVALID_TBLIDX

        return False

    rDest = nTemp

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def ReadFLOAT(self, rDest, wstrValue, fMaxValue) -> "bool":
    fTemp = INVALID_FLOAT

    if 0 != wstrValue.size():
        fTemp = _wtof(wstrValue.c_str())

    if fMaxValue < fTemp:
        rDest = INVALID_FLOAT
        return False

    rDest = fTemp

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def ReadSTR(self, pDest, dwDestLength, wstrSrc) -> "bool":
    # #ifdef _DEVEL  (preprocessor? i barely know her)
    if False != IsBadWritePtr( pDest, len(WCHAR) * dwDestLength):
        # #else
        if None == pDest:
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            #- yoshiki : To log system!
            return False

    if wstrSrc.c_str()[0] != NTL_W('@'):
        if dwDestLength < (wstrSrc.length() + 1):
            if None != m_pfnErrorCallback:
                CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : The string[%s]'s length[%u] is bigger than the max. length[%u]"), m_wszXmlFileName, wstrSrc.c_str(), wstrSrc.length(), dwDestLength - 1)

            return False
        else:
            wcscpy_s( pDest, dwDestLength, wstrSrc.c_str())
    else:
        pDest[0] = NTL_W('\0')

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetBinaryText(self, wstrValue, serializer) -> "bool":
    # text length
    wTextLength = 0
    if serializer.GetDataSize() < len(WORD):
        return False

    serializer >> wTextLength
    # value
    if serializer.GetDataSize() < (wTextLength * len(WCHAR)):
        return False

    pwszText = WCHAR[wTextLength + 1]
    if None == pwszText:
        return False

    serializer.Out(pwszText, wTextLength * len(WCHAR))
    pwszText[wTextLength] = NTL_W('\0')

    wstrValue = pwszText

    del pwszText

    return True
