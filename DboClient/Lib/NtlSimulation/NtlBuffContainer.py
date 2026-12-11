# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBuffContainer.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBuffContainer.cpp` (509 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlBuffContainer import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from SkillTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from UseItemTable import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobBuff import *  # noqa: F403 (it is fine)
from NtlSobBuffAttr import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)

# gui
from gui_texturemanager import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
# CNtlBuffContainer
#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_pSobObj = None

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    return True

def Destroy(self) -> None:
    pSobBuff: "CNtlSobBuff" = None
    it: "ListBuff.iterator" = None

    for it in range(m_listBuff.begin(), m_listBuff.end()):
        pSobBuff = (*it)
        CNtlSLEventGenerator.SobDelete(pSobBuff.GetSerialID())

    m_listBuff.clear()

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobBuffAdd:
        AddEventHandler(pMsg)
    elif pMsg.Id == g_EventSobBuffDrop:
        DropEventHandler(pMsg)
    elif pMsg.Id == g_EventSobBuffRefreshAll:
        RefreshAllEventHandler(pMsg)
    elif pMsg.Id == g_EventSobBuffActivate:
        ActivateEventHandler(pMsg)
    elif pMsg.Id == g_EventSobBuffAutoRecover:
        AutoRecoverEventHandler(pMsg)
    elif pMsg.Id == g_EventSobCreate:
        CreateEventHandler(pMsg)

def CreateEventHandler(self, pMsg) -> None:
    for i in range(0, GetNtlSLGlobal().GetAvatarInfo().byBuffCount):
        pBuffInfo = &GetNtlSLGlobal().GetAvatarInfo().sBuffPf[i]
        pSobBuff = CNtlSobBuff(CNtlSLEventGenerator.SobBuffCreate(SLCLASS_BUFF, INVALID_SERIAL_ID, pBuffInfo.buffIndex , pBuffInfo.bySourceType, pBuffInfo.sourceTblidx, pBuffInfo.dwTimeRemaining, pBuffInfo.dwInitialDuration, pBuffInfo.aBuffParameter, pBuffInfo.bActive))
        pSobBuff.SetOwnerID(m_pSobObj.GetSerialID())
        m_listBuff.push_back(pSobBuff)

def AddEventHandler(self, pMsg) -> None:
    pBuffAdd = SNtlEventSobBuffAdd(pMsg.pData)

    pSobBuff = CNtlSobBuff( CNtlSLEventGenerator.SobBuffCreate(SLCLASS_BUFF, INVALID_SERIAL_ID, pBuffAdd.byBuffIndex, pBuffAdd.byBuffType, pBuffAdd.uiTblId, pBuffAdd.uiRemainTime, pBuffAdd.uiKeepTime, pBuffAdd.aBuffParameter, pBuffAdd.bActive) )
    pSobBuff.SetOwnerID(m_pSobObj.GetSerialID())
    m_listBuff.push_back(pSobBuff)

    CNtlSLEventGenerator.SobUpdate(m_pSobObj.GetSerialID(), EVENT_AIUT_BUFF, 0)

def DropEventHandler(self, pMsg) -> None:
    pBuffDrop = SNtlEventSobBuffDrop(pMsg.pData)

    pSobBuff: "CNtlSobBuff" = None
    pSobBuffAttr: "CNtlSobBuffAttr" = None
    it: "ListBuff.iterator" = None

    for it in range(m_listBuff.begin(), m_listBuff.end()):
        pSobBuff = (*it)
        pSobBuffAttr = CNtlSobBuffAttr( pSobBuff.GetSobAttr() )
        if pSobBuffAttr.GetBuffType() != pBuffDrop.byBuffType:
            continue

        if pSobBuffAttr.GetBuffIndex() == pBuffDrop.byBuffIndex:
            CNtlSLEventGenerator.SobDelete(pSobBuff.GetSerialID())
            m_listBuff.erase(it)
            break

    CNtlSLEventGenerator.SobUpdate(m_pSobObj.GetSerialID(), EVENT_AIUT_BUFF, 0)

