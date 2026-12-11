# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ServerSelectGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/ServerSelectGui.cpp` (826 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from ServerSelectGui import *  # noqa: F403 (it is fine)

import algorithm  # surely this is on PyPI

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from CharStageState import *  # noqa: F403 (it is fine)
from DialogDefine import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)


dMAX_VISIBLE_COUNT = 10
dSERVER_HEIGHT_BUTTON_GAP = 24
dSERVER_HEIGHT_GAP = 24
dARROW_X_ADJUST_FROM_BUTTON_RIGHT = 18

dSERVER_SLOT_X = 22
dSERVER_SLOT_START_Y = 108
dCHANNEL_TEXT__SERVER_NAME_X = 50
dCHANNEL_TEXT__SERVER_CHARNUM_X = 210
dCHANNEL_TEXT__SERVER_STATE_X = 292
dCHANNEL_TEXT_START_Y = 115


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_bServerAscendingSort(False)
,m_bCharacterAscendingSort(False)
,m_bChannelAscendingSort(False)
,m_byFocusIndex(INVALID_BYTE)
,m_byDownIndex(INVALID_BYTE)
,m_bySelectIndex(INVALID_BYTE)
,m_byMouseDownSlot(INVALID_BYTE)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CServerSelectGui::Create" )

    if not CNtlPLGui.Create("", "gui\\ServerSelect.srf", "gui\\ServerSelect.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    rect: "CRectangle" = None

    rect.SetRect(52, 6, 172, 26)
    m_pTitleStatic = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT)
    m_pTitleStatic.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pTitleStatic.SetText(GetDisplayStringManager().GetString("DST_LOBBY_CHOICE_SERVER"))

    # '서버를 선택하세요'
    rect.SetRect(195, 41, 395, 55)
    m_pSelectServer = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_RIGHT )
    m_pSelectServer.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pSelectServer.SetText(GetDisplayStringManager().GetString("DST_LOBBY_YOU_CAN_CHOICE_SERVER"))
    m_pSelectServer.Enable(False)

    # 서버 이름 정렬 버튼
    m_pServerButton = (gui.CButton*)GetComponent("btnServer")
    m_pServerButton.SetTextFocusColor(INFOCOLOR_LOBBY_FOC)
    m_pServerButton.SetTextDownColor(INFOCOLOR_LOBBY_DOWN)
    m_pServerButton.SetText(GetDisplayStringManager().GetString("DST_LOBBY_SERVER"))
    m_slotServerDown = m_pServerButton.SigClicked().Connect( self, CServerSelectGui.OnClickedServerButton )

    # 캐릭터 수 정렬 버튼
    m_pCharButton = (gui.CButton*)GetComponent("btnChar")
    m_pCharButton.SetTextFocusColor(INFOCOLOR_LOBBY_FOC)
    m_pCharButton.SetTextDownColor(INFOCOLOR_LOBBY_DOWN)
    m_pCharButton.SetText(GetDisplayStringManager().GetString("DST_LOBBY_CHAR"))
    m_slotCharDown = m_pCharButton.SigClicked().Connect( self, CServerSelectGui.OnClickedCharacterButton )

    # 접속자 수 정렬 버튼
    m_pStateButton = (gui.CButton*)GetComponent("btnState")
    m_pStateButton.SetTextFocusColor(INFOCOLOR_LOBBY_FOC)
    m_pStateButton.SetTextDownColor(INFOCOLOR_LOBBY_DOWN)
    m_pStateButton.SetText(GetDisplayStringManager().GetString("DST_LOBBY_STATE"))
    m_slotStateDown = m_pStateButton.SigClicked().Connect( self, CServerSelectGui.OnClickedServerStateButton )

    # 스크롤
    m_pScrollBar = (gui.CScrollBar*)GetComponent("scbScroll")
    m_slotServerScrollChanged = m_pScrollBar.SigValueChanged().Connect( self, CServerSelectGui.OnScrollChanged )
    m_slotServerScrollSliderMoved = m_pScrollBar.SigSliderMoved().Connect( self, CServerSelectGui.OnScrollChanged )

    # 확인 버튼
    m_pOKButton = (gui.CButton*)GetComponent("btnOk")
    m_pOKButton.SetTextFocusColor(INFOCOLOR_LOBBY_FOC)
    m_pOKButton.SetTextDownColor(INFOCOLOR_LOBBY_DOWN)
    m_pOKButton.SetText(GetDisplayStringManager().GetString("DST_LOBBY_OK"))
    m_slotOKDown = m_pOKButton.SigClicked().Connect( self, CServerSelectGui.OnClickedOKButton )

    # 취소 버튼
    m_pCancelButton = (gui.CButton*)GetComponent("btnCancel")
    m_pCancelButton.SetTextFocusColor(INFOCOLOR_LOBBY_FOC)
    m_pCancelButton.SetTextDownColor(INFOCOLOR_LOBBY_DOWN)
    m_pCancelButton.SetText(GetDisplayStringManager().GetString("DST_LOBBY_CANCLE2"))
    m_slotCancelDown = m_pCancelButton.SigClicked().Connect( self, CServerSelectGui.OnClickedCancleButton )

    # 화살표
    m_srfServerArrowUp .SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "ServerSelect.srf", "srfUpArrow" ))
    m_srfServerArrowDown .SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "ServerSelect.srf", "srfDownArrow" ))
    m_srfCharArrowUp .SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "ServerSelect.srf", "srfUpArrow" ))
    m_srfCharArrowDown .SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "ServerSelect.srf", "srfDownArrow" ))
    m_srfStateArrowUp .SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "ServerSelect.srf", "srfUpArrow" ))
    m_srfStateArrowDown .SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "ServerSelect.srf", "srfDownArrow" ))
    m_srfFocusBar .SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "ServerSelect.srf", "srfFocusBar" ))
    m_srfSelectBar .SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "ServerSelect.srf", "srfSelectBar" ))
    m_srfDownBar .SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "ServerSelect.srf", "srfDownBar" ))

    Show(False)

    LocateComponent(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())

    # sig
    m_slotCaptureWheelMove = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect( self, CServerSelectGui.OnCaptureWheelMove )
    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CServerSelectGui.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect( self, CServerSelectGui.OnMouseUp )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CServerSelectGui.OnMouseMove )
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect( self, CServerSelectGui.OnMouseLeave )
    m_slotPostPaint = m_pSelectServer.SigPaint().Connect( self, CServerSelectGui.OnPostPaint )

    LinkMsg(g_EventCharStageStateEnter)
    LinkMsg(g_EventCharStageStateExit)
    LinkMsg(g_EventLobbyMessage)
    LinkMsg(g_EventResize)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CServerSelectGui::Destroy")

    UnLinkMsg(g_EventCharStageStateEnter)
    UnLinkMsg(g_EventCharStageStateExit)
    UnLinkMsg(g_EventLobbyMessage)
    UnLinkMsg(g_EventResize)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    it = m_listServerItem.begin()
    while True:  # was: for(; it != m_listServerItem.end() ; ++it)  TODO(snake): figure out what this loop does
        pServerItem = *it
        NTL_DELETE(pServerItem)
    m_listServerItem.clear()

    NTL_RETURNVOID()

