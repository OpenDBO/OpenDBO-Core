# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/StatusWindowGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/StatusWindowGui.cpp` (2484 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿#include "precomp_dboclient.h"

# shared
from NtlItem import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)

# core
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from gui_renderer import *  # noqa: F403 (it is fine)
from gui_texture import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# Table
from ItemTable import *  # noqa: F403 (it is fine)
from ItemMixExpTable import *  # noqa: F403 (it is fine)
from CharTitleTable import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobIcon import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobMonster import *  # noqa: F403 (it is fine)
from NtlSobMonsterAttr import *  # noqa: F403 (it is fine)

from NtlStorageManager import *  # noqa: F403 (it is fine)
from NtlStorageGroupScouter import *  # noqa: F403 (it is fine)

# DBO
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from PopupManager import *  # noqa: F403 (it is fine)
from ChatGui import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from GuiFunctor import *  # noqa: F403 (it is fine)

# Self
from StatusWindowGui import *  # noqa: F403 (it is fine)

#//////////////////////////////////////////////////////////////////////////////
# ! Define
MAX_STACK_NUM_WIDTH = 20
MAX_STACK_NUM_HEIGHT = 20

YELLOW_TEXT_COLOR = RGB( 0xFF, 0xD1, 0x44 )
BLUE_TEXT_COLOR = RGB( 0x9B, 0xE2, 0xFF )

# weight bar fill area inside the 180x18 frame
WEIGHT_BAR_FILL_X = 2
WEIGHT_BAR_FILL_Y = 3
WEIGHT_BAR_FILL_WIDTH = 176
WEIGHT_BAR_FILL_HEIGHT = 12

# cut a surface out of the texture of surTexture, rect is relative to the owning panel
def MakeTextureSurface(surTexture, nX, nY, nWidth, nHeight, nUVLeft, nUVTop, nUVRight, nUVBottom) -> "gui.CSurface":
    surface = surTexture

    surface.m_SnapShot.rtRect.SetRectWH(nX, nY, nWidth, nHeight)

    if surface.m_pTexture and surface.m_pTexture.GetWidth() > 0 and surface.m_pTexture.GetHeight() > 0:
        fWidth = surface.m_pTexture.GetWidth()
        fHeight = surface.m_pTexture.GetHeight()

        surface.m_SnapShot.UVs[0] = nUVLeft / fWidth
        surface.m_SnapShot.UVs[1] = nUVTop / fHeight
        surface.m_SnapShot.UVs[2] = nUVRight / fWidth
        surface.m_SnapShot.UVs[3] = nUVBottom / fHeight

    surface.m_Original = surface.m_SnapShot

    return surface

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# ! AvatarTab
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

#//////////////////////////////////////////////////////////////////////////////
# ! Construction & Destruction

def __init__(self, arg1):
    m_pSelf = None

    m_nShowPickedUp = -1

    m_nLSelectedSlotIdx = -1
    m_nRSelectedSlotIdx = -1
    m_nMouseOnIndex = -1
    m_nPushDownIndex = -1
    m_nDragRotX = 0

    memset(m_arrFocusEffect, 0, len(m_arrFocusEffect))

    m_sBattleAttr.eBattleAttrInfoType = stINFOWND_BATTLEATTR.TYPE_ATTR_INVALID
    m_sBattleAttr.bySourceWeaponAttr = INVALID_BYTE
    m_sBattleAttr.byTargetWeaponAttr = INVALID_BYTE

    m_pnlWeight = None
    m_pstbWeightTitle = None
    m_pstbWeightCurrent = None
    m_pstbWeightSlash = None
    m_pstbWeightMax = None
    m_pstbWeightRate = None


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


#//////////////////////////////////////////////////////////////////////////////
# ! Operation
def IsShow(self, arg1) -> "RwBool":
    if not m_pSelf.IsVisible():
        return False

    if not m_pSelf.GetParent().IsVisible():
        return False

    return True


def Create(self, pParent) -> "RwBool":
    m_pSelf = gui.CDialog(pParent.GetComponent("dlgAvatar"))

    m_pstbBattleAttrTitle = gui.CStaticBox(pParent.GetComponent("sttAttrTitle"))

    for i in range(0, NUM_BASIC_STAT):
        szFilename = [ "sttSTR", "sttDEX", "sttCON", "sttENG", "sttSOL", "sttFOC" ]
        buf = [None] * 256  # was char[256]

        sprintf_s(buf, 256, "%s%s", szFilename[i], "Title")

        m_pstbBasicStat[i] = gui.CStaticBox(pParent.GetComponent(szFilename[i]))
        m_pstbBasicStatTitle[i] = gui.CStaticBox(pParent.GetComponent(buf))

    for i in range(0, NUM_PCINFO):
        szFilename = [ "sttName", "sttClass", "sttLevel", "sttAP" ]
        buf = [None] * 256  # was char[256]

        sprintf_s(buf, 256, "%s%s", szFilename[i], "Title")

        m_pstbPCInfo[i] = gui.CStaticBox(pParent.GetComponent(szFilename[i]))
        m_pstbPCInfoTitle[i] = gui.CStaticBox(pParent.GetComponent(buf))

    for i in range(0, NUM_STAT):
        szFilename = [ "sttLP", "sttEP", "sttEXP_Cur", "sttEXP_Max" ]

        m_pstbStat[i] = gui.CStaticBox(pParent.GetComponent(szFilename[i]))

    for i in range(0, NUM_COMBAT_STAT):
        szFilename = [ "stt%sAttack", "stt%sDefence", "stt%sCritical" ]
        buf = [None] * 256  # was char[256]
        buftitle = [None] * 256  # was char[256]

        sprintf_s(buf, 256, szFilename[i], "Physical")
        sprintf_s(buftitle, 256, "%s%s", buf, "Title")

        m_pstbPhysicalCombatStat[i] = gui.CStaticBox(pParent.GetComponent(buf))
        m_pstbPhysicalCombatStatTitle[i] = gui.CStaticBox(pParent.GetComponent(buftitle))

        sprintf_s(buf, 256, szFilename[i], "Energy")
        sprintf_s(buftitle, 256, "%s%s", buf, "Title")

        m_pstbEnergyCombatStat[i] = gui.CStaticBox(pParent.GetComponent(buf))
        m_pstbEnergyCombatStatTitle[i] = gui.CStaticBox(pParent.GetComponent(buftitle))

    for i in range(0, NUM_ETC_STAT):
        szFilename = [ "sttAttackRate", "sttDodgeRate" ]
        buf = [None] * 256  # was char[256]

        sprintf_s(buf, 256, "%s%s", szFilename[i], "Title")

        m_pstbETCStat[i] = gui.CStaticBox(pParent.GetComponent(szFilename[i]))
        m_pstbETCStatTitle[i] = gui.CStaticBox(pParent.GetComponent(buf))

    for i in range(0, NUM_DOT_DEFENCE_STAT):
        szFilename = [ "sttStomachacheDefence", "sttPoisonDefence", "sttBleedDefence", "sttBurnDefence" ]
        buf = [None] * 256  # was char[256]

        sprintf_s(buf, 256, "%s%s", szFilename[i], "Title")

        m_pstbDotDefenceStat[i] = gui.CStaticBox(pParent.GetComponent(szFilename[i]))
        m_pstbDotDefenceStatTitle[i] = gui.CStaticBox(pParent.GetComponent(buf))


    m_pstbPCCharacterTitle = gui.CStaticBox(pParent.GetComponent("sttCharTitle"))

    m_pbtnLeftRot = gui.CButton(pParent.GetComponent("btnLeftSpin"))
    m_pbtnRightRot = gui.CButton(pParent.GetComponent("btnRightSpin"))
    m_pbtnDragRot = gui.CButton(pParent.GetComponent("btnCharDrag"))

    m_pCbbCharTitle = gui.CComboBox(pParent.GetComponent("cbbCharTitleCombo"))
    m_slotCharTitleSelected = m_pCbbCharTitle.SigSelected().Connect(self, CStatusAvatarTab.OnCharTitleSelected)
    m_slotTitleComboHighlighted = m_pCbbCharTitle.GetListBox().SigHighlighted().Connect(self, CStatusAvatarTab.OnCharTitleComboHighlighted)
    m_slotTitleComboMouseLeave = m_pCbbCharTitle.GetListBox().SigMouseLeave().Connect(self, CStatusAvatarTab.OnCharTitleComboMouseLeave)
    m_slotTitleComboListToggled = m_pCbbCharTitle.SigListToggled().Connect(self, CStatusAvatarTab.OnCharTitleComboListToggled)

    m_pnlBattleAttribute = gui.CPanel(pParent.GetComponent("pnlOffenceAttr"))
    m_pnlBattleAttributeDefense = gui.CPanel(pParent.GetComponent("pnlDefenceAttr"))

    m_slotMouseDown = m_pSelf.SigMouseDown().Connect(self, CStatusAvatarTab.OnMouseDown)
    m_slotMouseUp = m_pSelf.SigMouseUp().Connect(self, CStatusAvatarTab.OnMouseUp)
    m_slotMouseMove = m_pSelf.SigMouseMove().Connect(self, CStatusAvatarTab.OnMouseMove)
    m_slotMove = m_pSelf.SigMove().Connect(self, CStatusAvatarTab.OnMove)
    m_slotMouseLeave = m_pSelf.SigMouseLeave().Connect(self, CStatusAvatarTab.OnMouseLeave)
    m_slotPaint = m_pSelf.SigPaint().Connect(self, CStatusAvatarTab.OnPaint)
    m_slotSlotPaint = m_pstbBattleAttrTitle.SigPaint().Connect(self, CStatusAvatarTab.OnSlotPaint)

    m_slotLeftRotBtnPress = m_pbtnLeftRot.SigPressed().Connect(self, CStatusAvatarTab.OnLeftRotBtnPress)
    m_slotLeftRotBtnRelease = m_pbtnLeftRot.SigReleased().Connect(self, CStatusAvatarTab.OnLeftRotBtnRelease)
    m_slotRightRotBtnPress = m_pbtnRightRot.SigPressed().Connect(self, CStatusAvatarTab.OnRightRotBtnPress)
    m_slotRightRotBtnRelease = m_pbtnRightRot.SigReleased().Connect(self, CStatusAvatarTab.OnRightRotBtnRelease)
    m_slotDragRotBtnPress = m_pbtnDragRot.SigPressed().Connect(self, CStatusAvatarTab.OnDragRotBtnPress)
    m_slotDragRotBtnRelease = m_pbtnDragRot.SigReleased().Connect(self, CStatusAvatarTab.OnDragRotBtnRelease)
    m_slotDragRotMouseMove = m_pbtnDragRot.SigMouseMove().Connect(self, CStatusAvatarTab.OnDragRotMouseMove)

    m_slotWeaponMouseEnter = m_pnlBattleAttribute.SigMouseEnter().Connect(self, CStatusAvatarTab.OnMouseBattleAttrEnter)
    m_slotWeaponMouseLeave = m_pnlBattleAttribute.SigMouseLeave().Connect(self, CStatusAvatarTab.OnMouseBattleAttrLeave)

    m_slotArmorMouseEnter = m_pnlBattleAttributeDefense.SigMouseEnter().Connect(self, CStatusAvatarTab.OnMouseBattleAttrDefenseEnter)
    m_slotArmorMouseLeave = m_pnlBattleAttributeDefense.SigMouseLeave().Connect(self, CStatusAvatarTab.OnMouseBattleAttrDefenseLeave)

    # weight bar
    m_pnlWeight = gui.CPanel(pParent.GetComponent("stdbLimitShame"))
    m_pstbWeightTitle = gui.CStaticBox(pParent.GetComponent("sttLimitShameText"))
    m_pstbWeightCurrent = gui.CStaticBox(pParent.GetComponent("sttLimitShameCurrentText"))
    m_pstbWeightSlash = gui.CStaticBox(pParent.GetComponent("sttLimitShametaste"))
    m_pstbWeightMax = gui.CStaticBox(pParent.GetComponent("sttLimitShameMaxText"))
    m_pstbWeightRate = gui.CStaticBox(pParent.GetComponent("sttLimitShameRate"))

    if m_pnlWeight:
        # any StatusWnd.srf surface on rsrStatus1 (wnd_status.png) works as texture source
        surTexture = GetNtlGuiManager().GetSurfaceManager().GetSurface("StatusWnd.srf", "srfLeftSpinUp")

        m_surWeightBack = MakeTextureSurface(surTexture, 0, 0, m_pnlWeight.GetWidth(), m_pnlWeight.GetHeight(), 239, 464, 461, 478)
        m_surWeightGreen = MakeTextureSurface(surTexture, WEIGHT_BAR_FILL_X, WEIGHT_BAR_FILL_Y, WEIGHT_BAR_FILL_WIDTH, WEIGHT_BAR_FILL_HEIGHT, 239, 442, 457, 452)
        m_surWeightRed = MakeTextureSurface(surTexture, WEIGHT_BAR_FILL_X, WEIGHT_BAR_FILL_Y, WEIGHT_BAR_FILL_WIDTH, WEIGHT_BAR_FILL_HEIGHT, 239, 453, 457, 463)

        m_slotWeightMouseEnter = m_pnlWeight.SigMouseEnter().Connect(self, CStatusAvatarTab.OnMouseWeightEnter)
        m_slotWeightMouseLeave = m_pnlWeight.SigMouseLeave().Connect(self, CStatusAvatarTab.OnMouseWeightLeave)

    if m_pstbWeightTitle:
        # the frm box is sized for the 2-glyph TW label
        m_pstbWeightTitle.SetPosition(4, 1)
        m_pstbWeightTitle.SetSize(46, 17)
        m_pstbWeightTitle.SetText(GetDisplayStringManager().GetString("DST_LIMTI_WEIGHT"))

    if m_pstbWeightSlash:
        m_pstbWeightSlash.SetText(L"/")

    # replaces the frm's srfLimitShameEmptyBg, which StatusWnd.srf doesn't define
    UpdateWeightData()


    # Equip Slot CoordSet
    SetSlotRectHardCode()
    SetTextHardCode()

    # load title
    LoadCharTitleCombo()

    # Tooltip
    SetAttributeToolTip()

    return True

