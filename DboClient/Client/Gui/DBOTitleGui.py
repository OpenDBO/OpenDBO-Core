# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DBOTitleGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/DBOTitleGui.cpp` (350 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DBOTitleGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSystemInfo import *  # noqa: F403 (it is fine)

# sound
from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# client
from DisplayStringManager import *  # noqa: F403 (it is fine)
from MoviePlayer import *  # noqa: F403 (it is fine)
from DialogDefine import *  # noqa: F403 (it is fine)
from DboDef import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from LoginStageState import *  # noqa: F403 (it is fine)
from DialogPriority import *  # noqa: F403 (it is fine)


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("CDBOTitleGui::Create")

    if not CNtlPLGui.Create("gui\\DBOTitle.rsr", "gui\\DBOTitle.srf", "gui\\DBOTitle.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority( dDIALOGPRIORITY_DEFAULT )

    rect: "CRectangle" = None

    # 배경
    m_pFlashBackground = (gui.CFlash*)GetComponent("flaBackground")

    # 동영상 재생 버튼
    m_pCinemaButton = (gui.CButton*)GetComponent("CinemaButton")
    m_pCinemaButton.SetTextFont(DEFAULT_FONT, 105, DEFAULT_FONT_ATTR)
    m_pCinemaButton.SetTextFocusColor(INFOCOLOR_LOBBY_FOC)
    m_pCinemaButton.SetTextDownColor(INFOCOLOR_LOBBY_DOWN)
    m_pCinemaButton.SetText( GetDisplayStringManager().GetString("DST_LOGIN_PLAY_MOVIE") )
    m_slotCinemaButton = m_pCinemaButton.SigClicked().Connect( self, CDBOTitleGui.OnClicked_CinemaButton)

    # 약관 보기 버튼
    m_pContractButton = (gui.CButton*)GetComponent("ContractButton")
    m_pContractButton.SetTextFont(DEFAULT_FONT, 105, DEFAULT_FONT_ATTR)
    m_pContractButton.SetTextFocusColor(INFOCOLOR_LOBBY_FOC)
    m_pContractButton.SetTextDownColor(INFOCOLOR_LOBBY_DOWN)
    m_pContractButton.SetText( GetDisplayStringManager().GetString("DST_LOGIN_CONTRACT") )
    m_slotContractButton = m_pContractButton.SigClicked().Connect( self, CDBOTitleGui.OnClicked_ContractButton)

    # 게임 서버 접속 버튼
    m_pConnectGameServerButton = (gui.CButton*)GetComponent("ConnectGameServerButton")
    m_pConnectGameServerButton.SetTextFont(DEFAULT_FONT, 105, DEFAULT_FONT_ATTR)
    m_pConnectGameServerButton.SetTextFocusColor(INFOCOLOR_LOBBY_FOC)
    m_pConnectGameServerButton.SetTextDownColor(INFOCOLOR_LOBBY_DOWN)
    m_pConnectGameServerButton.SetText( GetDisplayStringManager().GetString("DST_LOGIN") )
    m_slotConnectGameServerButton = m_pConnectGameServerButton.SigClicked().Connect( self, CDBOTitleGui.OnClicked_ConnectGameServerButton)

    # 나가기 버튼
    m_pExitButton = (gui.CButton*)GetComponent("ExitButton")
    m_pExitButton.SetTextFont(DEFAULT_FONT, 105, DEFAULT_FONT_ATTR)
    m_pExitButton.SetTextFocusColor(INFOCOLOR_LOBBY_FOC)
    m_pExitButton.SetTextDownColor(INFOCOLOR_LOBBY_DOWN)
    m_pExitButton.SetText( GetDisplayStringManager().GetString("DST_LOBBY_EXIT") )
    m_slotExitButton = m_pExitButton.SigClicked().Connect( self, CDBOTitleGui.OnClicked_ExitButton)

    # Version
    rect.SetRectWH(920, 750, 100, 20)
    awcBuffer = L""
    swprintf_s(awcBuffer, L"Ver %d.%d", CLIENT_LVER, CLIENT_RVER)
    m_pVersion = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_RIGHT)
    m_pVersion.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pVersion.SetText(awcBuffer)
    m_pVersion.Enable(False)

    # 제목 서페이스
    m_srfTitle.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "DBOTitle.srf", "srfTitle" ))

    # Locate Component
    LocateComponent(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())

    # sig
    m_slotPaint = m_pFlashBackground.SigPaint().Connect( self, CDBOTitleGui.OnPaint )

    GetNtlGuiManager().AddUpdateFunc( self )

    # event 등록.
    LinkMsg(g_EventLoginGuiEnable, 0)
    LinkMsg(g_EventLogInStageStateEnter, 0)
    LinkMsg(g_EventLogInStageStateExit, 0)
    LinkMsg(g_EventLogInStageTimeOut, 0)
    LinkMsg(g_EventLoginMessage, 0)
    LinkMsg(g_EventResize, 0)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CDBOTitleGui::Destroy")

    m_pFlashBackground.Unload()

    GetNtlGuiManager().RemoveUpdateFunc( self )

    UnLinkMsg(g_EventLoginGuiEnable)
    UnLinkMsg(g_EventLogInStageStateEnter)
    UnLinkMsg(g_EventLogInStageStateExit)
    UnLinkMsg(g_EventLogInStageTimeOut)
    UnLinkMsg(g_EventLoginMessage)
    UnLinkMsg(g_EventResize)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if IsShow() == False:
        return

    m_pFlashBackground.Update(fElapsed)