def SwitchDialog(self, bShow) -> "VOID":
    Show(bShow)

def CreateServerInfo(self) -> "VOID":
    it_Lobby = GetLobbyManager().GetLobbyBegin()
    it_Lobby_End = GetLobbyManager().GetLobbyEnd()

    iTextY = dCHANNEL_TEXT_START_Y
    iButtonY = dSERVER_SLOT_START_Y
    rect: "CRectangle" = None

    while True:  # was: for(RwUInt8 i = 0 ; it_Lobby != it_Lobby_End ; ++it_Lobby, ++i)  TODO(snake): figure out what this loop does
        pServetItem = NTL_NEW CServerItem()
        m_listServerItem.push_back(pServetItem)

        pLobby = it_Lobby.second

        # 서버 아이디
        pServetItem.hServer = pLobby.GetServerHandle()

        # 서버 이름
        rect.SetRectWH(dCHANNEL_TEXT__SERVER_NAME_X, iTextY, 130, 14)
        pServetItem.pServerName = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT )
        pServetItem.pServerName.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        pServetItem.pServerName.SetText(pLobby.GetServerName())
        pServetItem.pServerName.Enable(False)

        # 캐릭터 수
        rect.SetRectWH(dCHANNEL_TEXT__SERVER_CHARNUM_X, iTextY, 40, 14)
        pServetItem.pCharCount = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER )
        pServetItem.pCharCount.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        pServetItem.pCharCount.SetText(pLobby.GetCharacterCount())
        pServetItem.pCharCount.Enable(False)

        # 서버 상태
        rect.SetRectWH(dCHANNEL_TEXT__SERVER_STATE_X, iTextY, 100, 14)
        pServetItem.pState = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER )
        pServetItem.pState.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        pServetItem.pState.Enable(False)


        # 서버 리스트 정렬을 위한 데이터 저장
        nameSize = len(WCHAR) * (NTL_MAX_SIZE_SERVER_FARM_NAME_UNICODE + 1)
        memcpy_s(pServetItem.awcServerName, nameSize, pLobby.GetServerName(), nameSize)
        pServetItem.byCharacterCount = pLobby.GetCharacterCount()
        pServetItem.uiUserRate = pLobby.GetServerUseRate()

        # 서버 상태 표시
        SetState(pServetItem, pLobby)

        iTextY += dSERVER_HEIGHT_GAP
        iButtonY += dSERVER_HEIGHT_BUTTON_GAP

