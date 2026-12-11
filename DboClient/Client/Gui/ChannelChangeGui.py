# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ChannelChangeGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/ChannelChangeGui.cpp` (653 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from ChannelChangeGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlWorldConcept import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from LobbyManager import *  # noqa: F403 (it is fine)


dCHANNEL_HEIGHT_BUTTON_GAP = 23
dCHANNEL_HEIGHT_GAP = 23

dCHANNEL_SLOT_X = 21
dCHANNEL_SLOT_START_Y = 109
dCHANNEL_TEXT__CHANNEL_NUM_X = 40
dCHANNEL_TEXT__CHANNEL_NUM_ADJUST_Y = (-4)
dCHANNEL_TEXT__CHANNEL_STATE_X = 120
dCHANNEL_TEXT_START_Y = 112
dCHANNEL_GAUGE_X = 108
dCHANNEL_GAUGE_START_Y = 117
dCHANNEL_GAUGE_BACK_X = 108
dCHANNEL_GAUGE_BACK_START_Y = 117
dCHANNEL_EVENT_ICON_X = 25
dCHANNEL_EVENT_ICON_Y = 108

dMAX_VISIBLE_COUNT = 9


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_byFocusIndex(INVALID_BYTE)
,m_byDownIndex(INVALID_BYTE)
,m_bySelectIndex(INVALID_BYTE)
,m_byMouseDownSlot(INVALID_BYTE)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CChannelChangeGui::Create" )

    if not CNtlPLGui.Create("", "gui\\ChannelChange.srf", "gui\\ChannelChange.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority( dDIALOGPRIORITY_CHANNEL_CHANGE )

    rect: "CRectangle" = None

    rect.SetRectWH(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y, 145, 14)
    m_pDialogName = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT )
    m_pDialogName.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pDialogName.SetText(GetDisplayStringManager().GetString("DST_MAINMENU_CHANNEL_CHANGE"))
    m_pDialogName.Enable(False)

    m_pExitButton = (gui.CButton*)GetComponent("ExitButton")
    m_slotCloseButton = m_pExitButton.SigClicked().Connect( self, CChannelChangeGui.OnClickCancleButton )

    # '채널선택'
    rect.SetRectWH(145, 40, 83, 14)
    m_pChannelSelect = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER )
    m_pChannelSelect.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pChannelSelect.SetText(GetDisplayStringManager().GetString("DST_LOBBY_CHOICE_CHANNEL"))
    m_pChannelSelect.Enable(False)

    # 서버 이름
    rect.SetRectWH(30, 77, 186, 14)
    m_pServerlName = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER )
    m_pServerlName.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pServerlName.SetTextColor(RGB(255, 192, 0))
    m_pServerlName.Enable(False)

    # 스크롤
    m_pScrollBar = (gui.CScrollBar*)GetComponent("scbScroll")
    m_slotServerScrollChanged = m_pScrollBar.SigValueChanged().Connect( self, CChannelChangeGui.OnScrollChanged )
    m_slotServerScrollSliderMoved = m_pScrollBar.SigSliderMoved().Connect( self, CChannelChangeGui.OnScrollChanged )

    # 확인 버튼
    m_pOkButton = (gui.CButton*)GetComponent("btnOk")
    m_pOkButton.SetTextFocusColor(INFOCOLOR_LOBBY_FOC)
    m_pOkButton.SetTextDownColor(INFOCOLOR_LOBBY_DOWN)
    m_pOkButton.SetText(GetDisplayStringManager().GetString("DST_LOBBY_OK"))
    m_slotOKButton = m_pOkButton.SigClicked().Connect( self, CChannelChangeGui.OnClickOKButton )

    # 취소 버튼
    m_pCancelButton = (gui.CButton*)GetComponent("btnCancel")
    m_pCancelButton.SetTextFocusColor(INFOCOLOR_LOBBY_FOC)
    m_pCancelButton.SetTextDownColor(INFOCOLOR_LOBBY_DOWN)
    m_pCancelButton.SetText(GetDisplayStringManager().GetString("DST_LOBBY_CANCLE2"))
    m_slotCancelButton = m_pCancelButton.SigClicked().Connect( self, CChannelChangeGui.OnClickCancleButton )

    m_srfFocusBar.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "ChannelChange.srf", "srfFocusBar" ))
    m_srfSelectBar.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "ChannelChange.srf", "srfSelectBar" ))
    m_srfDownBar.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "ChannelChange.srf", "srfDownBar" ))


    CreateChannels()
    SetServerName()

    Show(False)

    # sig
    m_slotCaptureWheelMove = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect( self, CChannelChangeGui.OnCaptureWheelMove )
    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CChannelChangeGui.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect( self, CChannelChangeGui.OnMouseUp )
    m_slotMove = m_pThis.SigMove().Connect( self, CChannelChangeGui.OnMove )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CChannelChangeGui.OnMouseMove )
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect( self, CChannelChangeGui.OnMouseLeave )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CChannelChangeGui.OnPaint )

    LinkMsg(g_EventGameServerChannelChanged)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CChannelChangeGui::Destroy")

    it = m_listChannel.begin()
    while True:  # was: for(; it != m_listChannel.end() ; ++it)  TODO(snake): figure out what this loop does
        pChannelGui = *it
        NTL_DELETE(pChannelGui)
    m_listChannel.clear()

    UnLinkMsg(g_EventGameServerChannelChanged)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def CreateChannels(self) -> "VOID":
    iButtonY = dCHANNEL_SLOT_START_Y
    iTextY = dCHANNEL_TEXT_START_Y
    iGaugeY = dCHANNEL_GAUGE_START_Y
    awcBuffer = L""
    rect: "CRectangle" = None

    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return

    for i in range(0, pLobby.GetChannelCount()):
        pChannelGui = NTL_NEW sChannelGui
        m_listChannel.push_back(pChannelGui)

        pDBO_GAME_SERVER_CHANNEL_INFO = pLobby.GetChannel(i)
        if not pDBO_GAME_SERVER_CHANNEL_INFO:
            continue

        # Channel ID
        pChannelGui.byChannelID = pDBO_GAME_SERVER_CHANNEL_INFO.byServerChannelIndex

        # Channel Usage Gauge
        rect.SetRectWH(dCHANNEL_GAUGE_X, iGaugeY, 110, 9)
        pChannelGui.pUseGauge = NTL_NEW gui.CProgressBar( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), GetNtlGuiManager().GetSurfaceManager().GetSurface( "ChannelChange.srf", "srfGauge" ) )
        pChannelGui.pUseGauge.Enable(False)
        pChannelGui.pUseGauge.SetRange(0, pDBO_GAME_SERVER_CHANNEL_INFO.dwMaxLoad)
        pChannelGui.pUseGauge.SetPos(pDBO_GAME_SERVER_CHANNEL_INFO.dwLoad)

        # Channel number
        rect.SetRectWH(dCHANNEL_TEXT__CHANNEL_NUM_X, iTextY + dCHANNEL_TEXT__CHANNEL_NUM_ADJUST_Y, 70, 25)
        pChannelGui.pChannelNum = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER )
        pChannelGui.pChannelNum.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        swprintf_s(awcBuffer, 64, L"%s %d", GetDisplayStringManager().GetString("DST_LOBBY_CHANNEL"), i + 1)
        pChannelGui.pChannelNum.SetTextColor(RGB(255, 192, 0))
        pChannelGui.pChannelNum.SetText(awcBuffer)
        pChannelGui.pChannelNum.Enable(False)

        # Channel status
        rect.SetRectWH(dCHANNEL_TEXT__CHANNEL_STATE_X, iTextY, 65, 14)
        pChannelGui.pChannelState = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER )
        pChannelGui.pChannelState.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        SetChannelState(pChannelGui, pDBO_GAME_SERVER_CHANNEL_INFO)
        pChannelGui.pChannelState.Enable(False)

        # dragonball scramble channel mark
        pChannelGui.srfEventIcon.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "ChannelChange.srf", "srfDBSSmallIcon" ))

        # Channel usage gauge background
        pChannelGui.srfGaugeBack.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "ChannelChange.srf", "srfGaugeBack" ))

        iButtonY += dCHANNEL_HEIGHT_BUTTON_GAP
        iTextY += dCHANNEL_HEIGHT_GAP
        iGaugeY += dCHANNEL_HEIGHT_GAP

    UpdateList(pLobby.GetSelectedChannelIndex())
    CalcSelectBarPosition(pLobby.GetSelectedChannelIndex())

