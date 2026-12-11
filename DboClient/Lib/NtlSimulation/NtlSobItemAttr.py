# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobItemAttr.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobItemAttr.cpp` (220 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)

# shared
from ItemTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)


ITEM_TIMELIMIT_NOTIFY_BEGINTIME = 3600.0 // 1시간.
ITEM_TIMELIMIT_NOTIFY_INTERVALTIME = 600.0 // 10분.

def DEFINITION_MEMORY_POOL(arg0):

    def IsContainerItem(self) -> "RwBool":
        if m_pItemTbl:
            if m_pItemTbl.byItem_Type == ITEM_TYPE_BAG or m_pItemTbl.byItem_Type == ITEM_TYPE_SCOUTER or m_pItemTbl.byItem_Type == ITEM_TYPE_WAREHOUSE or m_pItemTbl.byItem_Type == ITEM_TYPE_NETPYSTORE:
                return True


        return False

def GetChildSlotSize(self) -> "RwInt32":
    NTL_FUNCTION("CNtlSobItemAttr::GetBagSlotSize")

    if m_pItemTbl:
        NTL_RETURN(m_pItemTbl.byBag_Size)

    NTL_RETURN( 0 )

def IsBagItem(self) -> "RwBool":
    if m_pItemTbl:
        if m_pItemTbl.byItem_Type == ITEM_TYPE_BAG:
            return True

    return False

def IsEquipItem(self) -> "RwBool":
    if m_pItemTbl:
        if EQUIP_TYPE_FIRST <= m_pItemTbl.byEquip_Type and EQUIP_TYPE_LAST >= m_pItemTbl.byEquip_Type:
            return True
        else:
            return False

    return False

def IsScouterItem(self) -> "RwBool":
    if m_pItemTbl:
        if m_pItemTbl.byItem_Type == ITEM_TYPE_SCOUTER:
            return True

    return False