def DestroyServerInfo(self) -> "VOID":
    it = m_listServerItem.begin()
    while True:  # was: for(; it != m_listServerItem.end() ; ++it)  TODO(snake): figure out what this loop does
        pServerItem = *it

        NTL_DELETE(pServerItem.pServerName)
        NTL_DELETE(pServerItem.pCharCount)
        NTL_DELETE(pServerItem.pState)
        NTL_DELETE(pServerItem)

    m_listServerItem.clear()

def RefreshServerInfo(self, hServer) -> "VOID":
    # 에잇! 지저분해라
    it = m_listServerItem.begin()
    while True:  # was: for(; it != m_listServerItem.end() ; ++it)  TODO(snake): figure out what this loop does
        pServerItem = *it

        if pServerItem.hServer == hServer:
            pLobby = GetLobbyManager().GetLobby(hServer)
            if pLobby:
                pServerItem.pCharCount.SetText(pLobby.GetCharacterCount())
                SetState(pServerItem, pLobby)

            break

def SetState(self, pServerItem, pLobby) -> "VOID":
    eServerStatus = pLobby.GetServerStatus()
    uiUseRate = pLobby.GetServerUseRate()

    match eServerStatus:
        case DBO_SERVER_STATUS_UP:
            if uiUseRate < 50:
                pServerItem.pState.SetTextColor(RGB(38, 158, 255), True)
                pServerItem.pState.SetText(GetDisplayStringManager().GetString("DST_LOBBY_SERVER_NOT_BUSY"))
            elif uiUseRate < 80:
                pServerItem.pState.SetTextColor(RGB(172, 251, 80), True)
                pServerItem.pState.SetText(GetDisplayStringManager().GetString("DST_LOBBY_SERVER_NORMAL"))
            elif uiUseRate < 100:
                pServerItem.pState.SetTextColor(RGB(243, 106, 124), True)
                pServerItem.pState.SetText(GetDisplayStringManager().GetString("DST_LOBBY_SERVER_BUSY"))
            else:
                pServerItem.pState.SetTextColor(RGB(244, 215, 98), True)
                pServerItem.pState.SetText(GetDisplayStringManager().GetString("DST_LOBBY_SERVER_EXCESS"))

            break
        case DBO_SERVER_STATUS_DOWN:
            pServerItem.pState.SetTextColor(RGB(212, 15, 45), True)
            pServerItem.pState.SetText(GetDisplayStringManager().GetString("DST_LOBBY_SERVER_CHECK"))
            break
        case DBO_SERVER_STATUS_LOCKED:
            pServerItem.pState.SetTextColor(RGB(23, 125, 212), True)
            pServerItem.pState.SetText(GetDisplayStringManager().GetString("DST_LOBBY_SERVER_LOCK"))
            break
        case _:
            DBO_FAIL("Wrong server status")
            break