def Destroy(self, arg1) -> "VOID":
    pass  # TODO(snake): port the rest of this


def UpdateBeforeCamera(self, fElapsed) -> "VOID":
    if not IsShow():
        return

    pCharProxy = CNtlSobCharProxy(GetNtlSLGlobal().GetSobAvatar().GetSobProxy())

    m_texCharacter.Load(pCharProxy.UIPcStatusWndRender())
    m_surCharacter.SetTexture(m_texCharacter)

def HandleEvents(self, msg) -> "VOID":
    # Equip 정보
    if msg.Id == g_EventSobInfoUpdate:
        if not IsShow():
            return

        pUpdate = SNtlEventSobInfoUpdate(msg.pData)

        if pUpdate.hSerialId != GetNtlSLGlobal().GetSobAvatar().GetSerialID():
            return

        if pUpdate.uiUpdateType & EVENT_AIUT_ITEM:
            UpdateEquipData()
        if pUpdate.uiUpdateType & EVENT_AIUT_ATTR:
            UpdateStatData()

            # 아바타의 Attribute ( Battle Attribute bonus ) 가 업데이트 되면 다시 계산해준다.
            CalcBattleAttribute()
            OnBattleAttributeRefresh()
    elif msg.Id == g_EventSobConvertClass:
        pData = SNtlEventSobConvertClass(msg.pData)

        if pData.hSerialId == GetNtlSLGlobal().GetSobAvatar().GetSerialID():
            m_pstbPCInfo[CLASS].SetText(Logic_GetClassName(pData.byClass))
    elif msg.Id == g_EventIconMoveClick:
        ShowIconDestination()
    elif msg.Id == g_EventPickedUpHide:
        nSlotIdx = msg.pData
        if nSlotIdx != PLACE_EQUIP:
            return

        ShowPickedUp(False)
    elif msg.Id == g_EventEnableItemIcon:
        pData = SDboEventEnableItemIcon(msg.pData)

        if pData.ePlace == PLACE_EQUIP:
            ShowDisableSlot(not pData.bEnable, pData.uiSlotIdx)
        elif pData.ePlace == PLACE_SCOUTER_SLOT:
            ShowDisableSlot(not pData.bEnable, EQUIP_SLOT_TYPE_SCOUTER)
    elif msg.Id == g_EventSubWeaponActive:
        pActiveData = SNtlEventSubWeaponActive(msg.pData)

        if GetNtlSLGlobal().GetSobAvatar().GetSerialID() == pActiveData.uiSerialId or Logic_GetAvatarTargetHandle() == pActiveData.uiSerialId:
            CalcBattleAttribute()
            OnBattleAttributeRefresh()
    elif msg.Id == g_EventSubWeaponDeActive:
        pActiveData = SNtlEventSubWeaponDeActive(msg.pData)

        if GetNtlSLGlobal().GetSobAvatar().GetSerialID() == pActiveData.uiSerialId or Logic_GetAvatarTargetHandle() == pActiveData.uiSerialId:
            CalcBattleAttribute()
            OnBattleAttributeRefresh()
    elif msg.Id == g_EventSobEquipChange:
        pEquipChange = SNtlEventSobEquipChange(msg.pData)

        if GetNtlSLGlobal().GetSobAvatar().GetSerialID() == pEquipChange.hSerialId or Logic_GetAvatarTargetHandle() == pEquipChange.hSerialId:
            CalcBattleAttribute()
            OnBattleAttributeRefresh()

#//////////////////////////////////////////////////////////////////////////////
# ! Implements


def UpdateEquipData(self, arg1) -> "VOID":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()

    if not pAvatar:
        return  # 초기 아바타 생성전에 들어오는 경우.

    pInventory = pAvatar.GetInventory()

    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        hEquipSerial = pInventory.GetEquipItem(i)

        if hEquipSerial == INVALID_SERIAL_ID:
            if i == EQUIP_SLOT_TYPE_SCOUTER:
                if m_surIcon[i].GetTexture():
                    Logic_SendTutorialCondition(ETL_CONDITION_TYPE_STATUS_SCOUTER_SLOT_UNREG)
                    CNtlSLEventGenerator.ScouterEvent(SCOUTER_EVENT_STATUS, False)

            ShowDisableSlot(False, i)
            m_surIcon[i].SetTexture((gui.CTexture*)None)
            FritzEffect(FRITZ_NONE, i)
        else:
            if i == EQUIP_SLOT_TYPE_SCOUTER:
                if not m_surIcon[i].GetTexture():
                    Logic_SendTutorialCondition(ETL_CONDITION_TYPE_STATUS_SCOUTER_SLOT_REG)
                    CNtlSLEventGenerator.ScouterEvent(SCOUTER_EVENT_STATUS, False)

            pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hEquipSerial))
            pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())

            m_surIcon[i].SetTexture((gui.CTexture*)pItem.GetIcon().GetImage())

            if pItemAttr.IsExpired() or pItemAttr.GetDur() == 0:
                FritzEffect(FRITZ_ABSOLUTE, i)
            elif pItemAttr.GetDur() / pItemAttr.GetMaxDur() <= ITEM_DURATION_WARNING:
                FritzEffect(FRITZ_HALF, i)
            else:
                FritzEffect(FRITZ_NONE, i)

    if m_nMouseOnIndex >= 0 and GetInfoWndManager().GetRequestGui() == DIALOG_STATUS:
        rtScreen = m_pSelf.GetScreenRect()

        if pInventory.GetEquipItem(m_nMouseOnIndex) == INVALID_SERIAL_ID:
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_JUST_WTEXT, m_rtEquipSlot[m_nMouseOnIndex].left + rtScreen.left, m_rtEquipSlot[m_nMouseOnIndex].top + rtScreen.top, GetEquipSlotText(m_nMouseOnIndex), DIALOG_STATUS)
        else:
            pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(pInventory.GetEquipItem(m_nMouseOnIndex)))
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_ITEM, m_rtEquipSlot[m_nMouseOnIndex].left + rtScreen.left, m_rtEquipSlot[m_nMouseOnIndex].top + rtScreen.top, pItem, DIALOG_STATUS)

    UpdateWeightData()

def UpdateStatData(self, arg1) -> "VOID":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()

    if not pAvatar:
        return  # 초기 아바타 생성전에 들어오는 경우.

    pAvatarAttr = CNtlSobAvatarAttr(pAvatar.GetSobAttr())
    uiColor: "RwUInt32" = None

    # BasicStat
    uiColor = BASIC_STAT_COLOR  # GetGuiFuntor()->ColorDecision(pAvatarAttr->m_baseStr, pAvatarAttr->m_lastStr);
    m_pstbBasicStat[STR].SetTextColor(uiColor)
    m_pstbBasicStat[STR].SetText(pAvatarAttr.m_Str)
    m_pstbBasicStat[DEX].SetTextColor(uiColor)
    m_pstbBasicStat[DEX].SetText(pAvatarAttr.m_Dex)
    m_pstbBasicStat[CON].SetTextColor(uiColor)
    m_pstbBasicStat[CON].SetText(pAvatarAttr.m_Con)
    m_pstbBasicStat[ENG].SetTextColor(uiColor)
    m_pstbBasicStat[ENG].SetText(pAvatarAttr.m_Eng)
    m_pstbBasicStat[SOL].SetTextColor(uiColor)
    m_pstbBasicStat[SOL].SetText(pAvatarAttr.m_Sol)
    m_pstbBasicStat[FOC].SetTextColor(uiColor)
    m_pstbBasicStat[FOC].SetText(pAvatarAttr.m_Foc)

    # Physical Stat
    m_pstbPhysicalCombatStat[OFFENCE].SetTextColor(uiColor)
    m_pstbPhysicalCombatStat[OFFENCE].SetText(pAvatarAttr.m_wPhysicalOffence)
    m_pstbPhysicalCombatStat[DEFENCE].SetTextColor(uiColor)
    m_pstbPhysicalCombatStat[DEFENCE].SetText(pAvatarAttr.m_wPhysicalDefence)
    m_pstbPhysicalCombatStat[CRITICAL].SetTextColor(uiColor)
    m_pstbPhysicalCombatStat[CRITICAL].SetText(pAvatarAttr.m_wPhysicalCriticalRate)

    # Energy Stat
    m_pstbEnergyCombatStat[OFFENCE].SetTextColor(uiColor)
    m_pstbEnergyCombatStat[OFFENCE].SetText(pAvatarAttr.m_wEnergyOffence)
    m_pstbEnergyCombatStat[DEFENCE].SetTextColor(uiColor)
    m_pstbEnergyCombatStat[DEFENCE].SetText(pAvatarAttr.m_wEnergyDefence)
    m_pstbEnergyCombatStat[CRITICAL].SetTextColor(uiColor)
    m_pstbEnergyCombatStat[CRITICAL].SetText(pAvatarAttr.m_wEnergyCriticalRate)

    # Etc Stat
    m_pstbETCStat[ATTACKRATE].SetTextColor(uiColor)
    m_pstbETCStat[ATTACKRATE].SetText(pAvatarAttr.m_wAttackRate)
    m_pstbETCStat[DODGE].SetTextColor(uiColor)
    m_pstbETCStat[DODGE].SetText(pAvatarAttr.m_wDodgeRate)

    # DOT Defence Stat
    m_pstbDotDefenceStat[DOT_STOMACHACHE].SetTextColor(uiColor)
    m_pstbDotDefenceStat[DOT_STOMACHACHE].SetText(pAvatarAttr.m_wStomachacheDefence)
    m_pstbDotDefenceStat[DOT_POISON].SetTextColor(uiColor)
    m_pstbDotDefenceStat[DOT_POISON].SetText(pAvatarAttr.m_wPoisonDefence)
    m_pstbDotDefenceStat[DOT_BLEED].SetTextColor(uiColor)
    m_pstbDotDefenceStat[DOT_BLEED].SetText(pAvatarAttr.m_wBleedDefence)
    m_pstbDotDefenceStat[DOT_BURN].SetTextColor(uiColor)
    m_pstbDotDefenceStat[DOT_BURN].SetText(pAvatarAttr.m_wBurnDefence)

    # Name
    m_pstbPCInfo[NAME].SetText(pAvatarAttr.GetName())
    m_pstbPCInfo[LEVEL].SetText(pAvatarAttr.GetLevel())
    m_pstbPCInfo[CLASS].SetText(Logic_GetClassName(pAvatarAttr.GetClass()))
    m_pstbPCInfo[AP].SetText(pAvatarAttr.GetAP())

    m_pstbStat[LP].Format("%d / %d", pAvatarAttr.GetLp(), pAvatarAttr.GetMaxLp())
    m_pstbStat[EP].Format("%d / %d", pAvatarAttr.GetEp(), pAvatarAttr.GetMaxEp())

    if pAvatarAttr.m_uiMaxExp:
        m_pstbStat[EXP_CUR].Format(L"%s : %d", GetDisplayStringManager().GetString("DST_STATUS_CURRENT_EXP"), pAvatarAttr.m_uiExp)
        m_pstbStat[EXP_MAX].Format(L"%s : %d", GetDisplayStringManager().GetString("DST_STATUS_GOAL_EXP"), pAvatarAttr.m_uiMaxExp)

        if m_pstbStat[EXP_CUR].GetFitWidthToString() > m_pstbStat[EXP_CUR].GetWidth():
            m_pstbStat[EXP_CUR].SetText(pAvatarAttr.m_uiExp)
        if m_pstbStat[EXP_MAX].GetFitWidthToString() > m_pstbStat[EXP_MAX].GetWidth():
            m_pstbStat[EXP_MAX].SetText(pAvatarAttr.m_uiMaxExp)
    else:
        m_pstbStat[EXP_CUR].SetText("MAX EXP")
        m_pstbStat[EXP_MAX].Clear()

    UpdateWeightData()