def LocateComponent(self, iWidth, iHeight) -> "VOID":
    dADJUST_X_GAP = (29)

    rect: "CRectangle" = None

    rect.left = 0
    rect.top = 0
    rect.right = iWidth
    rect.bottom = iHeight

    m_pThis.SetPosition(rect)

    m_srfTitle.SetPosition((rect.GetWidth() - m_srfTitle.GetWidth())/2, (rect.GetHeight() - m_srfTitle.GetHeight())/2 - 270)

    m_pFlashBackground.SetPosition(rect)

    rect = m_pCinemaButton.GetPosition()
    m_pCinemaButton.SetPosition(dADJUST_X_GAP, iHeight - 113)
    m_pContractButton.SetPosition(dADJUST_X_GAP, iHeight - 73)

    m_pConnectGameServerButton.SetPosition((iWidth - m_pConnectGameServerButton.GetWidth())/2, iHeight - 73)

    m_pExitButton.SetPosition(iWidth - m_pExitButton.GetWidth() - dADJUST_X_GAP, iHeight - 73)

    m_pVersion.SetPosition(iWidth - 104, iHeight - 18)

def SwitchEnableButtons(self, bEnable) -> "VOID":
    pass  # TODO(snake): port the rest of this


def OnClicked_CinemaButton(self, pComponent) -> "VOID":
    if GetMoviePlayer().Play(dOPENING_MOVIE, MOVIE_SIZE_RATIO_FULL):
        Logic_SetOptionMoviePlay()
        GetMoviePlayer().SetCallBack(self, CDBOTitleGui.CallBackMoviePlayStop)
        CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_IMMEDIATELY_END_MAIN_THEME)

def CallBackMoviePlayStop(self) -> "int":
    Logic_SetOptionMovieStop()
    CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_START_MAIN_THEME)
    return True

def OnClicked_ContractButton(self, pComponent) -> "VOID":
    # 약관 보기
    CDboEventGenerator.LoginEvent(LOGIN_EVENT_SHOW_CONTRACT_PAGE)

def OnClicked_ConnectGameServerButton(self, pComponent) -> "VOID":
    # 게임 서버 접속하기
    SwitchEnableButtons(False)

    GetLogInStageState().ChangeState(LOGIN_STATE_CHAR_SERVER_CONNECT)

def OnClicked_ExitButton(self, pComponent) -> "VOID":
    # 게임 나가기
    pUserData = GetDboGlobal().GetUserData()
    pLoginPacketGenerator = GetDboGlobal().GetLoginPacketGenerator()

    pLoginPacketGenerator.SendLogOutReq(pUserData.wchUserID, False)

    PostQuitMessage(0)

