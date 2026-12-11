# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DwcStatusGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/DwcStatusGui.cpp` (380 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DwcStatusGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from TableContainer import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlWorldConcept import *  # noqa: F403 (it is fine)

# dbo
from CounterGui import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from SideDialogManager import *  # noqa: F403 (it is fine)

# same corner as the ccbd counter, above the quick slots
dDWC_COUNTER_X = 5
dDWC_COUNTER_BOTTOM_GAP = 125

# tw layout of the objective rows inside pnlInfoTextView
dDWC_OBJECTIVE_X = 3
dDWC_OBJECTIVE_GAP = 3
dDWC_OBJECTIVE_WIDTH = 135
dDWC_OBJECTIVE_HEIGHT = 15
dDWC_OBJECTIVE_FONT_SIZE = 90
dDWC_OBJECTIVE_VIEW_HEIGHT = 244
dDWC_OBJECTIVE_WHEEL_STEP = 18

# tw: a running objective is white, a done one grey
dDWC_OBJECTIVE_COLOR = RGB(255, 255, 255)
dDWC_OBJECTIVE_DONE_COLOR = RGB(183, 191, 195)


CDwcStatusGui* CDwcStatusGui.m_pInstance = None


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    m_pstbDialogName = None
    m_pstbManual = None
    m_pstbStep = None
    m_pbtnMinimize = None
    m_pbtnPrologInfo = None
    m_pbtnScenarioInfo = None
    m_ppnlClippingFrame = None
    m_ppnlInfoTextView = None
    m_pscbScroll = None
    m_iViewTop = 0
    m_pCounterGui = None

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this

def CreateInstance(self, arg1) -> "VOID":
    if m_pInstance:
        return

    m_pInstance = NTL_NEW CDwcStatusGui("DwcStatusGui")
    if not m_pInstance.Create():
        m_pInstance.Destroy()
        NTL_DELETE(m_pInstance)
        return

    CNtlPLGuiManager.GetInstance().AddGui(m_pInstance)
    GetSideDialogManager().RegistDialog(SDIALOG_DWC_STATUS, m_pInstance, CDwcStatusGui.SwitchDialog)

def DestroyInstance(self, arg1) -> "VOID":
    if not m_pInstance:
        return

    GetSideDialogManager().UnRegistDialog(SDIALOG_DWC_STATUS)
    GetNtlGuiManager().RemoveGui(m_pInstance)
    m_pInstance.Destroy()
    NTL_DELETE(m_pInstance)

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION("CDwcStatusGui::Create")

    if not CNtlPLGui.Create("gui\\DWC.rsr", "gui\\DWC.srf", "gui\\DWC_MissionInfo.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_SIDE_DIALOG)

    m_pbtnMinimize = (gui.CButton*)GetComponent("btnMinimize")
    m_slotClickedBtnMinimize = m_pbtnMinimize.SigClicked().Connect(self, CDwcStatusGui.OnClickedBtnMinimize)

    # tw: the prologue and the objectives of the dwc the avatar plays
    m_pbtnPrologInfo = (gui.CButton*)GetComponent("btnPrologInfo")
    m_pbtnPrologInfo.SetToolTip(GetDisplayStringManager().GetString("DST_DWC_PROLOG_TITLE"))
    m_slotClickedBtnPrologInfo = m_pbtnPrologInfo.SigClicked().Connect(self, CDwcStatusGui.OnClickedBtnPrologInfo)

    m_pbtnScenarioInfo = (gui.CButton*)GetComponent("btnScenarioInfo")
    m_pbtnScenarioInfo.SetToolTip(GetDisplayStringManager().GetString("DST_DWC_TARGET_TITLE"))
    m_slotClickedBtnScenarioInfo = m_pbtnScenarioInfo.SigClicked().Connect(self, CDwcStatusGui.OnClickedBtnScenarioInfo)

    # tw texts of the side dialog
    m_pstbDialogName = (gui.CStaticBox*)GetComponent("stbDialogName")
    m_pstbDialogName.SetText(GetDisplayStringManager().GetString("DST_DWC_STATUS"))

    m_pstbManual = (gui.CStaticBox*)GetComponent("stbManual")
    m_pstbManual.SetText(GetDisplayStringManager().GetString("DST_TMQ_STATUS_INFO"))

    m_pstbStep = (gui.CStaticBox*)GetComponent("stbStep")
    m_pstbStep.SetText(GetDisplayStringManager().GetString("DST_TMQ_STATUS_STATUS_INFO"))

    m_ppnlClippingFrame = (gui.CPanel*)GetComponent("pnlClippingFrame")
    m_ppnlInfoTextView = (gui.CPanel*)GetComponent("pnlInfoTextView")
    m_iViewTop = m_ppnlInfoTextView.GetPosition().top
    m_ppnlInfoTextView.SetClippingMode(True)

    m_pscbScroll = (gui.CScrollBar*)GetComponent("scbScroll")
    m_pscbScroll.Show(False)
    m_slotScrollChanged = m_pscbScroll.SigValueChanged().Connect(self, CDwcStatusGui.OnScrollChanged)
    m_slotScrollMoved = m_pscbScroll.SigSliderMoved().Connect(self, CDwcStatusGui.OnScrollChanged)

    m_slotMouseWheel = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect(self, CDwcStatusGui.OnMouseWheel)

    LinkMsg(g_EventCharReady)
    LinkMsg(g_EventDwcNotify)
    LinkMsg(g_EventResize)

    Show(False)

    NTL_RETURN(True)

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION("CDwcStatusGui::Destroy")

    StopCountdown()

    UnLinkMsg(g_EventCharReady)
    UnLinkMsg(g_EventDwcNotify)
    UnLinkMsg(g_EventResize)

    ClearObjectives()

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_DWC) == False:
            return -1

        RefreshObjectives()

    Show(bOpen)
    return True

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventCharReady:
        if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_DWC) == False:
            return

        if IsShow() == False:
            GetSideDialogManager().OpenDialog(SDIALOG_DWC_STATUS)
    elif msg.Id == g_EventDwcNotify:
        pData = SDboEventDwcNotify(msg.pData)

        if pData.byType == DWC_EVENT_SCRIPT_STATUS:
            RefreshObjectives()
        elif pData.byType == DWC_EVENT_COUNTDOWN:
            if pData.bValue:
                StartCountdown(pData.uiValue)
            else:
                StopCountdown()
    elif msg.Id == g_EventResize:
        LocateCountdown()

