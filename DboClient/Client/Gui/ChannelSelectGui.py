# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ChannelSelectGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/ChannelSelectGui.cpp` (810 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from ChannelSelectGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from CharStageState import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DialogDefine import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from LobbyManager import *  # noqa: F403 (it is fine)


dCHANNEL_HEIGHT_BUTTON_GAP = 23
dCHANNEL_HEIGHT_GAP = 23

dCHANNEL_SLOT_X = 21
dCHANNEL_SLOT_START_Y = 109
dCHANNEL_TEXT__CHANNEL_NUM_X = 32
dCHANNEL_TEXT__CHANNEL_NUM_ADJUST_Y = (-4)
dCHANNEL_TEXT__CHANNEL_STATE_X = 139
dCHANNEL_TEXT_START_Y = 112
dCHANNEL_GAUGE_X = 139
dCHANNEL_GAUGE_START_Y = 117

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
    NTL_FUNCTION( "CChannelSelectGui::Create" )

    if not CNtlPLGui.Create("", "gui\\CharChannelSelect.srf", "gui\\CharChannelSelect.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    rect: "CRectangle" = None

    rect.SetRect(52, 6, 172, 26)
    m_pSelectChannel = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT)
    m_pSelectChannel.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pSelectChannel.SetText(GetDisplayStringManager().GetString("DST_LOBBY_CHOICE_CHANNEL"))
    m_pSelectChannel.Enable(False)


    rect.SetRect(33, 77, 213, 91)
    m_pServerName = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER)
    m_pServerName.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pServerName.SetTextColor(RGB(255, 192, 0))
    m_pServerName.Enable(False)

    # 스크롤
    m_pScrollBar = (gui.CScrollBar*)GetComponent("scbScroll")
    m_slotServerScrollChanged = m_pScrollBar.SigValueChanged().Connect( self, CChannelSelectGui.OnScrollChanged )
    m_slotServerScrollSliderMoved = m_pScrollBar.SigSliderMoved().Connect( self, CChannelSelectGui.OnScrollChanged )

    # 확인 버튼
    m_pOkButton = (gui.CButton*)GetComponent("btnOk")
    m_pOkButton.SetTextFocusColor(INFOCOLOR_LOBBY_FOC)
    m_pOkButton.SetTextDownColor(INFOCOLOR_LOBBY_DOWN)
    m_pOkButton.SetText(GetDisplayStringManager().GetString("DST_LOBBY_OK"))
    m_slotOKButton = m_pOkButton.SigClicked().Connect( self, CChannelSelectGui.OnClickOKButton )

    # 취소 버튼
    m_pCancelButton = (gui.CButton*)GetComponent("btnCancel")
    m_pCancelButton.SetTextFocusColor(INFOCOLOR_LOBBY_FOC)
    m_pCancelButton.SetTextDownColor(INFOCOLOR_LOBBY_DOWN)
    m_pCancelButton.SetClickSound("System\\SYSTEM_CANCEL_LT.wav")
    m_pCancelButton.SetText(GetDisplayStringManager().GetString("DST_LOBBY_CANCLE2"))
    m_slotCancelButton = m_pCancelButton.SigClicked().Connect( self, CChannelSelectGui.OnClickCancleButton )

    m_srfFocusBar.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "CharChannelSelect.srf", "srfFocusBar" ))
    m_srfSelectBar.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "CharChannelSelect.srf", "srfSelectBar" ))
    m_srfDownBar.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "CharChannelSelect.srf", "srfDownBar" ))

    # dafault set
    # avooo's comment : 마지막에 접속했던 서버가 없는 상태에서 게임에 들어갔다가 로비로 나오면 여전히 마지막에 접속했던 서버의 인덱스가 없다.
    #				     이 때 GUI상에 채널 정보가 표시되지 않는다. 그러나, 실제로는 채널 정보를 가지고 있으므로 GUI 채널 정보를
    #					 구축하자.(마지막에 접속했던 서버의 인덱스는 인증 서버 접속시, 캐릭터 서버 접속시 서버로 부터 받는다.)
    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)

    if pLobby and pLobby.GetChannelCount() > 0:
        CreateChannels()


    Show(False)

    LinkMsg(g_EventCharStageStateEnter)
    LinkMsg(g_EventLobbyMessage)

    # sig
    m_slotCaptureWheelMove = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect( self, CChannelSelectGui.OnCaptureWheelMove )
    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CChannelSelectGui.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect( self, CChannelSelectGui.OnMouseUp )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CChannelSelectGui.OnMouseMove )
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect( self, CChannelSelectGui.OnMouseLeave )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CChannelSelectGui.OnPaint )

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CChannelSelectGui::Destroy")

    UnLinkMsg(g_EventCharStageStateEnter)
    UnLinkMsg(g_EventLobbyMessage)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    it = m_listChannel.begin()
    while True:  # was: for(; it != m_listChannel.end() ; ++it)  TODO(snake): figure out what this loop does
        pChannelGui = *it
        NTL_DELETE(pChannelGui)
    m_listChannel.clear()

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
        pChannelGui = NTL_NEW sChannelGui()
        m_listChannel.push_back(pChannelGui)

        pDBO_GAME_SERVER_CHANNEL_INFO = pLobby.GetChannel(i)
        if not pDBO_GAME_SERVER_CHANNEL_INFO:
            DBO_FAIL("Not exist channel of index : " << i)
            continue

        # 채널 ID
        pChannelGui.byChannelID = pDBO_GAME_SERVER_CHANNEL_INFO.byServerChannelIndex

        # 채널 사용 게이지
        rect.SetRectWH(dCHANNEL_GAUGE_X, iGaugeY, 68, 8)
        pChannelGui.pUseGauge = NTL_NEW gui.CProgressBar( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), GetNtlGuiManager().GetSurfaceManager().GetSurface( "CharChannelSelect.srf", "srfGauge" ) )
        pChannelGui.pUseGauge.Enable(False)
        pChannelGui.pUseGauge.SetRange(0, pDBO_GAME_SERVER_CHANNEL_INFO.dwMaxLoad)
        pChannelGui.pUseGauge.SetPos(pDBO_GAME_SERVER_CHANNEL_INFO.dwLoad)

        # 채널 번호
        rect.SetRectWH(dCHANNEL_TEXT__CHANNEL_NUM_X, iTextY + dCHANNEL_TEXT__CHANNEL_NUM_ADJUST_Y, 100, 25)
        pChannelGui.pChannelNum = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER )
        pChannelGui.pChannelNum.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        swprintf_s(awcBuffer, 64, L"%s %d", GetDisplayStringManager().GetString("DST_LOBBY_CHANNEL"), i+1)
        pChannelGui.pChannelNum.SetTextColor(RGB(255, 192, 0))
        pChannelGui.pChannelNum.SetText(awcBuffer)
        pChannelGui.pChannelNum.Enable(False)

        # 채널 상태
        rect.SetRectWH(dCHANNEL_TEXT__CHANNEL_STATE_X, iTextY, 68, 14)
        pChannelGui.pChannelState = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER )
        pChannelGui.pChannelState.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        SetChannelState(pChannelGui, pDBO_GAME_SERVER_CHANNEL_INFO)
        pChannelGui.pChannelState.Enable(False)

        # 채널 사용 게이지 배경
        pChannelGui.srfGaugeBack.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "CharChannelSelect.srf", "srfGaugeBack" ))

        iButtonY += dCHANNEL_HEIGHT_BUTTON_GAP
        iTextY += dCHANNEL_HEIGHT_GAP
        iGaugeY += dCHANNEL_HEIGHT_GAP



    UpdateList(pLobby.GetSelectedChannelIndex())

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

