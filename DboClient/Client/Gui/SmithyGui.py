# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SmithyGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/SmithyGui.cpp` (536 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from SmithyGui import *  # noqa: F403 (it is fine)

# shared
from ItemTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlWorldConceptNPCCommu import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)

SMITHY_DISASSEMBLE_FLASHFILE = "Item_decomposition_Effect.swf"

# tw: the tab pages sit 58 px under the top of the smithy
SMITHY_TAB_OFFSET_Y = 58

# tw layout of the frames drawn behind the components
SMITHY_BACK_X = 9
SMITHY_BACK_Y = 50
SMITHY_BACK_WIDTH = 303
SMITHY_BACK_HEIGHT = 379

DISASSEMBLE_BACK_X = 15
DISASSEMBLE_BACK_WIDTH = 288
DISASSEMBLE_TOP_BACK_Y = 0
DISASSEMBLE_TOP_BACK_HEIGHT = 98
DISASSEMBLE_BOTTOM_BACK_Y = 101
DISASSEMBLE_BOTTOM_BACK_HEIGHT = 262

DISASSEMBLE_RESULT_SLOT_X = 45
DISASSEMBLE_RESULT_SLOT_Y = 150
DISASSEMBLE_RESULT_SLOT_GAP_Y = 70


#//////////////////////////////////////////////////////////////////////////////
# CItemDisassembleTabGui (tw CItemDisassembleTabState)

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    m_pstbInfo = None
    m_pstbName = None
    m_pstbResultName = None
    m_pbtnDisassemble = None
    m_pbtnCancel = None
    m_pflsDisassemble = None
    m_iFocusSlot = -1
    m_bUpgradePages = False

    for i in range(0, ITEM_DISASSEMBLE_MAX_RESULT):
        m_apstbResultTitle[i] = None
        m_apstbResultInfo[i] = None

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this

def Create(self, pParent) -> "RwBool":
    NTL_FUNCTION("CItemDisassembleTabGui::Create")

    if not CNtlPLGui.Create("gui\\BaseTabStateGui.rsr", "gui\\BaseTabStateGui.srf", "gui\\ItemDisassembleTabGui.frm"):
        NTL_RETURN(False)

    # the cancel button uses the item upgrade surfaces
    GetNtlGuiManager().GetReourceManager().AddPage("gui\\ItemUpgrade.rsr")
    GetNtlGuiManager().GetSurfaceManager().AddPage("gui\\ItemUpgradeEx.srf")
    m_bUpgradePages = True

    CNtlPLGui.CreateComponents(pParent)

    m_pThis = (gui.CDialog*)GetComponent("dlgBase")

    m_pstbInfo = (gui.CStaticBox*)GetComponent("ItemDisassembleInfoStatic")
    m_pstbName = (gui.CStaticBox*)GetComponent("ItemDisassembleNameStatic")
    m_pstbResultName = (gui.CStaticBox*)GetComponent("ItemDisassembleResultName")
    m_pbtnDisassemble = (gui.CButton*)GetComponent("ItemDisassembleButton")
    m_pbtnCancel = (gui.CButton*)GetComponent("ItemDisassembleCancel")
    m_pflsDisassemble = (gui.CFlash*)GetComponent("FlashDisassemble")

    acName = [None] * 64  # was char[64]
    for i in range(0, ITEM_DISASSEMBLE_MAX_RESULT):
        sprintf_s(acName, 64, "ItemDisassembleResultTitle%d", i + 1)
        m_apstbResultTitle[i] = (gui.CStaticBox*)GetComponent(acName)
        m_apstbResultTitle[i].SetText(GetDisplayStringManager().GetString("DST_ITEMDISASSEMBLE_RESULT_TITLE"))

        sprintf_s(acName, 64, "ItemDisassembleResultInfo%d", i + 1)
        m_apstbResultInfo[i] = (gui.CStaticBox*)GetComponent(acName)

        m_ResultSlot[i].Create(m_pThis, DIALOG_SMITHY, REGULAR_SLOT_ITEM_SOB)
        m_ResultSlot[i].SetPosition_fromParent(DISASSEMBLE_RESULT_SLOT_X, DISASSEMBLE_RESULT_SLOT_Y + i * DISASSEMBLE_RESULT_SLOT_GAP_Y)

    m_pstbInfo.SetText(GetDisplayStringManager().GetString("DST_ITEMDISASSEMBLE_INFO"))
    m_pstbName.SetText(GetDisplayStringManager().GetString("DST_ITEMDISASSEMBLETABNAME"))
    m_pstbResultName.SetText(GetDisplayStringManager().GetString("DST_ITEMDISASSEMBLE_RESULT_NAME"))
    m_pbtnCancel.SetText(GetDisplayStringManager().GetString("DST_ITEMDISASSEMBLE_CLOSE"))

    m_TopBack.SetType(CWindowby3.WT_HORIZONTAL)
    m_TopBack.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface("BaseTabStateGui.srf", "srfBackLineTop"))
    m_TopBack.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface("BaseTabStateGui.srf", "srfBackLineCenter"))
    m_TopBack.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface("BaseTabStateGui.srf", "srfBackLineBottom"))
    m_TopBack.SetSize(DISASSEMBLE_BACK_WIDTH, DISASSEMBLE_TOP_BACK_HEIGHT)
    m_TopBack.SetPositionfromParent(DISASSEMBLE_BACK_X, DISASSEMBLE_TOP_BACK_Y)

    m_BottomBack.SetType(CWindowby3.WT_HORIZONTAL)
    m_BottomBack.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface("BaseTabStateGui.srf", "srfBackLineTop"))
    m_BottomBack.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface("BaseTabStateGui.srf", "srfBackLineCenter"))
    m_BottomBack.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface("BaseTabStateGui.srf", "srfBackLineBottom"))
    m_BottomBack.SetSize(DISASSEMBLE_BACK_WIDTH, DISASSEMBLE_BOTTOM_BACK_HEIGHT)
    m_BottomBack.SetPositionfromParent(DISASSEMBLE_BACK_X, DISASSEMBLE_BOTTOM_BACK_Y)

    # the effect covers the whole smithy, above the result frame
    m_pflsDisassemble.Raise()
    m_pflsDisassemble.Show(False)

    m_slotClickDisassemble = m_pbtnDisassemble.SigClicked().Connect(self, CItemDisassembleTabGui.OnClickDisassemble)
    m_slotClickCancel = m_pbtnCancel.SigClicked().Connect(self, CItemDisassembleTabGui.OnClickCancel)
    m_slotMouseMove = m_pThis.SigMouseMove().Connect(self, CItemDisassembleTabGui.OnMouseMove)
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect(self, CItemDisassembleTabGui.OnMouseLeave)
    m_slotPaintBack = m_pThis.SigPaint().Connect(self, CItemDisassembleTabGui.OnPaintBack)
    m_slotEffectEnd = m_pflsDisassemble.SigMovieEnd().Connect(self, CItemDisassembleTabGui.OnEffectEnd)

    # painted from the last frame child, the result frame would cover the icons otherwise
    m_slotPaint = GetComponent("OperateBackGround").SigPaint().Connect(self, CItemDisassembleTabGui.OnPaint)

    Reset()
    Show(False)

    NTL_RETURN(True)

