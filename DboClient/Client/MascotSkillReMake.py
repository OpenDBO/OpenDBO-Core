# -*- coding: utf-8 -*-
"""
DboClient/Client/MascotSkillReMake.py

Python module, lovingly hand-ported from `DboClient/Client/MascotSkillReMake.cpp` (543 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from MascotSkillReMake import *  # noqa: F403 (it is fine)

# Core
from NtlDebug import *  # noqa: F403 (it is fine)

# Shared
from ItemTable import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# Presetation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)

# Dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    def GetSkillName(skillTblidx) -> "WCHAR":
        pSkillTbl = API_GetTableContainer().GetSkillTable().FindData(skillTblidx)
        if pSkillTbl == None:
            return GetDisplayStringManager().GetString("DST_NOTTING")

        s_wstrName: "str" = None
        s_wstrName = API_GetTableContainer().GetTextAllTable().GetSkillTbl().GetText(pSkillTbl.Skill_Name)
        return s_wstrName.c_str()

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Init(self) -> "VOID":
    for i in range(0, REMAKE_SLOT_COUNT):
        m_pPanel[i] = None

    m_byMascotIndex = INVALID_BYTE
    m_bySkillSlot = INVALID_BYTE
    m_oldSkillTblidx = INVALID_TBLIDX
    m_newSkillTblidx = INVALID_TBLIDX
    m_hItem = INVALID_SERIAL_ID
    m_iFocusSlot = -1

    m_bFilling = False
    m_fFillTime = 0.0
    m_bResultArrived = False

def Create(self) -> "RwBool":
    NTL_FUNCTION("CMascotSkillReMake::Create")

    if not CNtlPLGui.Create("gui\\MascotEx.rsr", "gui\\MascotEx.srf", "gui\\MascotSkillReMake.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_Stb_Title = (gui.CStaticBox*)GetComponent("Stb_Title")
    m_Stb_OldSkillName = (gui.CStaticBox*)GetComponent("Stb_OldSkillName")
    m_Stb_NewSkillName = (gui.CStaticBox*)GetComponent("Stb_NewSkillName")
    m_Stb_TypeOld = (gui.CStaticBox*)GetComponent("Stb_TypeOld")
    m_Stb_TypeItem = (gui.CStaticBox*)GetComponent("Stb_TypeItem")
    m_Stb_TypeNew = (gui.CStaticBox*)GetComponent("Stb_TypeNew")
    m_Stb_TypeBefore = (gui.CStaticBox*)GetComponent("Stb_TypeBefore")
    m_Stb_TypeAfter = (gui.CStaticBox*)GetComponent("Stb_TypeAfter")
    m_Btn_Close = (gui.CButton*)GetComponent("Btn_Close")
    m_Btn_MascotSkillRemake = (gui.CButton*)GetComponent("Btn_MascotSkillRemake")
    m_Pgb_LeftGague = (gui.CProgressBar*)GetComponent("Pgb_LeftGague")
    m_Pgb_RightGague = (gui.CProgressBar*)GetComponent("Pgb_RightGague")
    m_HtmlBox_Explan = (gui.CHtmlBox*)GetComponent("HtmlBox_Explan")

    m_Pgb_LeftGague.SetRange(0, 100)
    m_Pgb_RightGague.SetRange(0, 100)

    m_Stb_TypeOld.SetText(GetDisplayStringManager().GetString("DST_MASCOTEX_ROLL_HAVESKILL"))
    m_Stb_TypeItem.SetText(GetDisplayStringManager().GetString("DST_MASCOTEX_ROLL_ROLLITEM"))
    m_Stb_TypeNew.SetText(GetDisplayStringManager().GetString("DST_MASCOTEX_ROLL_ROLLSKILL"))
    m_Stb_TypeBefore.SetText(GetDisplayStringManager().GetString("DST_MASCOTEX_ROLL_HAVESKILL_TITLE"))
    m_Stb_TypeAfter.SetText(GetDisplayStringManager().GetString("DST_MASCOTEX_ROLL_ROLLSKILL_TITLE"))

    s_apcPanel = [ "Pn_OldSkill", "Pn_Item", "Pn_NewSkill" ]
    s_aeSlotType = [ REGULAR_SLOT_SKILL_TABLE, REGULAR_SLOT_ITEM_SOB, REGULAR_SLOT_SKILL_TABLE ]

    for i in range(0, REMAKE_SLOT_COUNT):
        m_pPanel[i] = (gui.CPanel*)GetComponent(s_apcPanel[i])

        m_slotEnter[i] = m_pPanel[i].SigMouseEnter().Connect(self, CMascotSkillReMake.OnMouseEnter)
        m_slotLeave[i] = m_pPanel[i].SigMouseLeave().Connect(self, CMascotSkillReMake.OnMouseLeave)
        m_slotUp[i] = m_pPanel[i].SigMouseUp().Connect(self, CMascotSkillReMake.OnMouseUp)

        rect = m_pPanel[i].GetPosition()
        m_Slot[i].Create(m_pThis, DIALOG_MASCOT_SKILL_REMAKE, s_aeSlotType[i])
        m_Slot[i].SetPosition_fromParent(rect.left, rect.top)

    m_pPanel[REMAKE_SLOT_ITEM].SetToolTip(GetDisplayStringManager().GetString("DST_MASCOTEX_SKILLROLL_LEFTCLICK"))

    m_surFocus.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotFocusEffect"))
    m_surFocus.Show(False)

    m_slotCloseButton = m_Btn_Close.SigClicked().Connect(self, CMascotSkillReMake.ClickedCloseButton)
    m_slotRemakeButton = m_Btn_MascotSkillRemake.SigClicked().Connect(self, CMascotSkillReMake.ClickedRemakeButton)
    m_slotPaint = m_pThis.SigPaint().Connect(self, CMascotSkillReMake.OnPaint)
    m_slotMove = m_pThis.SigMove().Connect(self, CMascotSkillReMake.OnMove)

    LinkMsg(g_EventMascotUpdate)
    LinkMsg(g_EventMascotUnSummon)

    GetNtlGuiManager().AddUpdateFunc(self)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    UnLinkMsg(g_EventMascotUpdate)
    UnLinkMsg(g_EventMascotUnSummon)

    GetNtlGuiManager().RemoveUpdateFunc(self)

    for i in range(0, REMAKE_SLOT_COUNT):
        m_Slot[i].Destroy()

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        rtScreen = m_pThis.GetScreenRect()
        OnMove(rtScreen.left, rtScreen.top)
        Refresh()
    else:
        # a pending result is shown by the mascot window instead
        if m_bFilling:
            CDboEventGenerator.MascotUpdate(m_byMascotIndex, MASCOT_UPDATE_SKILL_SHOWN, m_bySkillSlot)

        StopFill()
        ClearItem()
        m_byMascotIndex = INVALID_BYTE
        m_bySkillSlot = INVALID_BYTE
        m_oldSkillTblidx = INVALID_TBLIDX
        m_newSkillTblidx = INVALID_TBLIDX

    Show(bOpen)
    return 1

def OpenSlot(self, byMascotIndex, bySkillSlot) -> "VOID":
    pData = GetNtlSLGlobal().GetAvatarMascotInfo().Find(byMascotIndex)
    if pData == None or bySkillSlot >= DBO_MASCOT_MAX_SKILL_COUNT:
        return

    m_byMascotIndex = byMascotIndex
    m_bySkillSlot = bySkillSlot
    m_oldSkillTblidx = pData.skillTblidx[bySkillSlot]
    m_newSkillTblidx = INVALID_TBLIDX

    if GetDialogManager().IsOpenDialog(DIALOG_MASCOT_SKILL_REMAKE):
        Refresh()
    else:
        GetDialogManager().OpenDialog(DIALOG_MASCOT_SKILL_REMAKE)

def OpenWithItem(self, hItem) -> "VOID":
    # already open on a skill, the item just goes into its slot
    if GetDialogManager().IsOpenDialog(DIALOG_MASCOT_SKILL_REMAKE):
        if m_hItem != hItem:
            SetItem(hItem)
        return

    pInfo = GetNtlSLGlobal().GetAvatarMascotInfo()
    pData = pInfo.GetSummoned()
    if pData == None:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILLGRADEUP_DONT_SUMMON")
        return

    # start on the first learned skill, another one is picked with its + button
    bySlot = INVALID_BYTE
    for i in range(0, DBO_MASCOT_MAX_SKILL_COUNT):
        if pData.skillTblidx[i] != INVALID_TBLIDX:
            bySlot = i
            break

    if bySlot == INVALID_BYTE:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILLROLL_NOT_SKILL")
        return

    if not GetDialogManager().IsOpenDialog(DIALOG_MASCOT):
        GetDialogManager().OpenDialog(DIALOG_MASCOT)

    rect = GetDialogManager().GetDialog(DIALOG_MASCOT).GetPosition()
    SetPosition(rect.left + rect.GetWidth() + NTL_LINKED_DIALOG_GAP, rect.top)

    OpenSlot(pData.byIndex, bySlot)
    SetItem(hItem)

def IsCreateMode(self, arg1) -> "RwBool":
    return m_oldSkillTblidx == INVALID_TBLIDX

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventMascotUpdate:
        pData = SDboEventMascotUpdate(msg.pData)
        if pData.byType != MASCOT_UPDATE_SKILL or pData.byIndex != m_byMascotIndex or pData.bySlot != m_bySkillSlot:
            return

        if not pData.bSuccess:
            StopFill()
            Refresh()
            return

        # shown once the gauges are full
        m_bResultArrived = True
        if not m_bFilling:
            RevealResult()
    elif msg.Id == g_EventMascotUnSummon:
        GetDialogManager().CloseDialog(DIALOG_MASCOT_SKILL_REMAKE)

def Refresh(self, arg1) -> "VOID":
    bCreate = IsCreateMode() and m_newSkillTblidx == INVALID_TBLIDX

    if bCreate:
        m_Stb_Title.SetText(GetDisplayStringManager().GetString("DST_MASCOTEX_SKILL_CREATE_TITLE"))
        m_Btn_MascotSkillRemake.SetText(GetDisplayStringManager().GetString("DST_MASCOTEX_SKILL_CREATE_BUTTON"))

        wchHtmlMsg = GetDisplayStringManager().GetString("DST_MASCOTEX_SKILL_CREATE_EXPALANATION")
        m_HtmlBox_Explan.SetHtmlFromMemory(wchHtmlMsg, wcslen(wchHtmlMsg))
    else:
        m_Stb_Title.SetText(GetDisplayStringManager().GetString("DST_MASCOTEX_ROLL_TITLE"))
        m_Btn_MascotSkillRemake.SetText(GetDisplayStringManager().GetString("DST_MASCOTEX_SKILLROLL_BUTTON"))

        wchHtmlMsg = GetDisplayStringManager().GetString("DST_MASCOTEX_ROLL_EXPALANATION")
        m_HtmlBox_Explan.SetHtmlFromMemory(wchHtmlMsg, wcslen(wchHtmlMsg))

    # a freshly learned skill can be re-rolled right away, show it as the current one
    oldSkill = m_oldSkillTblidx
    if oldSkill == INVALID_TBLIDX:
        oldSkill = m_newSkillTblidx

    if oldSkill != INVALID_TBLIDX:
        m_Slot[REMAKE_SLOT_OLD].SetIcon(oldSkill)
    else:
        m_Slot[REMAKE_SLOT_OLD].Clear()

    if m_newSkillTblidx != INVALID_TBLIDX:
        m_Slot[REMAKE_SLOT_NEW].SetIcon(m_newSkillTblidx)
    else:
        m_Slot[REMAKE_SLOT_NEW].Clear()

    if m_hItem != INVALID_SERIAL_ID:
        m_Slot[REMAKE_SLOT_ITEM].SetIcon(m_hItem)
    else:
        m_Slot[REMAKE_SLOT_ITEM].Clear()

    m_Stb_OldSkillName.SetText(GetSkillName(oldSkill))
    m_Stb_NewSkillName.SetText(GetSkillName(m_newSkillTblidx))

    # the gauges only fill while a request is answered
    if not m_bFilling:
        m_Pgb_LeftGague.SetPos(0)
        m_Pgb_RightGague.SetPos(0)

    m_Btn_MascotSkillRemake.ClickEnable(not m_bFilling)

def IsRevealPending(self, byMascotIndex, bySkillSlot) -> "RwBool":
    return m_bFilling and m_byMascotIndex == byMascotIndex and m_bySkillSlot == bySkillSlot

def StartFill(self, arg1) -> "VOID":
    m_bFilling = True
    m_fFillTime = 0.0
    m_bResultArrived = False

    m_Pgb_LeftGague.SetPos(0)
    m_Pgb_RightGague.SetPos(0)
    m_Btn_MascotSkillRemake.ClickEnable(False)

def StopFill(self, arg1) -> "VOID":
    m_bFilling = False
    m_fFillTime = 0.0
    m_bResultArrived = False

    m_Pgb_LeftGague.SetPos(0)
    m_Pgb_RightGague.SetPos(0)
    m_Btn_MascotSkillRemake.ClickEnable(True)

def RevealResult(self, arg1) -> "VOID":
    pMascot = GetNtlSLGlobal().GetAvatarMascotInfo().Find(m_byMascotIndex)

    StopFill()

    if pMascot == None:
        return

    m_newSkillTblidx = pMascot.skillTblidx[m_bySkillSlot]

    # a re-roll consumed the item, the server updates its stack on its own
    if m_hItem != INVALID_SERIAL_ID and GetNtlSobManager().GetSobObject(m_hItem) == None:
        m_hItem = INVALID_SERIAL_ID

    Refresh()

    # the mascot window held its skill icon back until now
    CDboEventGenerator.MascotUpdate(m_byMascotIndex, MASCOT_UPDATE_SKILL_SHOWN, m_bySkillSlot)

def Update(self, fElapsed) -> "VOID":
    if not m_bFilling:
        return

    # both arrows fill together, then the skill appears
    fFillLength = 1.6
    fTimeout = 10.0

    m_fFillTime += fElapsed

    iFill = (min(1.0, m_fFillTime / fFillLength) * 100.0)
    m_Pgb_LeftGague.SetPos(iFill)
    m_Pgb_RightGague.SetPos(iFill)

    if m_fFillTime < fFillLength:
        return

    if m_bResultArrived:
        RevealResult()
    elif m_fFillTime > fTimeout:
        # no answer from the server
        StopFill()
        Refresh()

def SetItem(self, hItem) -> "VOID":
    pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hItem))
    if pItem == None:
        return

    pItemTbl = CNtlSobItemAttr(pItem.GetSobAttr()).GetItemTbl()
    if pItemTbl == None or pItemTbl.byItem_Type != ITEM_TYPE_EVENT_MASCOT_CHANGE_SKILL:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILLROLL_NOT_ITEM")
        return

    if m_hItem != INVALID_SERIAL_ID and m_hItem != hItem:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILLROLL_ITEM_AGAINE")
        return

    m_hItem = hItem
    Logic_EnableBagItemIcon(m_hItem, False)
    Refresh()

def ClearItem(self, arg1) -> "VOID":
    if m_hItem != INVALID_SERIAL_ID:
        Logic_EnableBagItemIcon(m_hItem, True)

    m_hItem = INVALID_SERIAL_ID
    m_Slot[REMAKE_SLOT_ITEM].Clear()

def ClickedCloseButton(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog(DIALOG_MASCOT_SKILL_REMAKE)

def ClickedRemakeButton(self, pComponent) -> "VOID":
    pInfo = GetNtlSLGlobal().GetAvatarMascotInfo()
    pData = pInfo.Find(m_byMascotIndex)
    if m_bFilling or pData == None or m_bySkillSlot >= DBO_MASCOT_MAX_SKILL_COUNT:
        return

    if pInfo.bySummonIndex != m_byMascotIndex:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILLGRADEUP_DONT_SUMMON")
        return

    if pData.skillTblidx[m_bySkillSlot] == INVALID_TBLIDX:
        if GetDboGlobal().GetGamePacketGenerator().SendMascotSkillAddReq(m_bySkillSlot):
            StartFill()
        return

    RwUInt8 byItemPlace, byItemPos
    if not Logic_GetItemContainerPosFromHandle(m_hItem, byItemPlace, byItemPos):
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILLROLL_ITEM_NO")
        return

    # the slot shows what is re-rolled now, the result appears on the right
    m_oldSkillTblidx = pData.skillTblidx[m_bySkillSlot]

    if GetDboGlobal().GetGamePacketGenerator().SendMascotSkillUpdateReq(m_bySkillSlot, byItemPlace, byItemPos):
        # the new skill appears on the right once the gauges are full
        m_newSkillTblidx = INVALID_TBLIDX
        Refresh()
        StartFill()

def OnMouseEnter(self, pComponent) -> "VOID":
    m_iFocusSlot = -1
    for i in range(0, REMAKE_SLOT_COUNT):
        if m_pPanel[i] == pComponent:
            m_iFocusSlot = i

    if m_iFocusSlot < 0:
        return

    rtScreen = m_pThis.GetScreenRect()
    m_surFocus.SetRectWH(rtScreen.left + m_Slot[m_iFocusSlot].GetX_fromParent(), rtScreen.top + m_Slot[m_iFocusSlot].GetY_fromParent(), 32, 32)
    m_surFocus.Show(True)

def OnMouseLeave(self, pComponent) -> "VOID":
    m_iFocusSlot = -1
    m_surFocus.Show(False)

def OnMouseUp(self, key) -> "VOID":
    if m_iFocusSlot != REMAKE_SLOT_ITEM:
        return

    if GetIconMoveManager().IsActive():
        bFromBag = GetIconMoveManager().GetSrcPlace() == PLACE_BAG
        hItem = GetIconMoveManager().GetSrcSerial()
        GetIconMoveManager().IconMoveEnd()

        if bFromBag:
            SetItem(hItem)
    elif key.m_nID == UD_RIGHT_BUTTON:
        ClearItem()
        Refresh()

def OnPaint(self) -> "VOID":
    for i in range(0, REMAKE_SLOT_COUNT):
        m_Slot[i].Paint()

    m_surFocus.Render()

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, REMAKE_SLOT_COUNT):
        m_Slot[i].SetParentPosition(rtScreen.left, rtScreen.top)