def UpdateWeightData(self, arg1) -> "VOID":
    if not m_pnlWeight:
        return

    uiWeight = Logic_GetAvatarTotalWeight()
    uiWeightLimit = Logic_GetAvatarWeightLimit()
    fRate = Dbo_GetWeightRateInPercent(uiWeight, uiWeightLimit)
    bOverweight = fRate > 100.0

    # green bar filling up to the limit, a full red bar once over it
    surFill = bOverweight ? m_surWeightRed : m_surWeightGreen
    fFill = bOverweight ? 1.0 : fRate / 100.0
    nFillWidth = (WEIGHT_BAR_FILL_WIDTH * fFill)

    surFill.m_SnapShot.rtRect.SetRectWH(WEIGHT_BAR_FILL_X, WEIGHT_BAR_FILL_Y, nFillWidth, WEIGHT_BAR_FILL_HEIGHT)
    surFill.m_SnapShot.UVs[2] = surFill.m_SnapShot.UVs[0] + (surFill.m_SnapShot.UVs[2] - surFill.m_SnapShot.UVs[0]) * fFill
    surFill.m_Original = surFill.m_SnapShot

    m_pnlWeight.GetSurface().clear()
    m_pnlWeight.AddSurface(m_surWeightBack)

    if nFillWidth > 0:
        m_pnlWeight.AddSurface(surFill)

    uiColor = bOverweight ? INFOCOLOR_5 : INFOCOLOR_0

    if m_pstbWeightCurrent:
        m_pstbWeightCurrent.SetTextColor(uiColor)
        m_pstbWeightCurrent.Format("%u", uiWeight)

    if m_pstbWeightMax:
        m_pstbWeightMax.Format("%u", uiWeightLimit)

    if m_pstbWeightRate:
        m_pstbWeightRate.SetTextColor(uiColor)
        m_pstbWeightRate.Format(L"(%d%%)", fRate)

    # keep an open tooltip in sync
    if DIALOG_STATUS == GetInfoWndManager().GetRequestGui() and CInfoWndManager.INFOWND_WEIGHT == GetInfoWndManager().GetInfoWndState():
        rtScreen = m_pnlWeight.GetScreenRect()
        GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_WEIGHT, rtScreen.left, rtScreen.top, None, DIALOG_STATUS)

def GetEquipSlotIdx(self, nX, nY) -> "RwInt32":
    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        if m_rtEquipSlot[i].PtInRect(CPos(nX, nY)):
            return i

    return -1

def GetEquipSlotRect(self, nSlotIdx) -> "CRectangle":
    if nSlotIdx < 0 or nSlotIdx >= NTL_MAX_EQUIP_ITEM_SLOT:
        return CRectangle(0, 0, 0, 0)

    return m_rtEquipSlot[nSlotIdx]

def GetEquipSlotText(self, nSlotIdx) -> "WCHAR":
    if nSlotIdx < EQUIP_SLOT_TYPE_FIRST or nSlotIdx > EQUIP_SLOT_TYPE_LAST:
        return None


    match nSlotIdx:
        case EQUIP_SLOT_TYPE_HAND:
            return GetDisplayStringManager().GetString("DST_EQUIP_SLOT_TYPE_HAND")
            break
        case EQUIP_SLOT_TYPE_SUB_WEAPON:
            return GetDisplayStringManager().GetString("DST_EQUIP_SLOT_TYPE_SUB_WEAPON")
            break
        case EQUIP_SLOT_TYPE_JACKET:
            return GetDisplayStringManager().GetString("DST_EQUIP_SLOT_TYPE_JACKET")
            break
        case EQUIP_SLOT_TYPE_PANTS:
            return GetDisplayStringManager().GetString("DST_EQUIP_SLOT_TYPE_PANTS")
            break
        case EQUIP_SLOT_TYPE_BOOTS:
            return GetDisplayStringManager().GetString("DST_EQUIP_SLOT_TYPE_BOOTS")
            break
        case EQUIP_SLOT_TYPE_SCOUTER:
            return GetDisplayStringManager().GetString("DST_EQUIP_SLOT_TYPE_SCOUTER")
            break
        case EQUIP_SLOT_TYPE_QUEST:
            return GetDisplayStringManager().GetString("DST_EQUIP_SLOT_TYPE_QUEST")
            break
        case EQUIP_SLOT_TYPE_NECKLACE:
            return GetDisplayStringManager().GetString("DST_EQUIP_SLOT_TYPE_NECKLACE")
            break
        case EQUIP_SLOT_TYPE_EARRING_1:
            case EQUIP_SLOT_TYPE_EARRING_2:
                return GetDisplayStringManager().GetString("DST_EQUIP_SLOT_TYPE_EARRING")
                break
        case EQUIP_SLOT_TYPE_RING_1:
            case EQUIP_SLOT_TYPE_RING_2:
                return GetDisplayStringManager().GetString("DST_EQUIP_SLOT_TYPE_RING")
                break
        case EQUIP_SLOT_TYPE_COSTUME_SET:
            return GetDisplayStringManager().GetString("DST_EQUIP_SLOT_TYPE_DOGI")
            break
        case EQUIP_SLOT_TYPE_COSTUME_HAIR_STYLE:
            return GetDisplayStringManager().GetString("DST_EQUIP_SLOT_TYPE_HAIR")
            break
        case EQUIP_SLOT_TYPE_COSTUME_MASK:
            return GetDisplayStringManager().GetString("DST_EQUIP_SLOT_TYPE_ACCESSORY1")
            break
        case EQUIP_SLOT_TYPE_COSTUME_HAIR_ACCESSORY:
            return GetDisplayStringManager().GetString("DST_EQUIP_SLOT_TYPE_ACCESSORY2")
            break
        case EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY:
            return GetDisplayStringManager().GetString("DST_EQUIP_SLOT_TYPE_ACCESSORY3")
            break

    text = L"Equip slot not"
    return text

def IsEnableEquipPickUp(self, nSlotIdx) -> "RwBool":
    if nSlotIdx < 0:
        return False

    if IsDisableSlot(nSlotIdx):
        return False

    if not GetIconMoveManager().IsEnable():
        return False

    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
    hSlotSerial = pInventory.GetEquipItem(nSlotIdx)
    pSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hSlotSerial))

    if not pSobItem:
        return False

    pIcon = pSobItem.GetIcon()
    if not pIcon.IsDragAndDropPossible():
        return False

    return True

def IsEnableEquipPutDown(self, nSlotIdx) -> "RwBool":
    if nSlotIdx < 0:
        return False

    if IsDisableSlot(nSlotIdx):
        return False

    # 나머지 비교는 Logic에 맡긴다.

    return True

def IsEnableUnequipItem(self, nSlotIdx) -> "RwBool":
    if nSlotIdx < 0:
        return False

    if IsDisableSlot(nSlotIdx):
        return False

    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
    if pInventory.GetEquipItem(nSlotIdx) == INVALID_SERIAL_ID:
        return False

    return True

#RwBool CStatusAvatarTab::IsEnableEquipPopup( RwInt32 nSlotIdx )
#{
#	if( nSlotIdx < 0 )
#		return FALSE;
#
#	CNtlInventory* pInventory = GetNtlSLGlobal()->GetSobAvatar()->GetInventory();
#	SERIAL_HANDLE hSlotSerial = pInventory->GetEquipItem( nSlotIdx );
#
#	if( hSlotSerial == INVALID_SERIAL_ID )
#		return FALSE;
#
#	return TRUE;
#}

def ShowIconDestination(self, arg1) -> "VOID":
    if GetIconMoveManager().IsActive():
        if GetIconMoveManager().GetSrcPlace() != PLACE_BAG:
            return

        pSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject(GetIconMoveManager().GetSrcSerial()))
        if not pSobItem:
            return

        pSobAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())

        if not pSobItem.IsEquipItem():
            return


        for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
            if Logic_ConvertEquipSlotIdxToFlag(i) & pSobAttr.GetItemTbl().dwEquip_Slot_Type_Bit_Flag:
                m_arrFocusEffect[i] = m_arrFocusEffect[i] | SLOT_FOCUS_CAN_MOVE
            else:
                m_arrFocusEffect[i] = m_arrFocusEffect[i] & ~SLOT_FOCUS_CAN_MOVE
    else:
        for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
            m_arrFocusEffect[i] = m_arrFocusEffect[i] & ~SLOT_FOCUS_CAN_MOVE

def SetSlotRectHardCode(self, arg1) -> "VOID":
    rtScreen = m_pSelf.GetScreenRect()

    m_rtEquipSlot[EQUIP_SLOT_TYPE_HAND].SetRectWH(165, 231, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE)
    m_rtEquipSlot[EQUIP_SLOT_TYPE_SUB_WEAPON].SetRectWH(165, 273, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE)
    m_rtEquipSlot[EQUIP_SLOT_TYPE_JACKET].SetRectWH(165, 105, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE)
    m_rtEquipSlot[EQUIP_SLOT_TYPE_PANTS].SetRectWH(165, 147, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE)
    m_rtEquipSlot[EQUIP_SLOT_TYPE_BOOTS].SetRectWH(165, 189, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE)
    m_rtEquipSlot[EQUIP_SLOT_TYPE_SCOUTER].SetRectWH(66, 273, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE)
    m_rtEquipSlot[EQUIP_SLOT_TYPE_QUEST].SetRectWH(118, 273, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE)
    m_rtEquipSlot[EQUIP_SLOT_TYPE_NECKLACE].SetRectWH(20, 105, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE)
    m_rtEquipSlot[EQUIP_SLOT_TYPE_EARRING_1].SetRectWH(20, 147, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE)
    m_rtEquipSlot[EQUIP_SLOT_TYPE_EARRING_2].SetRectWH(20, 189, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE)
    m_rtEquipSlot[EQUIP_SLOT_TYPE_RING_1].SetRectWH(20, 231, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE)
    m_rtEquipSlot[EQUIP_SLOT_TYPE_RING_2].SetRectWH(20, 273, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE)

    # set dogi inventory slot
    m_rtEquipSlot[EQUIP_SLOT_TYPE_COSTUME_SET].SetRectWH(207, 105, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE)
    m_rtEquipSlot[EQUIP_SLOT_TYPE_COSTUME_HAIR_STYLE].SetRectWH(207, 147, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE)
    m_rtEquipSlot[EQUIP_SLOT_TYPE_COSTUME_MASK].SetRectWH(207, 189, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE)
    m_rtEquipSlot[EQUIP_SLOT_TYPE_COSTUME_HAIR_ACCESSORY].SetRectWH(207, 231, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE)
    m_rtEquipSlot[EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY].SetRectWH(207, 273, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE)

    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        m_surIcon[i].SetRect(rtScreen.left + m_rtEquipSlot[i].left, rtScreen.top + m_rtEquipSlot[i].top, rtScreen.left + m_rtEquipSlot[i].right, rtScreen.top + m_rtEquipSlot[i].bottom)
        m_surFocusSlot[i].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotFocusEffect"))
        m_surFocusSlot[i].SetRect(rtScreen.left + m_rtEquipSlot[i].left, rtScreen.top + m_rtEquipSlot[i].top, rtScreen.left + m_rtEquipSlot[i].right, rtScreen.top + m_rtEquipSlot[i].bottom)

        m_surDisableSlot[i].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotDisableEffect"))
        m_surDisableSlot[i].SetRect(rtScreen.left + m_rtEquipSlot[i].left, rtScreen.top + m_rtEquipSlot[i].top, rtScreen.left + m_rtEquipSlot[i].right, rtScreen.top + m_rtEquipSlot[i].bottom)
        m_surDisableSlot[i].Show(False)

        # Default
        m_surFritzSlot[i].Show(False)

    m_surPickedUp.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotGrayedEffect"))

    m_surCharacter.SetRectWH(rtScreen.left + 43, rtScreen.top + 96, 132, 176)

