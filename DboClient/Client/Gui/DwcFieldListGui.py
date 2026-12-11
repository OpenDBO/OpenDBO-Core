# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DwcFieldListGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/DwcFieldListGui.cpp` (389 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DwcFieldListGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from DwcTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)

# dbo
from AlarmManager import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from MsgBoxManager import *  # noqa: F403 (it is fine)

# tw layout of the list items
dDWC_FIELDLIST_ITEM_WIDTH = 215
dDWC_FIELDLIST_ITEM_HEIGHT = 19
dDWC_FIELDLIST_ITEM_TOP = 1
dDWC_FIELDLIST_ITEM_GAP = 21
dDWC_FIELDLIST_ITEM_LIST_HEIGHT = 22 ///< tw: the list grows by 22 per item
dDWC_FIELDLIST_VISIBLE_ITEM = 5
dDWC_FIELDLIST_WHEEL_STEP = 18

dDWC_FIELDLIST_METER_X = 117
dDWC_FIELDLIST_METER_Y = 4
dDWC_FIELDLIST_METER_GAP = 19
dDWC_FIELDLIST_METER_WIDTH = 18
dDWC_FIELDLIST_METER_HEIGHT = 11

# a full meter icon per 20 % of the admission count, a half one for the rest from 10 %
dDWC_FIELDLIST_METER_FULL_STEP = 20
dDWC_FIELDLIST_METER_HALF_STEP = 10

# a click opens the question once a second (tw needs a double click)
dDWC_FIELDLIST_CLICK_DELAY = 1000