def OnPaint(self) -> "VOID":
    m_srfTitle.Render()

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CDBOTitleGui::HandleEvents")

    if msg.Id == g_EventLoginGuiEnable:
        SwitchEnableButtons(True)
    elif msg.Id == g_EventLogInStageStateEnter:
        LogInStageEnterEventHandler(msg)
    elif msg.Id == g_EventLogInStageStateExit:
        LogInStageExitEventHandler(msg)
    elif msg.Id == g_EventLogInStageTimeOut:
        LogInStageTimeOutEventHandler(msg)
    elif msg.Id == g_EventLoginMessage:
        pEvent = SDboEventLoginMessage( msg.pData )

        if LOGIN_EVENT_START_INTRO_MOVIE_PLAY == pEvent.byMessage:
            m_pConnectGameServerButton.ClickEnable(True)
        elif LOGIN_EVENT_FINISH_LOADING_AND_MOVIE == pEvent.byMessage:
            Show(True)
    elif msg.Id == g_EventResize:
        pPacket = SNtlPLEventResize( msg.pData )
        LocateComponent(pPacket.iWidht, pPacket.iHeight)

def LogInStageEnterEventHandler(self, msg) -> "VOID":
    pStageStateEnter = SDboEventLogInStageStateEnter(msg.pData)

    eState = pStageStateEnter.byState

    match eState:
        case LOGIN_STATE_LOGO:
            m_pConnectGameServerButton.ClickEnable(False)
        break
        case LOGIN_STATE_SERVER_CONNECT:
            m_pConnectGameServerButton.ClickEnable(False)
        break
        case LOGIN_STATE_SERVER_CONNECT_FAIL:
            GetAlarmManager().AlarmMessage( "DST_CHAR_SERVER_CONNECT_FAIL" )
        break
        case LOGIN_STATE_IDLE:
            m_pConnectGameServerButton.ClickEnable(True)
        break
        case LOGIN_STATE_LOGINREQ:
            m_pConnectGameServerButton.ClickEnable(False)
        break
        case LOGIN_STATE_CHAR_SERVER_CONNECT:
            m_pConnectGameServerButton.ClickEnable(False)
        break
        case LOGIN_STATE_CHAR_SERVER_LOGIN:
            m_pConnectGameServerButton.ClickEnable(False)
        break

def LogInStageExitEventHandler(self, msg) -> "VOID":
    pStageStateExit = SDboEventLogInStageStateExit(msg.pData)

    eState = pStageStateExit.byState
    match eState:
        case LOGIN_STATE_LOGO:
            m_pConnectGameServerButton.ClickEnable(True)
        break
        case LOGIN_STATE_SERVER_CONNECT:
            m_pConnectGameServerButton.ClickEnable(True)
        break
        case LOGIN_STATE_SERVER_CONNECT_FAIL:
            break
        case LOGIN_STATE_IDLE:
            break
        case LOGIN_STATE_LOGINREQ:
            m_pConnectGameServerButton.ClickEnable(True)
        break
        case LOGIN_STATE_CHAR_SERVER_CONNECT:
            m_pConnectGameServerButton.ClickEnable(True)
        break
        case LOGIN_STATE_CHAR_SERVER_LOGIN:
            break

def LogInStageTimeOutEventHandler(self, msg) -> "VOID":
    pStageTimeOut = SDboEventLogInStageTimeOut(msg.pData)

    eState = pStageTimeOut.byState
    match eState:
        case LOGIN_STATE_LOGO:
            break
        case LOGIN_STATE_SERVER_CONNECT:
            break
        case LOGIN_STATE_SERVER_CONNECT_FAIL:
            break
        case LOGIN_STATE_IDLE:
            break
        case LOGIN_STATE_LOGINREQ:
            break
        case LOGIN_STATE_CHAR_SERVER_CONNECT:
            break
        case LOGIN_STATE_CHAR_SERVER_LOGIN:
            break