def SetTextHardCode(self, arg1) -> "VOID":
    m_pstbBasicStatTitle[0].SetText(GetDisplayStringManager().GetString("DST_STATUS_STAT_STR"))
    m_pstbBasicStatTitle[1].SetText(GetDisplayStringManager().GetString("DST_STATUS_STAT_DEX"))
    m_pstbBasicStatTitle[2].SetText(GetDisplayStringManager().GetString("DST_STATUS_STAT_CON"))
    m_pstbBasicStatTitle[3].SetText(GetDisplayStringManager().GetString("DST_STATUS_STAT_ENG"))
    m_pstbBasicStatTitle[4].SetText(GetDisplayStringManager().GetString("DST_STATUS_STAT_SOL"))
    m_pstbBasicStatTitle[5].SetText(GetDisplayStringManager().GetString("DST_STATUS_STAT_FOC"))

    m_pstbPhysicalCombatStatTitle[0].SetText(GetDisplayStringManager().GetString("DST_STATUS_PHYSICAL_ATTACK"))
    m_pstbPhysicalCombatStatTitle[1].SetText(GetDisplayStringManager().GetString("DST_STATUS_PHYSICAL_DEFENCE"))
    m_pstbPhysicalCombatStatTitle[2].SetText(GetDisplayStringManager().GetString("DST_STATUS_PHYSICAL_CRITICAL"))

    m_pstbEnergyCombatStatTitle[0].SetText(GetDisplayStringManager().GetString("DST_STATUS_ENERGY_ATTACK"))
    m_pstbEnergyCombatStatTitle[1].SetText(GetDisplayStringManager().GetString("DST_STATUS_ENERGY_DEFENCE"))
    m_pstbEnergyCombatStatTitle[2].SetText(GetDisplayStringManager().GetString("DST_STATUS_ENERGY_CRITICAL"))

    m_pstbETCStatTitle[0].SetText(GetDisplayStringManager().GetString("DST_STATUS_ATTACK_RATE"))
    m_pstbETCStatTitle[1].SetText(GetDisplayStringManager().GetString("DST_STATUS_DODGE"))

    m_pstbDotDefenceStatTitle[DOT_STOMACHACHE].SetText(GetDisplayStringManager().GetString("DST_STOMACHACHE_DEFENCE"))
    m_pstbDotDefenceStatTitle[DOT_POISON].SetText(GetDisplayStringManager().GetString("DST_POISON_DEFENCE"))
    m_pstbDotDefenceStatTitle[DOT_BLEED].SetText(GetDisplayStringManager().GetString("DST_BLEED_DEFENCE"))
    m_pstbDotDefenceStatTitle[DOT_BURN].SetText(GetDisplayStringManager().GetString("DST_BURN_DEFENCE"))

    for i in range(0, NUM_DOT_DEFENCE_STAT):
        m_pstbDotDefenceStatTitle[i].SetTextColor(RANKBATTLE_COLOR_GREEN, True)

    m_pstbPCInfoTitle[NAME].SetText(GetDisplayStringManager().GetString("DST_STATUS_NAME"))
    m_pstbPCInfoTitle[CLASS].SetText(GetDisplayStringManager().GetString("DST_STATUS_JOB"))
    m_pstbPCInfoTitle[LEVEL].SetText(GetDisplayStringManager().GetString("DST_STATUS_LEVEL"))
    m_pstbPCInfoTitle[AP].SetText(GetDisplayStringManager().GetString("DST_STATUS_AP"))

    m_pstbBattleAttrTitle.SetText(GetDisplayStringManager().GetString("DST_STATUS_ATTR"))

    m_pstbPCCharacterTitle.SetText(GetDisplayStringManager().GetString("DST_CHAR_TITLE"))

def CalcBattleAttribute(self, arg1) -> "VOID":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSobAvatar == None:
        return

    pSobAvatarAttr = CNtlSobAvatarAttr(pSobAvatar.GetSobAttr())
    pAvatarProxy = CNtlSobCharProxy(pSobAvatar.GetSobProxy())

    SetBattleAttribute(pSobAvatarAttr.GetMainBattleAttr())
    SetBattleAttribute2(pSobAvatarAttr.GetArmorBattleAttr())
    SetSourceAttr(pSobAvatarAttr.GetMainBattleAttr())
    SetSourceAttrArmor(pSobAvatarAttr.GetArmorBattleAttr())

    # Source�� Bonus�� ���⼭ ����. Target�� Bonus�� ��Ŷ�� ����� �� �����Ѵ�.
    m_sBattleAttr.afSourceOffenceBonus[BATTLE_ATTRIBUTE_HONEST] = pSobAvatarAttr.fHonestOffense
    m_sBattleAttr.afSourceOffenceBonus[BATTLE_ATTRIBUTE_STRANGE] = pSobAvatarAttr.fStrangeOffense
    m_sBattleAttr.afSourceOffenceBonus[BATTLE_ATTRIBUTE_WILD] = pSobAvatarAttr.fWildOffense
    m_sBattleAttr.afSourceOffenceBonus[BATTLE_ATTRIBUTE_ELEGANCE] = pSobAvatarAttr.fStrangeOffense
    m_sBattleAttr.afSourceOffenceBonus[BATTLE_ATTRIBUTE_FUNNY] = pSobAvatarAttr.fFunnyOffense

    m_sBattleAttr.afSourceDefenceBonus[BATTLE_ATTRIBUTE_HONEST] = pSobAvatarAttr.fHonestDefense
    m_sBattleAttr.afSourceDefenceBonus[BATTLE_ATTRIBUTE_STRANGE] = pSobAvatarAttr.fStrangeDefense
    m_sBattleAttr.afSourceDefenceBonus[BATTLE_ATTRIBUTE_WILD] = pSobAvatarAttr.fWildDefense
    m_sBattleAttr.afSourceDefenceBonus[BATTLE_ATTRIBUTE_ELEGANCE] = pSobAvatarAttr.fStrangeDefense
    m_sBattleAttr.afSourceDefenceBonus[BATTLE_ATTRIBUTE_FUNNY] = pSobAvatarAttr.fFunnyDefense

def SetBattleAttribute(self, byBattleAttribute) -> "VOID":
    Logic_SetBattleAttributeMark(m_pnlBattleAttribute, byBattleAttribute, False)

def SetBattleAttribute2(self, byBattleAttribute) -> "VOID":
    Logic_SetBattleAttributeMark(m_pnlBattleAttributeDefense, byBattleAttribute, False)


def ClickEffect(self, bPush, nSlotIdx=-1 */) -> "VOID":
    rtScreen = m_pSelf.GetScreenRect()

    if bPush:
        m_surIcon[nSlotIdx].SetRect(rtScreen.left + m_rtEquipSlot[nSlotIdx].left + ICONPUSH_SIZEDIFF, rtScreen.top + m_rtEquipSlot[nSlotIdx].top + ICONPUSH_SIZEDIFF, rtScreen.left + m_rtEquipSlot[nSlotIdx].right - ICONPUSH_SIZEDIFF, rtScreen.top + m_rtEquipSlot[nSlotIdx].bottom - ICONPUSH_SIZEDIFF)
    elif m_nPushDownIndex >= 0:
        m_surIcon[m_nPushDownIndex].SetRect(rtScreen.left + m_rtEquipSlot[m_nPushDownIndex].left, rtScreen.top + m_rtEquipSlot[m_nPushDownIndex].top, rtScreen.left + m_rtEquipSlot[m_nPushDownIndex].right, rtScreen.top + m_rtEquipSlot[m_nPushDownIndex].bottom)

    m_nPushDownIndex = nSlotIdx

def FritzEffect(self, eFritzState, nSlotIdx) -> "VOID":
    if nSlotIdx < 0 or nSlotIdx >= NTL_MAX_EQUIP_ITEM_SLOT:
        return

    match eFritzState:
        case FRITZ_NONE:
            m_surFritzSlot[nSlotIdx].Show(False)
        return
        case FRITZ_HALF:
            m_surFritzSlot[nSlotIdx].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfHalfFritzSlotEffect"))
        break
        case FRITZ_ABSOLUTE:
            m_surFritzSlot[nSlotIdx].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfFritzSlotEffect"))
        break

    rtScreen = m_pSelf.GetScreenRect()

    m_surFritzSlot[nSlotIdx].SetRect(rtScreen.left + m_rtEquipSlot[nSlotIdx].left, rtScreen.top + m_rtEquipSlot[nSlotIdx].top, rtScreen.left + m_rtEquipSlot[nSlotIdx].right, rtScreen.top + m_rtEquipSlot[nSlotIdx].bottom)

    m_surFritzSlot[nSlotIdx].Show(True)

def ShowPickedUp(self, bShow, nSlotIdx=0 */) -> "VOID":
    if bShow:
        rtScreen = m_pSelf.GetScreenRect()

        m_nShowPickedUp = nSlotIdx
        m_surPickedUp.SetPosition(m_rtEquipSlot[nSlotIdx].left + rtScreen.left, m_rtEquipSlot[nSlotIdx].top + rtScreen.top)
    else:
        m_nShowPickedUp = -1

def ShowDisableSlot(self, bShow, nSlotIdx) -> "VOID":
    m_surDisableSlot[nSlotIdx].Show(bShow)

def IsDisableSlot(self, nSlotIdx) -> "RwBool":
    if nSlotIdx < 0 and nSlotIdx >= NTL_MAX_EQUIP_ITEM_SLOT:
        return True

    return m_surDisableSlot[nSlotIdx].IsShow() ? True : False

#//////////////////////////////////////////////////////////////////////////////
# ! Callback

def OnMouseDown(self, key) -> "VOID":
    nClickIdx = GetEquipSlotIdx(key.m_fX, key.m_fY)

    if EQUIP_SLOT_TYPE_SCOUTER == nClickIdx:
        if not Logic_CanMouseInput_in_Tutorial(ETL_MOUSE_INPUT_TYPE_STATUS_WND_SCOUTER_SLOT):
            m_nLSelectedSlotIdx = -1
            m_nRSelectedSlotIdx = -1
            ClickEffect(False)
            m_pSelf.ReleaseMouse()
            return

    if nClickIdx >= 0 and not GetIconMoveManager().IsActive():
        ClickEffect(True, nClickIdx)

    if key.m_nID == UD_LEFT_BUTTON:
        # 1. Src선택인가 Dest선택인가.
        if GetIconMoveManager().IsActive():
            if IsEnableEquipPutDown(nClickIdx):
                m_nLSelectedSlotIdx = nClickIdx
        else:
            eMode = GetDialogManager().GetMode()

            if eMode == DIALOGMODE_ITEM_REPAIR or eMode == DIALOGMODE_ITEM_IDENTIFICATION or eMode == DIALOGMODE_NPCSHOP_ITEM_IDENTIFICATION:
                m_nLSelectedSlotIdx = nClickIdx
            # 2. DragDrop이 가능한 상황인가.
            elif IsEnableEquipPickUp(nClickIdx):
                m_nLSelectedSlotIdx = nClickIdx
    elif key.m_nID == UD_RIGHT_BUTTON:
        if GetDialogManager().GetMode() == DIALOGMODE_UNKNOWN:
            if not GetIconMoveManager().IsActive():
                if IsEnableUnequipItem(nClickIdx):
                    m_nRSelectedSlotIdx = nClickIdx

        # 1. 아이콘 유효성 검사
        #if( IsEnableEquipPopup( nClickIdx ) )
        #{
        #	m_nRSelectedSlotIdx = nClickIdx;
        #}

    m_pSelf.CaptureMouse()

    if m_nLSelectedSlotIdx >= 0 and m_nRSelectedSlotIdx >= 0:
        m_nLSelectedSlotIdx = -1
        m_nRSelectedSlotIdx = -1
        ClickEffect(False)
        m_pSelf.ReleaseMouse()

def OnMouseUp(self, key) -> "VOID":
    # 1. Left버튼인가 Right버튼인가
    # 2. Src선택인가 Dest선택인가.

    nSlotIdx = GetEquipSlotIdx(key.m_fX, key.m_fY)
    ClickEffect(False)
    m_pSelf.ReleaseMouse()

    if nSlotIdx < 0 or not m_pSelf.IsVisibleTruly():
        m_nLSelectedSlotIdx = -1
        m_nRSelectedSlotIdx = -1
        return

    if key.m_nID == UD_LEFT_BUTTON:
        if nSlotIdx == m_nLSelectedSlotIdx:
            if GetIconMoveManager().IsActive():
                if GetDialogManager().GetMode() == DIALOGMODE_UNKNOWN:
                    GetIconMoveManager().IconMovePutDown(PLACE_EQUIP, INVALID_SERIAL_ID, nSlotIdx)
            else:
                if GetDialogManager().IsMode(DIALOGMODE_ITEM_REPAIR):
                    Logic_ItemRepairProc(CONTAINER_TYPE_EQUIP, nSlotIdx)
                else:
                    if GetDialogManager().GetMode() == DIALOGMODE_UNKNOWN:
                        pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
                        hSrcSerial = pInventory.GetEquipItem(nSlotIdx)
                        pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hSrcSerial))
                        if pItem:
                            pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())
                            if GetIconMoveManager().IconMovePickUp(hSrcSerial, PLACE_EQUIP, nSlotIdx, pItemAttr.GetStackNum(), pItem.GetIcon().GetImage()):
                                ShowPickedUp(True, nSlotIdx)


        m_nLSelectedSlotIdx = -1
    elif key.m_nID == UD_RIGHT_BUTTON:
        if GetDialogManager().GetMode() == DIALOGMODE_UNKNOWN:
            if nSlotIdx == m_nRSelectedSlotIdx:
                nDestBagSlotIdx = 0, nDestSlotIdx = 0
                if Logic_FindEmptyItemSlot(nDestBagSlotIdx, nDestSlotIdx):
                    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
                    hSrcSerial = pInventory.GetEquipItem(nSlotIdx)
                    pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hSrcSerial))
                    if pItem:
                        pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())
                        Logic_ItemMoveProc(hSrcSerial, PLACE_EQUIP, nSlotIdx, PLACE_BAG, pInventory.GetBagItem(nDestBagSlotIdx), nDestSlotIdx, pItemAttr.GetStackNum())
                else:
                    GetAlarmManager().AlarmMessage("DST_ITEM_CAN_NOT_UNEQUIP_BAG_FULL")

        m_nRSelectedSlotIdx = -1

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    bFlag = False

    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        if m_rtEquipSlot[i].PtInRect(nX, nY):
            m_arrFocusEffect[i] = m_arrFocusEffect[i] | SLOT_FOCUS

            if m_nMouseOnIndex != i:
                hSerial = GetNtlSLGlobal().GetSobAvatar().GetInventory().GetEquipItem(i)
                pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hSerial))
                rtScreen = m_pSelf.GetScreenRect()

                if pItem:
                    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_ITEM, m_rtEquipSlot[i].left + rtScreen.left, m_rtEquipSlot[i].top + rtScreen.top, pItem, DIALOG_STATUS)
                else:
                    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_JUST_WTEXT, m_rtEquipSlot[i].left + rtScreen.left, m_rtEquipSlot[i].top + rtScreen.top, GetEquipSlotText(i), DIALOG_STATUS)

                if i == m_nPushDownIndex:
                    ClickEffect(True, i)
                elif m_nPushDownIndex >= 0:
                    ClickEffect(False, m_nPushDownIndex)

                m_nMouseOnIndex = i

            bFlag = True
        else:
            m_arrFocusEffect[i] = m_arrFocusEffect[i] & ~SLOT_FOCUS

    if not bFlag and m_nMouseOnIndex != -1:
        GetInfoWndManager().ShowInfoWindow(False)
        if m_nPushDownIndex >= 0:
            ClickEffect(False, m_nPushDownIndex)
        m_nMouseOnIndex = -1