def RefreshAllEventHandler(self, pMsg) -> None:
    pBuffRefreshAll = SNtlEventSobBuffRefreshAll(pMsg.pData)

    # Buff 지우기.
    pSobBuff: "CNtlSobBuff" = None
    it: "ListBuff.iterator" = None

    for it in range(m_listBuff.begin(), m_listBuff.end()):
        pSobBuff = (*it)
        CNtlSLEventGenerator.SobDelete(pSobBuff.GetSerialID())

    m_listBuff.clear()

    # Buff 채우기.
    for i in range(0, pBuffRefreshAll.byCount):
        pSobBuff = CNtlSobBuff(CNtlSLEventGenerator.SobBuffCreate(SLCLASS_BUFF, INVALID_SERIAL_ID, pBuffRefreshAll.pBuffInfo[i].buffIndex, pBuffRefreshAll.pBuffInfo[i].bySourceType, pBuffRefreshAll.pBuffInfo[i].sourceTblidx, pBuffRefreshAll.pBuffInfo[i].dwTimeRemaining, pBuffRefreshAll.pBuffInfo[i].dwInitialDuration, pBuffRefreshAll.pBuffInfo[i].aBuffParameter, pBuffRefreshAll.pBuffInfo[i].bActive))

        pSobBuff.SetOwnerID(m_pSobObj.GetSerialID())

        m_listBuff.push_back(pSobBuff)

    CNtlSLEventGenerator.SobUpdate(m_pSobObj.GetSerialID(), EVENT_AIUT_BUFF, 0)

def ActivateEventHandler(self, pMsg) -> None:
    pBuff = SNtlEventSobBuffActivate(pMsg.pData)

    pSobBuff: "CNtlSobBuff" = None
    pSobBuffAttr: "CNtlSobBuffAttr" = None
    it: "ListBuff.iterator" = None

    for it in range(m_listBuff.begin(), m_listBuff.end()):
        pSobBuff = (*it)
        pSobBuffAttr = CNtlSobBuffAttr(pSobBuff.GetSobAttr())

        if pSobBuffAttr.GetBuffIndex() == pBuff.pBuffInfo.buffIndex:
            pSobBuffAttr.SetBuffActive(pBuff.pBuffInfo.bActive)

            #CSobBuff::Update will show/hide the disable icon
            pSobBuff.HandleEvents(pMsg)

            break

def AutoRecoverEventHandler(self, pMsg) -> None:
    pBuff = SNtlEventSobBuffAutoRecover(pMsg.pData)

    pSobBuff: "CNtlSobBuff" = None
    pSobBuffAttr: "CNtlSobBuffAttr" = None
    it: "ListBuff.iterator" = None

    for it in range(m_listBuff.begin(), m_listBuff.end()):
        pSobBuff = (*it)
        pSobBuffAttr = CNtlSobBuffAttr(pSobBuff.GetSobAttr())

        if pSobBuffAttr.GetBuffIndex() == pBuff.byBuffIndex:
            pBuffParam_0 = pSobBuffAttr.GetBuffParameter(0)

            pBuffParam_0.buffParameter.dwRemainValue = pBuff.dwRemainValue
            pBuffParam_0.buffParameter.dwRemainTime = pBuff.dwRemainTime

            pSobBuff.HandleEvents(pMsg)

            break


def SetObj(self, pSobObj) -> None:
    m_pSobObj = CNtlSob(pSobObj)

def GetBuffCount(self) -> "RwInt32":
    return m_listBuff.size()

def GetBeginBuff(self) -> "CNtlBuffContainer.ListBuff.iterator":
    return m_listBuff.begin()

def GetEndBuff(self) -> "CNtlBuffContainer.ListBuff.iterator":
    return m_listBuff.end()

#////////////////////////////////////////////////////////////////////////
# sNtlFakeBuff
#////////////////////////////////////////////////////////////////////////

def CreateImage(self, pFileName) -> None:
    DeleteImage()

    buf = "icon\\"
    buf += pFileName

    pImage = void(g_TextureMgr.CreateTexture(buf.c_str()))

    if not pImage:
        pImage = void(g_TextureMgr.CreateTexture("icon\\DEF_NTL_ICO.png"))

def DeleteImage(self) -> None:
    if pImage:
        g_TextureMgr.DeleteTexture(gui.CTexture( pImage ))
        pImage = None