def RefreshObjectives(self, arg1) -> "VOID":
    ClearObjectives()

    pTextTable = API_GetTableContainer().GetTextAllTable().GetCSTextTble()
    pList = GetNtlSLGlobal().GetServerScriptEventStatus()
    pSurfaceManager = GetNtlGuiManager().GetSurfaceManager()

    iY = dDWC_OBJECTIVE_GAP
    awcCount = [None] * 32  # was WCHAR[32]

    for S in :iterator it = pList.begin(); it != pList.end(); it += 1:
        color = it.bSelected ? dDWC_OBJECTIVE_DONE_COLOR : dDWC_OBJECTIVE_COLOR

        rect: "CRectangle" = None
        rect.SetRectWH(dDWC_OBJECTIVE_X, iY, dDWC_OBJECTIVE_WIDTH, dDWC_OBJECTIVE_HEIGHT)

        sObjective: "sOBJECTIVE" = None

        sObjective.pstbText = NTL_NEW gui.CStaticBox(rect, m_ppnlInfoTextView, pSurfaceManager)
        sObjective.pstbText.CreateFontStd(DEFAULT_FONT, dDWC_OBJECTIVE_FONT_SIZE, DEFAULT_FONT_ATTR)
        sObjective.pstbText.SetTextStyle(COMP_TEXT_LEFT)
        sObjective.pstbText.SetTextColor(color)

        sObjective.pstbCount = NTL_NEW gui.CStaticBox(rect, m_ppnlInfoTextView, pSurfaceManager)
        sObjective.pstbCount.CreateFontStd(DEFAULT_FONT, dDWC_OBJECTIVE_FONT_SIZE, DEFAULT_FONT_ATTR)
        sObjective.pstbCount.SetTextStyle(COMP_TEXT_RIGHT)
        sObjective.pstbCount.SetTextColor(color)
        sObjective.pstbText.SetClippingMode(True)
        sObjective.pstbCount.SetClippingMode(True)

        # tw: the full text is in the tooltip, a long one does not fit the row
        if pTextTable:
            wstrText = pTextTable.GetText(it.textTblidx)
            sObjective.pstbText.SetText(wstrText.c_str())
            sObjective.pstbText.SetToolTip(wstrText)

        # tw: only the mob kill count shows the "%d/%d"
        if it.byType == SERVERSCRIPT_EVENTSTATUS_MOBKILL_COUNT and it.wMaxCount > 0:
            swprintf_s(awcCount, 32, L"%d/%d", it.wCount, it.wMaxCount)
            sObjective.pstbCount.SetText(awcCount)
            sObjective.pstbCount.SetToolTip(str(awcCount))

        m_vecObjective.push_back(sObjective)

        iY += dDWC_OBJECTIVE_HEIGHT + dDWC_OBJECTIVE_GAP

    # tw: the view grows with the rows, the scroll bar shows once they pass the frame
    m_ppnlInfoTextView.SetHeight(iY)
    # SetHeight keeps the old clipping rect, a move recalculates it for the panel and every child
    m_ppnlInfoTextView.SetPosition(m_ppnlInfoTextView.GetPosition().left, m_iViewTop + 1)
    m_ppnlInfoTextView.SetPosition(m_ppnlInfoTextView.GetPosition().left, m_iViewTop)

    iMax = iY - dDWC_OBJECTIVE_VIEW_HEIGHT
    if iMax > 0:
        m_pscbScroll.SetRange(0, iMax)
        m_pscbScroll.Show(True)
    else:
        m_pscbScroll.SetRange(0, 0)
        m_pscbScroll.Show(False)

    m_pscbScroll.SetValue(0, False)

