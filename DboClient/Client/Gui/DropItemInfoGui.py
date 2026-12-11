# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DropItemInfoGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/DropItemInfoGui.cpp` (394 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿#include "precomp_dboclient.h"
from DropItemInfoGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLDef import *  # noqa: F403 (it is fine)

# shared
from ItemTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobWorldItem import *  # noqa: F403 (it is fine)
from NtlSobWorldItemAttr import *  # noqa: F403 (it is fine)
from NtlSobWorldItemProxy import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)

# dbo
from DboDef import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from GuiFunctor import *  # noqa: F403 (it is fine)
from QuestGuiDef import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)

DROPITEM_OFFSET_X = -10
DROPITEM_OFFSET_Y = -60
DROPITEM_SHOW_TIME = 5.0
DROPITEM_FADE_TIME = 1.0

def __init__(self, init_m_uiDropItemSerial, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)

    Init(init_m_uiDropItemSerial, True)

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    Init(INVALID_SERIAL_ID, False)

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this

def Init(self, init_m_uiDropItemSerial, init_m_pDropItemShow) -> "VOID":
    m_fTime = 0.0
    m_eState = HIDE
    m_uiDropItemSerial = init_m_uiDropItemSerial
    m_pDropItemShow = init_m_pDropItemShow

def Create(self) -> "RwBool":
    NTL_FUNCTION("CDropItemInfoGui::Create")

    if not CNtlPLGui.Create("", "gui\\DropItemInfo.srf", "gui\\DropItemInfo.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pThis.SetPriority(dDIALOGPRIORITY_DROP_ITEM_INFO)

    m_slotMouseDown = m_pThis.SigMouseDown().Connect(self, CDropItemInfoGui.OnMouseDown)
    m_slotMouseEnter = m_pThis.SigMouseEnter().Connect(self, CDropItemInfoGui.OnMouseEnter)
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect(self, CDropItemInfoGui.OnMouseLeave)
    m_slotPaint = m_pThis.SigPaint().Connect(self, CDropItemInfoGui.OnPaint)
    m_slotMove = m_pThis.SigMove().Connect(self, CDropItemInfoGui.OnMove)

    m_surIcon.SetRectWH(0, 0, 32, 32)

    GetNtlGuiManager().AddUpdateFunc(self)

    if m_pDropItemShow:
        pObj = GetNtlSobManager().GetSobObject(m_uiDropItemSerial)
        m_pDropItem = CNtlSobWorldItem(pObj)
        ShowItemInCapsule()
    else:
        SetState(HIDE)
        CDboEventGenerator.OpenHelpContent(DIALOG_DROPITEM_INFO)

    LinkMsg(g_EventSobGotFocus)
    LinkMsg(g_EventSobLostFocus)
    LinkMsg(g_EventCharObjDelete)

    NTL_RETURN(True)

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION("CDropItemInfoGui::Destroy")

    UnLinkMsg(g_EventSobGotFocus)
    UnLinkMsg(g_EventSobLostFocus)
    UnLinkMsg(g_EventCharObjDelete)

    GetNtlGuiManager().RemoveUpdateFunc(self)
    SetState(HIDE)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsedTime) -> "VOID":
    if m_eState != HIDE:
        m_fTime += fElapsedTime
    PositionUpdate()
    FadeEffect()

def SwitchDialog(self, bOpen) -> "RwInt32":
    return 1

