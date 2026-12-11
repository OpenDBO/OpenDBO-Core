# -*- coding: utf-8 -*-
"""
DboClient/Client/Stage/GameStageState.py

Python module, lovingly hand-ported from `DboClient/Client/Stage/GameStageState.cpp` (224 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from GameStageState import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# PL
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from MsgBoxManager import *  # noqa: F403 (it is fine)


NP_CHECK_TIME = (0.5)

CGameStageState* CGameStageState.m_pGameState = None

def __init__(self):
    m_eState = GAME_STATE_NONE

    for i in range(0, GAME_STATE_END):
        m_fnUpdate[i] = None

    m_fnUpdate[GAME_STATE_CHAR_SERVER_CONNECT] = CGameStageState.UpdateServerConnect
    m_fnUpdate[GAME_STATE_CHAR_SERVER_LOGIN] = CGameStageState.UpdateServerConnect
    m_fnUpdate[GAME_STATE_CHAR_EXIT] = CGameStageState.UpdateServerConnect

    NTL_ASSERT(m_pGameState == None, "CGameStageState::CGameStageState")

    m_pGameState = self

    m_fNotifyTime = 0.0
    m_bNotifyShow = False

    m_fNPCheckTime = NP_CHECK_TIME

    m_bNPCheck = False

    LinkMsg(g_EventLobbyServerConnect, 0)

def __del__(self):
    UnLinkMsg(g_EventLobbyServerConnect)

    if m_hTimer.m_bActive:
        CEventTimer.RemoveTimer(m_hTimer)

    m_pGameState = None

def GetInstance(self) -> "CGameStageState":
    return m_pGameState

def Update(self, fElapsed) -> None:
    if m_fnUpdate[m_eState]:
        (self.*m_fnUpdate[m_eState])(fElapsed)

    m_fNPCheckTime -= fElapsed


def ChangeState(self, eState) -> None:
    ExitState(m_eState)

    EnterState(eState)

def GetCurrentState(self) -> "EGameStageState":
    return m_eState

def IsState(self, eState) -> "RwBool":
    if m_eState == eState:
        return True

    return False

def SetNPCheck(self, bCheck) -> None:
    m_bNPCheck = bCheck

def OnTimer(self) -> None:
    CEventTimer.RemoveTimer(m_hTimer)
    GetMsgBoxManager().DeleteNetConnectBox()

def CreateTimeOutTimer(self, eState) -> None:
    match eState:
        case GAME_STATE_CHAR_SERVER_CONNECT:
            if m_hTimer.m_bActive:
                CEventTimer.RemoveTimer(m_hTimer)

        m_hTimer = CEventTimer.AddTimer(GSS_TIME_SERVER_CONNECT, self, CGameStageState.OnTimer)
        break

def EnterState(self, eState) -> None:

    # #ifdef NET_SERVER_SYNC  (preprocessor? i barely know her)

    CreateTimeOutTimer(eState)

    # #endif

    m_eState = eState

    if m_eState == GAME_STATE_CHAR_SERVER_CONNECT:
        CharServerConnectEnter()
    elif m_eState == GAME_STATE_CHAR_SERVER_LOGIN:
        CharServerLoginEnter()

def CharServerConnectEnter(self) -> None:
    # #ifdef NET_SERVER_SYNC

    pConData = GetDboGlobal().GetConnectData()
    pNet = GetDboGlobal().GetNetwork()

    sCharServerInfo: "SCharServerInfo" = None
    bExist = pConData.PopCharacterServer(sCharServerInfo)
    if bExist:
        pNet.Connect( sCharServerInfo.chServerIP, sCharServerInfo.wServerPort, pConData.sCharCon.hSocket, True, NETCLIENT_ENCODE_NONE)
    # #endif

def CharServerLoginEnter(self) -> None:
    pConData = GetDboGlobal().GetConnectData()
    pLobbyPacketGenerator = GetDboGlobal().GetLobbyPacketGenerator()
    pLobbyPacketGenerator.SendCharLogInReq(pConData.uiAccountId, pConData.sCharCon.chAuthKey, pConData.byLastServerFarmID)

def ExitState(self, eState) -> None:
    GetMsgBoxManager().DeleteNetConnectBox()

    m_fNotifyTime = 0.0
    m_bNotifyShow = False

    if m_hTimer.m_bActive:
        GetMsgBoxManager().DeleteNetConnectBox()

    match eState:
        case GAME_STATE_CHAR_SERVER_CONNECT:
            if m_hTimer.m_bActive:
                CEventTimer.RemoveTimer(m_hTimer)
        break

        case GAME_STATE_CHAR_SERVER_LOGIN:
            if m_hTimer.m_bActive:
                CEventTimer.RemoveTimer(m_hTimer)
        break


def UpdateServerConnect(self, fElapsed) -> None:
    m_fNotifyTime += fElapsed

    if not m_bNotifyShow:
        if m_fNotifyTime >= dDELAY_BEFORE_VISIBLE_MESSAGEBOX:
            m_bNotifyShow = True
            fRemainTime = (GSS_TIME_SERVER_CONNECT/1000) - dDELAY_BEFORE_VISIBLE_MESSAGEBOX
            GetAlarmManager().AlarmMessage( "DST_SERVER_CONNECTING", False, None, fRemainTime )
            #   CNtlPLEventGenerator::CinematicFadeIn(CINEMATIC_FADEINOUT_SCREEN_PANEL, 0.1f, 0, 0, 0, 0);
    elif m_fNotifyTime * 1000.0 >= GSS_TIME_SERVER_CONNECT:
        if GetMsgBoxManager().GetMsgBox("DST_LOBBY_NO_RELPY_SERVER"):
            return

        # When the waiting time (30 seconds) is over, clear the existing message box and jump the message box to end the game.
        GetMsgBoxManager().DeleteNetConnectBox()
        GetAlarmManager().AlarmMessage( "DST_LOBBY_NO_RELPY_SERVER" )

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventLobbyServerConnect:
        pEvent = SDboEventServerConnect( pMsg.pData )

        if pEvent.byConnectType == SERVER_CONNECT_TYPE_CONNENCT_SUCCESS:
            ChangeState(GAME_STATE_CHAR_SERVER_LOGIN)