def OnMouseLeave(self, pComponent) -> "VOID":
    if m_nMouseOnIndex != -1:
        m_arrFocusEffect[m_nMouseOnIndex] = m_arrFocusEffect[m_nMouseOnIndex] & ~SLOT_FOCUS
        GetInfoWndManager().ShowInfoWindow(False)
        if m_nPushDownIndex >= 0:
            ClickEffect(False, m_nPushDownIndex)
        m_nMouseOnIndex = -1

def OnCharTitleSelected(self, nIndex) -> "VOID":
    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

    uiTitleIdx = m_pCbbCharTitle.GetItemData(nIndex)

    if uiTitleIdx == pAvatarInfo.sCharPf.charTitle:
        return

    # titles are all listed, but ones the player hasn't earned yet can't be selected
    if uiTitleIdx != INVALID_TBLIDX and not Logic_IsExistFlag(pAvatarInfo.abyTitleIndexFlag, uiTitleIdx - 1, -1):
        SetCharTitleText()
        return

    if GetDboGlobal().GetGamePacketGenerator().SendCharTitleSelectReq(uiTitleIdx) == False:
        GetAlarmManager().AlarmMessage("DST_ITEM_CAN_NOT_MOVE_ERROR_PACKET_SEND")

        # revert the dropdown back to the currently active title
        SetCharTitleText()

def OnCharTitleComboHighlighted(self, nIndex) -> "VOID":
    uiTitleIdx = m_pCbbCharTitle.GetItemData(nIndex)

    dict.iterator it = m_mapTitleEffectText.find(uiTitleIdx)
    if it == m_mapTitleEffectText.end():
        GetInfoWndManager().ShowInfoWindow(False)
        return

    # same InfoWndManager popup used by every other hover tooltip (e.g. the battle attribute one),
    # so it gets the same auto-fit width, styling, and always-on-top behavior for free
    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_CHARTITLE_EFFECT, CMouse.GetX(), CMouse.GetY(), (VOID*)&it.second, DIALOG_STATUS)

def OnCharTitleComboMouseLeave(self, pComponent) -> "VOID":
    if DIALOG_STATUS == GetInfoWndManager().GetRequestGui() and CInfoWndManager.INFOWND_CHARTITLE_EFFECT == GetInfoWndManager().GetInfoWndState():
        GetInfoWndManager().ShowInfoWindow(False)

def OnCharTitleComboListToggled(self, bShow, pComponent) -> "VOID":
    if not bShow and DIALOG_STATUS == GetInfoWndManager().GetRequestGui() and CInfoWndManager.INFOWND_CHARTITLE_EFFECT == GetInfoWndManager().GetInfoWndState():
        GetInfoWndManager().ShowInfoWindow(False)

def OnPaint(self, arg1) -> "VOID":
    # Avatar출력
    m_surCharacter.Render()

def OnSlotPaint(self, arg1) -> "VOID":
    # Icon 출력
    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        if m_surIcon[i].GetTexture():
            m_surIcon[i].Render()

    if m_nShowPickedUp >= 0:
        m_surPickedUp.Render()

    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        m_surFritzSlot[i].Render()
        m_surDisableSlot[i].Render()

        if m_arrFocusEffect[i]:
            m_surFocusSlot[i].Render()

def OnMove(self, nX, nY) -> "VOID":
    rtScreen = m_pSelf.GetScreenRect()

    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        m_surIcon[i].SetPosition(rtScreen.left + m_rtEquipSlot[i].left, rtScreen.top + m_rtEquipSlot[i].top)
        m_surFocusSlot[i].SetPosition(rtScreen.left + m_rtEquipSlot[i].left, rtScreen.top + m_rtEquipSlot[i].top)
        m_surFritzSlot[i].SetPosition(rtScreen.left + m_rtEquipSlot[i].left, rtScreen.top + m_rtEquipSlot[i].top)
        m_surDisableSlot[i].SetPosition(rtScreen.left + m_rtEquipSlot[i].left, rtScreen.top + m_rtEquipSlot[i].top)

    if m_nShowPickedUp >= 0:
        m_surPickedUp.SetPosition(rtScreen.left + m_rtEquipSlot[m_nShowPickedUp].left, rtScreen.top + m_rtEquipSlot[m_nShowPickedUp].top)

    m_surCharacter.SetPosition(rtScreen.left + 46, rtScreen.top + 96)

def OnLeftRotBtnPress(self, pComponent) -> "VOID":
    pCharProxy = CNtlSobCharProxy(GetNtlSLGlobal().GetSobAvatar().GetSobProxy())
    if pCharProxy:
        pCharProxy.PcStatusRotateLeft()

def OnLeftRotBtnRelease(self, pComponent) -> "VOID":
    pCharProxy = CNtlSobCharProxy(GetNtlSLGlobal().GetSobAvatar().GetSobProxy())
    if pCharProxy:
        pCharProxy.PcStatusRotateStop()

def OnRightRotBtnPress(self, pComponent) -> "VOID":
    pCharProxy = CNtlSobCharProxy(GetNtlSLGlobal().GetSobAvatar().GetSobProxy())
    if pCharProxy:
        pCharProxy.PcStatusRotateRight()

def OnRightRotBtnRelease(self, pComponent) -> "VOID":
    pCharProxy = CNtlSobCharProxy(GetNtlSLGlobal().GetSobAvatar().GetSobProxy())
    if pCharProxy:
        pCharProxy.PcStatusRotateStop()

def OnDragRotBtnPress(self, pComponent) -> "VOID":
    rtScreen = pComponent.GetScreenRect()
    m_nDragRotX = CMouse.GetX() - rtScreen.left

def OnDragRotBtnRelease(self, pComponent) -> "VOID":
    pass  # TODO(snake): port the rest of this


def OnDragRotMouseMove(self, nFlags, nX, nY) -> "VOID":
    if nFlags & UD_MK_LBUTTON:
        pCharProxy = CNtlSobCharProxy(GetNtlSLGlobal().GetSobAvatar().GetSobProxy())

        fDeltaAngle = (nX - m_nDragRotX) * 1.5
        pCharProxy.PcStatusRotate(fDeltaAngle)

        m_nDragRotX = nX
def OnMouseBattleAttrEnter(self, pComponent) -> "VOID":
    rtScreen = pComponent.GetScreenRect()

    m_sBattleAttr.eBattleAttrInfoType = stINFOWND_BATTLEATTR.TYPE_ATTR_WEAPON_INFO

    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_BATTLEATTRIBUTE, rtScreen.left, rtScreen.top, void(m_sBattleAttr), DIALOG_STATUS)


def OnMouseBattleAttrLeave(self, pComponent) -> "VOID":
    if DIALOG_STATUS == GetInfoWndManager().GetRequestGui() and CInfoWndManager.INFOWND_BATTLEATTRIBUTE == GetInfoWndManager().GetInfoWndState():
        GetInfoWndManager().ShowInfoWindow(False)


def OnMouseBattleAttrDefenseEnter(self, pComponent) -> "VOID":
    rtScreen = pComponent.GetScreenRect()

    m_sBattleAttr.eBattleAttrInfoType = stINFOWND_BATTLEATTR.TYPE_ATTR_ARMOR_INFO

    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_BATTLEATTRIBUTE_ARMOR, rtScreen.left, rtScreen.top, void(m_sBattleAttr), DIALOG_STATUS)


def OnMouseBattleAttrDefenseLeave(self, pComponent) -> "VOID":
    if DIALOG_STATUS == GetInfoWndManager().GetRequestGui() and CInfoWndManager.INFOWND_BATTLEATTRIBUTE_ARMOR == GetInfoWndManager().GetInfoWndState():
        GetInfoWndManager().ShowInfoWindow(False)

def OnMouseWeightEnter(self, pComponent) -> "VOID":
    rtScreen = pComponent.GetScreenRect()

    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_WEIGHT, rtScreen.left, rtScreen.top, None, DIALOG_STATUS)

def OnMouseWeightLeave(self, pComponent) -> "VOID":
    if DIALOG_STATUS == GetInfoWndManager().GetRequestGui() and CInfoWndManager.INFOWND_WEIGHT == GetInfoWndManager().GetInfoWndState():
        GetInfoWndManager().ShowInfoWindow(False)

def SetSourceAttr(self, bySourceWeaponAttr) -> "VOID":
    m_sBattleAttr.bySourceWeaponAttr = bySourceWeaponAttr

def SetSourceAttrArmor(self, bySourceArmorAttr) -> "VOID":
    m_sBattleAttr.bySourceArmorAttr = bySourceArmorAttr

def SetTargetAttr(self, byTargetWeaponAttr) -> "VOID":
    m_sBattleAttr.byTargetWeaponAttr = byTargetWeaponAttr


def SetTargetAttrArmor(self, byTargetArmorAttr) -> "VOID":
    m_sBattleAttr.byTargetArmorAttr = byTargetArmorAttr

def OnBattleAttributeRefreshCommon(self, pPanel, eAttrType, eInfoWndState) -> "VOID":
    if pPanel.GetScreenRect().PtInRect(CMouse.GetX(), CMouse.GetY()):
        m_sBattleAttr.eBattleAttrInfoType = eAttrType

    if DIALOG_STATUS == GetInfoWndManager().GetRequestGui() and eInfoWndState == GetInfoWndManager().GetInfoWndState():
        GetInfoWndManager().ShowInfoWindow(False)

        rtScreen = pPanel.GetScreenRect()

        GetInfoWndManager().ShowInfoWindow(True, eInfoWndState, rtScreen.left, rtScreen.top, void(m_sBattleAttr), DIALOG_STATUS)

def OnBattleAttributeRefresh(self) -> "VOID":
    OnBattleAttributeRefreshCommon( m_pnlBattleAttribute, stINFOWND_BATTLEATTR.TYPE_ATTR_WEAPON_INFO, CInfoWndManager.INFOWND_BATTLEATTRIBUTE)

    OnBattleAttributeRefreshCommon( m_pnlBattleAttributeDefense, stINFOWND_BATTLEATTR.TYPE_ATTR_ARMOR_INFO, CInfoWndManager.INFOWND_BATTLEATTRIBUTE_ARMOR)

def LoadCharTitleCombo(self) -> None:
    m_pCbbCharTitle.ClearAllItems()
    m_mapTitleEffectText.clear()

    # default entry: no title equipped
    m_pCbbCharTitle.AddItem(GetDisplayStringManager().GetString("DST_CHARTITLE_NOSELECT"), INVALID_TBLIDX)

    pTitleTextTable = API_GetTableContainer().GetTextAllTable().GetCharTitleTbl()
    pTable = API_GetTableContainer().GetCharTitleTable()

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

    # list every title, earned or not; OnCharTitleSelected() blocks selecting ones the player hasn't earned
    for e in :TABLEIT it = pTable.Begin(); it != pTable.End(); it += 1:
        pTblData = it.second
        if not pTblData:
            continue

        bRegistered = Logic_IsExistFlag(pAvatarInfo.abyTitleIndexFlag, pTblData.tblidx - 1, -1) ? True : False

        # blocked titles show as "Not Obtained" instead of revealing their name
        wstrTitleText = bRegistered ?
        pTitleTextTable.GetText(pTblData.tblNameIndex) :
            pass  # TODO(snake): port the rest of this
        GetDisplayStringManager().GetString("DST_CHARTITLE_INVALID")

        m_pCbbCharTitle.AddItem(wstrTitleText.c_str(), pTblData.tblidx)

        # blocked titles don't get an effects tooltip either
        if not bRegistered:
            continue

        wstrToolTip: "str" = None
        for i in range(0, NTL_MAX_CHAR_TITLE_EFFECT):
            if pTblData.atblSystem_Effect_Index[i] == INVALID_TBLIDX:
                break

            wstrEffect: "str" = None
            if Logic_GetSystemEffectText(pTblData.atblSystem_Effect_Index[i], pTblData.abySystem_Effect_Value[i], wstrEffect, pTblData.abySystem_Effect_Type[i]):
                if not wstrToolTip.empty():
                    wstrToolTip += L"\n"

                wstrToolTip += wstrEffect

        # titles with no stat effects are simply absent from the map, so no tooltip is shown for them
        if not wstrToolTip.empty():
            m_mapTitleEffectText[pTblData.tblidx] = wstrToolTip

    SetCharTitleText()