def GetSelectedChannelIndex(self) -> "RwUInt8":
    return m_bySelectIndex

def SetAlpha(self, byAlpha) -> "VOID":
    pass  # TODO(snake): port the rest of this


def SetPosition(self, iXPos, iYPos) -> "VOID":
    m_pThis.SetPosition(iXPos, iYPos)

    UpdateList(m_pScrollBar.GetValue())

def EnableButtons(self, bEnable) -> "VOID":
    m_pOkButton .ClickEnable(bEnable)
    m_pCancelButton .ClickEnable(bEnable)
    m_pScrollBar .Enable(bEnable)

def SetServerInfo(self) -> "VOID":
    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return

    m_pServerName.Format(L"%s", pLobby.GetServerName())

def SetChannelState(self, pChannelGui, pChannelInfo) -> "VOID":
    match pChannelInfo.byServerStatus:
        case DBO_SERVER_STATUS_UP:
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

            pChannelGui.pUseGauge.SetPos(pChannelInfo.dwLoad)

            break
        case DBO_SERVER_STATUS_DOWN:
            pChannelGui.pUseGauge.SetPos(0)
            pChannelGui.pChannelState.SetTextColor(RGB(212, 15, 45), True)
            pChannelGui.pChannelState.SetText(GetDisplayStringManager().GetString("DST_LOBBY_SERVER_CHECK"))

            break
        case DBO_SERVER_STATUS_LOCKED:
            pChannelGui.pUseGauge.SetPos(pChannelInfo.dwLoad)
            pChannelGui.pChannelState.SetTextColor(RGB(23, 125, 212), True)
            pChannelGui.pChannelState.SetText(GetDisplayStringManager().GetString("DST_LOBBY_SERVER_LOCK"))
            break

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
    iGaugeBackY = rtScreen.top + dCHANNEL_GAUGE_START_Y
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
            pChannelGui.srfGaugeBack.SetPosition(rtScreen.left + dCHANNEL_GAUGE_X, iGaugeBackY)

            iButtonY += dCHANNEL_HEIGHT_BUTTON_GAP
            iTextY += dCHANNEL_HEIGHT_GAP
            iGaugeY += dCHANNEL_HEIGHT_GAP
            iGaugeBackY += dCHANNEL_HEIGHT_GAP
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
            CDboEventGenerator.LobbyEvent(LMT_SELECT_CHANNEL, m_bySelectIndex)

            return


    m_bySelectIndex = INVALID_BYTE
    CDboEventGenerator.LobbyEvent(LMT_SELECT_CHANNEL, m_bySelectIndex)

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
    if GetCharStageState().GetCurrentState() != CHAR_STATE_SELECT_IDLE:
        return

    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return

    bySelectedCharIndex = pLobby.GetSelectedCharacterIndex()

    if False == Logic_IsUsableIndex(bySelectedCharIndex, NTL_MAX_COUNT_USER_CHAR_SLOT, INVALID_BYTE):
        GetAlarmManager().AlarmMessage( "DST_LOBBY_MUST_CHOICE_CHAR" )
        return

    if m_bySelectIndex == INVALID_BYTE:
        # 채널을 선택하십시요
        GetAlarmManager().AlarmMessage( "DST_LOBBY_MUST_CHOICE_CHANNEL" )
        return

    # 채널 다이얼로그 닫기
    Show(False)

    # 게임 시작
    if False == Logic_IsUsableIndex(bySelectedCharIndex, NTL_MAX_COUNT_USER_CHAR_SLOT):
        DBO_FAIL("Invalid index : " << bySelectedCharIndex)
        return

    pLOBBY_CHARACTER = pLobby.GetCharacter(bySelectedCharIndex)
    if not pLOBBY_CHARACTER:
        DBO_FAIL("Not exist character of index : " << bySelectedCharIndex)
        return

    if pLOBBY_CHARACTER.bReservatedDelete:
        GetAlarmManager().AlarmMessage( "DST_LOBBY_RESERVATED_CHAR" )
        return

    if pLOBBY_CHARACTER.tSummary.bTutorialFlag:
        # 바로 게임 진입
        CDboEventGenerator.LobbyEvent(LMT_GAME_SERVER_WAIT_CHECK_REQ)
        GetDboGlobal().SetEnterTutorial( False )
    else:
        # 튜토리얼을 진행할지 물어본다
        GetAlarmManager().AlarmMessage( "DST_TUTORIAL_ASK_BEGIN" )

    m_pThis.Popup(False)