def Destroy(self, arg1) -> "VOID":
    for i in range(0, ITEM_DISASSEMBLE_MAX_RESULT):
        m_ResultSlot[i].Destroy()

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    # the pages are shared with the item upgrade gui, only drop the ref this tab took
    if m_bUpgradePages:
        GetNtlGuiManager().GetSurfaceManager().RemovePage("gui\\ItemUpgradeEx.srf")
        GetNtlGuiManager().GetReourceManager().RemovePage("gui\\ItemUpgrade.rsr")
        m_bUpgradePages = False

def Update(self, fElapsed) -> "VOID":
    if m_pflsDisassemble.IsVisible():
        m_pflsDisassemble.Update(fElapsed)

def Activate(self, bActive) -> "VOID":
    Show(bActive ? True : False)

    if bActive:
        if not m_pflsDisassemble.Load(SMITHY_DISASSEMBLE_FLASHFILE, True):
            DBO_WARNING_MESSAGE("CItemDisassembleTabGui::Activate, can not load " << SMITHY_DISASSEMBLE_FLASHFILE)

        m_pflsDisassemble.SetPosition(0, -SMITHY_TAB_OFFSET_Y)
        m_pflsDisassemble.AutoRewind(False)
        m_pflsDisassemble.SetFrameCallback(True)  # SigMovieEnd only fires with it

        Reset()
        OnParentMove()
    else:
        if GetDialogManager().IsMode(DIALOGMODE_ITEM_DISASSEMBLE):
            GetDialogManager().OffMode()

        if GetInfoWndManager().GetRequestGui() == DIALOG_SMITHY:
            GetInfoWndManager().ShowInfoWindow(False)

        Reset()
        m_pflsDisassemble.Unload()

def Reset(self, arg1) -> "VOID":
    m_pflsDisassemble.PlayMovie(False)
    m_pflsDisassemble.Show(False)

    m_iFocusSlot = -1

    for i in range(0, ITEM_DISASSEMBLE_MAX_RESULT):
        m_apstbResultTitle[i].Show(False)
        m_apstbResultInfo[i].Show(False)
        m_ResultSlot[i].Clear()