def SetCharTitleText(self) -> None:
    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

    nSelectIdx = 0  # fall back to "No Title" if the active title isn't in the owned-title list yet
    nCount = m_pCbbCharTitle.GetListBox().GetItemCount()
    for i in range(0, nCount):
        if m_pCbbCharTitle.GetItemData(i) == pAvatarInfo.sCharPf.charTitle:
            nSelectIdx = i
            break

    m_pCbbCharTitle.SelectItem(nSelectIdx)
    m_pCbbCharTitle.SetText(m_pCbbCharTitle.GetItemText(nSelectIdx).c_str())

def SelectCharTitle(self, uiIndex) -> None:
    pActor = Logic_GetAvatarActor()
    pSobPlayer = CNtlSobPlayer(pActor)

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

    pAvatarInfo.sCharPf.charTitle = uiIndex

    SetCharTitleText()

    #pSobPlayer->SetCharTitle(pAvatarInfo->sCharPf.bInvisibleTitle, uiIndex);
    pSobPlayer.SetCharTitle(False, uiIndex)

    Logic_SetHeadNameColor(pSobPlayer)

def UpdateCharTitle(self, uiIndex, bDelete) -> None:
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    pOtherParam = pAvatar.GetOtherParam()

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

    if bDelete:
        # remove the title
        pOtherParam.UnSetCharTitleValue(uiIndex - 1)

        # when we delete char title and player currently use it, then the server will send nfy packet to everyone that the title has changed.
        # So we can do the following code and dont have to send SendCharTitleSelectReq packet to the server
        if pAvatarInfo.sCharPf.charTitle == uiIndex:
            SelectCharTitle(INVALID_TBLIDX)
    else:
        #add title
        pOtherParam.SetCharTitleValue(uiIndex - 1)

    # entries are named from the title flags when the list is built, rebuild it so the title shows its name
    LoadCharTitleCombo()

def SetAttributeToolTip(self, arg1) -> "VOID":
    m_pstbBattleAttrTitle.SetToolTip(GetDisplayStringManager().GetString("DST_STATUS_TOOLTIP_ATTR"))

    m_pstbBasicStatTitle[STR].SetToolTip(GetDisplayStringManager().GetString("DST_STATUS_TOOLTIP_STR"))
    m_pstbBasicStatTitle[DEX].SetToolTip(GetDisplayStringManager().GetString("DST_STATUS_TOOLTIP_DEX"))
    m_pstbBasicStatTitle[CON].SetToolTip(GetDisplayStringManager().GetString("DST_STATUS_TOOLTIP_CON"))
    m_pstbBasicStatTitle[ENG].SetToolTip(GetDisplayStringManager().GetString("DST_STATUS_TOOLTIP_ENG"))
    m_pstbBasicStatTitle[SOL].SetToolTip(GetDisplayStringManager().GetString("DST_STATUS_TOOLTIP_SOL"))
    m_pstbBasicStatTitle[FOC].SetToolTip(GetDisplayStringManager().GetString("DST_STATUS_TOOLTIP_FOC"))

#VOID CStatusWindowGui::SetStackNum( RwInt32 nSlot, RwInt32 nStackNum )
#{
#	if( nSlot >= NTL_MAX_EQUIP_ITEM_SLOT || nSlot < 0 )
#		return;
#
#	if( m_pGuiStackNum[nSlot] )
#	{
#		m_pGuiStackNum[nSlot]->SetText( nStackNum );
#	}
#	else
#	{
#		CRectangle rtStackNum( m_rtEquipSlot[nSlot].right - MAX_STACK_NUM_WIDTH,
#							   m_rtEquipSlot[nSlot].bottom - MAX_STACK_NUM_HEIGHT,
#							   MAX_STACK_NUM_WIDTH, MAX_STACK_NUM_HEIGHT );
#		m_pGuiStackNum[nSlot] = NTL_NEW gui::CStaticBox( rtStackNum, m_pThis, GetNtlGuiManager()->GetSurfaceManager(), COMP_TEXT_RIGHT );
#		m_pGuiStackNum[nSlot]->CreateFontStd( "Arial", 70, EZ_ATTR_BOLD );
#	}
#}
#
#VOID CStatusWindowGui::DeleteStackNum( RwInt32 nSlot )
#{
#	if( nSlot >= NTL_MAX_EQUIP_ITEM_SLOT || nSlot < 0 )
#		return;
#
#	if( m_pGuiStackNum[nSlot] )
#		NTL_DELETE( m_pGuiStackNum[nSlot] );
#}


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#// ! CStatusHonorList
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#CStatusHonorList::CStatusHonorList()
#{
#
#}
#
#CStatusHonorList::~CStatusHonorList()
#{
#
#}
#
#RwBool CStatusHonorList::Create( CRectangle& rect, gui::CComponent* pParent, RwInt32 nLineHeight, RwInt32 nLineMargin, RwInt32 nChildXMargin, RwInt32 nScrollBarWidth )
#{
#	if( !CGuiLineTree::Create( rect, pParent, nLineHeight, nLineMargin, nChildXMargin, nScrollBarWidth ))
#		return FALSE;
#
#	m_pScroll->AddSurfaceLayout( GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "GameCommon.srf", "srfScrollLayout" ) );
#	m_pScroll->AddSurfaceSlider( GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "GameCommon.srf", "srfScrollMedium" ) );
#	m_pScroll->GetDecreaseButton()->AddSurfaceUp( GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "GameCommon.srf", "srfScrollPrevBtnUp" ) );
#	m_pScroll->GetDecreaseButton()->AddSurfaceDown( GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "GameCommon.srf", "srfScrollPrevBtnDown" ) );
#	m_pScroll->GetDecreaseButton()->AddSurfaceFocus( GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "GameCommon.srf", "srfScrollPrevBtnFoc" ) );
#	m_pScroll->GetIncreaseButton()->AddSurfaceUp( GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "GameCommon.srf", "srfScrollNextBtnUp" ) );
#	m_pScroll->GetIncreaseButton()->AddSurfaceDown( GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "GameCommon.srf", "srfScrollNextBtnDown" ) );
#	m_pScroll->GetIncreaseButton()->AddSurfaceFocus( GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "GameCommon.srf", "srfScrollNextBtnUp" ) );
#	m_pScroll->SetButtonSize(dSTATUSWINDOW_LIST_SCROLL_WIDTH, dSTATUSWINDOW_LIST_SCROLL_HEIGHT);
#	m_pScroll->SetSliderSize(dSTATUSWINDOW_LIST_SLIDER_WIDTH, dSTATUSWINDOW_LIST_SLIDER_HEIGHT);
#
#	return TRUE;
#}
#
#void CStatusHonorList::CreateTree()
#{
#
#	// 명예 점수 카테고리
#	CGuiLineTreeNode* pNode = NTL_NEW CStatusHonorCategoryNode(this,
#		L"명예점수", -2 );
#	CGuiLineTree::AddNode( pNode, GUILINETREE_ROOTNODE_ID );
#	pNode->Expand( true );
#
#	pNode = NTL_NEW CStatusHonorContent( this, L"명예점수 : 9999999999", 10 );
#	CGuiLineTree::AddNode( pNode, -2 );
#
#	pNode = NTL_NEW CStatusHonorCategoryNode( this,
#		L"랭크배틀", -3 );
#	CGuiLineTree::AddNode( pNode, GUILINETREE_ROOTNODE_ID );
#	pNode->Expand( true );
#
#	pNode = NTL_NEW CStatusHonorContent( this, L"랭크포인트 : 99999999", 11 );
#	CGuiLineTree::AddNode( pNode, -3 );
#
#}
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#// ! CStatusHonorCategoryNode
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#CStatusHonorCategoryNode::CStatusHonorCategoryNode( CGuiLineTree* pMgr, std::wstring strTitle, RwInt32 nID )
#: CGuiLineTreeNode( pMgr, nID )
#, m_pBtnExpand(NULL)
#, m_pBtnReduce(NULL)
#{
#	CRectangle rect;
#	rect.SetRectWH( dSTATUSWINDOW_CATEGORY_BUTTON_X, dSTATUSWINDOW_CATEGORY_BUTTON_Y,
#		dSTATUSWINDOW_CATEGORY_BUTTON_WIDTH, dSTATUSWINDOW_CATEGORY_BUTTON_HEIGHT );
#	m_pBtnExpand = NTL_NEW gui::CButton( rect, std::string(),pMgr->GetParentGui(), GetNtlGuiManager()->GetSurfaceManager());
#	m_pBtnExpand->AddSurfaceUp(GetNtlGuiManager()->GetSurfaceManager()->GetSurface("QuestList.srf", "srfExpandBtnUp"));
#	m_pBtnExpand->AddSurfaceFocus(GetNtlGuiManager()->GetSurfaceManager()->GetSurface("QuestList.srf", "srfExpandBtnFoc"));
#	m_pBtnExpand->AddSurfaceDown(GetNtlGuiManager()->GetSurfaceManager()->GetSurface("QuestList.srf", "srfExpandBtnDown"));
#	m_pBtnExpand->SetText( strTitle.c_str() );
#
#	// -버튼
#	m_pBtnReduce = NTL_NEW gui::CButton(rect, std::string(),pMgr->GetParentGui(), GetNtlGuiManager()->GetSurfaceManager());
#	m_pBtnReduce->AddSurfaceUp(GetNtlGuiManager()->GetSurfaceManager()->GetSurface("QuestList.srf", "srfReduceBtnUp"));
#	m_pBtnReduce->AddSurfaceFocus(GetNtlGuiManager()->GetSurfaceManager()->GetSurface("QuestList.srf", "srfReduceBtnFoc"));
#	m_pBtnReduce->AddSurfaceDown(GetNtlGuiManager()->GetSurfaceManager()->GetSurface("QuestList.srf", "srfReduceBtnDown"));
#	m_pBtnReduce->SetText( strTitle.c_str() );
#
#	// Button의 Signal 연결
#	m_slotClickedBtnExpand = m_pBtnExpand->SigClicked().Connect(this, &CStatusHonorCategoryNode::OnClickBtnExpand);
#	m_slotClickedBtnReduce = m_pBtnReduce->SigClicked().Connect(this, &CStatusHonorCategoryNode::OnClickBtnReduce);
#}
#
#CStatusHonorCategoryNode::~CStatusHonorCategoryNode()
#{
#	NTL_DELETE( m_pBtnExpand );
#	NTL_DELETE( m_pBtnReduce );
#}
#
#void CStatusHonorCategoryNode::ShowProc()
#{
#	CGuiLineTreeNode::ShowProc();
#
#	if (IsExpand())
#	{
#		m_pBtnReduce->Show(true);
#		m_pBtnExpand->Show(false);
#	}
#	else
#	{
#		m_pBtnExpand->Show(true);
#		m_pBtnReduce->Show(false);
#	}
#
#	// 카테고리 노드들의 위치를 재 계산
#	m_pBtnExpand->SetPosition(m_nPosX + dSTATUSWINDOW_CATEGORY_BUTTON_X, m_nPosY + dSTATUSWINDOW_CATEGORY_BUTTON_Y);
#	m_pBtnReduce->SetPosition(m_nPosX + dSTATUSWINDOW_CATEGORY_BUTTON_X, m_nPosY + dSTATUSWINDOW_CATEGORY_BUTTON_Y);
#}
#
#void CStatusHonorCategoryNode::HideProc()
#{
#	CGuiLineTreeNode::HideProc();
#
#	m_pBtnExpand->Show(false);
#	m_pBtnReduce->Show(false);
#}
#
#void CStatusHonorCategoryNode::OnClickBtnExpand( gui::CComponent* pComponent )
#{
#	Expand(TRUE);
#}
#
#void CStatusHonorCategoryNode::OnClickBtnReduce( gui::CComponent* pComponent )
#{
#	Expand(FALSE);
#}
#
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#// ! CStatusHonorContent
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#CStatusHonorContent::CStatusHonorContent( CGuiLineTree* pMgr, const WCHAR* pwcContent, RwInt32 nID )
#: CGuiLineTreeNode( pMgr, nID )
#, m_pHtmlContent(NULL)
#{
#	CRectangle rect;
#	rect.SetRectWH( dSTATUSWINDOW_CONTENTS_X, dSTATUSWINDOW_CONTENTS_Y,
#		dSTATUSWINDOW_CONTENTS_WIDTH, dSTATUSWINDOW_CONTENTS_HEIGHT );
#
#	m_pHtmlContent = NTL_NEW gui::CHtmlBox( rect, pMgr->GetParentGui(), GetNtlGuiManager()->GetSurfaceManager() );
#	m_pHtmlContent->SetHtmlFromMemory( pwcContent, wcslen( pwcContent ) );
#}
#
#CStatusHonorContent::~CStatusHonorContent()
#{
#	NTL_DELETE( m_pHtmlContent );
#}
#
#void CStatusHonorContent::ShowProc()
#{
#	CGuiLineTreeNode::ShowProc();
#
#	m_pHtmlContent->Show(true);
#
#	m_pHtmlContent->SetPosition( m_nPosX, m_nPosY );
#}
#
#void CStatusHonorContent::HideProc()
#{
#	CGuiLineTreeNode::HideProc();
#
#	m_pHtmlContent->Show(false);
#}

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# ! CStatusHonorTab
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
def __init__(self):
    m_pSelf = None