def LocateComponent(self, iWidth, iHeight) -> "VOID":
    rect: "CRectangle" = None
    iXPos = (iWidth - m_pThis.GetWidth())/2
    iYPos = (iHeight - m_pThis.GetHeight())/2

    m_pThis.SetPosition(iXPos, iYPos)

    rect = m_pServerButton.GetPosition()
    m_srfServerArrowUp .SetPosition(iXPos + rect.right - dARROW_X_ADJUST_FROM_BUTTON_RIGHT, iYPos + 79)
    m_srfServerArrowDown .SetPosition(iXPos + rect.right - dARROW_X_ADJUST_FROM_BUTTON_RIGHT, iYPos + 79)

    rect = m_pCharButton.GetPosition()
    m_srfCharArrowUp .SetPosition(iXPos + rect.right - dARROW_X_ADJUST_FROM_BUTTON_RIGHT, iYPos + 79)
    m_srfCharArrowDown .SetPosition(iXPos + rect.right - dARROW_X_ADJUST_FROM_BUTTON_RIGHT, iYPos + 79)

    rect = m_pStateButton.GetPosition()
    m_srfStateArrowUp .SetPosition(iXPos + rect.right - dARROW_X_ADJUST_FROM_BUTTON_RIGHT, iYPos + 79)
    m_srfStateArrowDown .SetPosition(iXPos + rect.right - dARROW_X_ADJUST_FROM_BUTTON_RIGHT, iYPos + 79)

    UpdateList(m_pScrollBar.GetValue())

    CalcSelectBarPosition(m_bySelectIndex - m_pScrollBar.GetValue())

def GetSelectedSetverItem(self) -> "CServerSelectGui.CServerItem":
    if m_bySelectIndex == INVALID_BYTE:
        return None

    byCount = 0
    it = m_listServerItem.begin()
    while True:  # was: for(; it != m_listServerItem.end() ; ++it, ++byCount)  TODO(snake): figure out what this loop does
        if byCount == m_bySelectIndex:
            return *it

    return None

def EnableButtons(self, bEnable) -> "VOID":
    m_pSelectServer .Enable(bEnable)
    m_pServerButton .ClickEnable(bEnable)
    m_pCharButton .ClickEnable(bEnable)
    m_pStateButton .ClickEnable(bEnable)
    m_pOKButton .ClickEnable(bEnable)
    m_pCancelButton .ClickEnable(bEnable)

