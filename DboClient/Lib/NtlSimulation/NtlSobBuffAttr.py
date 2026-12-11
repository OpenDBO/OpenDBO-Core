# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobBuffAttr.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobBuffAttr.cpp` (97 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobBuffAttr import *  # noqa: F403 (it is fine)

# shared
from NtlObject import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from UseItemTable import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# simualtion
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)

def DEFINITION_MEMORY_POOL(arg0):

    def HandleEvents(self, pMsg) -> None:
        if pMsg.Id == g_EventSobCreate:
            pBuffCreate = CNtlEventSobBuffCreate(pMsg.pData)

            SetBuffIndex(pBuffCreate.byBuffIndex)
            SetBuffType(pBuffCreate.byBuffType)
            SetBuffActive(pBuffCreate.bActive)
            SetBuffParameter(pBuffCreate.aBuffParameter)

            if pBuffCreate.byBuffType == DBO_OBJECT_SOURCE_SKILL:
                pSkillTable = API_GetTableContainer().GetSkillTable()
                SetSkillTbl( sSKILL_TBLDAT( pSkillTable.FindData(pBuffCreate.uiTblId) ) )

                for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
                    pSystemEffectTable = sSYSTEM_EFFECT_TBLDAT( API_GetTableContainer().GetSystemEffectTable().FindData( GetSkillTbl().skill_Effect[i] ) )

                    if not pSystemEffectTable:
                        continue

                    if i == 0:
                        m_bBlessType = Dbo_IsForBlessBuff( pSystemEffectTable.byActive_Effect_Type )

                    m_SkillTbl.aSkill_Effect_Value[i] = pBuffCreate.aBuffParameter[i].buffParameter.fParameter

                # bless buffs can be dropped, sub buff system skills can not
                m_bCanDrop = m_bBlessType and not BIT_FLAG_TEST(GetSkillTbl().dwFunction_Bit_Flag, SKILL_FUNCTION_FLAG_SUB_BUFF_SYSTEM)
            elif pBuffCreate.byBuffType == DBO_OBJECT_SOURCE_ITEM:
                pItemTable = API_GetTableContainer().GetItemTable()
                m_pItemTbl = sITEM_TBLDAT( pItemTable.FindData(pBuffCreate.uiTblId) )
                NTL_ASSERT( m_pItemTbl, "CNtlSobBuffAttr::HandleEvents => item table is null (" << pBuffCreate.uiTblId << ")" )

                pUseItemTable = sUSE_ITEM_TBLDAT( API_GetTableContainer().GetUseItemTable().FindData( GetItemTbl().Use_Item_Tblidx ) )

                for i in range(0, NTL_MAX_EFFECT_IN_ITEM):
                    pSystemEffectTable = sSYSTEM_EFFECT_TBLDAT(API_GetTableContainer().GetSystemEffectTable().FindData( pUseItemTable.aSystem_Effect[i] ) )

                    if not pSystemEffectTable:
                        continue

                    m_bBlessType = Dbo_IsForBlessBuff( pSystemEffectTable.byActive_Effect_Type )
                    break

                if pUseItemTable:
                    # sub buff items (auto pots) ask first, the server switches them on/off instead of removing them
                    m_bDropConfirm = BIT_FLAG_TEST(pUseItemTable.wFunction_Bit_Flag, MAKE_BIT_FLAG(USE_ITEM_FUNCTION_SUB_BUFF_SYSTEM))
                    m_bCanDrop = m_bBlessType and not BIT_FLAG_TEST(pUseItemTable.wFunction_Bit_Flag, MAKE_BIT_FLAG(USE_ITEM_FUNCTION_IRREMOVABLE_BUFF))


def GetTblIdx(self) -> "TBLIDX":
    if m_byType == DBO_OBJECT_SOURCE_SKILL:
        return m_SkillTbl.tblidx
    elif m_byType == DBO_OBJECT_SOURCE_ITEM:
        return m_pItemTbl.tblidx
    else:
        return INVALID_TBLIDX