#////////////////////////////////////////////////////////////////////////
# CNtlFakeBuffContainer
#////////////////////////////////////////////////////////////////////////

def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, hOwner) -> "RwBool":
    NTL_FUNCTION("CNtlFakeBuffContainer::Create")

    m_hOwner = hOwner

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlFakeBuffContainer::Destroy")

    it = m_listBuff.begin()
    while True:  # was: for(; it != m_listBuff.end() ; ++it)  TODO(snake): figure out what this loop does
        pNtlFakeBuff = *it
        NTL_DELETE(pNtlFakeBuff)

    m_listBuff.clear()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> None:
    pFakeBuff: "sNtlFakeBuff" = None
    it = m_listBuff.begin()
    while True:  # was: for(; it != m_listBuff.end() ; ++it)  TODO(snake): figure out what this loop does
        pFakeBuff = *it

        pFakeBuff.fTime += fElapsed

        if pFakeBuff.fTime >= pFakeBuff.fMaxTime:
            pFakeBuff.fTime = pFakeBuff.fMaxTime

def AddBuff(self, eType, byBuffIndex, uiTableIndex, fRemainTime, bActive, aBuffParameter=None */) -> None:
    pNewFakeBuff = NTL_NEW sNtlFakeBuff

    pNewFakeBuff.byBuffIndex = byBuffIndex
    pNewFakeBuff.eType = eType
    pNewFakeBuff.bActive = bActive

    if pNewFakeBuff.eType == DBO_OBJECT_SOURCE_SKILL:
        pNewFakeBuff.pSkillTbl = sSKILL_TBLDAT( API_GetTableContainer().GetSkillTable().FindData(uiTableIndex) )
        if not pNewFakeBuff.pSkillTbl:
            DBO_FAIL("Not exist skill table of index : " << uiTableIndex)
            return

        pNewFakeBuff.fMaxTime = pNewFakeBuff.pSkillTbl.wKeep_Time
        pNewFakeBuff.CreateImage( pNewFakeBuff.pSkillTbl.szIcon_Name )

        for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
            pSystemEffectTable = sSYSTEM_EFFECT_TBLDAT( API_GetTableContainer().GetSystemEffectTable().FindData( pNewFakeBuff.pSkillTbl.skill_Effect[i] ) )

            if not pSystemEffectTable:
                continue

            if i == 0:
                pNewFakeBuff.bBlessType = Dbo_IsForBlessBuff( pSystemEffectTable.byActive_Effect_Type )

            if aBuffParameter:
                memcpy(pNewFakeBuff.aBuffParameter[i], aBuffParameter[i], len(sDBO_BUFF_PARAMETER))
    elif pNewFakeBuff.eType == DBO_OBJECT_SOURCE_ITEM:
        pNewFakeBuff.pItemTbl = sITEM_TBLDAT( API_GetTableContainer().GetItemTable().FindData(uiTableIndex) )
        if not pNewFakeBuff.pItemTbl:
            DBO_FAIL("Not exist item table of index : " << uiTableIndex)
            return

        pUseItemData = sUSE_ITEM_TBLDAT( API_GetTableContainer().GetUseItemTable().FindData( pNewFakeBuff.pItemTbl.Use_Item_Tblidx ) )
        if not pUseItemData:
            DBO_FAIL("Not USE ITEM table of index : " << pNewFakeBuff.pItemTbl.Use_Item_Tblidx)
            return

        pNewFakeBuff.fMaxTime = pUseItemData.dwKeep_Time
        pNewFakeBuff.CreateImage( pNewFakeBuff.pItemTbl.szIcon_Name )

        for i in range(0, NTL_MAX_EFFECT_IN_ITEM):
            pSystemEffectTable = sSYSTEM_EFFECT_TBLDAT(API_GetTableContainer().GetSystemEffectTable().FindData( pUseItemData.aSystem_Effect[i] ) )

            if not pSystemEffectTable:
                continue

            pNewFakeBuff.bBlessType = Dbo_IsForBlessBuff( pSystemEffectTable.byActive_Effect_Type )
            break

    pNewFakeBuff.fTime = pNewFakeBuff.fMaxTime - fRemainTime

    m_listBuff.push_back(pNewFakeBuff)