def __del__(self):
    pass  # TODO(snake): port the rest of this


def IsShow(self, arg1) -> "RwBool":
    if not m_pSelf.IsVisible():
        return False

    if not m_pSelf.GetParent().IsVisible():
        return False

    return True

def Init(self) -> "VOID":
    m_bExpandHonor = False
    m_bExpandRankBattle = False

def Create(self, pParent) -> "RwBool":
    NTL_FUNCTION("CStatusHonorTab::Create")

    Init()

    m_pSelf = gui.CDialog(pParent.GetComponent("dlgHonor"))

    m_pBtnExpandHonor = (gui.CButton*)pParent.GetComponent("btnHonorExpand")
    m_pBtnReduceHonor = (gui.CButton*)pParent.GetComponent("btnHonorReduce")
    m_pBtnExpandRankBattle = (gui.CButton*)pParent.GetComponent("btnRankBattleExpand")
    m_pBtnReduceRankBattle = (gui.CButton*)pParent.GetComponent("btnRankBattleReduce")

    m_pHtmlHonor = (gui.CHtmlBox*)pParent.GetComponent("htmlHonor")
    m_pHtmlRankBattle = (gui.CHtmlBox*)pParent.GetComponent("htmlRankBattle")

    m_slotClickedBtnExpandHonor = m_pBtnExpandHonor.SigClicked().Connect(self, CStatusHonorTab.OnClickedBtnExpandHonor)
    m_slotClickedBtnReduceHonor = m_pBtnReduceHonor.SigClicked().Connect(self, CStatusHonorTab.OnClickedBtnReduceHonor)
    m_slotClickedBtnExpandRankBattle = m_pBtnExpandRankBattle.SigClicked().Connect(self, CStatusHonorTab.OnClickedBtnExpandRankBattle)
    m_slotClickedBtnReduceRankBattle = m_pBtnReduceRankBattle.SigClicked().Connect(self, CStatusHonorTab.OnClickedBtnReduceRankBattle)

    m_pBtnExpandHonor.SetText(GetDisplayStringManager().GetString("DST_STATUS_HONOR_TITLE_HONOR"))
    m_pBtnReduceHonor.SetText(GetDisplayStringManager().GetString("DST_STATUS_HONOR_TITLE_HONOR"))
    m_pBtnExpandRankBattle.SetText(GetDisplayStringManager().GetString("DST_STATUS_HONOR_TITLE_RANKBATTLE"))
    m_pBtnReduceRankBattle.SetText(GetDisplayStringManager().GetString("DST_STATUS_HONOR_TITLE_RANKBATTLE"))

    UpdateUI()
    Refresh()

    NTL_RETURN(True)

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION("CStatusHonorTab::Destroy")

    NTL_RETURNVOID()

def UpdateUI(self) -> "VOID":
    m_pBtnExpandRankBattle.Show(not m_bExpandRankBattle)
    m_pBtnReduceRankBattle.Show(B2b(m_bExpandRankBattle))

    m_pBtnExpandRankBattle.SetPosition(20, m_pBtnExpandHonor.GetPosition().top)
    m_pBtnReduceRankBattle.SetPosition(20, m_pBtnExpandHonor.GetPosition().top)

    if m_bExpandRankBattle:
        m_pHtmlRankBattle.SetPosition(50, m_pBtnExpandRankBattle.GetPosition().bottom + 5)
        m_pHtmlRankBattle.Show(True)
    else:
        m_pHtmlRankBattle.Show(False)

def Refresh(self, arg1) -> "VOID":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

    if pSobAvatar:
        pRankBattle = pSobAvatar.GetRankBattle()

        if pRankBattle:
            pScore = pRankBattle.GetRankBattleScore()

            uiTotal = pScore.dwWin
            + pScore.dwDraw + pScore.dwLose

            awcData = [None] * 256  # was WCHAR[256]
            swprintf_s(awcData, 256, GetDisplayStringManager().GetString("DST_STATUS_HONOR_PRIVATE_SCORE"), uiTotal, pScore.dwWin, pScore.dwLose)

            awcRankPoint = [None] * 256  # was WCHAR[256]
            swprintf_s(awcRankPoint, 256, GetDisplayStringManager().GetString("DST_STATUS_HONOR_RANK_SCORE"), pScore.fPoint)

            awcMudosaPoint = [None] * 256  # was WCHAR[256]
            swprintf_s(awcMudosaPoint, 256, GetDisplayStringManager().GetString("DST_STATUS_HONOR_MUDOSA_SCORE"), Logic_GetMudosaPoint())

            awcRankBattle = [None] * 1024  # was WCHAR[1024]
            swprintf_s(awcRankBattle, 1024, GetDisplayStringManager().GetString("DST_STATUS_HONOR_HTMLTAG_RANKBATTLE"), awcData, awcRankPoint, awcMudosaPoint)

            m_pHtmlRankBattle.SetHtmlFromMemory(awcRankBattle, 1024 * len(WCHAR))
    else:
        pInfo = GetNtlSLGlobal().GetAvatarInfo()

        if pInfo:
            uiTotal = pInfo.sRankBattleScoreInfo.dwWin
            + pInfo.sRankBattleScoreInfo.dwDraw + pInfo.sRankBattleScoreInfo.dwLose

            awcData = [None] * 256  # was WCHAR[256]
            swprintf_s(awcData, 256, GetDisplayStringManager().GetString("DST_STATUS_HONOR_PRIVATE_SCORE"), uiTotal, pInfo.sRankBattleScoreInfo.dwWin, pInfo.sRankBattleScoreInfo.dwLose)

            awcRankPoint = [None] * 256  # was WCHAR[256]
            swprintf_s(awcRankPoint, 256, GetDisplayStringManager().GetString("DST_STATUS_HONOR_RANK_SCORE"), pInfo.sRankBattleScoreInfo.fPoint)

            awcMudosaPoint = [None] * 256  # was WCHAR[256]
            swprintf_s(awcMudosaPoint, 256, GetDisplayStringManager().GetString("DST_STATUS_HONOR_MUDOSA_SCORE"), Logic_GetMudosaPoint())

            awcRankBattle = [None] * 1024  # was WCHAR[1024]
            swprintf_s(awcRankBattle, 1024, GetDisplayStringManager().GetString("DST_STATUS_HONOR_HTMLTAG_RANKBATTLE"), awcData, awcRankPoint, awcMudosaPoint)

            m_pHtmlRankBattle.SetHtmlFromMemory(awcRankBattle, 1024 * len(WCHAR))

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventRBTotalScoreUpdate or msg.Id == g_EventCharRankPointResetNfy:
        Refresh()
    elif msg.Id == g_EventSobInfoUpdate:
        if not IsShow():
            return

        pUpdate = SNtlEventSobInfoUpdate(msg.pData)

        if pUpdate.hSerialId != GetNtlSLGlobal().GetSobAvatar().GetSerialID():
            return

        if pUpdate.uiUpdateType & EVENT_AIUT_POINT_MUDOSA or pUpdate.uiUpdateType & EVENT_AIUT_POINT_HONOR:
            Refresh()

def OnClickedBtnExpandHonor(self, pComponent) -> "VOID":
    m_bExpandHonor = True
    UpdateUI()

def OnClickedBtnReduceHonor(self, pComponent) -> "VOID":
    m_bExpandHonor = False
    UpdateUI()

def OnClickedBtnExpandRankBattle(self, pComponent) -> "VOID":
    m_bExpandRankBattle = True
    UpdateUI()

def OnClickedBtnReduceRankBattle(self, pComponent) -> "VOID":
    m_bExpandRankBattle = False
    UpdateUI()

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# ! StatusTechnicTab
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def IsShow(self, arg1) -> "RwBool":
    return m_pSelf.IsVisible()

def Init(self) -> "VOID":
    m_bHoipoiMixExpand = True

def Create(self, pParent) -> "RwBool":
    Init()

    m_pSelf = gui.CDialog(pParent.GetComponent("dlgTechnic"))

    m_pBtnExpandHoipoiMix = gui.CButton(pParent.GetComponent("btnHoipoiExpand"))
    m_pBtnExpandHoipoiMix.SetText(GetDisplayStringManager().GetString("DST_STATUS_TECHNIC_HOIPOIMIX_TITLE"))
    m_pBtnReduceHoipoiMix = gui.CButton(pParent.GetComponent("btnHoipoiReduce"))
    m_pBtnReduceHoipoiMix.SetText(GetDisplayStringManager().GetString("DST_STATUS_TECHNIC_HOIPOIMIX_TITLE"))

    m_slotClickedBtnExpandHoipoiMix = m_pBtnExpandHoipoiMix.SigClicked().Connect(self, CStatusTechnicTab.OnClickedBtnExpandHoipoiMix)
    m_slotClickedBtnReduceHoipoiMix = m_pBtnReduceHoipoiMix.SigClicked().Connect(self, CStatusTechnicTab.OnClickedBtnReduceHoipoiMix)

    m_pHoipoiMixDlg = gui.CDialog(pParent.GetComponent("dlgHoipoiMix"))

    m_pStbMixLevel = gui.CStaticBox(pParent.GetComponent("stbMixlevel"))
    m_pStbMixLevel.SetText(GetDisplayStringManager().GetString("DST_STATUS_TECHNIC_HOIPOIMIX_MIXLEVEL"))
    m_pStbMixLevelData = gui.CStaticBox(pParent.GetComponent("stbMixLevelData"))
    m_pStbMixExp = gui.CStaticBox(pParent.GetComponent("stbMixExp"))
    m_pStbMixExp.SetText(GetDisplayStringManager().GetString("DST_STATUS_TECHNIC_HOIPOIMIX_MIXEXPDATA"))
    m_pStbMixExpData = gui.CStaticBox(pParent.GetComponent("stbMixExpData"))
    m_pPgbExpData = gui.CProgressBar(pParent.GetComponent("pgbMixExpData"))
    m_pPgbExpData.SetRange(0, 100)

    m_pStbNormalMix = gui.CStaticBox(pParent.GetComponent("stbNormalMix"))
    m_pStbNormalMix.SetText(GetDisplayStringManager().GetString("DST_STATUS_TECHNIC_HOIPOIMIX_INFO"))
    m_pStbNormalRequireGuide = gui.CStaticBox(pParent.GetComponent("stbNormalRequireGuide"))
    m_pStbNormalRequireGuide.SetText(GetDisplayStringManager().GetString("DST_STATUS_TECHNIC_HOIPOIMIX_INFO_GUIDE"))
    m_pHtmlNormalGuide = gui.CHtmlBox(pParent.GetComponent("htmlNormalGuide"))
    m_pHtmlNormalGuide.SetHtmlFromMemory(GetDisplayStringManager().GetString("DST_STATUS_TECHNIC_HOIPOIMIX_INFO_GUIDE_HTML"), wcslen(GetDisplayStringManager().GetString("DST_STATUS_TECHNIC_HOIPOIMIX_INFO_GUIDE_HTML")))

    m_pStbSpecialMix = gui.CStaticBox(pParent.GetComponent("stbSpecialMix"))
    m_pStbSpecialMix.SetText(GetDisplayStringManager().GetString("DST_STATUS_TECHNIC_HOIPOIMIX_SPECIAL_SKILL"))
    m_pStbSpecialRequireGuide = gui.CStaticBox(pParent.GetComponent("stbSpecialRequireGuide"))
    m_pStbSpecialRequireGuide.SetText(GetDisplayStringManager().GetString("DST_STATUS_TECHNIC_HOIPOIMIX_SPECIAL_SKILL_GUIDE"))
    m_pHtmlSpecialGuide = gui.CHtmlBox(pParent.GetComponent("htmlSpecialGuide"))
    m_pHtmlSpecialGuide.SetHtmlFromMemory(GetDisplayStringManager().GetString("DST_STATUS_TECHNIC_HOIPOIMIX_SPECIAL_SKILL_GUIDE_HTML"), wcslen(GetDisplayStringManager().GetString("DST_STATUS_TECHNIC_HOIPOIMIX_SPECIAL_SKILL_GUIDE_HTML")))

    m_pStbSpecialMix.Show(False)
    m_pStbSpecialRequireGuide.Show(False)
    m_pHtmlSpecialGuide.Show(False)


    UpdateUI()
    Refresh(None)

    return True

def Destroy(self, arg1) -> "VOID":
    pass  # TODO(snake): port the rest of this


def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventHoipoiMixItemMakeExpNfy:
        Refresh(msg.pData)