def ClearObjectives(self, arg1) -> "VOID":
    for d in :vector<sOBJECTIVE>.iterator it = m_vecObjective.begin(); it != m_vecObjective.end(); it += 1:
        NTL_DELETE(it.pstbText)
        NTL_DELETE(it.pstbCount)

    m_vecObjective.clear()

def StartCountdown(self, fSecond) -> "VOID":
    if m_pCounterGui:
        m_pCounterGui.SetTime(fSecond)
        return

    m_pCounterGui = NTL_NEW CCounterGui("DwcCounterGui")
    if m_pCounterGui.Create(COUNTER_DISPLAY_2, fSecond, COUNTER_QUADRANT_4) == False:
        m_pCounterGui.Destroy()
        NTL_DELETE(m_pCounterGui)
        return

    CNtlPLGuiManager.GetInstance().AddGui(m_pCounterGui)
    m_pCounterGui.AlarmSound(True)

    LocateCountdown()

def StopCountdown(self, arg1) -> "VOID":
    if m_pCounterGui == None:
        return

    CNtlPLGuiManager.GetInstance().RemoveGui(m_pCounterGui)
    m_pCounterGui.Destroy()
    NTL_DELETE(m_pCounterGui)

def LocateCountdown(self, arg1) -> "VOID":
    if m_pCounterGui:
        m_pCounterGui.SetPosition(dDWC_COUNTER_X, GetDboGlobal().GetScreenHeight() - dDWC_COUNTER_BOTTOM_GAP)

def OnClickedBtnMinimize(self, pComponent) -> "VOID":
    CDboEventGenerator.SideDialogEvent(SDIALOG_MESSAGE_MINIMIZE, SDIALOG_DWC_STATUS, DIALOG_SIDEDIALOG_CONTROLLER)

def OnClickedBtnPrologInfo(self, pComponent) -> "VOID":
    GetDialogManager().SwitchDialog(DIALOG_DWC_PROLOG)

def OnClickedBtnScenarioInfo(self, pComponent) -> "VOID":
    GetDialogManager().SwitchDialog(DIALOG_DWC_SCENARIO_MAIN)

def OnScrollChanged(self, iValue) -> "VOID":
    m_ppnlInfoTextView.SetPosition(m_ppnlInfoTextView.GetPosition().left, m_iViewTop - iValue)

def OnMouseWheel(self, nFlag, sDelta, pos) -> "VOID":
    if not IsShow() or not m_pscbScroll.IsVisible():
        return

    if m_pThis.GetParent().GetChildComponentReverseAt(pos.x, pos.y) != m_pThis:
        return

    if m_pThis.PosInRect(pos.x, pos.y) != gui.CComponent.INRECT:
        return

    # tw: 18 pixels per wheel notch
    iValue = m_pscbScroll.GetValue() - sDelta * dDWC_OBJECTIVE_WHEEL_STEP / GUI_MOUSE_WHEEL_DELTA
    if iValue < 0:
        iValue = 0
    elif iValue > m_pscbScroll.GetMaxValue():
        iValue = m_pscbScroll.GetMaxValue()

    m_pscbScroll.SetValue(iValue)