dDWC_FIELDLIST_DISABLE_COLOR = RGB(183, 191, 195)


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    m_pstbTitle = None
    m_ppnlFieldList = None
    m_pscbScroll = None
    m_pbtnExit = None
    m_hNPCSerial = INVALID_SERIAL_ID
    m_byRemainCount = 0
    m_iListTop = 0

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION("CDwcFieldListGui::Create")

    if not CNtlPLGui.Create("gui\\DWC.rsr", "gui\\DWC.srf", "gui\\DWC_FieldList.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_DEFAULT)

    m_pstbTitle = (gui.CStaticBox*)GetComponent("stbTitle")
    m_pstbTitle.SetText(GetDisplayStringManager().GetString("DST_DWC_FIELD_ENTER"))

    m_ppnlFieldList = (gui.CPanel*)GetComponent("pnlFieldList")
    m_iListTop = m_ppnlFieldList.GetPosition().top
    m_ppnlFieldList.SetClippingMode(True)

    m_pscbScroll = (gui.CScrollBar*)GetComponent("scbScroll")
    m_slotScrollChanged = m_pscbScroll.SigValueChanged().Connect(self, CDwcFieldListGui.OnScrollChanged)
    m_slotScrollMoved = m_pscbScroll.SigSliderMoved().Connect(self, CDwcFieldListGui.OnScrollChanged)

    m_pbtnExit = (gui.CButton*)GetComponent("btnExit")
    m_pbtnExit.SetText(GetDisplayStringManager().GetString("DST_LOBBY_EXIT"))
    m_slotClickExit = m_pbtnExit.SigClicked().Connect(self, CDwcFieldListGui.OnClickExit)

    m_slotMouseWheel = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect(self, CDwcFieldListGui.OnMouseWheel)

    LinkMsg(g_EventNPCDialogOpen)
    LinkMsg(g_EventDialog)
    LinkMsg(g_EventDwcNotify)
    LinkMsg(g_EventResize)

    Show(False)

    NTL_RETURN(True)

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION("CDwcFieldListGui::Destroy")

    UnLinkMsg(g_EventNPCDialogOpen)
    UnLinkMsg(g_EventDialog)
    UnLinkMsg(g_EventDwcNotify)
    UnLinkMsg(g_EventResize)

    ClearFieldList()

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        PositionAlign()
    else:
        ClearFieldList()
        Logic_CancelNpcFacing()

        m_hNPCSerial = INVALID_SERIAL_ID

    Show(bOpen)
    return True

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventNPCDialogOpen:
        pData = SDboNpcDialogOpen(msg.pData)
        if pData.eDialog != DIALOG_DWC_FIELDLIST:
            return

        # tw: the command only asks the server, the answer opens the list
        m_hNPCSerial = pData.hSerialId
        GetDboGlobal().GetGamePacketGenerator().SendDwcWorldCountInfoReq(m_hNPCSerial)
    elif msg.Id == g_EventDialog:
        pData = SDboEventDialog(msg.pData)
        if pData.iDestDialog != DIALOG_DWC_FIELDLIST:
            return

        if pData.iType == DIALOGEVENT_OPEN_FAIL_NPC_DIALOG:
            Logic_CancelNpcFacing()
            GetDialogManager().CloseDialog(DIALOG_DWC_FIELDLIST)
        elif pData.iType == DIALOGEVENT_NPC_BYEBYE:
            GetDialogManager().CloseDialog(DIALOG_DWC_FIELDLIST)
    elif msg.Id == g_EventDwcNotify:
        pData = SDboEventDwcNotify(msg.pData)

        match pData.byType:
            case DWC_EVENT_WORLDCOUNT_INFO:
                pResult = sGU_DWC_WORLDCOUNT_INFO_RES(pData.pData)

                m_hNPCSerial = pResult.hNpc
                m_byRemainCount = pResult.byLimitCount
                SetFieldList(pResult.byWorldCount, pResult.asWorldCountInfo)

                if not GetDialogManager().IsOpenDialog(DIALOG_DWC_FIELDLIST):
                    GetDialogManager().OpenDialog(DIALOG_DWC_FIELDLIST, m_hNPCSerial)
            break
            case DWC_EVENT_LIMIT_COUNT:
                m_byRemainCount = pData.uiValue
            break
            case DWC_EVENT_ENTER_CONFIRM:
                case DWC_EVENT_ENTER_DIRECTION:
                    # tw: the list closes once the entry was answered
                    if GetDialogManager().IsOpenDialog(DIALOG_DWC_FIELDLIST):
                        GetDialogManager().CloseDialog(DIALOG_DWC_FIELDLIST)
            break
    elif msg.Id == g_EventResize:
        if IsShow():
            PositionAlign()

def SetFieldList(self, byWorldCount, pInfo) -> "VOID":
    ClearFieldList()

    pDwcTable = API_GetTableContainer().GetDwcTable()
    pTextTable = API_GetTableContainer().GetTextAllTable().GetDWCTbl()
    pSurfaceManager = GetNtlGuiManager().GetSurfaceManager()

    for i in range(0, byWorldCount and i < MAX_DWC_COUNT):
        pDwcTbldat = sDWC_TBLDAT(pDwcTable.FindData(pInfo[i].tblidx))
        if pDwcTbldat == None:
            continue

        pItem = NTL_NEW sFIELD_ITEM
        pItem.dwcTblidx = pInfo[i].tblidx
        pItem.uiLastClickTime = 0

        rect: "CRectangle" = None
        rect.SetRectWH(0, dDWC_FIELDLIST_ITEM_TOP + m_vecItem.size() * dDWC_FIELDLIST_ITEM_GAP, dDWC_FIELDLIST_ITEM_WIDTH, dDWC_FIELDLIST_ITEM_HEIGHT)
        pItem.pButton = NTL_NEW gui.CButton(rect, m_ppnlFieldList, pSurfaceManager)
        pItem.pButton.AddSurfaceUp(pSurfaceManager.GetSurface("DWC.srf", "srfFieldItem_Normal"))
        pItem.pButton.AddSurfaceDown(pSurfaceManager.GetSurface("DWC.srf", "srfFieldItem_Down"))
        pItem.pButton.AddSurfaceDisabled(pSurfaceManager.GetSurface("DWC.srf", "srfFieldItem_Normal"))
        pItem.pButton.AddSurfaceFocus(pSurfaceManager.GetSurface("DWC.srf", "srfFieldItem_Up"))
        pItem.pButton.SetTextFont(DEFAULT_FONT, 80, DEFAULT_FONT_ATTR)
        pItem.pButton.SetTextStyle(COMP_TEXT_LEFT)
        pItem.pButton.SetTextCoord(5, 4)
        pItem.pButton.SetTextDownCoordDiff(0, 0)
        # tw: a dwc the avatar can not enter yet (level, admission conditions) is greyed and can not be clicked
        pItem.pButton.SetTextUpColor(RGB(255, 255, 255))
        pItem.pButton.SetTextFocusColor(RGB(255, 255, 255))
        pItem.pButton.SetTextDownColor(RGB(255, 255, 255))
        pItem.pButton.SetTextDisableColor(dDWC_FIELDLIST_DISABLE_COLOR)
        pItem.pButton.Enable(Logic_IsDwcEnterable(pDwcTbldat) ? True : False)
        if pTextTable:
            pItem.pButton.SetText(pTextTable.GetText(pDwcTbldat.tblNameIndex))
        pItem.pButton.ApplyText()
        pItem.pButton.SetClippingMode(True)
        pItem.slotClicked = pItem.pButton.SigClicked().Connect(self, CDwcFieldListGui.OnClickItem)

        # tw: a half and a full icon per meter slot, the busy rate picks which one shows
        for j in range(0, dDWC_FIELDLIST_METER_COUNT):
            rtMeter: "CRectangle" = None
            rtMeter.SetRectWH(dDWC_FIELDLIST_METER_X + j * dDWC_FIELDLIST_METER_GAP, dDWC_FIELDLIST_METER_Y, dDWC_FIELDLIST_METER_WIDTH, dDWC_FIELDLIST_METER_HEIGHT)

            pItem.apHalfMeter[j] = NTL_NEW gui.CPanel(rtMeter, pItem.pButton, pSurfaceManager, pSurfaceManager.GetSurface("DWC.srf", "srfFieldStateLevel1"))
            pItem.apFullMeter[j] = NTL_NEW gui.CPanel(rtMeter, pItem.pButton, pSurfaceManager, pSurfaceManager.GetSurface("DWC.srf", "srfFieldStateLevel2"))
            pItem.apHalfMeter[j].Enable(False)
            pItem.apFullMeter[j].Enable(False)
            pItem.apHalfMeter[j].SetClippingMode(True)
            pItem.apFullMeter[j].SetClippingMode(True)

        SetMeter(pItem, pInfo[i].wUseCount)

        m_vecItem.push_back(pItem)

    # tw: the list scrolls by pixel once more than 5 dwcs are listed
    iCount = m_vecItem.size()
    m_ppnlFieldList.SetHeight(iCount * dDWC_FIELDLIST_ITEM_LIST_HEIGHT)
    # SetHeight keeps the old clipping rect, a move recalculates it for the panel and every child
    m_ppnlFieldList.SetPosition(m_ppnlFieldList.GetPosition().left, m_iListTop + 1)
    m_ppnlFieldList.SetPosition(m_ppnlFieldList.GetPosition().left, m_iListTop)

    if iCount > dDWC_FIELDLIST_VISIBLE_ITEM:
        m_pscbScroll.SetRange(0, (iCount - dDWC_FIELDLIST_VISIBLE_ITEM) * dDWC_FIELDLIST_ITEM_LIST_HEIGHT)
        m_pscbScroll.SetValue(0, False)
        m_pscbScroll.Show(True)
    else:
        m_pscbScroll.SetRange(0, 0)
        m_pscbScroll.SetValue(0, False)
        m_pscbScroll.Show(False)

def SetMeter(self, pItem, wUseCount) -> "VOID":
    iFull = wUseCount / dDWC_FIELDLIST_METER_FULL_STEP
    bHalf = (wUseCount % dDWC_FIELDLIST_METER_FULL_STEP) >= dDWC_FIELDLIST_METER_HALF_STEP

    for j in range(0, dDWC_FIELDLIST_METER_COUNT):
        pItem.apFullMeter[j].Show(j < iFull)
        pItem.apHalfMeter[j].Show(j == iFull and bHalf)

def ClearFieldList(self, arg1) -> "VOID":
    for d in :vector<sFIELD_ITEM*>.iterator it = m_vecItem.begin(); it != m_vecItem.end(); it += 1:
        pItem = *it

        for j in range(0, dDWC_FIELDLIST_METER_COUNT):
            NTL_DELETE(pItem.apHalfMeter[j])
            NTL_DELETE(pItem.apFullMeter[j])

        NTL_DELETE(pItem.pButton)
        NTL_DELETE(pItem)

    m_vecItem.clear()

def PositionAlign(self, arg1) -> "VOID":
    # tw: the list sits in the middle of the screen
    iX = GetDboGlobal().GetScreenWidth() / 2 - m_pThis.GetWidth() / 2
    iY = GetDboGlobal().GetScreenHeight() / 2 - m_pThis.GetHeight() / 2

    m_pThis.SetPosition(iX, iY)

def OnClickItem(self, pComponent) -> "VOID":
    for d in :vector<sFIELD_ITEM*>.iterator it = m_vecItem.begin(); it != m_vecItem.end(); it += 1:
        pItem = *it
        if pItem.pButton != pComponent:
            continue

        uiTime = GetTickCount()
        if pItem.uiLastClickTime != 0 and uiTime - pItem.uiLastClickTime < dDWC_FIELDLIST_CLICK_DELAY:
            return

        pItem.uiLastClickTime = uiTime

        if GetMsgBoxManager().GetMsgBox("DST_DWC_ENTER_QUESTION"):
            return

        sData: "sMsgBoxData" = None
        sData.sDwcEnter.hNpc = m_hNPCSerial
        sData.sDwcEnter.dwcTblidx = pItem.dwcTblidx

        GetAlarmManager().FormattedAlarmMessage("DST_DWC_ENTER_QUESTION", False, sData, m_byRemainCount)
        return

def OnClickExit(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog(DIALOG_DWC_FIELDLIST)

def OnScrollChanged(self, iValue) -> "VOID":
    m_ppnlFieldList.SetPosition(m_ppnlFieldList.GetPosition().left, m_iListTop - iValue)

def OnMouseWheel(self, nFlag, sDelta, pos) -> "VOID":
    if not IsShow() or not m_pscbScroll.IsVisible():
        return

    if m_pThis.GetParent().GetChildComponentReverseAt(pos.x, pos.y) != m_pThis:
        return

    if m_pThis.PosInRect(pos.x, pos.y) != gui.CComponent.INRECT:
        return

    # tw: 18 pixels per wheel notch
    iValue = m_pscbScroll.GetValue() - sDelta * dDWC_FIELDLIST_WHEEL_STEP / GUI_MOUSE_WHEEL_DELTA
    if iValue < 0:
        iValue = 0
    elif iValue > m_pscbScroll.GetMaxValue():
        iValue = m_pscbScroll.GetMaxValue()

    m_pscbScroll.SetValue(iValue)