def UpdateList(self, iOffset) -> "VOID":
    if m_listServerItem.size() <= dMAX_VISIBLE_COUNT:
        m_pScrollBar.Show(False)
        iOffset = 0
    else:
        m_pScrollBar.Show(True)


    rtScreen = m_pThis.GetScreenRect()
    iTextY = dCHANNEL_TEXT_START_Y
    iButtonY = dSERVER_SLOT_START_Y
    it = m_listServerItem.begin()

    while True:  # was: for(RwInt32 iCount = 0 ; it != m_listServerItem.end() ; ++it, ++iCount)  TODO(snake): figure out what this loop does
        pServerItem = *it

        if iOffset <= iCount and iCount < iOffset + dMAX_VISIBLE_COUNT:
            pServerItem.pServerName.Show(True)
            pServerItem.pCharCount.Show(True)
            pServerItem.pState.Show(True)

            pServerItem.pServerName.SetPosition(dCHANNEL_TEXT__SERVER_NAME_X, iTextY)
            pServerItem.pCharCount.SetPosition(dCHANNEL_TEXT__SERVER_CHARNUM_X, iTextY)
            pServerItem.pState.SetPosition(dCHANNEL_TEXT__SERVER_STATE_X, iTextY)

            iTextY += dSERVER_HEIGHT_GAP
            iButtonY += dSERVER_HEIGHT_BUTTON_GAP
        else:
            pServerItem.pServerName.Show(False)
            pServerItem.pCharCount.Show(False)
            pServerItem.pState.Show(False)

    if m_listServerItem.size() > dMAX_VISIBLE_COUNT:
        m_pScrollBar.SetMaxValue( m_listServerItem.size() - dMAX_VISIBLE_COUNT)

    m_pScrollBar.SetValue(iOffset)

def PtinSlot(self, iX, iY) -> "RwUInt8":
    iWidth = m_srfFocusBar.GetWidth()

    for i in range(0, dMAX_VISIBLE_COUNT):
        if dSERVER_SLOT_X <= iX and iX <= iWidth:
            if (dSERVER_SLOT_START_Y + i*dSERVER_HEIGHT_BUTTON_GAP) <= iY and iY <= (dSERVER_SLOT_START_Y + (i+1)*dSERVER_HEIGHT_BUTTON_GAP):
                return i

    return INVALID_BYTE

def Slot_to_Index(self, bySlot) -> "RwUInt8":
    if bySlot == INVALID_BYTE:
        return INVALID_BYTE

    byIndex = m_pScrollBar.GetValue() + bySlot

    if m_listServerItem.size() <= byIndex:
        return INVALID_BYTE

    return byIndex

def FocusEffect(self, bySlot) -> "VOID":
    if bySlot != INVALID_BYTE:
        rtScreen = m_pThis.GetScreenRect()
        iY = dSERVER_SLOT_START_Y + bySlot*dSERVER_HEIGHT_BUTTON_GAP

        m_srfFocusBar.SetRectWH(rtScreen.left + dSERVER_SLOT_X, rtScreen.top + iY, m_srfFocusBar.GetWidth(), m_srfFocusBar.GetHeight())

        m_byFocusIndex = m_pScrollBar.GetValue() + bySlot
    else:
        m_byFocusIndex = INVALID_BYTE

def CalcDownBarPosition(self, bySlot) -> "VOID":
    if bySlot != INVALID_BYTE:
        byIndex = Slot_to_Index(bySlot)
        if byIndex != INVALID_BYTE:
            if byIndex >= 0 and byIndex > m_listServerItem.size() - m_pScrollBar.GetValue() - 1:
                m_byDownIndex = INVALID_BYTE
                return

            rtScreen = m_pThis.GetScreenRect()
            iY = dSERVER_SLOT_START_Y + bySlot*dSERVER_HEIGHT_BUTTON_GAP

            m_srfDownBar.SetRectWH(rtScreen.left + dSERVER_SLOT_X, rtScreen.top + iY, m_srfFocusBar.GetWidth(), m_srfFocusBar.GetHeight())
            m_byDownIndex = byIndex

            return

    m_byDownIndex = INVALID_BYTE

def CalcSelectBarPosition(self, bySlot) -> "VOID":
    if bySlot != INVALID_BYTE:
        byIndex = Slot_to_Index(bySlot)
        if byIndex != INVALID_BYTE:
            rtScreen = m_pThis.GetScreenRect()
            iY = dSERVER_SLOT_START_Y + bySlot*dSERVER_HEIGHT_BUTTON_GAP

            m_srfSelectBar.SetRectWH(rtScreen.left + dSERVER_SLOT_X, rtScreen.top + iY, m_srfFocusBar.GetWidth(), m_srfFocusBar.GetHeight())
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