def ShowItemInCapsule(self) -> "VOID":
    # icon surface setting.
    pAttr = CNtlSobWorldItemAttr(m_pDropItem.GetSobAttr())

    match pAttr.GetRank():
        case ITEM_RANK_NORMAL:
            m_pThis.SetColor(255, 255, 255)
            break
        case ITEM_RANK_SUPERIOR:
            m_pThis.SetColor(106, 136, 167)
            break
        case ITEM_RANK_EXCELLENT:
            m_pThis.SetColor(180, 154, 53)
            break
        case ITEM_RANK_RARE:
            m_pThis.SetColor(173, 76, 89)
            break
        case ITEM_RANK_LEGENDARY:
            m_pThis.SetColor(163, 85, 148)
            break

    if pAttr.IsItem():
        if pAttr.IsIdentified():
            m_surIcon.SetTexture(Logic_CreateTexture(pAttr.GetItemTbl().szIcon_Name))
        else:
            m_surIcon.SetTexture(Logic_CreateTexture(UNIDENTIFIED_ICON_NAME))
    elif pAttr.IsMoney():
        m_surIcon.SetTexture(Logic_CreateTexture(QUEST_REWARD_ICONNAME_ZENY))
    else:
        return

    SetState(FADE_IN)

def HandleEvents(self, msg) -> "VOID":

    if msg.Id == g_EventSobGotFocus:

        m_pThis.SetPriority(dDIALOGPRIORITY_DROP_ITEM_INFO + 1)

        if not m_pDropItemShow:
            pData = SNtlEventSobGotFocus(msg.pData)
            pObj = GetNtlSobManager().GetSobObject(pData.hSerialId)

            if not pObj:
                return

            if pObj.GetClassID() != SLCLASS_WORLD_ITEM:
                return

            pDropObject = CNtlSobWorldItem(pObj)

            if m_uiDropItemSerial == pDropObject.GetSerialID():
                match m_eState:
                    case SHOW_WAIT_FADE:
                        SetState(SHOW)
                        break
                    case FADE_OUT:
                        SetState(FADE_IN)
                        break
            else:
                m_pDropItem = pDropObject
                m_uiDropItemSerial = pDropObject.GetSerialID()
                Logic_DeleteTexture(m_surIcon.GetTexture())
                m_surIcon.UnsetTexture()

                ShowItemInCapsule()
    elif msg.Id == g_EventSobLostFocus:
        m_pThis.SetPriority(dDIALOGPRIORITY_DROP_ITEM_INFO)

        if not m_pDropItemShow:

            pData = SNtlEventSobLostFocus(msg.pData)

            if pData.hSerialId != m_uiDropItemSerial:
                return

            match m_eState:
                case FADE_IN:
                    m_bDirectToShowWaitFade = True
                    break
                case SHOW:
                    SetState(SHOW_WAIT_FADE)
                    break
    elif msg.Id == g_EventCharObjDelete:
        pDeleteSerial = RwUInt32(msg.pData)

        if m_uiDropItemSerial == *pDeleteSerial:
            SetState(HIDE)

def SetState(self, eState) -> "VOID":
    match eState:
        case HIDE:
            if not m_pDropItemShow:
                m_uiDropItemSerial = INVALID_SERIAL_ID
                m_pDropItem = None
                OnMouseLeave(None)
                Logic_DeleteTexture(m_surIcon.GetTexture())
                m_surIcon.UnsetTexture()
                Show(False)
        break
        case FADE_IN:
            m_fTime = 15.0
        Show(True)
        break
        case SHOW_WAIT_FADE:
            case FADE_OUT:
                if not m_pDropItemShow:
                    m_fTime = 0.0
        break

    m_eState = eState

def PositionUpdate(self, arg1) -> "VOID":
    if not m_pDropItem:
        return

    posRes: "CPos" = None
    CPos posOffset(DROPITEM_OFFSET_X, DROPITEM_OFFSET_Y)

    vDropItemPos = m_pDropItem.GetPosition()

    if not GetGuiFuntor().Calc3DPosTo2D(vDropItemPos, 1.0, posOffset, posRes):
        Show(False)
        return

    SetPosition(posRes.x, posRes.y)
    Show(not m_pDropItemShow or (m_pDropItemShow and CNtlPLGlobal.m_bItemDropDisplay))

