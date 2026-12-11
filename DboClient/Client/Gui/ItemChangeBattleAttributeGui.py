# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ItemChangeBattleAttributeGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/ItemChangeBattleAttributeGui.cpp` (1462 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿#include "precomp_dboclient.h"
from ItemChangeBattleAttributeGui import *  # noqa: F403 (it is fine)

# shared
from NtlCharacter import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobItemIcon import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlWorldConceptNPCCommu import *  # noqa: F403 (it is fine)

# Dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from GUISoundDefine import *  # noqa: F403 (it is fine)


ITEMUPGRADEGUI_SUCCESS_FLASHFILE = "ItemUpgrade_Success.swf"
ITEMUPGRADEGUI_FAIL_FLASHFILE = "ItemUpgrade_Fail.swf"
ITEMUPGRADEGUI_PROCESS_FLASHFILE = "ItemUpgrade_Effect.swf"



def __init__(self, arg1):
    Init()

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    Init()

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Init(self, arg1) -> "VOID":
    m_pUpgradeItem = None
    m_pOfferItem = None
    m_uiOfferItemParentSlotIdx = INVALID_INDEX
    m_uiOfferItemSlotIdx = INVALID_INDEX

    m_nOfferItemBattleSlotIdx = INVALID_INDEX

    m_nLSelectedSlotIdx = INVALID_INDEX
    m_nRSelectedSlotIdx = INVALID_INDEX
    m_nMouseOnIdx = INVALID_INDEX
    m_nPushDownIndex = INVALID_INDEX

    m_byUpgradeItemBattleAttribute = BATTLE_ATTRIBUTE_NONE

    for i in range(0, NUM_SLOT):
        m_anFocusEffect[i] = SLOT_FOCUS_NONE

    m_eState = STATE_NONE

    m_fCurrentTime = 0.0

    m_hNPCSerial = INVALID_SERIAL_ID

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION("CItemChangeBattleAttributeGui::Create")

    if not CNtlPLGui.Create("gui\\ItemChangeBattleAtt.rsr", "gui\\ItemChangeBattleAtt.srf", "gui\\ItemChangeBattleAtt.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")


    m_pstbTitle = (gui.CStaticBox*)GetComponent("stbTitle")
    m_pstbInfoTitle = (gui.CStaticBox*)GetComponent("stbInfoTitle")

    m_pflsUpgradeEffect = (gui.CFlash*)GetComponent("flsUpgradeEffect")
    m_phtmlInfoText = (gui.CHtmlBox*)GetComponent("htmlUpgradeInfo")

    m_pbtnExit = (gui.CButton*)GetComponent("btnExit")
    m_pbtnCompound = (gui.CButton*)GetComponent("btnCompound")

    m_pdlgResult = (gui.CDialog*)GetComponent("dlgResult")
    m_pflsResult = (gui.CFlash*)GetComponent("flsResult")
    m_pbtnCloseResult = (gui.CButton*)GetComponent("btnClose")

    m_slotMouseDown = m_pThis.SigMouseDown().Connect(self, CItemChangeBattleAttributeGui.OnMouseDown)
    m_slotMouseUp = m_pThis.SigMouseUp().Connect(self, CItemChangeBattleAttributeGui.OnMouseUp)
    m_slotMouseMove = m_pThis.SigMouseMove().Connect(self, CItemChangeBattleAttributeGui.OnMouseMove)
    m_slotMouseOut = m_pThis.SigMouseLeave().Connect(self, CItemChangeBattleAttributeGui.OnMouseOut)
    m_slotPaint = m_pThis.SigPaint().Connect(self, CItemChangeBattleAttributeGui.OnPaint)
    m_slotMove = m_pThis.SigMove().Connect(self, CItemChangeBattleAttributeGui.OnMove)
    m_slotClickExitBtn = m_pbtnExit.SigClicked().Connect(self, CItemChangeBattleAttributeGui.OnClickExitBtn)
    m_slotClickCompoundBtn = m_pbtnCompound.SigClicked().Connect(self, CItemChangeBattleAttributeGui.OnClickCompoundBtn)
    m_slotClickCloseResult = m_pbtnCloseResult.SigClicked().Connect(self, CItemChangeBattleAttributeGui.OnClickCloseResult)
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect(self, CItemChangeBattleAttributeGui.OnCaptureMouseDown)
    m_slotCaptureMouseWheel = m_phtmlInfoText.SigMouseWheel().Connect(self, CItemChangeBattleAttributeGui.OnCaptureMouseWheel)
    m_slotChangeAttributeEffectEnd = m_pflsUpgradeEffect.SigMovieEnd().Connect(self, CItemChangeBattleAttributeGui.OnChangeAttributeEffectEnd)
    m_slotChangeAttributeEffectResultEnd = m_pflsResult.SigMovieEnd().Connect(self, CItemChangeBattleAttributeGui.OnChangeAttributeResultEffectEnd)

    # Above the stack number.
    m_pdlgResult.Raise()

    SetSlotRectHardCode()
    SetBasicUISetting()
    Show(False)

    m_pdlgResult.Show(False)

    LinkMsg(g_EventItemChangeBattleAttributeResult, 0)
    LinkMsg(g_EventNPCDialogOpen, 0)
    LinkMsg(g_EventDialog, 0)
    LinkMsg(g_EventSobInfoUpdate, 0)
    LinkMsg(g_EventIconMoveClick, 0)
    LinkMsg(g_EventSobItemDelete, 0, 0x9000)  # Because you are writing a pointer, you must come in before the object is cleared.
    LinkMsg(g_EventRegisterItemChangeBattleAttribute, 0)
    LinkMsg(g_EventGameServerChangeOut)
    LinkMsg(g_EventMsgBoxResult)

    # Dialog Priority
    m_pThis.SetPriority(dDIALOGPRIORITY_DEFAULT)

    NTL_RETURN(True)

def Destroy(self, arg1) -> "VOID":
    UnLinkMsg(g_EventItemChangeBattleAttributeResult)
    UnLinkMsg(g_EventNPCDialogOpen)
    UnLinkMsg(g_EventDialog)
    UnLinkMsg(g_EventSobInfoUpdate)
    UnLinkMsg(g_EventIconMoveClick)
    UnLinkMsg(g_EventSobItemDelete)
    UnLinkMsg(g_EventRegisterItemChangeBattleAttribute)
    UnLinkMsg(g_EventGameServerChangeOut)
    UnLinkMsg(g_EventMsgBoxResult)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def DestroyResultDialog(self, arg1) -> "VOID":
    m_pdlgResult.Show(False)
    m_pflsResult.PlayMovie(False)
# 占쏙옙占쏙옙
def Update(self, fElapsed) -> "VOID":
    if m_eState == STATE_RESULT:
        m_pflsResult.Update(fElapsed)
    elif m_eState == STATE_UPGRADE_PROCESS:
        m_pflsUpgradeEffect.Update(fElapsed)

    for i in range(0, NUM_SLOT):
        m_aSlotEffect[i].Update(fElapsed)

    m_TempItemSlot.Update(fElapsed)
    #m_BackFocus.Update( fElapsed );