def DestroyChannels(self) -> "VOID":
    it = m_listChannel.begin()
    while True:  # was: for(; it != m_listChannel.end() ; ++it)  TODO(snake): figure out what this loop does
        pChannelGui = *it

        NTL_DELETE(pChannelGui.pUseGauge)
        NTL_DELETE(pChannelGui.pChannelNum)
        NTL_DELETE(pChannelGui.pChannelState)
    m_listChannel.clear()

def RefreshChannel(self, pChannelInfo) -> "VOID":
    it = m_listChannel.begin()
    while True:  # was: for(; it != m_listChannel.end() ; ++it)  TODO(snake): figure out what this loop does
        pChannelGui = *it

        if pChannelGui.byChannelID == pChannelInfo.byServerChannelIndex:
            pChannelGui.pUseGauge.SetRange(0, pChannelInfo.dwMaxLoad)
            pChannelGui.pUseGauge.SetPos(pChannelInfo.dwLoad)
            SetChannelState(pChannelGui, pChannelInfo)
            break

def SetServerName(self) -> "VOID":
    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return

    m_pServerlName.Format(L"%s  %s %d", pLobby.GetServerName(), GetDisplayStringManager().GetString("DST_LOBBY_CHANNEL"), pLobby.GetSelectedChannelIndex() + 1)