def FadeEffect(self, arg1) -> "VOID":
    if m_eState == SHOW_WAIT_FADE:
        if m_fTime > DROPITEM_SHOW_TIME and not m_pDropItemShow:
            SetState(FADE_OUT)
    elif m_eState == FADE_IN:
        if m_fTime < DROPITEM_FADE_TIME:
            fResult = gui.GetResultLineInterpolation(m_fTime, DROPITEM_FADE_TIME, 0.0, 255.0)
            SetAlpha(fResult)
        else:
            SetAlpha(255)
            if m_bDirectToShowWaitFade:
                SetState(SHOW_WAIT_FADE)
            else:
                SetState(SHOW)
    elif m_eState == FADE_OUT:
        if m_fTime < DROPITEM_FADE_TIME:
            fResult = gui.GetResultLineInterpolation(m_fTime, DROPITEM_FADE_TIME, 255.0, 0.0)
            SetAlpha(fResult)
        else:
            SetState(HIDE)

def SetAlpha(self, ucAlpha) -> "VOID":
    m_pThis.SetAlpha(ucAlpha)
    m_surIcon.SetAlpha(ucAlpha)

def OnMouseDown(self, key) -> "VOID":
    pGuiManager = GetNtlGuiManager().GetGuiManager()
    pGuiManager.SetFocus(pGuiManager)

    Logic_WorldItemPick(m_uiDropItemSerial)

def OnMouseEnter(self, pComponent) -> "VOID":
    pAttr = CNtlSobWorldItemAttr(m_pDropItem.GetSobAttr())
    rtScreen = m_pThis.GetScreenRect()

    if pAttr.IsItem():
        if pAttr.IsIdentified():
            sItemProfile: "sITEM_PROFILE" = None
            sItemProfile.handle = m_pDropItem.GetSerialID()
            sItemProfile.tblidx = pAttr.GetItemTbl().tblidx
            sItemProfile.byPlace = CONTAINER_TYPE_NONE
            sItemProfile.byPos = INVALID_BYTE
            sItemProfile.byStackcount = 1
            sItemProfile.byRank = pAttr.GetRank()
            sItemProfile.byCurDur = pAttr.GetItemTbl().byDurability
            sItemProfile.bNeedToIdentify = not pAttr.IsIdentified()
            sItemProfile.byGrade = pAttr.GetGrade()
            sItemProfile.byBattleAttribute = pAttr.GetBattleAttribute()

            sItemProfile.byRestrictState = ITEM_RESTRICT_STATE_TYPE_NONE
            memset(sItemProfile.awchMaker, 0, NTL_MAX_SIZE_CHAR_NAME + 1)

            sItemProfile.byDurationType = eDURATIONTYPE_NORMAL
            sItemProfile.nUseStartTime = 0
            sItemProfile.nUseEndTime = 0

            sItemProfile.sOptionSet.Init()
            memcpy(sItemProfile.sOptionSet, pAttr.GetItemOptionSet(), len(sITEM_OPTION_SET))

            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_PROFILE_ITEM, rtScreen.left, rtScreen.top, sItemProfile, DIALOG_DROPITEM_INFO)
        else:
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_UNIDENTIFIED_ITEM, rtScreen.left, rtScreen.top, None, DIALOG_DROPITEM_INFO)
    elif pAttr.IsMoney():
        wBuf = [None] * 256  # was WCHAR[256]
        swprintf_s(wBuf, 256, GetDisplayStringManager().GetString("DST_DROPITEM_ZENNY"), Logic_FormatZeni(pAttr.GetMoney()))
        GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_JUST_WTEXT, rtScreen.left, rtScreen.top, wBuf, DIALOG_DROPITEM_INFO)

def OnMouseLeave(self, pComponent) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_DROPITEM_INFO:
        GetInfoWndManager().ShowInfoWindow(False)

def OnPaint(self, arg1) -> "VOID":
    m_surIcon.Render()

def OnMove(self, nX, nY) -> "VOID":
    rect = m_pThis.GetScreenRect()
    m_surIcon.SetPosition(rect.left, rect.top)