# 占쌉삼옙占쏠역뱄옙
def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        pWorldConceptController = CNtlWorldConceptNPCCOMMU(GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_NPC_COMMU))
        pWorldConceptController.ChangeState(WORLD_NPC_ITEM_UPGRADE)

        RaiseTop()

        Show(True)
        DeleteOfferItem()
        DeleteUpgradeItem()
        SetState(STATE_NONE)

        for i in range(0, NUM_SLOT):
            m_aSlotEffect[i].SetState(stSLOTEFFECT.SLOT_EFFECT_NONE)

        m_TempItemSlot.SetState(stSLOTEFFECT.SLOT_EFFECT_NONE)
        m_BackFocus.SetState(stSLOTEFFECT.SLOT_EFFECT_ON)

        GetNtlGuiManager().AddUpdateFunc(self)
        m_pflsUpgradeEffect.Show(False)
    else:
        if m_eState == STATE_PACKETWAIT:
            return -1

        GetNtlWorldConcept().RemoveWorldPlayConcept(WORLD_PLAY_NPC_COMMU)
        GetDialogManager().SwitchBag(False)

        if GetIconMoveManager().GetSrcPlace() == PLACE_ITEMUPGRADE:
            GetIconMoveManager().IconMoveEnd()

        if m_pdlgResult.IsVisible():
            DestroyResultDialog()

        Show(False)
        DeleteOfferItem()
        DeleteUpgradeItem()

        for i in range(0, NUM_SLOT):
            m_aSlotEffect[i].SetState(stSLOTEFFECT.SLOT_EFFECT_NONE)

        m_TempItemSlot.SetState(stSLOTEFFECT.SLOT_EFFECT_NONE)
        m_BackFocus.SetState(stSLOTEFFECT.SLOT_EFFECT_ON)

        Logic_CancelNpcFacing()

        GetNtlGuiManager().RemoveUpdateFunc(self)
        m_pflsUpgradeEffect.Unload()

    return 1

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventItemChangeBattleAttributeResult:  # �ı���ߵ� ���Ը�ħ
        pData = SDboItemChangeBattleAttributeResult(msg.pData)

        SetResult(pData.wResultcode, pData.byBattleAttribute)
    elif msg.Id == g_EventNPCDialogOpen:  # npc ��Ϣ���
        pData = SDboNpcDialogOpen(msg.pData)

        if pData.eDialog != DIALOG_ITEM_CHANGE_BATTLE_ATTRIBUTE:
            return

        GetDialogManager().OpenDialog(DIALOG_ITEM_CHANGE_BATTLE_ATTRIBUTE, GetNtlSLGlobal().GetSobAvatar().GetSerialID())
        GetDialogManager().SwitchBag(True)
        m_hNPCSerial = pData.hSerialId
    elif msg.Id == g_EventDialog:  # 占쏙옙UI占쌉삼옙
        pData = SDboEventDialog(msg.pData)
        if pData.iType == DIALOGEVENT_NPC_BYEBYE and pData.iDestDialog == DIALOG_ITEM_CHANGE_BATTLE_ATTRIBUTE:
            GetDialogManager().CloseDialog(DIALOG_ITEM_CHANGE_BATTLE_ATTRIBUTE)
    elif msg.Id == g_EventSobInfoUpdate:  # 占쏙옙占승듸옙占쌩듸옙占쏙옙口
        pData = SNtlEventSobInfoUpdate(msg.pData)

        if pData.hSerialId != GetNtlSLGlobal().GetSobAvatar().GetSerialID():
            return

        if pData.uiUpdateType & EVENT_AIUT_ITEM:
            UpdateSlotIcon()
    elif msg.Id == g_EventIconMoveClick:  # 占쏙옙占쏙옙占쏙옙占폠CON 占싣띰옙
        bPickUpState = msg.pData
        ShowIconDestination(bPickUpState)
    elif msg.Id == g_EventSobItemDelete:  # ɾ����ħ�ĵ���
        pData = SNtlEventSobItemDelete(msg.pData)

        if m_pOfferItem:
            if pData.hItemSerialId == m_pOfferItem.GetSerialID():
                DeleteOfferItem()
    elif msg.Id == g_EventRegisterItemChangeBattleAttribute:  # 占싼듸옙占쌩렴듸옙GUI占쏙옙
        pData = SDboRegisterItemUpgrade(msg.pData)

        pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(pData.hSrcSerial))
        # �жϵ����Ƿ����
        if pItem:
            pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())

            # �жϷ������������������������
            if m_pUpgradeItem == None:
                if IsUpgradableItem(pItemAttr):  # 占싻띰옙占실뤄옙占쏙옙占쏙옙占쏙옙퓻占쏙옙占식듸옙占쏙옙
                    if SetItemSlot(pData.hSrcSerial, pData.eSrcPlace, pData.uiSrcSlotIdx, SLOT_ITEM, True):
                        RaiseTop()
            else:
                if SetItemSlot(pData.hSrcSerial, pData.eSrcPlace, pData.uiSrcSlotIdx, SLOT_HONEST, True):
                    RaiseTop()
    elif msg.Id == g_EventGameServerChangeOut:
        GetDialogManager().CloseDialog(DIALOG_ITEM_CHANGE_BATTLE_ATTRIBUTE)
    elif msg.Id == g_EventMsgBoxResult:  # �����ʼ��ħ
        pEvent = SDboEventMsgBoxResult(msg.pData)

        if pEvent.strID == "DST_CHANGE_ITEMBATTLEATTR_ONE_MSG" or pEvent.strID == "DST_CHANGE_ITEMBATTLEATTR_TWO_MSG":
            if pEvent.eResult == MBR_OK:
                pSobItemAttr = CNtlSobItemAttr(m_pUpgradeItem.GetSobAttr())
                dwPrice = Dbo_GetChargeItemBattleAttributeChange(pSobItemAttr.GetRank(), pSobItemAttr.GetItemTbl().byNeed_Min_Level)

                if Logic_GetZenny() >= dwPrice:
                    SetState(STATE_UPGRADE_PROCESS)
                else:
                    GetAlarmManager().AlarmMessage("DST_LACK_OF_ZENNY")
                    SetState(STATE_UPGRADE_READY)
            else:
                SetState(STATE_UPGRADE_READY)