def OnClickCancleButton(self, pComponent) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_SELECT_IDLE:
        return

    # 채널 다이얼로그 닫기
    Show(False)
    m_pThis.Popup(False)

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

    bySlot = PtinSlot(key.m_fX, key.m_fY)
    if m_byMouseDownSlot != bySlot:
        m_byMouseDownSlot = INVALID_BYTE
        return

    CalcSelectBarPosition(m_byMouseDownSlot)

    m_byMouseDownSlot = INVALID_BYTE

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

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CChannelSelectGui::HandleEvents")

    if msg.Id == g_EventCharStageStateEnter:
        pEvent = SDboEventCharStageStateEnter( msg.pData )

        if pEvent.byState == CHAR_STATE_SELECT_IDLE:
            EnableButtons(True)
        else:
            EnableButtons(False)

        if pEvent.byState == CHAR_STATE_SELECT_ENTER:
            SetServerInfo()
    elif msg.Id == g_EventLobbyMessage:
        pEvent = SDboEventLobbyMessage( msg.pData )

        match pEvent.byMessage:
            case LMT_UPDATE_CHANNEL:
                DestroyChannels()
                CreateChannels()
                break
            case LMT_REFRESH_CHANEL:
                hServer = GetLobbyManager().GetSelectedServerHandle()
                pLobby = GetLobbyManager().GetLobby(hServer)
                if not pLobby:
                    DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
                    NTL_RETURNVOID()

                for i in range(0, NTL_MAX_SERVER_CHANNEL_COUNT_IN_SERVER_FARM):
                    pDBO_GAME_SERVER_CHANNEL_INFO = pLobby.GetChannel(i)
                    if not pDBO_GAME_SERVER_CHANNEL_INFO:
                        DBO_FAIL("Not exist channel of index : " << i)
                        continue

                    if pDBO_GAME_SERVER_CHANNEL_INFO.byServerChannelIndex == pEvent.uiExData:
                        RefreshChannel(pDBO_GAME_SERVER_CHANNEL_INFO)
                        break

                break
            case LMT_GAME_SERVER_WAIT_CHECK_REQ:
                hServer = GetLobbyManager().GetSelectedServerHandle()
                pLobby = GetLobbyManager().GetLobby(hServer)
                if not pLobby:
                    DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
                    NTL_RETURNVOID()

                pDBO_GAME_SERVER_CHANNEL_INFO = pLobby.GetChannel(m_bySelectIndex)
                if not pDBO_GAME_SERVER_CHANNEL_INFO:
                    DBO_FAIL("Not exist channel of index : " << m_bySelectIndex)
                    NTL_RETURNVOID()

                if GetDboGlobal().GetLobbyPacketGenerator().SendCharConnectGameServer_WaitCheckReq(pDBO_GAME_SERVER_CHANNEL_INFO.byServerChannelIndex):
                    GetCharStageState().ChangeState(CHAR_STATE_GAME_SERVER_WAIT_CHECK_REQ)

                break
            case LMT_START_CONNECT_GAME_SERVER:
                # 캐릭터 서버로 부터 게임 서버로 연결을 해도 좋다는 패킷을 받은 이후
                hServer = GetLobbyManager().GetSelectedServerHandle()
                pLobby = GetLobbyManager().GetLobby(hServer)
                if not pLobby:
                    DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
                    NTL_RETURNVOID()

                bySelectedCharIndex = pLobby.GetSelectedCharacterIndex()

                if Logic_IsUsableIndex(bySelectedCharIndex, NTL_MAX_COUNT_USER_CHAR_SLOT, INVALID_BYTE):
                    pLOBBY_CHARACTER = pLobby.GetCharacter(bySelectedCharIndex)
                    if not pLOBBY_CHARACTER:
                        DBO_FAIL("Not exist character of index : " << bySelectedCharIndex)
                        NTL_RETURNVOID()

                    pDBO_GAME_SERVER_CHANNEL_INFO = pLobby.GetChannel(m_bySelectIndex)
                    if not pDBO_GAME_SERVER_CHANNEL_INFO:
                        DBO_FAIL("Not exist channel of index : " << m_bySelectIndex)
                        NTL_RETURNVOID()

                    charID = pLOBBY_CHARACTER.tSummary.charId
                    byServerChannelIndex = pDBO_GAME_SERVER_CHANNEL_INFO.byServerChannelIndex

                    if GetDboGlobal().GetLobbyPacketGenerator().SendCharSelectReq(charID, byServerChannelIndex):
                        GetCharStageState().ChangeState(CHAR_STATE_CHARACTER_SELECT_REQ)
                else:
                    DBO_FAIL("Invalid index selected character index : " << bySelectedCharIndex )

    NTL_RETURNVOID()