def GetTblIdx(self) -> "RwUInt32":
    if m_pItemTbl:
        return m_pItemTbl.tblidx

    return INVALID_TBLIDX

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobCreate:
        pSobItemCreate = SNtlEventSobItemCreate(pMsg.pData)
        pItemTbl = API_GetTableContainer().GetItemTable()

        if not pSobItemCreate.bNeedToIdentify:
            m_pItemTbl = sITEM_TBLDAT( pItemTbl.FindData(pSobItemCreate.uiItemTblId) )
            NTL_ASSERT(pItemTbl, "CNtlSobItemAttr::HandleEvents is table id invalid(" << pSobItemCreate.uiItemTblId << ")" )
            if not m_pItemTbl:
                return

            m_byStackNum = pSobItemCreate.byStackCount
            m_byRank = pSobItemCreate.byRank
            m_byGrade = pSobItemCreate.byGrade
            m_byDur = pSobItemCreate.byDur
            m_byMaxDur = m_pItemTbl.byDurability
            memcpy(m_sOptionSet, pSobItemCreate.sOptionSet, len(sITEM_OPTION_SET))
            m_ucBattleAttribute = pSobItemCreate.byBattleAttribute
            m_ucRestrictState = pSobItemCreate.byRestrictState
            m_ucDurationType = pSobItemCreate.byDurationType
            if m_ucDurationType:
                m_StartTime = pSobItemCreate.StartTime
                m_EndTime = pSobItemCreate.EndTime
                m_RemainTime = m_EndTime - GetNtlSLGlobal().GetServerTime()
                if m_RemainTime < 0:
                    m_RemainTime = 0
                    m_fRemainTimeBelowPeriod = 0.0
                    m_fNotifyTime = 0.0

            if pSobItemCreate.wszMaker:
                m_wstrMaker = pSobItemCreate.wszMaker

            NTL_ASSERT(m_byMaxDur, " CNtlSobItemAttr::HandleEvents => max dur value is 0 ( " << m_pItemTbl.tblidx << ")" )
        m_bNeedToIdentify = pSobItemCreate.bNeedToIdentify
    elif pMsg.Id == g_EventSobItemUpdate:
        pSobItemUpdate = SNtlEventSobItemUpdate(pMsg.pData)
        pItemTbl = API_GetTableContainer().GetItemTable()

        if not pSobItemUpdate.bNeedToIdentify:
            m_pItemTbl = sITEM_TBLDAT( pItemTbl.FindData(pSobItemUpdate.uiItemTblId) )
            NTL_ASSERT( m_pItemTbl, "CNtlSobItemAttr::HandleEvents is table id invalid(" << pSobItemUpdate.uiItemTblId << ")" )
            m_byStackNum = pSobItemUpdate.byStackCount
            m_byRank = pSobItemUpdate.byRank
            m_byGrade = pSobItemUpdate.byGrade
            m_byDur = pSobItemUpdate.byDur
            m_byMaxDur = m_pItemTbl.byDurability
            memcpy(m_sOptionSet, pSobItemUpdate.sOptionSet, len(sITEM_OPTION_SET))
            m_ucBattleAttribute = pSobItemUpdate.byBattleAttribute
            m_ucRestrictState = pSobItemUpdate.byRestrictState
            m_ucDurationType = pSobItemUpdate.byDurationType
            m_StartTime = pSobItemUpdate.StartTime
            m_EndTime = pSobItemUpdate.EndTime
            if m_ucDurationType:
                m_StartTime = pSobItemUpdate.StartTime
                m_EndTime = pSobItemUpdate.EndTime
                m_RemainTime = m_EndTime - GetNtlSLGlobal().GetServerTime()
                if m_RemainTime < 0:
                    m_RemainTime = 0
                    m_fRemainTimeBelowPeriod = 0.0
                    m_fNotifyTime = 0.0

            if pSobItemUpdate.wszMaker:
                m_wstrMaker = pSobItemUpdate.wszMaker

            NTL_ASSERT(m_byMaxDur, " CNtlSobItemAttr::HandleEvents => max dur value is 0 ( " << m_pItemTbl.tblidx << ")" )
        m_bNeedToIdentify = pSobItemUpdate.bNeedToIdentify

def Update(self, fElapsedTime) -> None:
    if m_ucDurationType:
        if m_RemainTime > 0:
            m_fRemainTimeBelowPeriod += fElapsedTime
            if m_fRemainTimeBelowPeriod > 1.0:
                nRemainTimeAbovePeriod = m_fRemainTimeBelowPeriod
                m_RemainTime -= nRemainTimeAbovePeriod
                m_fRemainTimeBelowPeriod -= nRemainTimeAbovePeriod

            # 사용기간 만료
            if m_RemainTime < 0:
                m_RemainTime = 0
                m_fRemainTimeBelowPeriod = 0.0
                m_fNotifyTime = 0.0

                # 패킷에서 처리.
                #CTextTable* pItemTextTable = API_GetTableContainer()->GetTextAllTable()->GetItemTbl();
                #CNtlSLEventGenerator::FormatSysMsg( INVALID_SERIAL_ID, DST_COMMERCIAL_MB_UPDATE_TERM_LIMETED_ITEM_MSG, FALSE, pItemTextTable->GetText( m_pItemTbl->Name ).c_str() );
            # 사용기간 만료 알림
            elif m_RemainTime < ITEM_TIMELIMIT_NOTIFY_BEGINTIME:
                if m_fNotifyTime > 0.0:
                    m_fNotifyTime -= fElapsedTime
                else:
                    pItemTextTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()
                    CNtlSLEventGenerator.FormatSysMsg( INVALID_SERIAL_ID, "DST_COMMERCIAL_TERM_LIMITED_ITEM_WARNING_MSG", False, pItemTextTable.GetText( m_pItemTbl.Name ).c_str() )

                    m_fNotifyTime = ITEM_TIMELIMIT_NOTIFY_INTERVALTIME