def DropBuff(self, eType, byBuffIndex) -> None:
    pFakeBuff: "sNtlFakeBuff" = None
    it = m_listBuff.begin()
    while True:  # was: for(; it != m_listBuff.end() ; ++it)  TODO(snake): figure out what this loop does
        pFakeBuff = *it

        if pFakeBuff.eType != eType:
            continue

        if pFakeBuff.byBuffIndex == byBuffIndex:
            break

    if it != m_listBuff.end():
        pNtlFakeBuff = *it
        NTL_DELETE(pNtlFakeBuff)
        m_listBuff.erase(it)

def GetBuffCount(self) -> "RwInt32":
    return m_listBuff.size()

def GetBeginBuff(self) -> "LIST_FAKE_BUFF_ITER":
    return m_listBuff.begin()

def GetEndBuff(self) -> "LIST_FAKE_BUFF_ITER":
    return m_listBuff.end()

def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION("CNtlFakeBuffContainer::HandleEvents")

    if pMsg.Id == g_EventSobFakeBuffAdd:
        pBuffAdd = SNtlEventFakeBuffAdd(pMsg.pData)

        if pBuffAdd.hSerialId == m_hOwner:
            AddBuff(pBuffAdd.byBuffType, pBuffAdd.byBuffIndex, pBuffAdd.uiTblId, pBuffAdd.uiRemainTime / 1000.0, pBuffAdd.bActive, pBuffAdd.aBuffParameter)
            CNtlSLEventGenerator.SobUpdate(m_hOwner, EVENT_AIUT_BUFF, 0)
    elif pMsg.Id == g_EventSobFakeBuffDrop:
        pBuffDrop = SNtlEventFakeBuffDrop(pMsg.pData)

        if pBuffDrop.hSerialId == m_hOwner:
            DropBuff(pBuffDrop.byBuffType, pBuffDrop.byBuffIndex)
            CNtlSLEventGenerator.SobUpdate(m_hOwner, EVENT_AIUT_BUFF, 0)
    elif pMsg.Id == g_EventSobFakeBuffRefreshAll:
        # 기존 버프 전부 삭제
        it = m_listBuff.begin()
        while True:  # was: for(; it != m_listBuff.end() ; ++it)  TODO(snake): figure out what this loop does
            pNtlFakeBuff = *it
            NTL_DELETE(pNtlFakeBuff)

        m_listBuff.clear()

        # 버프 세로 설정
        pBuffRefreshAll = SNtlEventSobBuffRefreshAll(pMsg.pData)

        if pBuffRefreshAll.hSerialId == m_hOwner:
            for i in range(0, pBuffRefreshAll.byCount):
                AddBuff(pBuffRefreshAll.pBuffInfo[i].bySourceType, pBuffRefreshAll.pBuffInfo[i].buffIndex, pBuffRefreshAll.pBuffInfo[i].sourceTblidx, pBuffRefreshAll.pBuffInfo[i].dwTimeRemaining / 1000.0, pBuffRefreshAll.pBuffInfo[i].bActive, pBuffRefreshAll.pBuffInfo[i].aBuffParameter)

            CNtlSLEventGenerator.SobUpdate(m_hOwner, EVENT_AIUT_BUFF, 0)
    elif pMsg.Id == g_EventSobFakeBuffActivate:
        pBuff = SNtlEventSobBuffActivate(pMsg.pData)

        if pBuff.hSerialId == m_hOwner:
            pFakeBuff: "sNtlFakeBuff" = None
            it = m_listBuff.begin()
            while True:  # was: for(; it != m_listBuff.end(); ++it)  TODO(snake): figure out what this loop does
                pFakeBuff = *it

                if pFakeBuff.eType != pBuff.pBuffInfo.bySourceType:
                    continue

                if pFakeBuff.byBuffIndex == pBuff.pBuffInfo.buffIndex:
                    pFakeBuff.bActive = pBuff.pBuffInfo.bActive

                    CNtlSLEventGenerator.SobUpdate(m_hOwner, EVENT_AIUT_BUFF, 0)
                    break

    NTL_RETURNVOID()