def SetSlotRectHardCode(self, arg1) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    # 占쏙옙占쏙옙暠
    m_BackFocus.m_rtEffectSlot.SetRectWH(15, 152, 290, 276)
    m_BackFocus.m_surSlotEffect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemChangeBattleAtt.srf", "srfSlotBack"))

    # 占쏙옙占쏙옙占쏙옙暠占쏙옙
    m_rtSlot[SLOT_ITEM].SetRectWH(144, 267, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)
    m_rtSlot[SLOT_HONEST].SetRectWH(144, 201, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)
    m_rtSlot[SLOT_STRANGE].SetRectWH(179, 327, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)
    m_rtSlot[SLOT_WILD].SetRectWH(211, 263, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)
    m_rtSlot[SLOT_ELEGANT].SetRectWH(109, 327, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)
    m_rtSlot[SLOT_FUNNY].SetRectWH(76, 263, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)


    # 陋占쏙옙占쏙옙占쏙옙占쏙옙槻占쏙옙
    m_aSlotEffect[SLOT_ITEM].m_rtEffectSlot.SetRectWH(110, 236, 101, 92)
    m_aSlotEffect[SLOT_HONEST].m_rtEffectSlot.SetRectWH(126, 171, 64, 72)
    m_aSlotEffect[SLOT_STRANGE].m_rtEffectSlot.SetRectWH(168, 317, 93, 76)
    m_aSlotEffect[SLOT_WILD].m_rtEffectSlot.SetRectWH(200, 244, 81, 62)
    m_aSlotEffect[SLOT_ELEGANT].m_rtEffectSlot.SetRectWH(61, 317, 90, 81)
    m_aSlotEffect[SLOT_FUNNY].m_rtEffectSlot.SetRectWH(36, 239, 84, 66)
    m_TempItemSlot.m_rtEffectSlot = m_aSlotEffect[SLOT_ITEM].m_rtEffectSlot

    m_aSlotEffect[SLOT_HONEST].m_surSlotEffect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemChangeBattleAtt.srf", "srfEffectHonest"))
    m_aSlotEffect[SLOT_STRANGE].m_surSlotEffect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemChangeBattleAtt.srf", "srfEffectStrange"))
    m_aSlotEffect[SLOT_WILD].m_surSlotEffect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemChangeBattleAtt.srf", "srfEffectWild"))
    m_aSlotEffect[SLOT_ELEGANT].m_surSlotEffect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemChangeBattleAtt.srf", "srfEffectElegant"))
    m_aSlotEffect[SLOT_FUNNY].m_surSlotEffect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemChangeBattleAtt.srf", "srfEffectFunny"))


    for i in range(0, NUM_SLOT):
        m_surSlot[i].SetRectWH(rtScreen.left + m_rtSlot[i].left, rtScreen.top + m_rtSlot[i].top, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)
        m_asurFocus[i].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotFocusEffect"))
        m_asurFocus[i].SetRectWH(0, 0, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)
        m_asurDisableSlot[i].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotDisableEffect"))
        m_asurDisableSlot[i].SetRectWH(rtScreen.left + m_rtSlot[i].left, rtScreen.top + m_rtSlot[i].top, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)
        m_aSlotEffect[i].m_surSlotEffect.Show(False)

def SetBasicUISetting(self, arg1) -> "VOID":
    m_pstbTitle.SetText(GetDisplayStringManager().GetString("DST_ITEMPROPERTY_TRANSFER"))
    m_pstbInfoTitle.SetText(GetDisplayStringManager().GetString("DST_ITEMPROPERTY_TRANSFER_INFOTITLE"))
    m_pbtnCompound.SetText(GetDisplayStringManager().GetString("DST_ITEMPROPERTY_TRANSFER"))

def GetChildSlotIdx(self, nX, nY) -> "RwInt32":
    for i in range(0, NUM_SLOT):
        if m_rtSlot[i].PtInRect(nX, nY):
            return i

    return -1

# Error Notify占쏙옙 占쏙옙占썩서 처占쏙옙.
def SetItemSlot(self, hSerialID, eSrcplace, uiSrcSlotIdx, uiDestSlotIdx, bNeedToIconMoveEnd) -> "bool":
    if m_eState == STATE_UPGRADE_PROCESS or m_eState == STATE_PACKETWAIT or m_eState == STATE_RESULT:
        GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_NOTIFY_CANNOT_CONTROL_STATE")
        return False

    pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hSerialID))
    NTL_ASSERT(pItem, "CItemChangeBattleAttributeGui::SetITemSlot : pItem is must be present!")

    pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())
    nSrcPlace = eSrcplace

    if nSrcPlace == PLACE_ITEMUPGRADE:
        nSrcSlotIdx = uiSrcSlotIdx

        if uiSrcSlotIdx == uiDestSlotIdx:
            if bNeedToIconMoveEnd:
                GetIconMoveManager().IconMoveEnd()

            return True

        if uiDestSlotIdx == SLOT_ITEM:
            GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_NOTIFY_CAN_INSERT_ONLY_UPGRADEBLE_ITEM")
            return False
        else:
            SetOfferItem(uiDestSlotIdx, pItem)

            if m_eState == STATE_UPGRADE_READY:
                SetState(STATE_UPGRADE_READY)
    elif nSrcPlace == PLACE_BAG:
        if m_eState == STATE_NONE:
            if uiDestSlotIdx == SLOT_ITEM:
                if not IsUpgradableItem(pItemAttr):
                    GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_NOTIFY_CAN_INSERT_ONLY_UPGRADEBLE_ITEM")
                    return False

                SetUpgradeItem(pItem)
                SetState(STATE_UPGRADE_READY)
            else:
                if m_pUpgradeItem == None:
                    GetAlarmManager().AlarmMessage("DST_ITEMPROPERTY_NOTIFY_TRANSITEM_NONE")
                    return False

                if not IsValidOfferItem(pItemAttr):
                    GetAlarmManager().AlarmMessage("DST_ITEMPROPERTY_NOTIFY_TRANSITEM_NEED_LEVEL_ERR")
                    return False


                DeleteOfferItem(True)

                SetOfferItem(uiDestSlotIdx, pItem)
        elif m_eState == STATE_UPGRADE_READY:
            if uiDestSlotIdx == SLOT_ITEM:
                if IsUpgradableItem(pItemAttr):
                    GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_NOTIFY_CANNOT_INSERT_DUPLEX")
                    return False
                else:
                    GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_NOTIFY_CAN_INSERT_ONLY_UPGRADEBLE_ITEM")
                    return False
            else:
                if not IsValidOfferItem(pItemAttr):
                    GetAlarmManager().AlarmMessage("DST_ITEMPROPERTY_NOTIFY_TRANSITEM_NEED_LEVEL_ERR")
                    return False

                DeleteOfferItem(True)

                SetOfferItem(uiDestSlotIdx, pItem)
        else:  # Upgrade Ready
            if uiDestSlotIdx == SLOT_ITEM:
                GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_NOTIFY_CANNOT_INSERT_DUPLEX")
            else:
                GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_NOTIFY_CANNOT_INSERT_HOIPOISTONE")

            return False

        CDboEventGenerator.DialogEvent(DIALOGEVENT_BEGIN_UPGRADE_ITEM_IN_BAG, PLACE_ITEMUPGRADE, PLACE_BAG, pItem.GetParentItemSlotIdx(), pItem.GetItemSlotIdx())
    else:
        return False

    #
    UpdateSlotIcon()

    # 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 占싹뤄옙
    if bNeedToIconMoveEnd:
        GetIconMoveManager().IconMoveEnd()

    return True

