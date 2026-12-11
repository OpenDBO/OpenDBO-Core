# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSContReward.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSContReward.cpp` (446 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSContReward import *  # noqa: F403 (it is fine)
from NtlTSLog import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from QuestRewardTable import *  # noqa: F403 (it is fine)
from QuestRewardSelectTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)

#
# Reward container


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_uiDesc( 0xffffffff ),
        m_tcNextLinkId( NTL_TS_TC_ID_INVALID ),
m_tcCancelLinkId( NTL_TS_TC_ID_INVALID )
    m_eRwdContType = eREWARD_CONTAINER_TYPE_QUEST
    m_uiLimitTime = 0xffffffff

    m_bUseTable = False
    m_bLoadTable = False

    m_uiRewardTblIdx = 0xffffffff
    m_uiRewardZenny = 0xffffffff
    m_uiRewardExp = 0xffffffff

    memset( m_asDefReward, 0xff, len(m_asDefReward) )
    memset( m_asSelReward, 0xff, len(m_asSelReward) )

def AttachNextLink(self, tcId) -> "bool":
    m_tcNextLinkId = tcId
    return True

def DetachNextLink(self) -> None:
    m_tcNextLinkId = NTL_TS_TC_ID_INVALID

def AttachCancelLink(self, tcId) -> "bool":
    m_tcCancelLinkId = tcId
    return True

def DetachCancelLink(self) -> None:
    m_tcCancelLinkId = NTL_TS_TC_ID_INVALID

def SetRewardContType(self, eRwdContType) -> None:
    m_eRwdContType = eRwdContType

def SetLimitTime(self, uiLimitTime) -> None:
    m_uiLimitTime = uiLimitTime

def SetDesc(self, uiDesc) -> None:
    m_uiDesc = uiDesc

def SetRewardZeny(self, uiRewardZenny) -> None:
    m_uiRewardZenny = uiRewardZenny
def SetRewardExp(self, uiRewardExp) -> None:
    m_uiRewardExp = uiRewardExp

def GetContRewardFinal(self, pTableContainer, byAvatarClass) -> None:
    GET_TRIGGER_ID = (m_pParent ? ( m_pParent.GetParent() ? (m_pParent.GetParent()).GetID() : 0 ) : 0)

    if IsUseTable() and not m_bLoadTable:
        m_bLoadTable = True

        memset(m_asDefReward, 0xff, len(m_asDefReward))
        memset(m_asSelReward, 0xff, len(m_asSelReward))

        if None == pTableContainer.GetQuestRewardTable():
            CNtlTSLog.Log("Can not find the reward table. [%d]", GET_TRIGGER_ID, TS_CODE_TRACE())
            return

        i = 0

        if m_eRwdContType == eREWARD_CONTAINER_TYPE_QUEST:
            LoadTable(pTableContainer)

            for i in range(0, MAX_DEFAULT_REWARD):
                if m_asDefReward[i].m_eType == eREWARD_TYPE_INVALID:
                    break

                if m_asDefReward[i].m_eType == eREWARD_TYPE_USE_SELECT_REWARD_TABLE:
                    idx = m_asDefReward[i].m_uiIdx
                    LoadRwdSelTable(True, i, idx, pTableContainer, byAvatarClass)

            if m_asSelReward[0].m_eType == eREWARD_TYPE_USE_SELECT_REWARD_TABLE:
                idx = m_asSelReward[0].m_uiIdx
                LoadRwdSelTable(False, 0, idx, pTableContainer, byAvatarClass)

def GetDefRewardInfo(self, nIdx) -> "sREWARD_INFO":
    return m_asDefReward[nIdx]

def GetSelRewardInfo(self, nIdx) -> "sREWARD_INFO":
    return m_asSelReward[nIdx]

def GetDefRewardInfo(self) -> "sREWARD_INFO":
    return m_asDefReward

