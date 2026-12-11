# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobWorldItemAttr.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobWorldItemAttr.cpp` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobWorldItemAttr import *  # noqa: F403 (it is fine)

# shared
from ItemTable import *  # noqa: F403 (it is fine)
from NtlObject import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)

def DEFINITION_MEMORY_POOL(arg0):

    def __del__(self):
        NTL_DELETE(m_pItemOptionSet)

def HandleEvents(self, msg) -> None:
    if msg.Id == g_EventSobCreate:
        pSobWorldItemCreate = SNtlEventSobWorldItemCreate( msg.pData )

        if pSobWorldItemCreate.eObjType == OBJTYPE_DROPITEM:
            m_eType = DROPTYPE_ITEM

            pItemState = sITEM_STATE( pSobWorldItemCreate.pState )
            m_bUnidentified = pItemState.bNeedToIdentify

            pItemBrief = sITEM_BRIEF( pSobWorldItemCreate.pBrief )
            pItemTbl = API_GetTableContainer().GetItemTable()

            m_uiGrade = pItemBrief.byGrade
            m_uiRank = pItemBrief.byRank
            m_ucBattleAttribute = pItemBrief.byBattleAttribute
            m_pItemTbl = sITEM_TBLDAT( pItemTbl.FindData( pItemBrief.tblidx ) )

            m_pItemOptionSet = NTL_NEW sITEM_OPTION_SET
            m_pItemOptionSet.Init()
            memcpy(m_pItemOptionSet, pSobWorldItemCreate.pItemOptionSet, len(sITEM_OPTION_SET))

            NTL_ASSERT( m_pItemTbl, "CNtlSobWorldItemAttr::HandleEvents is table id invalid(" << pItemBrief.tblidx << ")" )
        elif pSobWorldItemCreate.eObjType == OBJTYPE_DROPMONEY:
            m_eType = DROPTYPE_MONEY

            pMoneyBrief = sMONEY_BRIEF( pSobWorldItemCreate.pBrief )
            m_uiMoneyAmount = pMoneyBrief.dwZenny

def IsDragonBall(self, arg1) -> "RwBool":
    if m_eType == DROPTYPE_ITEM:
        return m_pItemTbl.byItem_Type == ITEM_TYPE_DRAGONBALL ? True : False

    return False