def UpdateSlotIcon(self, arg1) -> "VOID":
    # Info Wnd 占쏙옙占쏙옙
    if m_nMouseOnIdx >= 0 and GetInfoWndManager().GetRequestGui() == DIALOG_ITEM_CHANGE_BATTLE_ATTRIBUTE:
        ShowInfoWnd(True, m_nMouseOnIdx)

    # UpgradeReady���½� ��ī���� ���� �����ؼ� �ٲ������ �ٽ� ����
    if m_eState == STATE_UPGRADE_READY:
        SetState(STATE_UPGRADE_READY)

# 占쏙옙占시듸옙占쏙옙icon
def SetUpgradeItem(self, pUpgradeItem) -> "VOID":
    if not pUpgradeItem:
        NTL_ASSERTFAIL("CItemChangeBattleAttributeGui::SetUpgrade : Slot Fail or Invalid Icon")
        return

    m_pUpgradeItem = pUpgradeItem
    m_surSlot[SLOT_ITEM].SetTexture((gui.CTexture*)pUpgradeItem.GetIcon().GetImage())
    SetAttributeSlotEffect(SLOT_ITEM, True)
    UpdateCurrentBattleAttribute()


def SetOfferItem(self, nSlotIdx, pOfferItem) -> "VOID":
    if not pOfferItem or not IsValidIdx(nSlotIdx):
        NTL_ASSERTFAIL("CItemChangeBattleAttributeGui::SetOfferItem : Slot Fail or Invalid Icon")
        return

    # ������ ���׷��̵� ���ο��� �����϶� ���� ����Ʈ�� �����. DeleteHoipoiStone�� ���׷��̵� â���� ��������� ȣ��ȴ�.
    if m_pOfferItem:
        m_surSlot[nSlotIdx].UnsetTexture()
        SetAttributeSlotEffect(m_nOfferItemBattleSlotIdx, False)

    m_pOfferItem = pOfferItem

    m_uiOfferItemParentSlotIdx = m_pOfferItem.GetParentItemSlotIdx()
    m_uiOfferItemSlotIdx = m_pOfferItem.GetItemSlotIdx()

    m_nOfferItemBattleSlotIdx = nSlotIdx
    m_surSlot[nSlotIdx].SetTexture((gui.CTexture*)pOfferItem.GetIcon().GetImage())

    SetAttributeSlotEffect(nSlotIdx, True)

    Logic_PlayGUISound(GSD_SYSTEM_ITEM_LIGHT_ON)

def DeleteUpgradeItem(self, arg1) -> "VOID":
    if m_pUpgradeItem:
        CDboEventGenerator.DialogEvent(DIALOGEVENT_END_UPGRADE_ITEM_IN_BAG, PLACE_ITEMUPGRADE, PLACE_BAG, m_pUpgradeItem.GetParentItemSlotIdx(), m_pUpgradeItem.GetItemSlotIdx())

        m_surSlot[SLOT_ITEM].SetTexture((gui.CTexture*)None)
        m_pUpgradeItem = None
        m_byUpgradeItemBattleAttribute = BATTLE_ATTRIBUTE_NONE

        SetAttributeSlotEffect(SLOT_ITEM, False)

    if m_eState != STATE_RESULT:
        SetState(STATE_NONE)

def DeleteOfferItem(self, bReplace) -> "VOID":
    if m_uiOfferItemParentSlotIdx != INVALID_INDEX:
        CDboEventGenerator.DialogEvent(DIALOGEVENT_END_UPGRADE_ITEM_IN_BAG, PLACE_ITEMUPGRADE, PLACE_BAG, m_uiOfferItemParentSlotIdx, m_uiOfferItemSlotIdx)

        m_pOfferItem = None
        m_uiOfferItemParentSlotIdx = INVALID_INDEX
        m_uiOfferItemSlotIdx = INVALID_INDEX

        SetAttributeSlotEffect(m_nOfferItemBattleSlotIdx, False)
        m_surSlot[m_nOfferItemBattleSlotIdx].SetTexture((gui.CTexture*)None)
        m_nOfferItemBattleSlotIdx = -1

        # Info
        if m_pUpgradeItem and bReplace == False:
            pInfo = GetDisplayStringManager().GetString("DST_ITEMUPGRADE_MSG_MINLEVEL_ITEM_IN")
            m_phtmlInfoText.SetHtmlFromMemory(pInfo, wcslen(pInfo))

# peessiupgrade : If it disappears, it should be received and processed.
def SetResult(self, wResultcode, byBattleAttribute) -> "VOID":
    NTL_ASSERT(m_pUpgradeItem, "CItemChangeBattleAttributeGui::HandleEvents : UpgradeItem Must be Present!")

    # execption.. --;; �����޽����� ��Ŷ�ڵ鷯���� ó���ȴ�.
    if wResultcode != GAME_SUCCESS:
        SetState(STATE_UPGRADE_READY)
        return

    pUpgradeItemAttr = CNtlSobItemAttr(m_pUpgradeItem.GetSobAttr())

    if byBattleAttribute == m_byUpgradeItemBattleAttribute or (m_uiOfferItemParentSlotIdx != INVALID_INDEX and byBattleAttribute != GetAttributeFromSlot()):
        m_pflsResult.Load(ITEMUPGRADEGUI_FAIL_FLASHFILE)
        m_pflsResult.PlayMovie(True)
    else:
        m_pflsResult.Load(ITEMUPGRADEGUI_SUCCESS_FLASHFILE)
        m_pflsResult.PlayMovie(True)

    # remove the offer item
    DeleteOfferItem()

    SetState(STATE_RESULT)

    UpdateCurrentBattleAttribute()

def SetState(self, eState) -> "VOID":
    m_pbtnExit.ClickEnable(True)
    m_pbtnCompound.ClickEnable(False)

    DisableSlot(False)

    pInfo: "WCHAR" = None

    match eState:
        case STATE_NONE:
            # Info
            pInfo = GetDisplayStringManager().GetString("DST_ITEMUPGRADE_MSG_SLOT_IS_EMPTY")
            m_phtmlInfoText.SetHtmlFromMemory(pInfo, wcslen(pInfo))

            if GetIconMoveManager().IsActive():
                ShowIconDestination(True)

            #if( m_BackFocus.m_eSlotEffect != stSLOTEFFECT::SLOT_EFFECT_NONE )
            m_BackFocus.SetState(stSLOTEFFECT.SLOT_EFFECT_ON)
        break
        case STATE_UPGRADE_READY:
            # Info
            if m_pOfferItem == None:
                pInfo = GetDisplayStringManager().GetString("DST_ITEMUPGRADE_MSG_MINLEVEL_ITEM_IN")
                m_phtmlInfoText.SetHtmlFromMemory(pInfo, wcslen(pInfo))
            else:
                pInfo = GetDisplayStringManager().GetString("DST_ITEMUPGRADE_MSG_BLACK_HOIPOISTONE_IN")
                m_phtmlInfoText.SetHtmlFromMemory(pInfo, wcslen(pInfo))

            # enable change attribute Button
            m_pbtnCompound.ClickEnable(True)

            #if( m_BackFocus.m_eSlotEffect != stSLOTEFFECT::SLOT_EFFECT_NONE )
            m_BackFocus.SetState(stSLOTEFFECT.SLOT_EFFECT_ON)
        break
        case TATE_UPGRADE_CONFIRM:
            DisableSlot(True)

            pSobItemAttr = CNtlSobItemAttr(m_pUpgradeItem.GetSobAttr())

            dwPrice = Dbo_GetChargeItemBattleAttributeChange(pSobItemAttr.GetRank(), pSobItemAttr.GetItemTbl().byNeed_Min_Level)

            if m_pOfferItem:
                nPercent = 70
                GetAlarmManager().FormattedAlarmMessage("DST_CHANGE_ITEMBATTLEATTR_TWO_MSG", False, None, Logic_FormatZeni(dwPrice), nPercent)
            else:
                nPercent = 50
                GetAlarmManager().FormattedAlarmMessage("DST_CHANGE_ITEMBATTLEATTR_ONE_MSG", False, None, Logic_FormatZeni(dwPrice), nPercent)
        break
        case STATE_UPGRADE_PROCESS:
            DisableSlot(True)

            m_pflsUpgradeEffect.Load(ITEMUPGRADEGUI_PROCESS_FLASHFILE)

            m_pflsUpgradeEffect.RestartMovie()
            m_pflsUpgradeEffect.Show(True)
        break
        case STATE_PACKETWAIT:
            DisableSlot(True)

            # Exit button disabled !!!
            m_pbtnExit.ClickEnable(False)
        break
        case STATE_RESULT:
            DisableSlot(True)
            m_pdlgResult.Show(True)
        break

    m_eState = eState

