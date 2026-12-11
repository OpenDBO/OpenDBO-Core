# -*- coding: utf-8 -*-
"""
DboClient/Client/Stage/LogInStage.py

Python module, lovingly hand-ported from `DboClient/Client/Stage/LogInStage.cpp` (367 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from LogInStage import *  # noqa: F403 (it is fine)

# shared
from NtlResultCode import *  # noqa: F403 (it is fine)

# network
from NtlClientNet import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlEventQueue import *  # noqa: F403 (it is fine)
from NtlSystemInfo import *  # noqa: F403 (it is fine)

# simulation
from NtlNetSender import *  # noqa: F403 (it is fine)
from InputActionMap import *  # noqa: F403 (it is fine)
from NtlStorageManager import *  # noqa: F403 (it is fine)

# dbo
from DboDef import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from LogInGuiGroup import *  # noqa: F403 (it is fine)
from LogInStageState import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)

from DboApplication import *  # noqa: F403 (it is fine)
from MoviePlayer import *  # noqa: F403 (it is fine)

# discord
# #ifdef USE_DISCORD  (preprocessor? i barely know her)
from Discord import *  # noqa: F403 (it is fine)
# #endif




def __init__(self, pStageName):
    super().__init__()  # was a C++ initializer list: CNtlStage(pStageName),
    m_bAutoLogIn(False),
m_pState(None),
m_pGuiGroup(None)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "bool":
    NTL_FUNCTION("CLogInStage::Create" )

    # event 등록.
    LinkMsg(g_EventUpdateTick, 0)
    LinkMsg(g_EventLogInServerConnect, 0)
    LinkMsg(g_EventLobbyServerConnect, 0)
    LinkMsg(g_EventLogInStageStateEnter, 0)
    LinkMsg(g_EventLogInStageStateExit, 0)
    LinkMsg(g_EventLogInStageTimeOut, 0)
    LinkMsg(g_EventLoginMessage, 0)

    m_pState = NTL_NEW CLogInStageState

    m_pGuiGroup = NTL_NEW CLogInGuiGroup
    if not m_pGuiGroup.Create():
        NTL_DELETE(m_pGuiGroup)
        NTL_RETURN(False)

    # avooo's commnet: The logo is visible only when the application is first run.
    # It's awkward to see the logo again when you return to the login screen during the game.
    bFirstRunLogo = True
    if bFirstRunLogo:
        GetLogInStageState().ChangeState(LOGIN_STATE_SERVER_CONNECT)
        GetLogInStageState().ChangeState(LOGIN_STATE_LOGO)

        # #ifndef NDEBUG
        bWindowMode = GetNtlStorageManager().GetBoolData( dSTORAGE_GRAPHIC_WINDOW_MODE )
        nScreenWidth = GetNtlStorageManager().GetIntData( dSTORAGE_GRAPHIC_SELECT_VIDEOWIDTH )
        nScreenHeight = GetNtlStorageManager().GetIntData( dSTORAGE_GRAPHIC_SELECT_VIDEOHEIGHT )
        GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_WINDOW_MODE, B2b(not NTL_DEBUG_WINDOW_MODE) )
        GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_SELECT_VIDEOWIDTH, DEFAULT_SCREEN_WIDTH )
        GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_SELECT_VIDEOHEIGHT, DEFAULT_SCREEN_HEIGHT )
        GetNtlStorageManager().ApplyStorageType( eNTL_STORAGE_GRAPHIC, eNTL_STORAGE_APPLY_ALL )
        GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_WINDOW_MODE, B2b(bWindowMode) )
        GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_SELECT_VIDEOWIDTH, nScreenWidth )
        GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_SELECT_VIDEOHEIGHT, nScreenHeight )
        # #else
        GetNtlStorageManager().ApplyStorageType( eNTL_STORAGE_GRAPHIC, eNTL_STORAGE_APPLY_ALL )
        # #endif

        GetNtlStorageManager().ApplyStorageType( eNTL_STORAGE_SOUND, eNTL_STORAGE_APPLY_ALL )

        bFirstRunLogo = not bFirstRunLogo
    else:
        GetLogInStageState().ChangeState(LOGIN_STATE_SERVER_CONNECT)

    GetInputActionMap().LinkGameExit(self, CLogInStage.ActionGameExit)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CLogInStage::Destroy" )

    CNtlPostEffectCamera.SetPostEffectFilters(POST_EFFECT_FILTER_NONE)

    # event 해제.
    UnLinkMsg(g_EventUpdateTick)
    UnLinkMsg(g_EventLogInServerConnect)
    UnLinkMsg(g_EventLobbyServerConnect)
    UnLinkMsg(g_EventLogInStageStateEnter)
    UnLinkMsg(g_EventLogInStageStateExit)
    UnLinkMsg(g_EventLogInStageTimeOut)
    UnLinkMsg(g_EventLoginMessage)

    if m_pGuiGroup:
        m_pGuiGroup.Destroy()
        NTL_DELETE(m_pGuiGroup)

    if m_pState:
        NTL_DELETE(m_pState)

    GetInputActionMap().UnLinkGameExit()

    NTL_RETURNVOID()

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventUpdateTick:
        fElapsed = *float(pMsg.pData)
        EventProcUpdateTick(fElapsed)
    elif pMsg.Id == g_EventLogInServerConnect:
        LogInServerConnect(pMsg)
    elif pMsg.Id == g_EventLobbyServerConnect:
        LobbyServerConnect(pMsg)
    elif pMsg.Id == g_EventLogInStageStateEnter:
        LoginStageStateEnter(pMsg)
    elif pMsg.Id == g_EventLogInStageStateExit:
        LoginStageStateExit(pMsg)
    elif pMsg.Id == g_EventLogInStageTimeOut:
        LogInStageTimeOutEventHandler(pMsg)
    elif pMsg.Id == g_EventLoginMessage:
        LogInMessageEventHandler(pMsg)

def EventProcUpdateTick(self, fElapsed) -> None:
    GetLogInStageState().Update(fElapsed)

def LogInServerConnect(self, pMsg) -> None:
    pConnect = SDboEventServerConnect( pMsg.pData )

    if pConnect.byConnectType == SERVER_CONNECT_TYPE_CONNENCT_SUCCESS:
        # #ifdef USE_DISCORD
        GetDiscordManager().LoginAuthServer()
        # #endif

        GetLogInStageState().ChangeState(LOGIN_STATE_IDLE)
    elif pConnect.byConnectType == SERVER_CONNECT_TYPE_CONNENCT_FAIL:
        GetLogInStageState().ChangeState(LOGIN_STATE_SERVER_CONNECT_FAIL)
        GetAlarmManager().AlarmMessage( "DST_ACCOUNT_SERVER_CONNECT_FAIL" )
    elif pConnect.byConnectType == SERVER_CONNECT_TYPE_CONNENCT_DISCONNECT:
        GetAlarmManager().AlarmMessage( "DST_SERVER_DISCONNECT" )

def LobbyServerConnect(self, pMsg) -> None:
    pConnect = SDboEventServerConnect( pMsg.pData )

    if pConnect.byConnectType == SERVER_CONNECT_TYPE_CONNENCT_SUCCESS:
        GetLogInStageState().ChangeState(LOGIN_STATE_CHAR_SERVER_LOGIN)
    elif pConnect.byConnectType == SERVER_CONNECT_TYPE_CONNENCT_FAIL:
        m_bAutoLogIn = True
        GetLogInStageState().ChangeState(LOGIN_STATE_CHAR_SERVER_CONNECT)

def LoginStageStateEnter(self, pMsg) -> None:
    pStageStateEnter = SDboEventLogInStageStateEnter(pMsg.pData)

    eState = pStageStateEnter.byState
    match eState:
        case LOGIN_STATE_LOGO:
            break
        case LOGIN_STATE_SERVER_CONNECT:
            # account server connect...
            pConfigData = GetDboGlobal().GetConfigData()
            pConnectData = GetDboGlobal().GetConnectData()
            pNet = GetDboGlobal().GetNetwork()


            # #ifdef NET_SERVER_SYNC
            pNet.Connect( pConfigData.strAddr.c_str(), pConfigData.dwPort, pConnectData.sAuthCon.hSocket, True, NETCLIENT_ENCODE_NONE)
            # #else
            pLoginPackGenerator = CDboGlobal.GetInstance().GetLoginPacketGenerator()
            pNetSender = pLoginPackGenerator.GetNetSender()
            pNetSender.SetData(INVALID_HSERVER, None)
            GetLogInStageState().ChangeState(LOGIN_STATE_IDLE)
            # #endif
        break
        case LOGIN_STATE_SERVER_CONNECT_FAIL:
            break
        case LOGIN_STATE_CONTRACT:
            m_bAutoLogIn = True
        break
        case LOGIN_STATE_IDLE:
            if m_bAutoLogIn:
                m_bAutoLogIn = False

                # Request login to server
                pUserData = GetDboGlobal().GetUserData()
                pMacAddress = GetSystemMacAddress()

                if pMacAddress:
                    GetDboGlobal().GetLoginPacketGenerator().SendLonInReq(pUserData.wchUserID, pUserData.wchPassword, CLIENT_LVER, CLIENT_RVER, pMacAddress)
                    GetLogInStageState().ChangeState(LOGIN_STATE_LOGINREQ)
                else:
                    GetAlarmManager().AlarmMessage(L"Fail read MAC address", CAlarmManager.ALARM_TYPE_LOBBY_MSGBOX)
        break
        case LOGIN_STATE_LOGINREQ:
            break
        case LOGIN_STATE_CHAR_SERVER_CONNECT:
            # #ifdef NET_SERVER_SYNC

            pConData = GetDboGlobal().GetConnectData()
            pNet = GetDboGlobal().GetNetwork()

            sCharServerInfo: "SCharServerInfo" = None
            bExist = pConData.PopCharacterServer(sCharServerInfo)
            if bExist:
                pNet.Connect( sCharServerInfo.chServerIP, sCharServerInfo.wServerPort, pConData.sCharCon.hSocket, True, NETCLIENT_ENCODE_NONE)
            else:
                GetAlarmManager().AlarmMessage( "DST_CHAR_SERVER_CONNECT_FAIL" )
                GetLogInStageState().ChangeState(LOGIN_STATE_SERVER_CONNECT_FAIL)
            # #else
            pLobbyPacketGenerator = GetDboGlobal().GetLobbyPacketGenerator()
            pNetSender = pLobbyPacketGenerator.GetNetSender()
            pNetSender.SetData(INVALID_HSERVER, None)

            GetLogInStageState().ChangeState(LOGIN_STATE_CHAR_SERVER_LOGIN)
            # #endif
        break

def LoginStageStateExit(self, pMsg) -> None:
    pass  # TODO(snake): port the rest of this

def LogInStageTimeOutEventHandler(self, msg) -> None:
    pStageTimeOut = SDboEventLogInStageTimeOut(msg.pData)

    eState = pStageTimeOut.byState
    match eState:
        case LOGIN_STATE_LOGO:
            break
        case LOGIN_STATE_SERVER_CONNECT:
            GetAlarmManager().AlarmMessage( "DST_ACCOUNT_SERVER_CONNECT_FAIL" )
        break
        case LOGIN_STATE_SERVER_CONNECT_FAIL:
            break
        case LOGIN_STATE_IDLE:
            break
        case LOGIN_STATE_LOGINREQ:
            GetAlarmManager().AlarmMessage( "AUTH_AUTHKEY_FAIL", True )
        GetLogInStageState().ChangeState(LOGIN_STATE_IDLE)
        break
        case LOGIN_STATE_CHAR_SERVER_CONNECT:
            GetLogInStageState().ChangeState(LOGIN_STATE_CHAR_SERVER_CONNECT)
        break
        case LOGIN_STATE_CHAR_SERVER_LOGIN:
            GetAlarmManager().AlarmMessage( "CHARACTER_AUTHKEY_FAIL", True )
        m_bAutoLogIn = False
        GetLogInStageState().ChangeState(LOGIN_STATE_SERVER_CONNECT)
        break

def LogInMessageEventHandler(self, msg) -> None:
    pEvent = SDboEventLoginMessage( msg.pData )

    match pEvent.byMessage:
        case LOGIN_EVENT_FINISH_LOGO_PLAY:
            Logic_SetOptionMovieStop()
            GetLogInStageState().ChangeState(LOGIN_STATE_SERVER_CONNECT)
        break

        case _:
            break

def ActionGameExit(self) -> "int":
    CDboApplication.GetInstance().SetRenderEnable(True)
    # CDboApplication::GetInstance()->SetToggleScreenMode(TRUE);

    GetInputActionMap().SetActive(False)

    return True