def GetSelectedChannelIndex(self) -> "RwUInt8":
    return m_bySelectIndex

def SetChannelState(self, pChannelGui, pChannelInfo) -> "VOID":
    pChannelGui.bScrambleChannel = pChannelInfo.bIsScrambleChannel

    if pChannelInfo.byServerStatus == DBO_SERVER_STATUS_UP:
        if pChannelInfo.dwLoad < 50:
            pChannelGui.pChannelState.SetTextColor(RGB(38, 158, 255), True)
            pChannelGui.pChannelState.SetText(GetDisplayStringManager().GetString("DST_LOBBY_SERVER_NOT_BUSY"))
        elif pChannelInfo.dwLoad < 80:
            pChannelGui.pChannelState.SetTextColor(RGB(172, 251, 80), True)
            pChannelGui.pChannelState.SetText(GetDisplayStringManager().GetString("DST_LOBBY_SERVER_NORMAL"))
        elif pChannelInfo.dwLoad < 100:
            pChannelGui.pChannelState.SetTextColor(RGB(243, 106, 124), True)
            pChannelGui.pChannelState.SetText(GetDisplayStringManager().GetString("DST_LOBBY_SERVER_BUSY"))
        elif pChannelInfo.dwLoad >= 100:
            pChannelGui.pChannelState.SetTextColor(RGB(244, 215, 98), True)
            pChannelGui.pChannelState.SetText(GetDisplayStringManager().GetString("DST_LOBBY_SERVER_EXCESS"))
        else:
            pChannelGui.pChannelState.Clear()

        pChannelGui.pUseGauge.SetPos(pChannelInfo.dwLoad)
    elif pChannelInfo.byServerStatus == DBO_SERVER_STATUS_DOWN:
        pChannelGui.pUseGauge.SetPos(0)
        pChannelGui.pChannelState.SetTextColor(RGB(212, 15, 45), True)
        pChannelGui.pChannelState.SetText(GetDisplayStringManager().GetString("DST_LOBBY_SERVER_CHECK"))
    elif pChannelInfo.byServerStatus == DBO_SERVER_STATUS_LOCKED:
        pChannelGui.pUseGauge.SetPos(pChannelInfo.dwLoad)
        pChannelGui.pChannelState.SetTextColor(RGB(23, 125, 212), True)
        pChannelGui.pChannelState.SetText(GetDisplayStringManager().GetString("DST_LOBBY_SERVER_LOCK"))

def UpdateList(self, iOffset) -> "VOID":
    if m_listChannel.size() <= dMAX_VISIBLE_COUNT:
        m_pScrollBar.Show(False)
        iOffset = 0
    else:
        m_pScrollBar.Show(True)


    rtScreen = m_pThis.GetScreenRect()
    iButtonY = dCHANNEL_SLOT_START_Y
    iTextY = dCHANNEL_TEXT_START_Y
    iGaugeY = dCHANNEL_GAUGE_START_Y
    iGaugeBackY = rtScreen.top + dCHANNEL_GAUGE_BACK_START_Y
    iEventIconY = rtScreen.top + dCHANNEL_EVENT_ICON_Y
    it = m_listChannel.begin()

    while True:  # was: for(RwInt32 iCount = 0 ; it != m_listChannel.end() ; ++it, ++iCount)  TODO(snake): figure out what this loop does
        pChannelGui = *it

        if iOffset <= iCount and iCount < iOffset + dMAX_VISIBLE_COUNT:
            pChannelGui.pUseGauge.Show(True)
            pChannelGui.pChannelNum.Show(True)
            pChannelGui.pChannelState.Show(True)

            pChannelGui.pUseGauge.SetPosition(dCHANNEL_GAUGE_X, iGaugeY)
            pChannelGui.pChannelNum.SetPosition(dCHANNEL_TEXT__CHANNEL_NUM_X, iTextY + dCHANNEL_TEXT__CHANNEL_NUM_ADJUST_Y)
            pChannelGui.pChannelState.SetPosition(dCHANNEL_TEXT__CHANNEL_STATE_X, iTextY)
            pChannelGui.srfGaugeBack.SetPosition(rtScreen.left + dCHANNEL_GAUGE_BACK_X, iGaugeBackY)
            pChannelGui.srfEventIcon.SetPosition(rtScreen.left + dCHANNEL_EVENT_ICON_X, iEventIconY)

            iButtonY += dCHANNEL_HEIGHT_BUTTON_GAP
            iTextY += dCHANNEL_HEIGHT_GAP
            iGaugeY += dCHANNEL_HEIGHT_GAP
            iGaugeBackY += dCHANNEL_HEIGHT_GAP
            iEventIconY += dCHANNEL_HEIGHT_GAP
        else:
            pChannelGui.pUseGauge.Show(False)
            pChannelGui.pChannelNum.Show(False)
            pChannelGui.pChannelState.Show(False)

    if m_listChannel.size() > dMAX_VISIBLE_COUNT:
        m_pScrollBar.SetMaxValue( m_listChannel.size() - dMAX_VISIBLE_COUNT)

    m_pScrollBar.SetValue(iOffset)