def GetSelRewardInfo(self) -> "sREWARD_INFO":
    return m_asSelReward

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSCont.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "nextlnk" ):
        AttachNextLink(clProperty.GetValueAsInt( "nextlnk" ) )

    if clProperty.IsExist( "canclnk" ):
        AttachCancelLink(clProperty.GetValueAsInt( "canclnk" ) )

    if clProperty.IsExist( "rwdtype" ):
        SetRewardContType( clProperty.GetValueAsInt( "rwdtype" ) )

    if clProperty.IsExist( "ltime" ):
        SetLimitTime( clProperty.GetValueAsInt( "ltime" ) )

    if clProperty.IsExist( "desc" ):
        SetDesc( clProperty.GetValueAsInt( "desc" ) )

    if clProperty.IsExist( "usetbl" ):
        m_bUseTable = clProperty.GetValueAsBool( "usetbl" ) ? True : False

    if clProperty.IsExist( "rwdtbl" ):
        m_uiRewardTblIdx = clProperty.GetValueAsInt( "rwdtbl" )

    if not IsUseTable():
        i = 0
        stInfo: "sREWARD_INFO" = None

        # 기본 보상
        for i in range(0, 4):
            stInfo.m_eType = eREWARD_TYPE_INVALID
            stInfo.m_uiIdx = 0xffffffff
            stInfo.m_nValue = 0xffffffff

            sprintf_s( g_NtlTSString, "dtype%d", i )
            if clProperty.IsExist( g_NtlTSString ):
                stInfo.m_eType = clProperty.GetValueAsInt( g_NtlTSString )

            sprintf_s( g_NtlTSString, "didx%d", i )
            if clProperty.IsExist( g_NtlTSString ):
                stInfo.m_uiIdx = clProperty.GetValueAsInt( g_NtlTSString )

            sprintf_s( g_NtlTSString, "dval%d", i )
            if clProperty.IsExist( g_NtlTSString ):
                stInfo.m_nValue = clProperty.GetValueAsInt( g_NtlTSString )

            m_asDefReward[i] = stInfo

        # 선택 보상
        for i in range(0, 4):
            stInfo.m_eType = eREWARD_TYPE_INVALID
            stInfo.m_uiIdx = 0xffffffff
            stInfo.m_nValue = 0xffffffff

            sprintf_s( g_NtlTSString, "stype%d", i )
            if clProperty.IsExist( g_NtlTSString ):
                stInfo.m_eType = clProperty.GetValueAsInt( g_NtlTSString )

            sprintf_s( g_NtlTSString, "sidx%d", i )
            if clProperty.IsExist( g_NtlTSString ):
                stInfo.m_uiIdx = clProperty.GetValueAsInt( g_NtlTSString )

            sprintf_s( g_NtlTSString, "sval%d", i )
            if clProperty.IsExist( g_NtlTSString ):
                stInfo.m_nValue = clProperty.GetValueAsInt( g_NtlTSString )

            m_asSelReward[i] = stInfo

    if clProperty.IsExist( "rwdzeny" ):
        SetRewardZeny(clProperty.GetValueAsInt( "rwdzeny" ))
    if clProperty.IsExist( "rwdexp" ):
        SetRewardExp(clProperty.GetValueAsInt( "rwdexp" ))

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSCont.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetNextLinkID() )
    clProperty.m_defProperty["nextlnk"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetCancelLinkID() )
    clProperty.m_defProperty["canclnk"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetRewardContType() )
    clProperty.m_defProperty["rwdtype"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetLimitTime() )
    clProperty.m_defProperty["ltime"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetDesc() )
    clProperty.m_defProperty["desc"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", IsUseTable() ? 1 : 0 )
    clProperty.m_defProperty["usetbl"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetRewardTableIndex() )
    clProperty.m_defProperty["rwdtbl"] = g_NtlTSString

    if not IsUseTable():
        i: "int" = None
        stInfo: "sREWARD_INFO" = None
        szKey = [None] * 128  # was char[128]

        # 기본 보상
        for i in range(0, 4):
            memcpy( stInfo, m_asDefReward[i], len( sREWARD_INFO ) )

            if eREWARD_TYPE_INVALID != stInfo.m_eType:
                sprintf_s( szKey, "dtype%d", i )
                sprintf_s( g_NtlTSString, "%d", stInfo.m_eType )
                clProperty.m_defProperty[szKey] = g_NtlTSString

                sprintf_s( szKey, "didx%d", i )
                sprintf_s( g_NtlTSString, "%d", stInfo.m_uiIdx )
                clProperty.m_defProperty[szKey] = g_NtlTSString

                sprintf_s( szKey, "dval%d", i )
                sprintf_s( g_NtlTSString, "%d", stInfo.m_nValue )
                clProperty.m_defProperty[szKey] = g_NtlTSString

        # 선택 보상
        for i in range(0, 4):
            memcpy( stInfo, m_asSelReward[i], len( sREWARD_INFO ) )

            if eREWARD_TYPE_INVALID != stInfo.m_eType:
                sprintf_s( szKey, "stype%d", i )
                sprintf_s( g_NtlTSString, "%d", stInfo.m_eType )
                clProperty.m_defProperty[szKey] = g_NtlTSString

                sprintf_s( szKey, "sidx%d", i )
                sprintf_s( g_NtlTSString, "%d", stInfo.m_uiIdx )
                clProperty.m_defProperty[szKey] = g_NtlTSString

                sprintf_s( szKey, "sval%d", i )
                sprintf_s( g_NtlTSString, "%d", stInfo.m_nValue )
                clProperty.m_defProperty[szKey] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetRewardZeny() )
    clProperty.m_defProperty["rwdzeny"] = g_NtlTSString
    sprintf_s( g_NtlTSString, "%d", GetRewardExp() )
    clProperty.m_defProperty["rwdexp"] = g_NtlTSString