# peessiupgrade : Info window check ��Ϣ���ڼ��
def ShowInfoWnd(self, bShow, nMouseOnIdx=-1 */) -> "VOID":
    if nMouseOnIdx >= NUM_SLOT:
        return

    if bShow:
        rtScreen = m_pThis.GetScreenRect()

        if nMouseOnIdx == SLOT_ITEM:
            if m_pUpgradeItem:
                GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_ITEM, m_rtSlot[nMouseOnIdx].left + rtScreen.left, m_rtSlot[nMouseOnIdx].top + rtScreen.top, GetSlotObject(nMouseOnIdx), DIALOG_ITEM_CHANGE_BATTLE_ATTRIBUTE)
            else:
                GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_JUST_WTEXT, m_rtSlot[nMouseOnIdx].left + rtScreen.left, m_rtSlot[nMouseOnIdx].top + rtScreen.top, GetDisplayStringManager().GetString("DST_ITEMUPGRADE_INFO_ITEM_SLOT"), DIALOG_ITEM_CHANGE_BATTLE_ATTRIBUTE)
        else:
            if m_eState != STATE_UPGRADE_PROCESS and m_eState != STATE_PACKETWAIT and m_eState != STATE_RESULT:
                if m_pOfferItem:
                    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_ITEM, m_rtSlot[nMouseOnIdx].left + rtScreen.left, m_rtSlot[nMouseOnIdx].top + rtScreen.top, GetSlotObject(nMouseOnIdx), DIALOG_ITEM_CHANGE_BATTLE_ATTRIBUTE)
                else:
                    # 占싯댐옙占쏙옙刻占쏙옙占쌩몌옙침占쏙옙占쏙옙占쏙옙
                    sBattleAttr: "stINFOWND_BATTLEATTR" = None
                    sBattleAttr.eBattleAttrInfoType = stINFOWND_BATTLEATTR.TYPE_ATTR_UPGRADE

                    match nMouseOnIdx:
                        case SLOT_HONEST:
                            sBattleAttr.bySourceWeaponAttr = BATTLE_ATTRIBUTE_HONEST
                            sBattleAttr.bySourceArmorAttr = BATTLE_ATTRIBUTE_HONEST
                            break
                        case SLOT_STRANGE:
                            sBattleAttr.bySourceWeaponAttr = BATTLE_ATTRIBUTE_STRANGE
                            sBattleAttr.bySourceArmorAttr = BATTLE_ATTRIBUTE_STRANGE
                            break
                        case SLOT_WILD:
                            sBattleAttr.bySourceWeaponAttr = BATTLE_ATTRIBUTE_WILD
                            sBattleAttr.bySourceArmorAttr = BATTLE_ATTRIBUTE_WILD
                            break
                        case SLOT_ELEGANT:
                            sBattleAttr.bySourceWeaponAttr = BATTLE_ATTRIBUTE_ELEGANCE
                            sBattleAttr.bySourceArmorAttr = BATTLE_ATTRIBUTE_ELEGANCE
                            break
                        case SLOT_FUNNY:
                            sBattleAttr.bySourceWeaponAttr = BATTLE_ATTRIBUTE_FUNNY
                            sBattleAttr.bySourceArmorAttr = BATTLE_ATTRIBUTE_FUNNY
                            break
                        case _:
                            return

                    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_BATTLEATTRIBUTE, m_rtSlot[nMouseOnIdx].left + rtScreen.left, m_rtSlot[nMouseOnIdx].top + rtScreen.top, (VOID*)&sBattleAttr, DIALOG_ITEM_CHANGE_BATTLE_ATTRIBUTE)
    else:
        GetInfoWndManager().ShowInfoWindow(False)

def SendItemChangeBattleAttributePacket(self) -> None:
    byItemPlace = m_pUpgradeItem.GetParentItemSlotIdx() + CONTAINER_TYPE_BAG1
    byItemPos = m_pUpgradeItem.GetItemSlotIdx()

    byAdditialItemPlace = INVALID_BYTE
    byAdditialItemPos = INVALID_BYTE
    byAdditionalAttribute = INVALID_BYTE

    UpdateCurrentBattleAttribute()

    if m_pOfferItem:
        byAdditialItemPlace = m_pOfferItem.GetParentItemSlotIdx() + CONTAINER_TYPE_BAG1
        byAdditialItemPos = m_pOfferItem.GetItemSlotIdx()

        byAdditionalAttribute = GetAttributeFromSlot()


    GetDboGlobal().GetGamePacketGenerator().SendItemChangeBattleAttributeReq(m_hNPCSerial, byItemPlace, byItemPos, byAdditialItemPlace, byAdditialItemPos, byAdditionalAttribute)
    SetState(STATE_PACKETWAIT)

def UpdateCurrentBattleAttribute(self) -> None:
    if m_pUpgradeItem:
        pUpgradeItemAttr = CNtlSobItemAttr(m_pUpgradeItem.GetSobAttr())
        m_byUpgradeItemBattleAttribute = pUpgradeItemAttr.GetBattleAttribute()