def FocusEffect(self, bySlot) -> "VOID":
    if bySlot != INVALID_BYTE:
        rtScreen = m_pThis.GetScreenRect()
        iY = dCHANNEL_SLOT_START_Y + bySlot*dCHANNEL_HEIGHT_BUTTON_GAP

        m_srfFocusBar.SetRectWH(rtScreen.left + dCHANNEL_SLOT_X, rtScreen.top + iY, m_srfFocusBar.GetWidth(), m_srfFocusBar.GetHeight())

        m_byFocusIndex = m_pScrollBar.GetValue() + bySlot
    else:
        m_byFocusIndex = INVALID_BYTE

def CalcDownBarPosition(self, bySlot) -> "VOID":
    if bySlot != INVALID_BYTE:
        byIndex = Slot_to_Index(bySlot)
        if byIndex != INVALID_BYTE:
            if byIndex >= 0 and byIndex > m_listChannel.size() - m_pScrollBar.GetValue() - 1:
                m_byDownIndex = INVALID_BYTE
                return

            rtScreen = m_pThis.GetScreenRect()
            iY = dCHANNEL_SLOT_START_Y + bySlot*dCHANNEL_HEIGHT_BUTTON_GAP

            m_srfDownBar.SetRectWH(rtScreen.left + dCHANNEL_SLOT_X, rtScreen.top + iY, m_srfFocusBar.GetWidth(), m_srfFocusBar.GetHeight())
            m_byDownIndex = byIndex

            return

    m_byDownIndex = INVALID_BYTE

def CalcSelectBarPosition(self, bySlot) -> "VOID":
    if bySlot != INVALID_BYTE:
        byIndex = Slot_to_Index(bySlot)
        if byIndex != INVALID_BYTE:
            rtScreen = m_pThis.GetScreenRect()
            iY = dCHANNEL_SLOT_START_Y + bySlot*dCHANNEL_HEIGHT_BUTTON_GAP

            m_srfSelectBar.SetRectWH(rtScreen.left + dCHANNEL_SLOT_X, rtScreen.top + iY, m_srfFocusBar.GetWidth(), m_srfFocusBar.GetHeight())
            m_bySelectIndex = byIndex

            return


    m_bySelectIndex = INVALID_BYTE

def OnScrollChanged(self, iOffset) -> "VOID":
    UpdateList(iOffset)

def OnCaptureWheelMove(self, iFlag, sDelta, pos) -> "VOID":
    if not IsShow():
        return

    if m_pThis.GetParent().GetChildComponentReverseAt( pos.x, pos.y ) != m_pThis:
        return

    if m_pThis.PosInRect( pos.x, pos.y ) != gui.CComponent.INRECT:
        return

    iValue = m_pScrollBar.GetValue()
    iMaxValue = m_pScrollBar.GetMaxValue()

    if sDelta < 0:
        iValue += 1
    else:
        iValue -= 1

    if iValue < 0:
        iValue = 0
    elif iValue > iMaxValue:
        iValue = iMaxValue

    m_pScrollBar.SetValue( iValue )