def SetResult(self, ahResultItem) -> "VOID":
    Reset()

    m_pflsDisassemble.Show(True)
    m_pflsDisassemble.RestartMovie()
    m_pflsDisassemble.PlayMovie(True)

    Logic_PlayGUISound(GSD_SYSTEM_DRAGOBALL_REGISTRATION)

    for i in range(0, ITEM_DISASSEMBLE_MAX_RESULT):
        if ahResultItem[i] == INVALID_SERIAL_ID:
            continue

        pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(ahResultItem[i]))
        if not pItem:
            continue

        pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())
        pITEM_TBLDAT = pItemAttr ? pItemAttr.GetItemTbl() : None
        if not pITEM_TBLDAT:
            continue

        m_ResultSlot[i].SetIcon(ahResultItem[i])

        m_apstbResultInfo[i].SetText(API_GetTableContainer().GetTextAllTable().GetItemTbl().GetText(pITEM_TBLDAT.Name).c_str())
        m_apstbResultTitle[i].Show(True)
        m_apstbResultInfo[i].Show(True)

def RemoveResultItem(self, hItem) -> "VOID":
    for i in range(0, ITEM_DISASSEMBLE_MAX_RESULT):
        if m_ResultSlot[i].GetSerial() != hItem:
            continue

        if m_iFocusSlot == i and GetInfoWndManager().GetRequestGui() == DIALOG_SMITHY:
            GetInfoWndManager().ShowInfoWindow(False)

        m_ResultSlot[i].Clear()
        m_apstbResultTitle[i].Show(False)
        m_apstbResultInfo[i].Show(False)

def OnParentMove(self, arg1) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, ITEM_DISASSEMBLE_MAX_RESULT):
        m_ResultSlot[i].SetParentPosition(rtScreen.left, rtScreen.top)

    m_TopBack.SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_BottomBack.SetPositionbyParent(rtScreen.left, rtScreen.top)

def OnClickDisassemble(self, pComponent) -> "VOID":
    # tw: the button only arms the disassemble cursor, the item is picked in the bag
    if GetDialogManager().GetMode() != DIALOGMODE_UNKNOWN:
        return

    GetDialogManager().OnMode(DIALOGMODE_ITEM_DISASSEMBLE)

def OnClickCancel(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog(DIALOG_SMITHY)

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    iSlot = -1
    for i in range(0, ITEM_DISASSEMBLE_MAX_RESULT):
        if m_ResultSlot[i].GetSerial() != INVALID_SERIAL_ID and m_ResultSlot[i].PtInRect(nX, nY):
            iSlot = i
            break

    if iSlot == m_iFocusSlot:
        return

    m_iFocusSlot = iSlot

    if GetInfoWndManager().GetRequestGui() == DIALOG_SMITHY:
        GetInfoWndManager().ShowInfoWindow(False)

    if iSlot < 0:
        return

    rtScreen = m_pThis.GetScreenRect()
    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_ITEM, rtScreen.left + m_ResultSlot[iSlot].GetX_fromParent(), rtScreen.top + m_ResultSlot[iSlot].GetY_fromParent(), m_ResultSlot[iSlot].GetSobItem(), DIALOG_SMITHY)

def OnMouseLeave(self, pComponent) -> "VOID":
    m_iFocusSlot = -1

    if GetInfoWndManager().GetRequestGui() == DIALOG_SMITHY:
        GetInfoWndManager().ShowInfoWindow(False)

def OnPaint(self, arg1) -> "VOID":
    for i in range(0, ITEM_DISASSEMBLE_MAX_RESULT):
        m_ResultSlot[i].Paint()

def OnPaintBack(self, arg1) -> "VOID":
    m_TopBack.Render()
    m_BottomBack.Render()

def OnEffectEnd(self, pComponent) -> "VOID":
    m_pflsDisassemble.PlayMovie(False)
    m_pflsDisassemble.Show(False)