def ShowIconDestination(self, isPick) -> "VOID":
    if isPick:
        if GetIconMoveManager().GetSrcPlace() == PLACE_BAG:
            if m_eState == STATE_UPGRADE_PROCESS or m_eState == STATE_PACKETWAIT or m_eState == STATE_RESULT:
                return
            else:
                pSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject(GetIconMoveManager().GetSrcSerial()))
                NTL_ASSERT(pSobItem, "CItemChangeBattleAttributeGui::ShowIconDestination : pSobItem is must be present!")

                pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())
                NTL_ASSERT(pSobItemAttr, "CItemChangeBattleAttributeGui::ShowIconDestination : pSobItemAttr is must be present!")

                if m_pUpgradeItem == None and IsUpgradableItem(pSobItemAttr):
                    m_anFocusEffect[SLOT_ITEM] |= SLOT_FOCUS_CAN_MOVE
                elif IsValidOfferItem(pSobItemAttr):
                    for i in range(0, NUM_SLOTEFFECT):
                        m_anFocusEffect[i] = m_anFocusEffect[i] | SLOT_FOCUS_CAN_MOVE
        elif GetIconMoveManager().GetSrcPlace() == PLACE_ITEMUPGRADE:
            if m_eState == STATE_UPGRADE_PROCESS or m_eState == STATE_PACKETWAIT or m_eState == STATE_RESULT:
                return
            else:
                # Item 占쏙옙 占쏙옙占쏙옙占쏙옙占식울옙占쏙옙 Pickup占쏙옙 占쏙옙占쏙옙 占십는댐옙.
                for i in range(0, NUM_SLOTEFFECT):
                    m_anFocusEffect[i] = m_anFocusEffect[i] | SLOT_FOCUS_CAN_MOVE
    else:
        for i in range(0, NUM_SLOT):
            m_anFocusEffect[i] = m_anFocusEffect[i] & ~SLOT_FOCUS_CAN_MOVE

def DisableSlot(self, bDisable) -> "VOID":
    for i in range(0, NUM_SLOT):
        m_asurDisableSlot[i].Show(bDisable)

def ClickEffect(self, bPush, nSlotIdx=-1 */) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    if bPush:
        m_surSlot[nSlotIdx].SetRect(rtScreen.left + m_rtSlot[nSlotIdx].left + ICONPUSH_SIZEDIFF, rtScreen.top + m_rtSlot[nSlotIdx].top + ICONPUSH_SIZEDIFF, rtScreen.left + m_rtSlot[nSlotIdx].right - ICONPUSH_SIZEDIFF, rtScreen.top + m_rtSlot[nSlotIdx].bottom - ICONPUSH_SIZEDIFF)
    elif m_nPushDownIndex >= 0:
        m_surSlot[m_nPushDownIndex].SetRect(rtScreen.left + m_rtSlot[m_nPushDownIndex].left, rtScreen.top + m_rtSlot[m_nPushDownIndex].top, rtScreen.left + m_rtSlot[m_nPushDownIndex].right, rtScreen.top + m_rtSlot[m_nPushDownIndex].bottom)

    m_nPushDownIndex = nSlotIdx

# 占쏙옙占쏙옙占쏙옙占쌉꾼듸옙槻占쏙옙
def SetAttributeSlotEffect(self, nSlotIdx, bInSlot) -> "VOID":
    if nSlotIdx >= NUM_SLOT:
        return

    if bInSlot:
        if nSlotIdx == SLOT_ITEM:  # ���������װ��
            if not m_pOfferItem:
                m_aSlotEffect[SLOT_ITEM].m_surSlotEffect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemChangeBattleAtt.srf", "srfItemEffectNone"))
            else:
                match m_nOfferItemBattleSlotIdx:
                    case SLOT_HONEST:
                        m_aSlotEffect[SLOT_ITEM].m_surSlotEffect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemChangeBattleAtt.srf", "srfItemEffectHonest"))
                        break
                    case SLOT_STRANGE:
                        m_aSlotEffect[SLOT_ITEM].m_surSlotEffect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemChangeBattleAtt.srf", "srfItemEffectStrange"))
                        break
                    case SLOT_WILD:
                        m_aSlotEffect[SLOT_ITEM].m_surSlotEffect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemChangeBattleAtt.srf", "srfItemEffectWild"))
                        break
                    case SLOT_ELEGANT:
                        m_aSlotEffect[SLOT_ITEM].m_surSlotEffect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemChangeBattleAtt.srf", "srfItemEffectElegant"))
                        break
                    case SLOT_FUNNY:
                        m_aSlotEffect[SLOT_ITEM].m_surSlotEffect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemChangeBattleAtt.srf", "srfItemEffectFunny"))
                        break

            rtScreen = m_pThis.GetScreenRect()
            m_aSlotEffect[SLOT_ITEM].m_surSlotEffect.SetPosition(rtScreen.left + m_aSlotEffect[SLOT_ITEM].m_rtEffectSlot.left, rtScreen.top + m_aSlotEffect[SLOT_ITEM].m_rtEffectSlot.top)
            m_aSlotEffect[SLOT_ITEM].SetState(stSLOTEFFECT.SLOT_EFFECT_ON)
        else:  # hoipoi stone slot ���ʯͷ��
            if m_pUpgradeItem:
                m_TempItemSlot.m_surSlotEffect.SetSurface(*m_aSlotEffect[SLOT_ITEM].m_surSlotEffect.GetSurface())

                match m_nOfferItemBattleSlotIdx:
                    case SLOT_HONEST:
                        m_aSlotEffect[SLOT_ITEM].m_surSlotEffect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemChangeBattleAtt.srf", "srfItemEffectHonest"))
                        break
                    case SLOT_STRANGE:
                        m_aSlotEffect[SLOT_ITEM].m_surSlotEffect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemChangeBattleAtt.srf", "srfItemEffectStrange"))
                        break
                    case SLOT_WILD:
                        m_aSlotEffect[SLOT_ITEM].m_surSlotEffect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemChangeBattleAtt.srf", "srfItemEffectWild"))
                        break
                    case SLOT_ELEGANT:
                        m_aSlotEffect[SLOT_ITEM].m_surSlotEffect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemChangeBattleAtt.srf", "srfItemEffectElegant"))
                        break
                    case SLOT_FUNNY:
                        m_aSlotEffect[SLOT_ITEM].m_surSlotEffect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemChangeBattleAtt.srf", "srfItemEffectFunny"))
                        break

                rtScreen = m_pThis.GetScreenRect()
                m_aSlotEffect[SLOT_ITEM].m_surSlotEffect.SetPosition(rtScreen.left + m_aSlotEffect[SLOT_ITEM].m_rtEffectSlot.left, rtScreen.top + m_aSlotEffect[SLOT_ITEM].m_rtEffectSlot.top)
                m_aSlotEffect[SLOT_ITEM].SetState(stSLOTEFFECT.SLOT_EFFECT_ON)

                m_TempItemSlot.m_surSlotEffect.SetPosition(rtScreen.left + m_TempItemSlot.m_rtEffectSlot.left, rtScreen.top + m_TempItemSlot.m_rtEffectSlot.top)
                m_TempItemSlot.SetState(stSLOTEFFECT.SLOT_EFFECT_OFF)

            m_aSlotEffect[nSlotIdx].SetState(stSLOTEFFECT.SLOT_EFFECT_ON)
    else:
        if nSlotIdx == SLOT_ITEM:
            m_aSlotEffect[SLOT_ITEM].SetState(stSLOTEFFECT.SLOT_EFFECT_OFF)
        else:
            # Only when the Hoi Poi Stone has completely disappeared, the original slot is turned to a no-attribute effect.
            if m_pUpgradeItem and not m_pOfferItem:
                m_TempItemSlot.m_surSlotEffect.SetSurface(*m_aSlotEffect[SLOT_ITEM].m_surSlotEffect.GetSurface())
                m_aSlotEffect[SLOT_ITEM].m_surSlotEffect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemChangeBattleAtt.srf", "srfItemEffectNone"))

                rtScreen = m_pThis.GetScreenRect()
                m_aSlotEffect[SLOT_ITEM].m_surSlotEffect.SetPosition(rtScreen.left + m_aSlotEffect[SLOT_ITEM].m_rtEffectSlot.left, rtScreen.top + m_aSlotEffect[SLOT_ITEM].m_rtEffectSlot.top)
                m_aSlotEffect[SLOT_ITEM].SetState(stSLOTEFFECT.SLOT_EFFECT_ON)

                m_TempItemSlot.m_surSlotEffect.SetPosition(rtScreen.left + m_TempItemSlot.m_rtEffectSlot.left, rtScreen.top + m_TempItemSlot.m_rtEffectSlot.top)
                m_TempItemSlot.SetState(stSLOTEFFECT.SLOT_EFFECT_OFF)

            m_aSlotEffect[nSlotIdx].SetState(stSLOTEFFECT.SLOT_EFFECT_OFF)