def LoadTable(self, pTableContainer) -> None:
    pTblData = pTableContainer.GetQuestRewardTable().FindData(GetRewardTableIndex())
    #CNtlTSLog::Log("LoadTable [%d] [%d]", GetRewardTableIndex(), GET_TRIGGER_ID, TS_CODE_TRACE());
    if None == pTblData:
        CNtlTSLog.Log("Can not find the reward table. [%d, %d]", GET_TRIGGER_ID, GetRewardTableIndex(), TS_CODE_TRACE())
        return

    SetRewardZeny(pTblData.dwDef_Reward_Zeny)
    SetRewardExp(pTblData.dwDef_Reward_EXP)

    i = 0

    for i in range(0, QUEST_REWARD_DEF_MAX_CNT):
        m_asDefReward[i].m_eType = pTblData.arsDefRwd[i].byRewardType == 255 ? eREWARD_TYPE_INVALID : pTblData.arsDefRwd[i].byRewardType
        m_asDefReward[i].m_uiIdx = pTblData.arsDefRwd[i].dwRewardIdx
        m_asDefReward[i].m_nValue = pTblData.arsDefRwd[i].dwRewardVal

    for i in range(0, QUEST_REWARD_SEL_MAX_CNT):
        m_asSelReward[i].m_eType = pTblData.arsSelRwd[i].byRewardType == 255 ? eREWARD_TYPE_INVALID : pTblData.arsSelRwd[i].byRewardType
        m_asSelReward[i].m_uiIdx = pTblData.arsSelRwd[i].dwRewardIdx
        m_asSelReward[i].m_nValue = pTblData.arsSelRwd[i].dwRewardVal

def LoadRwdSelTable(self, bDefineReward, i, tblidx, pTableContainer, byAvatarClass) -> None:
    byX = i

    selrwdtblData = pTableContainer.GetQuestRewardSelectTable().FindData(tblidx)
    if selrwdtblData:
        #CNtlTSLog::Log("CDboTSContReward::LoadRwdSelTable [%d][%d] [%d]", tblidx, (int)selrwdtblData->bySelect_Type, GET_TRIGGER_ID, TS_CODE_TRACE());

        for rewsel in range(0, DBO_MAX_COUNT_OF_QUEST_REWARD_SELECT):
            if selrwdtblData.aRewardSet[rewsel].byRewardType == INVALID_BYTE:
                break

            if byX == MAX_SELECTION_REWARD:
                return
            #	CNtlTSLog::Log("[%d][%d][%d] [%d]", selrwdtblData->aRewardSet[rewsel].dwRewardIdx, (int)byX, (int)selrwdtblData->bySelect_Type, GET_TRIGGER_ID, TS_CODE_TRACE());
            match selrwdtblData.aRewardSet[rewsel].byRewardType:
                case eREWARD_TYPE_NORMAL_ITEM:
                    pItemRewardSlTbldat = pTableContainer.GetItemTable().FindData(selrwdtblData.aRewardSet[rewsel].dwRewardIdx)
                    if not pItemRewardSlTbldat:
                        continue

                    if Dbo_CheckClass(byAvatarClass, pItemRewardSlTbldat.dwNeed_Class_Bit_Flag) == False:  #check class
                        continue

                    if bDefineReward:
                        m_asDefReward[byX].m_eType = selrwdtblData.aRewardSet[rewsel].byRewardType
                        m_asDefReward[byX].m_uiIdx = selrwdtblData.aRewardSet[rewsel].dwRewardIdx
                        m_asDefReward[byX].m_nValue = selrwdtblData.aRewardSet[rewsel].dwRewardVal
                    else:
                        m_asSelReward[byX].m_eType = selrwdtblData.aRewardSet[rewsel].byRewardType
                        m_asSelReward[byX].m_uiIdx = selrwdtblData.aRewardSet[rewsel].dwRewardIdx
                        m_asSelReward[byX].m_nValue = selrwdtblData.aRewardSet[rewsel].dwRewardVal
                break

                case eREWARD_TYPE_SKILL:
                    pSkillTbldat = pTableContainer.GetSkillTable().FindData(selrwdtblData.aRewardSet[rewsel].dwRewardIdx)
                    if not pSkillTbldat:
                        continue

                    if Dbo_CheckClass(byAvatarClass, pSkillTbldat.dwPC_Class_Bit_Flag) == False:  #check class
                        continue

                    if bDefineReward:
                        m_asDefReward[byX].m_eType = selrwdtblData.aRewardSet[rewsel].byRewardType
                        m_asDefReward[byX].m_uiIdx = selrwdtblData.aRewardSet[rewsel].dwRewardIdx
                        m_asDefReward[byX].m_nValue = selrwdtblData.aRewardSet[rewsel].dwRewardVal
                    else:
                        m_asSelReward[byX].m_eType = selrwdtblData.aRewardSet[rewsel].byRewardType
                        m_asSelReward[byX].m_uiIdx = selrwdtblData.aRewardSet[rewsel].dwRewardIdx
                        m_asSelReward[byX].m_nValue = selrwdtblData.aRewardSet[rewsel].dwRewardVal
                break

                case _:
                    CNtlTSLog.Log("Can not find the reward type. [%d] [%d]", selrwdtblData.aRewardSet[rewsel].byRewardType, GET_TRIGGER_ID, TS_CODE_TRACE())
                    break

            byX += 1
    else:
        CNtlTSLog.Log("Can not find the reward table. [%d] [%d]", tblidx, GET_TRIGGER_ID, TS_CODE_TRACE())