def UpdateUI(self, arg1) -> "VOID":
    m_pBtnExpandHoipoiMix.Show(not m_bHoipoiMixExpand)
    m_pBtnReduceHoipoiMix.Show(m_bHoipoiMixExpand)
    m_pHoipoiMixDlg.Show(m_bHoipoiMixExpand)

def Refresh(self, pNotify) -> "VOID":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSobAvatar:
        pHoipoiMix = pSobAvatar.GetHoipoiMix()
        if pHoipoiMix:
            byLevel = pHoipoiMix.GetMixLevel()

            pTblDat = API_GetTableContainer().GetItemMixExpTable().FindData(byLevel)
            if not pTblDat:
                NTL_ASSERT(False, "Not Exist sITEM_MIX_EXP_TBLDAT of index : " << byLevel)
                return

            # set level
            m_pStbMixLevelData.SetText(byLevel)

            # set exp
            uiExp = pHoipoiMix.GetMixExp()
            uiMaxExp = pTblDat.dwNeedEXP

            awcBuffer = [None] * 128  # was WCHAR[128]
            swprintf_s(awcBuffer, 128, L"%u / %u", uiExp, uiMaxExp)

            m_pStbMixExpData.SetText(awcBuffer)
            nPercent = 0

            if uiExp != 0:
                nPercent = ((uiExp / uiMaxExp) * 100.)
                if nPercent > 100:
                    nPercent = 100

            if pNotify:
                pInfo = pNotify

                if pInfo.dwExpGained > 0:
                    GetAlarmManager().FormattedAlarmMessage("DST_NOTIFY_GAIN_MIX_EXP", False, None, pInfo.dwExpGained)

                    if nPercent == 100:
                        GetAlarmManager().AlarmMessage("DST_NOTIFY_GAIN_MIX_EXP_MAX")

            m_pPgbExpData.SetPos(nPercent)

            m_pHtmlNormalGuide.SetHtmlFromMemory(GetDisplayStringManager().GetString("DST_STATUS_TECHNIC_HOIPOIMIX_NORMAL_SKILL_GUIDE_HTML"), wcslen(GetDisplayStringManager().GetString("DST_STATUS_TECHNIC_HOIPOIMIX_NORMAL_SKILL_GUIDE_HTML")))

            m_pHtmlSpecialGuide.SetHtmlFromMemory(GetDisplayStringManager().GetString("DST_STATUS_TECHNIC_HOIPOIMIX_NORMAL_SKILL_GUIDE_HTML"), wcslen(GetDisplayStringManager().GetString("DST_STATUS_TECHNIC_HOIPOIMIX_NORMAL_SKILL_GUIDE_HTML")))

def OnClickedBtnExpandHoipoiMix(self, pComponent) -> "VOID":
    m_bHoipoiMixExpand = True
    UpdateUI()

def OnClickedBtnReduceHoipoiMix(self, pComponent) -> "VOID":
    m_bHoipoiMixExpand = False
    UpdateUI()

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# ! StatusWnd
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

#//////////////////////////////////////////////////////////////////////////////
# ! Construction & Destruction

def __init__(self, arg1):
    m_pstbTitle = None
    m_ptabStatus = None
    m_pbtnExit = None

    m_pAvatarTab = None
    m_pHonorTab = None
    m_pTechnicTab = None

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    m_pstbTitle = None
    m_ptabStatus = None
    m_pbtnExit = None

    m_pAvatarTab = None
    m_pHonorTab = None
    m_pTechnicTab = None

    m_nCurrentTab = -1

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this

#//////////////////////////////////////////////////////////////////////////////
# ! Operation
def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION("CStatusWindowGui::Create")

    if not CNtlPLGui.Create("", "gui\\StatusWnd.srf", "gui\\StatusWnd.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pstbTitle = gui.CStaticBox(GetComponent("stbTitle"))
    m_ptabStatus = gui.CTabButton(GetComponent("tabStatus"))
    m_pbtnExit = gui.CButton(GetComponent("btnClose"))
    m_pBtnHelp = gui.CButton(GetComponent("btnHelp"))

    m_slotHelp = m_pBtnHelp.SigClicked().Connect(self, CStatusWindowGui.OnClickedHelp)

    m_slotSelectTab = m_ptabStatus.SigSelectChanged().Connect(self, CStatusWindowGui.OnSelectedTab)
    m_slotExit = m_pbtnExit.SigClicked().Connect(self, CStatusWindowGui.OnClickedExit)
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect(self, CStatusWindowGui.OnAbsolulteClick)

    m_pAvatarTab = NTL_NEW CStatusAvatarTab
    NTL_ASSERT(m_pAvatarTab, "CStatusWindowGui::Create() : Alloc Fail")
    if not m_pAvatarTab.Create(self):
        m_pAvatarTab.Destroy()

        NTL_DELETE(m_pAvatarTab)

        NTL_RETURN(False)

    m_pHonorTab = NTL_NEW CStatusHonorTab
    NTL_ASSERT(m_pHonorTab, "CStatusWindowGui::Create() : Alloc Failed")
    if not m_pHonorTab.Create(self):
        m_pHonorTab.Destroy()

        NTL_DELETE(m_pHonorTab)

        NTL_RETURN(False)

    m_pTechnicTab = NTL_NEW CStatusTechnicTab
    NTL_ASSERT(m_pTechnicTab, "CStatusWindowGui::Create() : Alloc Failed")
    if not m_pTechnicTab.Create(self):
        m_pTechnicTab.Destroy()

        NTL_DELETE(m_pTechnicTab)

        NTL_RETURN(False)

    # Initial Setting
    SetBasicUISetting()
    m_pThis.Show(False)

    # serialize setting
    EnableSerialize(True)

    # Update 연결
    GetNtlGuiManager().AddUpdateBeforeFunc(self)

    # Event Link
    LinkMsg(g_EventSobInfoUpdate, 0)
    LinkMsg(g_EventIconMoveClick, 0)
    LinkMsg(g_EventPickedUpHide, 0)
    LinkMsg(g_EventEnableItemIcon, 0)
    LinkMsg(g_EventSubWeaponActive, (const char*)0, 0x7000)
    LinkMsg(g_EventSubWeaponDeActive, (const char*)0, 0x7000)
    LinkMsg(g_EventSobEquipChange, (const char*)0, 0x7000)
    LinkMsg(g_EventTLNotifyLockUnlock, 0)
    LinkMsg(g_EventChangeWorldConceptState, 0)
    LinkMsg(g_EventSobConvertClass)
    LinkMsg(g_EventChangeClassAuthorityChangedNfy)
    LinkMsg(g_EventRBTotalScoreUpdate)
    LinkMsg(g_EventCharRankPointResetNfy)
    LinkMsg(g_EventHoipoiMixItemMakeExpNfy)
    LinkMsg(g_EventCharTitleSelectRes)
    LinkMsg(g_EventCharTitleUpdate)

    NTL_RETURN(True)

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION("CStatusWindowGui::Destroy")

    # Event Unlink
    UnLinkMsg(g_EventIconMoveClick)
    UnLinkMsg(g_EventSobInfoUpdate)
    UnLinkMsg(g_EventPickedUpHide)
    UnLinkMsg(g_EventEnableItemIcon)
    UnLinkMsg(g_EventSubWeaponActive)
    UnLinkMsg(g_EventSubWeaponDeActive)
    UnLinkMsg(g_EventSobEquipChange)
    UnLinkMsg(g_EventTLNotifyLockUnlock)
    UnLinkMsg(g_EventChangeWorldConceptState)
    UnLinkMsg(g_EventSobConvertClass)
    UnLinkMsg(g_EventChangeClassAuthorityChangedNfy)
    UnLinkMsg(g_EventRBTotalScoreUpdate)
    UnLinkMsg(g_EventCharRankPointResetNfy)
    UnLinkMsg(g_EventHoipoiMixItemMakeExpNfy)
    UnLinkMsg(g_EventCharTitleSelectRes)
    UnLinkMsg(g_EventCharTitleUpdate)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    # Update 해제
    GetNtlGuiManager().RemoveUpdateBeforeFunc(self)

    NTL_DELETE(m_pAvatarTab)
    NTL_DELETE(m_pHonorTab)
    NTL_DELETE(m_pTechnicTab)

    NTL_RETURNVOID()

def UpdateBeforeCamera(self, fElapsed) -> "VOID":
    if m_nCurrentTab == TAB_AVATAR:
        m_pAvatarTab.UpdateBeforeCamera(fElapsed)

def HandleEvents(self, msg) -> "VOID":
    if m_nCurrentTab == TAB_AVATAR:
        m_pAvatarTab.HandleEvents(msg)
    elif m_nCurrentTab == TAB_HONOR:
        m_pHonorTab.HandleEvents(msg)
    elif m_nCurrentTab == TAB_TECHNIC:
        m_pTechnicTab.HandleEvents(msg)

    if msg.Id == g_EventTLNotifyLockUnlock:
        pEvent = SNtlEventTLLockUnlcok(msg.pData)

        if pEvent.byLockType != TLLOCK_MOUSE:
            return

        if pEvent.byIndex != ETL_MOUSE_INPUT_TYPE_STATUS_WND_TAB and pEvent.byIndex != ETL_MOUSE_INPUT_TYPE_ALL:
            return

        for i in range(0, m_ptabStatus.GetButtonCount()):
            m_ptabStatus.EnableTab(i, not pEvent.bLock)
    elif msg.Id == g_EventChangeWorldConceptState:
        pEvent = SNtlEventWorldConceptState(msg.pData)

        if pEvent.eWorldConcept == WORLD_PLAY_TUTORIAL:
            if pEvent.uiState == WORLD_STATE_EXIT:
                for i in range(0, m_ptabStatus.GetButtonCount()):
                    m_ptabStatus.EnableTab(i, True)
    elif msg.Id == g_EventChangeClassAuthorityChangedNfy:
        pData = SNtlEventChangeClassAuthorityChanged(msg.pData)

        if pData.bCanChangeClass:
            GetAlarmManager().AlarmMessage("DST_CHAR_CAN_CHANGE_CLASS")
    elif msg.Id == g_EventCharTitleSelectRes:
        pData = SDboEventCharTitleSelectRes(msg.pData)

        m_pAvatarTab.SelectCharTitle(pData.uiTitle)
    elif msg.Id == g_EventCharTitleUpdate:
        pData = SDboEventCharTitleUpdate(msg.pData)

        m_pAvatarTab.UpdateCharTitle(pData.uiTitle, pData.bDelete)

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        RaiseTop()
        Show(True)
        m_ptabStatus.SelectTab(TAB_AVATAR)
        SelectTab(TAB_AVATAR)
        Logic_SendTutorialCondition(ETL_CONDITION_TYPE_STATUS_OPEN)
    else:
        if GetInfoWndManager().GetRequestGui() == DIALOG_STATUS:
            GetInfoWndManager().ShowInfoWindow(False)

        Show(False)
        Logic_SendTutorialCondition(ETL_CONDITION_TYPE_STATUS_CLOSE)

    return 1

#//////////////////////////////////////////////////////////////////////////////
# ! Implementation

def SetBasicUISetting(self, arg1) -> "VOID":
    m_pstbTitle.SetText(GetDisplayStringManager().GetString("DST_STATUS_WINDOW_TITLE"))

    m_ptabStatus.AddTab(str(GetDisplayStringManager().GetString("DST_STATUS_TAB_AVATAR")))
    m_ptabStatus.AddTab(str(GetDisplayStringManager().GetString("DST_STATUS_TAB_FAMILY")))
    m_ptabStatus.AddTab(str(GetDisplayStringManager().GetString("DST_STATUS_TECHNIC_TITLE")))

    m_ptabStatus.SelectTab(TAB_AVATAR)
    SelectTab(TAB_AVATAR)

def SelectTab(self, nIndex) -> "VOID":
    match nIndex:
        case TAB_AVATAR:
            m_pAvatarTab.Show(True)
        m_pAvatarTab.Refresh()
        m_pHonorTab.Show(False)
        m_pTechnicTab.Show(False)
        break
        case TAB_HONOR:
            m_pAvatarTab.Show(False)
        m_pHonorTab.Show(True)
        m_pHonorTab.Refresh()
        m_pTechnicTab.Show(False)
        break
        case TAB_TECHNIC:
            m_pAvatarTab.Show(False)
        m_pHonorTab.Show(False)
        m_pTechnicTab.Show(True)
        m_pTechnicTab.Refresh(None)
        break

    m_nCurrentTab = nIndex

#//////////////////////////////////////////////////////////////////////////////
# ! Callbacks
def OnClickedExit(self, pComponent) -> "VOID":
    if not Logic_CanMouseInput_in_Tutorial(ETL_MOUSE_INPUT_TYPE_STATUS_WND_CLOSE_BTN):
        return

    GetDialogManager().SwitchDialog(DIALOG_STATUS)

def OnSelectedTab(self, nSelectIndex, nPreviousIndex) -> "VOID":
    SelectTab(nSelectIndex)

def OnAbsolulteClick(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE(DIALOG_STATUS, key.m_fX, key.m_fY)

def OnClickedHelp(self, pComponent) -> "VOID":
    CDboEventGenerator.OpenHelpContent(DIALOG_STATUS)