# 占싻뙤듸옙占쏙옙占실뤄옙占실울옙占쌉몌옙침占쏙옙占쏙옙占쏙옙
def IsUpgradableItem(self, pItemAttr) -> "RwBool":
    if pItemAttr.IsNeedToIdentify():
        return False

    pData = pItemAttr.GetItemTbl()

    if not pData:
        return False

    return Dbo_CanChangeItemBattleAttribute(pData.byEquip_Type, pData.byItem_Type) ? True : False

# 占싻띰옙占써묩占쏙옙陋占쏙옙占실뤄옙占쏙옙槻
def IsValidOfferItem(self, pItemAttr) -> "RwBool":
    pData = pItemAttr.GetItemTbl()

    if not m_pUpgradeItem:
        return True

    pUpgradeItemAttr = CNtlSobItemAttr(m_pUpgradeItem.GetSobAttr())
    pItemData = pUpgradeItemAttr.GetItemTbl()
    NTL_ASSERT(pItemData, "CItemChangeBattleAttributeGui::IsValidOfferItem : Item Must have ItemTable")

    if pData.byNeed_Min_Level >= pItemData.byNeed_Min_Level and pItemAttr.GetRank() >= pUpgradeItemAttr.GetRank() and pItemAttr.GetGrade() == 0:
        return True

    return False


def IsValidIconPickup(self, nClickIdx) -> "RwBool":
    if m_eState == STATE_UPGRADE_PROCESS or m_eState == STATE_PACKETWAIT or m_eState == STATE_RESULT:
        GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_NOTIFY_CANNOT_CONTROL_STATE")
        return False

    if IsEmptySlot(nClickIdx):
        return False
    elif IsUpgradeItemSlot(nClickIdx):
        GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_NOTIFY_CANNOT_PICKUP_UPGRADE_ITEM")
        return False

    return True

def IsValidRightBtnProc(self, nClickIdx) -> "RwBool":
    if m_eState == STATE_UPGRADE_PROCESS or m_eState == STATE_PACKETWAIT or m_eState == STATE_RESULT:
        GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_NOTIFY_CANNOT_CONTROL_STATE")
        return False

    if IsEmptySlot(nClickIdx):
        return False

    return True

def IsValidIdx(self, nIdx) -> "RwBool":
    if nIdx >= 0 and nIdx < NUM_SLOT:
        return True

    return False

def IsEmptySlot(self, nSlotIdx) -> "RwBool":
    if nSlotIdx == SLOT_ITEM:
        if m_pUpgradeItem:
            return False
        else:
            return True
    else:
        if m_nOfferItemBattleSlotIdx == nSlotIdx:
            return False
        else:
            return True

def IsUpgradeItemSlot(self, nSlotIdx) -> "RwBool":
    return (SLOT_ITEM == nSlotIdx) ? True : False

def IsOfferItemSlot(self, nSlotIdx) -> "RwBool":
    return (m_nOfferItemBattleSlotIdx == nSlotIdx) ? True : False

def GetAttributeFromSlot(self) -> "BYTE":
    if m_pOfferItem:
        match m_nOfferItemBattleSlotIdx:
            case SLOT_HONEST:
                return BATTLE_ATTRIBUTE_HONEST
            case SLOT_STRANGE:
                return BATTLE_ATTRIBUTE_STRANGE
            case SLOT_WILD:
                return BATTLE_ATTRIBUTE_WILD
            case SLOT_ELEGANT:
                return BATTLE_ATTRIBUTE_ELEGANCE
            case SLOT_FUNNY:
                return BATTLE_ATTRIBUTE_FUNNY

            case _:
                return INVALID_BYTE

    return INVALID_BYTE

def GetSlotObject(self, nSlotIdx) -> "CNtlSobItem":
    if IsUpgradeItemSlot(nSlotIdx):
        return m_pUpgradeItem
    elif IsOfferItemSlot(nSlotIdx):
        return m_pOfferItem

    return None

def OnMouseDown(self, key) -> "VOID":
    nClickIdx = GetChildSlotIdx(key.m_fX, key.m_fY)

    if nClickIdx < 0:
        return

    if not GetIconMoveManager().IsActive():
        ClickEffect(True, nClickIdx)

    if m_asurDisableSlot[nClickIdx].IsShow():
        return

    if key.m_nID == UD_LEFT_BUTTON:
        if GetIconMoveManager().IsActive():
            m_nLSelectedSlotIdx = nClickIdx
        else:
            if IsValidIconPickup(nClickIdx):
                m_nLSelectedSlotIdx = nClickIdx
    elif key.m_nID == UD_RIGHT_BUTTON:
        if not GetIconMoveManager().IsActive():
            if IsValidRightBtnProc(nClickIdx):
                if nClickIdx == SLOT_ITEM:
                    if m_pUpgradeItem:
                        m_nRSelectedSlotIdx = nClickIdx
                else:
                    if nClickIdx == m_nOfferItemBattleSlotIdx:
                        m_nRSelectedSlotIdx = nClickIdx

    m_pThis.CaptureMouse()

    if m_nLSelectedSlotIdx >= 0 and m_nRSelectedSlotIdx >= 0:
        m_nLSelectedSlotIdx = -1
        m_nRSelectedSlotIdx = -1
        m_pThis.ReleaseMouse()
        ClickEffect(False)