#//////////////////////////////////////////////////////////////////////////////
# CSmithyGui

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    def m_DisassembleTab(arg0) -> ",":
        m_pbtnExit = None
        m_pstbTitle = None
        m_ptabSmithy = None
        m_hNPCSerial = INVALID_SERIAL_ID

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION("CSmithyGui::Create")

    if not CNtlPLGui.Create("", "", "gui\\SmithyGui.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pbtnExit = (gui.CButton*)GetComponent("ExitButton")
    m_pstbTitle = (gui.CStaticBox*)GetComponent("TitleNameStaticBox")
    m_ptabSmithy = (gui.CTabButton*)GetComponent("SmithyTabButton")

    # tw: "Item " + "Upgrade" / "Disassemble" for the tabs that are on
    wstrTitle = GetDisplayStringManager().GetString("DST_ITEM")
    wstrTitle += L" "
    wstrTitle += GetDisplayStringManager().GetString("DST_MULTIDIALOG_MENU_SMITH_DISASSEMBLE")
    m_pstbTitle.SetText(wstrTitle.c_str())

    m_BackLine.SetType(CWindowby3.WT_HORIZONTAL)
    m_BackLine.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfBackLineTop"))
    m_BackLine.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfBackLineCenter"))
    m_BackLine.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfBackLineBottom"))
    m_BackLine.SetSize(SMITHY_BACK_WIDTH, SMITHY_BACK_HEIGHT)
    m_BackLine.SetPositionfromParent(SMITHY_BACK_X, SMITHY_BACK_Y)

    if not m_DisassembleTab.Create(m_pThis):
        NTL_RETURN(False)  # AddDialog calls Destroy

    m_ptabSmithy.AddTab(str(GetDisplayStringManager().GetString("DST_ITEMDISASSEMBLETABNAME")))
    m_ptabSmithy.SelectTab(0)

    m_slotClickExit = m_pbtnExit.SigClicked().Connect(self, CSmithyGui.OnClickExit)
    m_slotPaint = m_pThis.SigPaint().Connect(self, CSmithyGui.OnPaint)
    m_slotMove = m_pThis.SigMove().Connect(self, CSmithyGui.OnMove)

    Show(False)

    LinkMsg(g_EventNPCDialogOpen, 0)
    LinkMsg(g_EventDialog, 0)
    LinkMsg(g_EventItemDisassembleResult, 0)
    LinkMsg(g_EventSobItemDelete, 0, 0x9000)  # the result slots keep the item pointer
    LinkMsg(g_EventGameServerChangeOut)

    m_pThis.SetPriority(dDIALOGPRIORITY_DEFAULT)

    NTL_RETURN(True)

def Destroy(self, arg1) -> "VOID":
    UnLinkMsg(g_EventNPCDialogOpen)
    UnLinkMsg(g_EventDialog)
    UnLinkMsg(g_EventItemDisassembleResult)
    UnLinkMsg(g_EventSobItemDelete)
    UnLinkMsg(g_EventGameServerChangeOut)

    m_DisassembleTab.Destroy()

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def Update(self, fElapsed) -> "VOID":
    m_DisassembleTab.Update(fElapsed)

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        pWorldConceptController = CNtlWorldConceptNPCCOMMU(GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_NPC_COMMU))
        pWorldConceptController.ChangeState(WORLD_NPC_ITEM_UPGRADE)

        RaiseTop()
        PositionAlign(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())
        Show(True)

        m_DisassembleTab.Activate(True)

        GetNtlGuiManager().AddUpdateFunc(self)
    else:
        m_DisassembleTab.Activate(False)

        GetNtlWorldConcept().RemoveWorldPlayConcept(WORLD_PLAY_NPC_COMMU)
        GetDialogManager().SwitchBag(False)

        Show(False)

        Logic_CancelNpcFacing()

        GetNtlGuiManager().RemoveUpdateFunc(self)

        m_hNPCSerial = INVALID_SERIAL_ID

    return 1

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventNPCDialogOpen:
        pData = SDboNpcDialogOpen(msg.pData)

        if pData.eDialog != DIALOG_SMITHY:
            return

        m_hNPCSerial = pData.hSerialId
        GetDialogManager().OpenDialog(DIALOG_SMITHY, GetNtlSLGlobal().GetSobAvatar().GetSerialID())
        GetDialogManager().SwitchBag(True)
    elif msg.Id == g_EventDialog:
        pData = SDboEventDialog(msg.pData)
        if pData.iType == DIALOGEVENT_NPC_BYEBYE and pData.iDestDialog == DIALOG_SMITHY:
            GetDialogManager().CloseDialog(DIALOG_SMITHY)
    elif msg.Id == g_EventItemDisassembleResult:
        if not IsShow():
            return

        pData = SDboItemDisassembleResult(msg.pData)
        m_DisassembleTab.SetResult(pData.ahResultItem)
    elif msg.Id == g_EventSobItemDelete:
        pData = SNtlEventSobItemDelete(msg.pData)
        m_DisassembleTab.RemoveResultItem(pData.hItemSerialId)
    elif msg.Id == g_EventGameServerChangeOut:
        GetDialogManager().CloseDialog(DIALOG_SMITHY)

def PositionAlign(self, nScreenWidth, nScreenHeight) -> "VOID":
    m_pThis.SetPosition((nScreenWidth - m_pThis.GetWidth()) / 2, (nScreenHeight - m_pThis.GetHeight()) / 2)

def OnClickExit(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog(DIALOG_SMITHY)

def OnPaint(self, arg1) -> "VOID":
    m_BackLine.Render()

def OnMove(self, nOldX, nOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()
    m_BackLine.SetPositionbyParent(rtScreen.left, rtScreen.top)

    m_DisassembleTab.OnParentMove()