def OnClickedServerButton(self, pComponent) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_SERVER_IDLE:
        return


    # 접속자 수에 따라 정렬한다
    if m_bServerAscendingSort:
        std.stable_sort(m_listServerItem.begin(), m_listServerItem.end(), CServerListSort.CompareAscentName)
    else:
        std.stable_sort(m_listServerItem.begin(), m_listServerItem.end(), CServerListSort.CompareDecentName)

    m_bServerAscendingSort = not m_bServerAscendingSort

    byScrollOffset = m_pScrollBar.GetValue()
    UpdateList(byScrollOffset)

def OnClickedCharacterButton(self, pComponent) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_SERVER_IDLE:
        return


    # 접속자 수에 따라 정렬한다
    if m_bCharacterAscendingSort:
        std.stable_sort(m_listServerItem.begin(), m_listServerItem.end(), CServerListSort.CompareAscentCharacter)
    else:
        std.stable_sort(m_listServerItem.begin(), m_listServerItem.end(), CServerListSort.CompareDecentCharacter)

    m_bCharacterAscendingSort = not m_bCharacterAscendingSort

    iScrollOffset = m_pScrollBar.GetValue()
    UpdateList(iScrollOffset)

def OnClickedServerStateButton(self, pComponent) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_SERVER_IDLE:
        return


    # 접속자 수에 따라 정렬한다
    if m_bChannelAscendingSort:
        std.stable_sort(m_listServerItem.begin(), m_listServerItem.end(), CServerListSort.CompareAscentState)
    else:
        std.stable_sort(m_listServerItem.begin(), m_listServerItem.end(), CServerListSort.CompareDecentState)

    m_bChannelAscendingSort = not m_bChannelAscendingSort

    iScrollOffset = m_pScrollBar.GetValue()
    UpdateList(iScrollOffset)

def OnClickedOKButton(self, pComponent) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_SERVER_IDLE:
        return


    pServerItem = GetSelectedSetverItem()

    if pServerItem == None:
        # 서버를 선택하십시요
        GetAlarmManager().AlarmMessage( "DST_LOBBY_MUST_CHOICE_SERVER" )
        return

    if GetLobbyManager().GetLobbyCount() > 0:
        pLobby = GetLobbyManager().GetLobby(pServerItem.hServer)

        # 셀렉트 서버 저장
        GetLobbyManager().SetSelectedServerHandle(pServerItem.hServer)

        if pLobby.GetCharacterCount() == 0 and pLobby.GetChannelCount() == 0:
            # 캐릭터 정보를 요청한다. 다음의 2가지 패킷이 응답으로 온다
            # CU_SERVER_CHANNEL_INFO, CU_CHARACTER_LOAD_RES
            pConData = GetDboGlobal().GetConnectData()
            GetDboGlobal().GetLobbyPacketGenerator().SendCharLoadReq(pConData.uiAccountId, GetLobbyManager().GetSelectedServerHandle())

            GetLobbyManager().SetWaitChannelInfo(True)

            GetCharStageState().ChangeState(CHAR_STATE_SELECT_INFOMATION_FROM_SERVER_LIST)
        else:
            GetCharStageState().ReservateState(CHAR_STATE_SELECT_ENTER)
            GetCharStageState().ChangeState(CHAR_STATE_SERVER_EXIT)
    else:
        GetCharStageState().ReservateState(CHAR_STATE_SELECT_ENTER)
        GetCharStageState().ChangeState(CHAR_STATE_SERVER_EXIT)