def OnClickOKButton(self, pComponent) -> "VOID":
    # tw: not while a mascot skill is in use
    if not GetNtlWorldConcept().IsEnableAction(E_ACTION_CHANGE_CHANNEL):
        return

    if m_bySelectIndex == INVALID_BYTE:
        # 채널을 선택하십시요
        GetAlarmManager().AlarmMessage( "DST_LOBBY_MUST_CHOICE_CHANNEL" )
        return

    GetDialogManager().CloseDialog(DIALOG_CHANNGEL_CHANGE)

    data: "sMsgBoxData" = None
    data.byIndex = m_bySelectIndex

    # 채널을 변경하시겠습니까?
    GetAlarmManager().AlarmMessage( "DST_ASK_CHANGE_CHANNEL", False, data )

def OnClickCancleButton(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog(DIALOG_CHANNGEL_CHANGE)

def PtinSlot(self, iX, iY) -> "RwUInt8":
    iWidth = m_srfFocusBar.GetWidth()

    for i in range(0, dMAX_VISIBLE_COUNT):
        if dCHANNEL_SLOT_X <= iX and iX <= iWidth:
            if (dCHANNEL_SLOT_START_Y + i*dCHANNEL_HEIGHT_BUTTON_GAP) <= iY and iY <= (dCHANNEL_SLOT_START_Y + (i+1)*dCHANNEL_HEIGHT_BUTTON_GAP):
                return i

    return INVALID_BYTE

def Slot_to_Index(self, bySlot) -> "RwUInt8":
    if bySlot == INVALID_BYTE:
        return INVALID_BYTE

    byIndex = m_pScrollBar.GetValue() + bySlot

    if m_listChannel.size() <= byIndex:
        return INVALID_BYTE

    return byIndex

def OnMouseDown(self, key) -> "VOID":
    m_byMouseDownSlot = PtinSlot(key.m_fX, key.m_fY)
    if m_byMouseDownSlot == INVALID_BYTE:
        return

    byIndex = Slot_to_Index(m_byMouseDownSlot)
    if byIndex == INVALID_BYTE:
        m_byMouseDownSlot = INVALID_BYTE
        return

    if byIndex >= 0 and byIndex > m_listChannel.size() - m_pScrollBar.GetValue() - 1:
        m_byMouseDownSlot = INVALID_BYTE
        return

    CalcDownBarPosition(m_byMouseDownSlot)

    if key.m_nState == CKey.DBLPRESSED:
        CalcSelectBarPosition(m_byMouseDownSlot)
        OnClickOKButton(None)
        m_byDownIndex = INVALID_BYTE
        m_byMouseDownSlot = INVALID_BYTE

def OnMouseUp(self, key) -> "VOID":
    CalcDownBarPosition(INVALID_BYTE)

    if m_byMouseDownSlot == INVALID_BYTE:
        return

    m_bySlot = PtinSlot(key.m_fX, key.m_fY)
    if m_byMouseDownSlot != m_bySlot:
        m_byMouseDownSlot = INVALID_BYTE
        return

    CalcSelectBarPosition(m_byMouseDownSlot)

    m_byMouseDownSlot = INVALID_BYTE

def OnMove(self, iOldX, iOldY) -> "VOID":
    UpdateList(m_pScrollBar.GetValue())
    CalcSelectBarPosition(m_bySelectIndex)

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    byCurSlot = PtinSlot(nX, nY)

    FocusEffect(byCurSlot)

def OnMouseLeave(self, pComponent) -> "VOID":
    FocusEffect(INVALID_BYTE)
    CalcDownBarPosition(INVALID_BYTE)

def OnPaint(self) -> "VOID":
    if m_byDownIndex != INVALID_BYTE:
        m_srfDownBar.Render()

    if m_bySelectIndex != INVALID_BYTE:
        if m_bySelectIndex != m_byDownIndex:
            m_srfSelectBar.Render()

    if m_byFocusIndex != INVALID_BYTE:
        if m_byFocusIndex != m_byDownIndex:
            if m_byFocusIndex != m_bySelectIndex:
                m_srfFocusBar.Render()

    it = m_listChannel.begin()
    while True:  # was: for(; it != m_listChannel.end() ; ++it)  TODO(snake): figure out what this loop does
        if (*it).pChannelNum.IsVisible():
            (*it).srfGaugeBack.Render()

            if (*it).bScrambleChannel:
                (*it).srfEventIcon.Render()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen and not GetNtlWorldConcept().IsEnableAction(E_ACTION_CHANGE_CHANNEL):
        return -1

    Show(bOpen)
    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CChannelChangeGui::HandleEvents")

    if msg.Id == g_EventGameServerChannelChanged:
        SetServerName()

    NTL_RETURNVOID()
