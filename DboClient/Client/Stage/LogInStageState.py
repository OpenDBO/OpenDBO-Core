# -*- coding: utf-8 -*-
"""
DboClient/Client/Stage/LogInStageState.py

Python module, lovingly hand-ported from `DboClient/Client/Stage/LogInStageState.cpp` (252 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from LogInStageState import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from MsgBoxManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)

CLogInStageState* CLogInStageState.m_pLoginState = None

def __init__(self):
    m_eState = LOGIN_STATE_NONE

    for i in range(0, LOGIN_STATE_END):
        m_fnUpdate[i] = None

    m_fnUpdate[LOGIN_STATE_SERVER_CONNECT] = CLogInStageState.UpdateServerConnect
    m_fnUpdate[LOGIN_STATE_LOGINREQ] = CLogInStageState.UpdateLoginReq
    m_fnUpdate[LOGIN_STATE_CHAR_SERVER_LOGIN] = CLogInStageState.UpdateLoginReq
    m_fnUpdate[LOGIN_STATE_CHAR_SERVER_CONNECT] = CLogInStageState.UpdateServerConnect

    NTL_ASSERT(m_pLoginState == None, "CLogInStageState::CLogInStageState")

    m_pLoginState = self

    m_tCHAR_SERVER_LOGIN.bDisconnectedAuthServer = False
    m_tCHAR_SERVER_LOGIN.bConnectedCharServer = False
    m_tCHAR_SERVER_LOGIN.bAskedLoginCharServer = False

    m_fNotifyTime = 0.0
    m_bNotifyShow = False

    LinkMsg(g_EventLoginMessage)

def __del__(self):
    if m_hTimer.m_bActive:
        CEventTimer.RemoveTimer(m_hTimer)

    m_pLoginState = None

    UnLinkMsg(g_EventLoginMessage)

def GetInstance(self) -> "CLogInStageState":
    return m_pLoginState

def UpdateLoginReq(self, fElapsed) -> None:
    if not m_hTimer.m_bActive:
        return

    m_fNotifyTime += fElapsed

    if not m_bNotifyShow:
        if m_fNotifyTime >= 3.0:
            m_bNotifyShow = True
            fRemainTime = (LSS_TIMER_LOGIN_REQ/1000) - 3.0
            GetAlarmManager().AlarmMessage( "DST_SERVER_CONNECTING", False, None, fRemainTime )

def UpdateServerConnect(self, fElapsed) -> None:
    if not m_hTimer.m_bActive:
        return

    m_fNotifyTime += fElapsed

    if not m_bNotifyShow:
        if m_fNotifyTime >= 3.0:
            m_bNotifyShow = True
            fRemainTime = (LSS_TIME_SERVER_CONNECT/1000) - 3.0
            GetAlarmManager().AlarmMessage( "DST_SERVER_CONNECTING", False, None, fRemainTime )

def Update(self, fElapsed) -> None:
    if m_tCHAR_SERVER_LOGIN.bDisconnectedAuthServer and m_tCHAR_SERVER_LOGIN.bConnectedCharServer and False == m_tCHAR_SERVER_LOGIN.bAskedLoginCharServer:
        pConData = GetDboGlobal().GetConnectData()
        pLobbyPacketGenerator = GetDboGlobal().GetLobbyPacketGenerator()

        pLobbyPacketGenerator.SendCharLogInReq(pConData.uiAccountId, pConData.sCharCon.chAuthKey, pConData.byLastServerFarmID)

        m_tCHAR_SERVER_LOGIN.bAskedLoginCharServer = True

    if m_fnUpdate[m_eState]:
        (self.*m_fnUpdate[m_eState])(fElapsed)

def EnterState(self, eState) -> None:
    # #ifdef NET_SERVER_SYNC  (preprocessor? i barely know her)

    CreateTimeOutTimer(eState)

    # #endif

    m_eState = eState

    match m_eState:
        case LOGIN_STATE_SERVER_CONNECT:
            CDboEventGenerator.LoginEvent(LOGIN_EVENT_FINISH_LOADING_AND_MOVIE)
        break
        case LOGIN_STATE_CHAR_SERVER_LOGIN:
            m_tCHAR_SERVER_LOGIN.bConnectedCharServer = True
            break

    CDboEventGenerator.LogInStageStateEnter( eState)

def ExitState(self, eState) -> None:
    m_fNotifyTime = 0.0
    m_bNotifyShow = False

    if m_hTimer.m_bActive:
        GetMsgBoxManager().DeleteNetConnectBox()

    match eState:
        case LOGIN_STATE_LOGO:
            break
        case LOGIN_STATE_SERVER_CONNECT:
            if m_hTimer.m_bActive:
                CEventTimer.RemoveTimer(m_hTimer)
        break
        case LOGIN_STATE_SERVER_CONNECT_FAIL:
            break
        case LOGIN_STATE_IDLE:
            break
        case LOGIN_STATE_CONTRACT:
            break
        case LOGIN_STATE_LOGINREQ:
            if m_hTimer.m_bActive:
                CEventTimer.RemoveTimer(m_hTimer)
        break
        case LOGIN_STATE_CHAR_SERVER_CONNECT:
            if m_hTimer.m_bActive:
                CEventTimer.RemoveTimer(m_hTimer)
        break
        case LOGIN_STATE_CHAR_SERVER_LOGIN:
            if m_hTimer.m_bActive:
                CEventTimer.RemoveTimer(m_hTimer)
        break
        case LOGIN_STATE_EXIT:
            if m_hTimer.m_bActive:
                CEventTimer.RemoveTimer(m_hTimer)
        break

    CDboEventGenerator.LogInStageStateExit( m_eState)


def ChangeState(self, eState) -> None:
    ExitState(m_eState)

    EnterState(eState)

def GetCurrentState(self) -> "ELogInStageState":
    return m_eState

def IsState(self, eState) -> "RwBool":
    if m_eState == eState:
        return True

    return False

def OnTimer(self) -> None:
    CEventTimer.RemoveTimer(m_hTimer)

    GetMsgBoxManager().DeleteNetConnectBox()

    CDboEventGenerator.LogInStageTimeOut( m_eState)

def CreateTimeOutTimer(self, eState) -> None:
    match eState:
        case LOGIN_STATE_LOGO:
            break
        case LOGIN_STATE_SERVER_CONNECT:
            m_hTimer = CEventTimer.AddTimer(LSS_TIME_SERVER_CONNECT, self, CLogInStageState.OnTimer)
        break
        case LOGIN_STATE_SERVER_CONNECT_FAIL:
            break
        case LOGIN_STATE_CONTRACT:
            break
        case LOGIN_STATE_IDLE:
            break
        case LOGIN_STATE_LOGINREQ:
            m_hTimer = CEventTimer.AddTimer(LSS_TIMER_LOGIN_REQ, self, CLogInStageState.OnTimer)
        break
        case LOGIN_STATE_CHAR_SERVER_CONNECT:
            m_hTimer = CEventTimer.AddTimer(LSS_TIME_SERVER_CONNECT, self, CLogInStageState.OnTimer)
        break
        case LOGIN_STATE_CHAR_SERVER_LOGIN:
            m_hTimer = CEventTimer.AddTimer(LSS_TIMER_LOGIN_REQ, self, CLogInStageState.OnTimer)
        break

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventLoginMessage:
        pEvent = SDboEventLoginMessage( pMsg.pData )

        if LOGIN_EVENT_DISCONNECTED_AUTH_SERVER == pEvent.byMessage:
            m_tCHAR_SERVER_LOGIN.bDisconnectedAuthServer = True