def OnMouseUp(self, key) -> "VOID":
    nClickIdx = GetChildSlotIdx(key.m_fX, key.m_fY)
    ClickEffect(False)

    m_pThis.ReleaseMouse()

    if nClickIdx < 0 or not IsShow():
        m_nLSelectedSlotIdx = -1
        m_nRSelectedSlotIdx = -1
        return

    if key.m_nID == UD_LEFT_BUTTON:
        if nClickIdx == m_nLSelectedSlotIdx:
            if GetIconMoveManager().IsActive():
                if GetIconMoveManager().GetSrcSerial() != INVALID_SERIAL_ID:
                    SetItemSlot(GetIconMoveManager().GetSrcSerial(), GetIconMoveManager().GetSrcPlace(), GetIconMoveManager().GetSrcSlotIdx(), nClickIdx, True)
            else:
                if IsOfferItemSlot(nClickIdx):
                    GetIconMoveManager().IconMovePickUp(m_pOfferItem.GetSerialID(), PLACE_ITEMUPGRADE, nClickIdx, 1, m_pOfferItem.GetIcon().GetImage())

        m_nLSelectedSlotIdx = -1
    elif key.m_nID == UD_RIGHT_BUTTON:
        if nClickIdx == m_nRSelectedSlotIdx:
            if not GetIconMoveManager().IsActive():
                if nClickIdx == SLOT_ITEM:
                    DeleteUpgradeItem()
                    DeleteOfferItem()
                else:
                    DeleteOfferItem()

                # Info Wnd 占쏙옙占쏙옙
                if m_nMouseOnIdx >= 0 and GetInfoWndManager().GetRequestGui() == DIALOG_ITEM_CHANGE_BATTLE_ATTRIBUTE:
                    ShowInfoWnd(True, m_nMouseOnIdx)

        m_nRSelectedSlotIdx = -1

def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID":
    nMouseOnIdx = GetChildSlotIdx(nXPos, nYPos)

    if nMouseOnIdx >= 0:
        m_anFocusEffect[nMouseOnIdx] = m_anFocusEffect[nMouseOnIdx] | SLOT_FOCUS

        if m_nMouseOnIdx != nMouseOnIdx:
            m_anFocusEffect[m_nMouseOnIdx] = m_anFocusEffect[m_nMouseOnIdx] & ~SLOT_FOCUS
            m_nMouseOnIdx = nMouseOnIdx

            ShowInfoWnd(True, m_nMouseOnIdx)

            if nMouseOnIdx == m_nPushDownIndex:
                ClickEffect(True, nMouseOnIdx)
            elif m_nPushDownIndex >= 0:
                ClickEffect(False, m_nPushDownIndex)
    else:
        if m_nMouseOnIdx >= 0:
            m_anFocusEffect[m_nMouseOnIdx] = m_anFocusEffect[m_nMouseOnIdx] & ~SLOT_FOCUS
            m_nMouseOnIdx = -1
            if m_nPushDownIndex >= 0:
                ClickEffect(False, m_nPushDownIndex)
            ShowInfoWnd(False)

def OnMouseOut(self, pComponent) -> "VOID":
    if m_nMouseOnIdx >= 0:
        m_anFocusEffect[m_nMouseOnIdx] = m_anFocusEffect[m_nMouseOnIdx] & ~SLOT_FOCUS
        m_nMouseOnIdx = -1
        if m_nPushDownIndex >= 0:
            ClickEffect(False, m_nPushDownIndex)
        ShowInfoWnd(False)

# 占싯댐옙占쏙옙횡 占쌨몌옙貫占쌘듸옙占승듸옙친占쏙옙
def OnPaint(self, arg1) -> "VOID":
    m_BackFocus.m_surSlotEffect.Render()

    if m_pUpgradeItem:
        m_surSlot[SLOT_ITEM].Render()


    if m_nOfferItemBattleSlotIdx >= 0:
        m_surSlot[m_nOfferItemBattleSlotIdx].Render()

    for i in range(0, NUM_SLOT):
        if m_anFocusEffect[i]:
            m_asurFocus[i].Render()

        m_asurDisableSlot[i].Render()
        m_aSlotEffect[i].m_surSlotEffect.Render()

    m_TempItemSlot.m_surSlotEffect.Render()

def OnMove(self, nXPos, nYPos) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()
    rect: "CRectangle" = None

    for i in range(0, NUM_SLOT):
        m_surSlot[i].SetPosition(rtScreen.left + m_rtSlot[i].left, rtScreen.top + m_rtSlot[i].top)
        m_asurFocus[i].SetPosition(rtScreen.left + m_rtSlot[i].left, rtScreen.top + m_rtSlot[i].top)
        m_asurDisableSlot[i].SetPosition(rtScreen.left + m_rtSlot[i].left, rtScreen.top + m_rtSlot[i].top)
        m_aSlotEffect[i].m_surSlotEffect.SetPosition(rtScreen.left + m_aSlotEffect[i].m_rtEffectSlot.left, rtScreen.top + m_aSlotEffect[i].m_rtEffectSlot.top)

    m_TempItemSlot.m_surSlotEffect.SetPosition(rtScreen.left + m_TempItemSlot.m_rtEffectSlot.left, rtScreen.top + m_TempItemSlot.m_rtEffectSlot.top)
    m_BackFocus.m_surSlotEffect.SetPosition(rtScreen.left + m_BackFocus.m_rtEffectSlot.left, rtScreen.top + m_BackFocus.m_rtEffectSlot.top)

def OnClickExitBtn(self, pComponent) -> "VOID":
    if m_eState == STATE_PACKETWAIT:
        return

    GetDialogManager().CloseDialog(DIALOG_ITEM_CHANGE_BATTLE_ATTRIBUTE)

def OnClickCompoundBtn(self, pComponent) -> "VOID":
    if m_eState != STATE_UPGRADE_READY:
        return

    SetState(TATE_UPGRADE_CONFIRM)

    if GetIconMoveManager().GetSrcPlace() == PLACE_ITEMUPGRADE:
        GetIconMoveManager().IconMoveEnd()

def OnClickCloseResult(self, pComponent) -> "VOID":
    if m_pUpgradeItem:
        SetState(STATE_UPGRADE_READY)
    else:
        SetState(STATE_NONE)

    DestroyResultDialog()

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE(DIALOG_ITEM_CHANGE_BATTLE_ATTRIBUTE, key.m_fX, key.m_fY)

def OnCaptureMouseWheel(self, nFlag, sDelta, pos) -> "VOID":
    pScrollBar = m_phtmlInfoText.GetScrollBar()

    nValue = pScrollBar.GetValue()
    nMaxValue = pScrollBar.GetMaxValue()
    nDelta = nValue - (sDelta * 18) / GUI_MOUSE_WHEEL_DELTA

    if nDelta < 0:
        nDelta = 0
    elif nDelta > nMaxValue:
        nDelta = nMaxValue

    pScrollBar.SetValue(nDelta)

def OnChangeAttributeEffectEnd(self, pComponent) -> "VOID":
    m_pflsUpgradeEffect.Show(False)
    SendItemChangeBattleAttributePacket()

def OnChangeAttributeResultEffectEnd(self, pComponent) -> None:
    if m_pUpgradeItem:
        SetState(STATE_UPGRADE_READY)
    else:
        SetState(STATE_NONE)

    DestroyResultDialog()