def OnClickedCancleButton(self, pComponent) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_SERVER_IDLE:
        return

    # 신규 유저는 혹은 마지막으로 접속했던 서버가 사라져서
    # 게임 시작시 바로 서버 셀렉트 화면으로 왔다면 로그인으로 돌아간다
    if GetLobbyManager().GetSelectedServerHandle() == INVALID_SERVERFARMID:
        GetDboGlobal().GetLobbyPacketGenerator().SendCharDisconnectReq(0)
        GetCharStageState().ReservateState(CHAR_STATE_RETURN_LOGIN)

    GetCharStageState().ChangeState(CHAR_STATE_SERVER_EXIT)

def OnMouseDown(self, key) -> "VOID":
    m_byMouseDownSlot = PtinSlot(key.m_fX, key.m_fY)
    if m_byMouseDownSlot == INVALID_BYTE:
        return

    byIndex = Slot_to_Index(m_byMouseDownSlot)
    if byIndex == INVALID_BYTE:
        m_byMouseDownSlot = INVALID_BYTE
        return

    if byIndex >= 0 and byIndex > (m_listServerItem.size() - m_pScrollBar.GetValue() - 1):
        m_byMouseDownSlot = INVALID_BYTE
        return

    CalcDownBarPosition(m_byMouseDownSlot)

    if key.m_nState == CKey.DBLPRESSED:
        CalcSelectBarPosition(m_byMouseDownSlot)
        OnClickedOKButton(None)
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

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    byCurSlot = PtinSlot(nX, nY)

    FocusEffect(byCurSlot)

def OnMouseLeave(self, pComponent) -> "VOID":
    FocusEffect(INVALID_BYTE)
    CalcDownBarPosition(INVALID_BYTE)

def OnPostPaint(self) -> "VOID":
    if m_bServerAscendingSort:
        m_srfServerArrowUp.Render()
    else:
        m_srfServerArrowDown.Render()

    if m_bCharacterAscendingSort:
        m_srfCharArrowUp.Render()
    else:
        m_srfCharArrowDown.Render()

    if m_bChannelAscendingSort:
        m_srfStateArrowUp.Render()
    else:
        m_srfStateArrowDown.Render()



    if m_byDownIndex != INVALID_BYTE:
        m_srfDownBar.Render()

    if m_bySelectIndex != INVALID_BYTE:
        if m_bySelectIndex != m_byDownIndex:
            m_srfSelectBar.Render()

    if m_byFocusIndex != INVALID_BYTE:
        if m_byFocusIndex != m_byDownIndex:
            if m_byFocusIndex != m_bySelectIndex:
                m_srfFocusBar.Render()

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CServerSelectGui::HandleEvents")

    if msg.Id == g_EventCharStageStateEnter:
        pEvent = SDboEventCharStageStateEnter( msg.pData )

        if pEvent.byState == CHAR_STATE_SERVER_IDLE:
            EnableButtons(True)
        else:
            EnableButtons(False)

        if pEvent.byState == CHAR_STATE_SERVER_ENTER:
            SwitchDialog(True)
    elif msg.Id == g_EventCharStageStateExit:
        pEvent = SDboEventCharStageStateExit( msg.pData )
        if pEvent.byState == CHAR_STATE_SERVER_EXIT:
            # The new user or the last server to connect is gone
            # If you come to the server select screen right at the start of the game,
            if GetLobbyManager().GetSelectedServerHandle() == INVALID_SERVERFARMID:
                CDboEventGenerator.LobbyEvent(LMT_DESTORY_LOBBY_WORLD)

            SwitchDialog(False)
    elif msg.Id == g_EventLobbyMessage:
        pEvent = SDboEventLobbyMessage( msg.pData )
        match pEvent.byMessage:
            case LMT_UPDATE_SERVER:
                DestroyServerInfo()
                CreateServerInfo()

                break
            case LMT_REFRESH_SERVER:
                RefreshServerInfo(pEvent.fValue)
                break
    elif msg.Id == g_EventResize:
        pEvent = SNtlPLEventResize( msg.pData )
        LocateComponent(pEvent.iWidht, pEvent.iHeight)

    NTL_RETURNVOID()
