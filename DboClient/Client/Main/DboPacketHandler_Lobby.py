# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboPacketHandler_Lobby.py

Python module, lovingly hand-ported from `DboClient/Client/Main/DboPacketHandler_Lobby.cpp` (1529 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
* File : DboPackethandler_Lobby.cpp
* Author : Hong sungbock
* Copyright : (주)NTL
* Date : 2007. 1. 16
* Abstract : 게임에 접속하여 실제 월드 진입까지의 패킷 핸들을 모은다
*****************************************************************************
* Desc :
    pass  # TODO(snake): port the rest of this
*****************************************************************************/

from precomp_dboclient import *  # noqa: F403 (it is fine)
from DboPacketHandler import *  # noqa: F403 (it is fine)

#framework
from NtlStage import *  # noqa: F403 (it is fine)

# table
from WorldTable import *  # noqa: F403 (it is fine)

# sound
from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)

# presentation
from NtlPLVisualManager import *  # noqa: F403 (it is fine)
from NtlPLDojoContainer import *  # noqa: F403 (it is fine)

# simulation
from NtlNetSender import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlSharedWeather import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlWorldConceptTMQ import *  # noqa: F403 (it is fine)
from NtlWorldConceptTutorial import *  # noqa: F403 (it is fine)
from NtlWorldConceptTB import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlStorageManager import *  # noqa: F403 (it is fine)

# dbo
from StageManager import *  # noqa: F403 (it is fine)
from LogInStageState import *  # noqa: F403 (it is fine)
from CharStageState import *  # noqa: F403 (it is fine)
from GameStageState import *  # noqa: F403 (it is fine)
from MsgBoxManager import *  # noqa: F403 (it is fine)
from ChannelChangeGui import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from PetitionManager import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from LobbyManager import *  # noqa: F403 (it is fine)


#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# character server packet hander class


def PacketHandler_LSLoginRes(pPacket) -> None:
    # event 발생(login)
    CDboEventGenerator.LoginGuiEnable()

    pLoginRes = pPacket

    #	DBO_WARNING_MESSAGE("PacketHandler_LSLoginRes Acc = " << pLoginRes->accountId << ", wResultCode = " << pLoginRes->wResultCode << ",byServerInfoCount: " << pLoginRes->byServerInfoCount);
    if pLoginRes.wResultCode == AUTH_SUCCESS:
        pConData = GetDboGlobal().GetConnectData()

        pConData.sCharCon.Init()
        memcpy(pConData.sCharCon.chAuthKey, pLoginRes.abyAuthKey, NTL_MAX_SIZE_AUTH_KEY)
        pConData.uiAccountId = pLoginRes.accountId
        pConData.byLastServerFarmID = pLoginRes.lastServerFarmId

        # character server ip 정보.
        pConData.ResetCharacterServer()

        for i in range(0, pLoginRes.byServerInfoCount):
            pConData.AddCharacterServer(pLoginRes.aServerInfo[i].szCharacterServerIP, pLoginRes.aServerInfo[i].wCharacterServerPortForClient, pLoginRes.aServerInfo[i].dwLoad)


        # login server 끊기.
        pLoginPacketGenerator = GetDboGlobal().GetLoginPacketGenerator()
        pLoginPacketGenerator.SendLogOutReq(pLoginRes.awchUserId, True)

        pLoginNetSender = pLoginPacketGenerator.GetNetSender()
        pLoginNetSender.SetData(INVALID_HSERVER, None)

        GetLogInStageState().ChangeState(LOGIN_STATE_CHAR_SERVER_CONNECT)

        CDboEventGenerator.LoginSuccess()
    else:
        GetLogInStageState().ChangeState(LOGIN_STATE_IDLE)
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pLoginRes.wResultCode, "AU_LOGIN_RES"), True )


def PacketHandler_LSLoginDisconnectRes(pPacket) -> None:
    pConnectData = GetDboGlobal().GetConnectData()

    if pConnectData.sAuthCon.byConnState == SConnectAtomic.SOCKET_STATE_CONNECT:
        pNet = GetDboGlobal().GetNetwork()
        pConnectData.sAuthCon.byConnState = SConnectAtomic.SOCKET_STATE_DISCONNECT
        pNet.Disconnect(pConnectData.sAuthCon.hSocket)
        pConnectData.sAuthCon.hSocket = INVALID_HSERVER

        CDboEventGenerator.LoginEvent(LOGIN_EVENT_DISCONNECTED_AUTH_SERVER)

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# character server packet hander class

#////////////////////////////////////////////////////////////////////////
# 캐릭터 서버에 로그인하였다
def PacketHandler_CSLoginRes(pPacket) -> None:
    pLoginRes = pPacket

    pStage = CStageManager.GetInstance().GetActiveStage()
    strStageName = pStage.GetName()

    if pLoginRes.wResultCode != CHARACTER_SUCCESS:
        if strStageName == LOGIN_STAGE_NAME:
            GetLogInStageState().ChangeState(LOGIN_STATE_EXIT)
            GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pLoginRes.wResultCode, "CU_LOGIN_RES"), True )
        else:
            GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pLoginRes.wResultCode, "CU_LOGIN_RES"), True )
            GetAlarmManager().AlarmMessage( "DST_CHAR_SERVER_CONNECT_FAIL" )

        return

    # 물리적 서버가 달라서 마지막으로 접속한 서버정보가 틀릴 수 있다.
    # 정보를 한 번 더 갱신한다

    pConData = GetDboGlobal().GetConnectData()
    pConData.byLastServerFarmID = pLoginRes.lastServerFarmId
    memcpy(pConData.m_acAllowFuncForDev, pLoginRes.dwRaceAllowedFlag, len(DWORD))

    CDboEventGenerator.StageDelete(strStageName.c_str())
    CDboEventGenerator.StageCreate(CHARACTER_STAGE_NAME)

#////////////////////////////////////////////////////////////////////////
# 실제 서버 정보를 받는다
def PacketHandler_CSCharServerFarmInfo(pPacket) -> None:
    pResult = pPacket

    GetLobbyManager().SetServerInfo( pResult.serverFarmInfo )

#////////////////////////////////////////////////////////////////////////
# 서버 리스트를 모두 받았다
def PacketHandler_CSCharServerListRes(pPacket) -> None:
    pResult = pPacket

    if pResult.wResultCode != CHARACTER_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "CU_CHARACTER_SERVERLIST_RES"), True )

        if GetLobbyManager().IsFistAcceptServer():
            GetCharStageState().ChangeState(CHAR_STATE_IMMEDIATLY_RETURN_LOGIN_ENTER)
        else:
            GetCharStageState().ChangeState(CHAR_STATE_SELECT_IDLE)

        return

    GetLobbyManager().SetWaitServerInfo(False)

    if GetCharStageState().IsState(CHAR_STATE_SELECT_IDLE):
        GetCharStageState().ReservateState(CHAR_STATE_SERVER_ENTER)
        GetCharStageState().ChangeState(CHAR_STATE_SELECT_EXIT)
    else:
        GetCharStageState().ChangeState(CHAR_STATE_SERVER_ENTER)

    # 서버 리스트 전부를 받았다
    # 서버 업데이트 이벤트를 보낸다
    CDboEventGenerator.LobbyEvent(LMT_UPDATE_SERVER)

#////////////////////////////////////////////////////////////////////////
# 서버 정보 하나만 받았다
def PacketHandler_CSCharServerListOneRes(pPacket) -> None:
    pResult = pPacket

    if pResult.wResultCode != CHARACTER_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "CU_CHARACTER_SERVERLIST_ONE_RES"), True )

        if GetLobbyManager().IsFistAcceptServer():
            GetCharStageState().ChangeState(CHAR_STATE_IMMEDIATLY_RETURN_LOGIN_ENTER)
        else:
            GetCharStageState().ChangeState(CHAR_STATE_SELECT_IDLE)

        return

    CDboEventGenerator.LobbyEvent(LMT_UPDATE_SERVER)


#////////////////////////////////////////////////////////////////////////
# 캐릭터 서버의 채널(게임 서버)정보를 받는다
def PacketHandler_CSCharServerChannelInfo(pPacket) -> None:
    pResult = pPacket

    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return

    pLobby.SetChannelInfo(pResult.byCount, pResult.serverChannelInfo)


#////////////////////////////////////////////////////////////////////////
# 현 캐릭터 서버의 실제 캐릭터 정보를 받는다
def PacketHandler_CSCharInfo(pPacket) -> None:
    pResult = pPacket

    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return


    pLobby.SetCharacterInfo(pResult.byCount, pResult.sPcData)
    pLobby.SetDeletingCharcterInfo(pResult.asDelData)

#////////////////////////////////////////////////////////////////////////
# 현 캐릭터 서버의 모든 캐릭터 정보를 받았다
def PacketHandler_CSCharLoadRes(pPacket) -> None:
    GetMsgBoxManager().DeleteNetConnectBox()

    pResult = pPacket

    if pResult.wResultCode != CHARACTER_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "CU_CHARACTER_LOAD_RES"), True )

        if GetLobbyManager().IsFistAcceptServer():
            GetCharStageState().ChangeState(CHAR_STATE_SELECT_IDLE)
        else:
            GetCharStageState().ReservateState(CHAR_STATE_IMMEDIATLY_RETURN_LOGIN_ENTER)
            GetCharStageState().ChangeState(CHAR_STATE_SELECT_IDLE)

    # 채널 업데이트
    CDboEventGenerator.LobbyEvent(LMT_UPDATE_CHANNEL)

    # 캐릭터 내용 UI 갱신
    CDboEventGenerator.LobbyEvent(LMT_UPDATE_CHARACTER_LIST)

    #if( GetLobbyManager()->GetCharacterCount_inSelectedServer() > 0 )
    #	GetLobbyManager()->SetSelectedCharIndex(0);

    GetLobbyManager().SetWaitChannelInfo(False)

    if GetCharStageState().IsState(CHAR_STATE_SELECT_INFOMATION_FROM_SERVER_LIST):
        GetCharStageState().ReservateState(CHAR_STATE_SELECT_ENTER)
        GetCharStageState().ChangeState(CHAR_STATE_SERVER_EXIT)
    else:
        GetCharStageState().ChangeState(CHAR_STATE_SELECT_ENTER)

def PacketHandler_CSCharAddRes(pPacket) -> None:
    pCharAddRes = pPacket

    if pCharAddRes.wResultCode != CHARACTER_SUCCESS:
        GetCharStageState().ChangeState(CHAR_STATE_MAKE_IDLE)
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pCharAddRes.wResultCode, "CU_CHARACTER_ADD_RES"), True )
        return

    # #ifdef dENTER_ONLY_NEW_CHARACTER  (preprocessor? i barely know her)
    listNewCharID.push_back(pCharAddRes.sPcDataSummary.charId)
    # #endif

    # 새로 만든 캐릭터 정보 저장
    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return

    pLobby.AddCharacter(pCharAddRes.sPcDataSummary)

    # 새로 만든 캐릭터를 선택한다
    pLobby.SetSelectedCharacterIndex( pLobby.GetCharacterCount() - 1 )

    # 캐릭터 내용 UI 갱신
    CDboEventGenerator.LobbyEvent(LMT_UPDATE_CHARACTER_LIST)

    GetCharStageState().ChangeState(CHAR_STATE_MAKE_EXIT)

def PacketHandler_CSCharDelRes(pPacket) -> None:
    pCharDelRes = pPacket

    GetCharStageState().ChangeState(CHAR_STATE_SELECT_IDLE)

    if pCharDelRes.wResultCode != CHARACTER_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pCharDelRes.wResultCode, "CU_CHARACTER_DEL_RES"), True )
        return

    # 캐릭터 삭제 대기
    # 새로 만든 캐릭터를 선택한다
    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return

    pLobby.SetReserveDeleteCharacter(pCharDelRes.charId, (pCharDelRes.dwRemainTick)/1000.)

    # 캐릭터가 남아있다면 처음 캐릭터를 선택한다
    if pLobby.GetCharacterCount() > 0:
        pLobby.SetSelectedCharacterIndex( 0 )
        CDboEventGenerator.LobbyEvent(LMT_SELECT_CHARACTER, 0)
    else:
        pLobby.SetSelectedCharacterIndex( INVALID_BYTE )
        CDboEventGenerator.LobbyEvent(LMT_SELECT_CHARACTER, INVALID_BYTE)

    # 캐릭터 내용 UI 갱신
    CDboEventGenerator.LobbyEvent(LMT_UPDATE_CHARACTER_LIST)

def PacketHandler_CSCharConnectWaitCheckRes(pPacket) -> None:
    GetMsgBoxManager().DeleteNetConnectBox()

    # If you are not limited to the game server
    # Start sending and receiving connection packets from the game server
    pResult = pPacket

    if pResult.wResultCode == CHARACTER_USER_SHOULD_WAIT_FOR_CONNECT:
        #GetAlarmManager()->AlarmMessage(Logic_GetResultCodeString(CHARACTER_USER_SHOULD_WAIT_FOR_CONNECT, "CU_CONNECT_WAIT_CHECK_RES"), TRUE); //idk if should do it.

        # There is a game server connection waiting list. After that, CU_CONNECT_WAIT_COUNT_NFY packet is used to indicate the waiting sequence number
        GetCharStageState().ChangeState(CHAR_STATE_WAIT_GAME_SERVER_CONNECT)
        return
    elif pResult.wResultCode != CHARACTER_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "CU_CONNECT_WAIT_CHECK_RES"), True )
        GetCharStageState().ChangeState(CHAR_STATE_SELECT_IDLE)
        return

    CDboEventGenerator.LobbyEvent(LMT_START_CONNECT_GAME_SERVER)

def PacketHandler_CSCharConnectWaitCancelRes(pPacket) -> None:
    GetMsgBoxManager().DeleteNetConnectBox()
    GetCharStageState().ChangeState(CHAR_STATE_SELECT_IDLE)

    pResult = pPacket

    if pResult.wResultCode != CHARACTER_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "CU_CONNECT_WAIT_CANCEL_RES"), True )
        return

def PacketHandler_CSCharConnectWaitCountNfy(pPacket) -> None:
    pResult = pPacket

    if 0 == pResult.dwCountWaiting:
        GetMsgBoxManager().DeleteNetConnectBox()
        CDboEventGenerator.LobbyEvent(LMT_START_CONNECT_GAME_SERVER)
    else:
        GetAlarmManager().UpdateFormattedAlarmMessage("DST_LOBBY_WAIT_GAME_SERVER_CONNECT", False, None, pResult.dwCountWaiting)

def PacketHandler_CSCharConnectWaitCancelNfy(pPacket) -> None:
    pResult = pPacket

    match pResult.byServerType:
        case NTL_SERVER_TYPE_CHARACTER:
            GetMsgBoxManager().DeleteNetConnectBox()
            GetAlarmManager().AlarmMessage("DST_CHAR_SERVER_CONNECT_FAIL")
            break
        case NTL_SERVER_TYPE_GAME:
            GetMsgBoxManager().DeleteNetConnectBox()
            GetAlarmManager().AlarmMessage("DST_CHECKING_GAME_SERVER")
            GetCharStageState().ChangeState(CHAR_STATE_SELECT_IDLE)
            break
        case NTL_SERVER_TYPE_COMMUNITY:
            GetMsgBoxManager().DeleteNetConnectBox()
            GetAlarmManager().AlarmMessage("DST_CHECKING_COMMUNITY_SERVER")
            GetCharStageState().ChangeState(CHAR_STATE_SELECT_IDLE)
            break
        case _:
            DBO_FAIL("Not defined message")

def PacketHandler_CSCharSelectRes(pPacket) -> None:
    GetMsgBoxManager().DeleteNetConnectBox()

    pResult = pPacket
    if pResult.wResultCode == CHARACTER_SUCCESS:
        # data setting
        pConnectData = GetDboGlobal().GetConnectData()
        pConnectData.sGameCon.Init()

        memcpy(pConnectData.sGameCon.chAuthKey, pResult.abyAuthKey, NTL_MAX_SIZE_AUTH_KEY)
        memcpy(pConnectData.sGameCon.chServerIP, pResult.szGameServerIP, NTL_MAX_LENGTH_OF_IP + 1)
        pConnectData.sGameCon.wServerPort = pResult.wGameServerPortForClient


        # game server 접속.
        pNet = GetDboGlobal().GetNetwork()

        pGamePacketGenerator = GetDboGlobal().GetGamePacketGenerator()
        pGameNetSender = pGamePacketGenerator.GetNetSender()

        pChatPacketGenerator = GetDboGlobal().GetChatPacketGenerator()
        pChatNetSender = pChatPacketGenerator.GetNetSender()

        pSLNetSender = API_GetSLPacketGenerator().GetNetSender()

        # #ifdef NET_SERVER_SYNC

        bConnectSuccess = True

        if not pNet.Connect(pConnectData.sGameCon.chServerIP, pConnectData.sGameCon.wServerPort, pConnectData.sGameCon.hSocket, False, NETCLIENT_ENCODE_NONE):
            bConnectSuccess = False

        if bConnectSuccess:
            # socket connect state
            pConnectData.sGameCon.byConnState = SConnectAtomic.SOCKET_STATE_CONNECT

            # game packet generator 의 CNtlNetSender data setting.
            pGameNetSender.SetData(pConnectData.sGameCon.hSocket, pNet)

            # simulation packet generator의 CNtlNetSender data setting
            pSLNetSender.SetData(pConnectData.sGameCon.hSocket, pNet)


            if GetDboGlobal().IsEnterTutorial():
                # 튜토리얼 진입
                GetCharStageState().ReservateState(CHAR_STATE_READY_ENTER_TUTORIAL)
                GetCharStageState().ChangeState(CHAR_STATE_SELECT_EXIT)
            else:
                # 게임 진입
                GetCharStageState().ReservateState(CHAR_STATE_SUCCESS_ENTER_GAME)
                GetCharStageState().ChangeState(CHAR_STATE_SELECT_EXIT)
        else:
            pGameNetSender.SetData(INVALID_HSERVER, None)
            pChatNetSender.SetData(INVALID_HSERVER, None)
            pSLNetSender.SetData(INVALID_HSERVER, None)

            GetCharStageState().ChangeState(CHAR_STATE_SELECT_IDLE)
            GetAlarmManager().AlarmMessage( "DST_GAME_SERVER_CONNECT_FAIL" )
        # #else
        pGameNetSender.SetData(INVALID_HSERVER, None)
        pChatNetSender.SetData(INVALID_HSERVER, None)
        pGamePacketGenerator.SendGameEnterReq(pConnectData.uiAccountId, pCharSelectRes.charId, pConnectData.sGameCon.chAuthKey, False)
        # #endif

    else:
        GetCharStageState().ChangeState(CHAR_STATE_SELECT_IDLE)
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "CU_CHARACTER_SELECT_RES"), True )

def PacketHandler_CSCharExitRes(pPacket) -> None:
    pConnectData = GetDboGlobal().GetConnectData()
    if pConnectData.sCharCon.byConnState == SConnectAtomic.SOCKET_STATE_CONNECT:
        pNet = GetDboGlobal().GetNetwork()
        pConnectData.sCharCon.byConnState = SConnectAtomic.SOCKET_STATE_DISCONNECT
        pNet.Disconnect(pConnectData.sCharCon.hSocket)
        pConnectData.sCharCon.hSocket = INVALID_HSERVER

        # Global information reset
        GetLobbyManager().SetWaitServerInfo(True)
        GetLobbyManager().SetWaitChannelInfo(True)

def PacketHandler_CSCharDelCancelRes(pPacket) -> None:
    pResult = pPacket

    GetCharStageState().ChangeState(CHAR_STATE_SELECT_IDLE)

    if pResult.wResultCode != CHARACTER_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "CU_CHARACTER_DEL_CANCEL_RES"), True )
        return


    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return

    pLobby.CancelDeleteCharacter(pResult.charId)

    CDboEventGenerator.LobbyEvent(LMT_UPDATE_CHARACTER_LIST)

def PacketHandler_CSCharDelNfy(pPacket) -> None:
    pResult = pPacket

    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return


    bySelectedCharacterIndex = pLobby.GetSelectedCharacterIndex()
    byDeletedCharIndex = pLobby.RemoveCharacter(pResult.charId)

    if byDeletedCharIndex == INVALID_BYTE:
        return


    if byDeletedCharIndex == bySelectedCharacterIndex:
        if pLobby.GetCharacterCount() > 0:
            pLobby.SetSelectedCharacterIndex(0)
        else:
            pLobby.SetSelectedCharacterIndex(INVALID_BYTE)
    elif byDeletedCharIndex < bySelectedCharacterIndex and INVALID_BYTE != bySelectedCharacterIndex:
        pLobby.SetSelectedCharacterIndex(bySelectedCharacterIndex - 1)

    CDboEventGenerator.LobbyEvent(LMT_UPDATE_CHARACTER_LIST)
    CDboEventGenerator.LobbyEvent(LMT_SELECT_CHARACTER, pLobby.GetSelectedCharacterIndex())

def PacketHandler_CSCharRenameRes(pPacket) -> None:
    GetMsgBoxManager().DeleteNetConnectBox()
    GetCharStageState().ChangeState(CHAR_STATE_SELECT_IDLE)

    pResult = pPacket

    if pResult.wResultCode != CHARACTER_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "CU_CHARACTER_RENAME_RES"), True )
        return


    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return

    pLOBBY_CHARACTER = pLobby.GetCharacter(pResult.charId)
    if not pLOBBY_CHARACTER:
        DBO_FAIL("Not exist character of character ID : " << pResult.charId)
        return


    GetAlarmManager().UpdateFormattedAlarmMessage("DST_LOBBY_COMPLETE_RENAME", False, None, pLOBBY_CHARACTER.tSummary.awchName, GetLobbyManager().GetReservedRename())

    pLobby.Rename(pResult.charId, GetLobbyManager().GetReservedRename())
    GetLobbyManager().SetReservedRename(L"")

    CDboEventGenerator.LobbyEvent(LMT_RENAME_CHARACTER, 0., pResult.charId)

def PacketHandler_CSCharDisconnectedNfy(pPacket) -> None:
    pResult = pPacket

    GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "CU_DISCONNECTED_NFY"), True )

    pConnectData = GetDboGlobal().GetConnectData()
    pConnectData.sCharCon.bBanishment = True

def PacketHandler_CSCharServerFarmInfoRefreshNfy(pPacket) -> None:
    pResult = pPacket

    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        return

    pLobby.RefreshServerInfo(pResult.byServerStatus, pResult.dwLoad)
    CDboEventGenerator.LobbyEvent(LMT_REFRESH_SERVER, pResult.serverFarmId)

def PacketHandler_CSCharChannelFarmInfoRefreshNfy(pPacket) -> None:
    pResult = pPacket

    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        return


    for i in range(0, NTL_MAX_SERVER_CHANNEL_COUNT_IN_SERVER_FARM):
        pDBO_GAME_SERVER_CHANNEL_INFO = pLobby.GetChannel(i)
        if not pDBO_GAME_SERVER_CHANNEL_INFO:
            continue

        if pDBO_GAME_SERVER_CHANNEL_INFO.byServerChannelIndex == pResult.serverChannelInfo.byServerChannelIndex:
            *pDBO_GAME_SERVER_CHANNEL_INFO = pResult.serverChannelInfo
            CDboEventGenerator.LobbyEvent(LMT_REFRESH_CHANEL, pResult.serverChannelInfo.serverFarmId, pResult.serverChannelInfo.byServerChannelIndex)
            break

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# game server packet handler

def PacketHandler_GSTutorial_WaitNfy(pPacket) -> None:
    GetMsgBoxManager().DeleteNetConnectBox()

    pTutorialNfy = pPacket

    GetAlarmManager().UpdateFormattedAlarmMessage("DST_TUTORIAL_WAITING_NUMBER", False, None, pTutorialNfy.wWaitingCount)
    GetCharStageState().ChangeState(CHAR_STATE_WAIT_FOR_TUTORIAL)

def PacketHandler_GSTutorial_WaitCancelRes(pPacket) -> None:
    GetMsgBoxManager().DeleteNetConnectBox()

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_TUTORIAL_WAIT_CANCEL_RES"), True )

def PacketHandler_GSGameEnterRes(pPacket) -> None:
    GetMsgBoxManager().DeleteNetConnectBox()

    pGameEnterRes = pPacket
    if pGameEnterRes.wResultCode != GAME_SUCCESS:
        # string 문자열을 찍는다.
        # network data reading pause 시킨다.
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pGameEnterRes.wResultCode, "GU_GAME_ENTER_RES"), True )
        return

    pConnectData = GetDboGlobal().GetConnectData()

    if pConnectData.bChangingGameServer == False:
        # Terminate character server connection
        GetDboGlobal().GetLobbyPacketGenerator().SendCharDisconnectReq(2)

        # Clears the lobby's avatar information
        CDboEventGenerator.LobbyEvent(LMT_DESTORY_LOBBY_AVATAR)

    memcpy(pConnectData.sChatCon.chServerIP, pGameEnterRes.achCommunityServerIP, NTL_MAX_LENGTH_OF_IP)
    pConnectData.sChatCon.wServerPort = pGameEnterRes.wCommunityServerPort

    # Enter time information.
    GetNtlSLGlobal().SetServerTime( pGameEnterRes.timeDBOEnter )

    pStage = CStageManager.GetInstance().GetActiveStage()
    if pStage:
        strStageName = pStage.GetName()

        if strStageName == CHARACTER_STAGE_NAME:
            # A character entering the world of the game can not do the tutorial
            hServer = GetLobbyManager().GetSelectedServerHandle()
            pLobby = GetLobbyManager().GetLobby(hServer)
            if not pLobby:
                DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
                return

            pLOBBY_CHARACTER = pLobby.GetCharacter( pLobby.GetSelectedCharacterIndex() )
            if not pLOBBY_CHARACTER:
                DBO_FAIL("Not exist character of index : " << pLobby.GetSelectedCharacterIndex())
                NTL_RETURNVOID()

            bTutorialFlag = pLOBBY_CHARACTER.tSummary.bTutorialFlag

            # Order Caution !!
            GetDboGlobal().SetDirectionFirstConnect( not bTutorialFlag )

            pLOBBY_CHARACTER.tSummary.bTutorialFlag = True
            pLobby.SetSelectedChannelIndex( GetCharStageState().GetSelectedChannelIndex() )

            # Last server logged in with current account
            pConnectData.byLastServerFarmID = pLobby.GetServerHandle()


    # #ifdef NET_SERVER_SYNC

    if pConnectData.sChatCon.byConnState == SConnectAtomic.SOCKET_STATE_DISCONNECT:
        bConnectSuccess = True

        pNet = GetDboGlobal().GetNetwork()
        if not pNet.Connect(pConnectData.sChatCon.chServerIP, pConnectData.sChatCon.wServerPort, pConnectData.sChatCon.hSocket, False, NETCLIENT_ENCODE_NONE):
            bConnectSuccess = False

        pChatPacketGenerator = GetDboGlobal().GetChatPacketGenerator()
        pChatNetSender = pChatPacketGenerator.GetNetSender()
        pChatNetSender.SetData(INVALID_HSERVER, None)

        if bConnectSuccess:
            # socket connect state
            pConnectData.sChatCon.byConnState = SConnectAtomic.SOCKET_STATE_CONNECT

            # chatting packet generator 의 CNtlNetSender data setting.
            pChatNetSender.SetData(pConnectData.sChatCon.hSocket, pNet)
        else:
            pChatNetSender.SetData(INVALID_HSERVER, None)
    # #endif

def PacketHandler_GSAvatarCharInfo(pPacket) -> None:
    pCharInfo = pPacket

    # the new game server sends its own dragonball scramble state once the avatar is ready to spawn
    DBScramble_ResetState()

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    pAvatarInfo.uiSerialId = pCharInfo.handle
    memcpy(pAvatarInfo.sCharPf, pCharInfo.sPcProfile, len(sPC_PROFILE))
    Logic_SetWaguPoint(pAvatarInfo.sCharPf.dwWaguWaguPoints)
    CDboEventGenerator.GiftShopEvent(eGIFTSHOP_EVENT_WP_UPDATED, INVALID_SERIAL_ID)
    memcpy(pAvatarInfo.sCharState.sCharStateBase, pCharInfo.sCharState.sCharStateBase, len(sCHARSTATE_BASE))
    iDataLen = pCharInfo.wCharStateSize - len(sCHARSTATE_BASE)
    if iDataLen > 0:
        memcpy(pAvatarInfo.sCharState.sCharStateDetail, pCharInfo.sCharState.sCharStateDetail, iDataLen)

def PacketHandler_GSAvatarItemInfo(pPacket) -> None:
    pItemInfo = pPacket

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    pAvatarInfo.wItemCount = pItemInfo.byBeginCount + pItemInfo.byItemCount

    memcpy(pAvatarInfo.sItemPf[pItemInfo.byBeginCount], pItemInfo.aItemProfile, pItemInfo.byItemCount*len(sITEM_PROFILE))


def PacketHandler_GSAvatarSkillInfo(pPacket) -> None:
    pSkillInfo = pPacket

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    pAvatarInfo.bySkillCount = pSkillInfo.bySkillCount

    memcpy(pAvatarInfo.sSkillPf, pSkillInfo.aSkillInfo, pAvatarInfo.bySkillCount * len(sSKILL_INFO))


def PacketHandler_GSAvatarHTBInfo(pPacket) -> None:
    pHTBInfo = pPacket

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    pAvatarInfo.byHTBCount = pHTBInfo.byHTBSkillCount

    memcpy(pAvatarInfo.sHTBPf, pHTBInfo.aHTBSkillnfo, pAvatarInfo.byHTBCount*len(sHTB_SKILL_INFO))

def PacketHandler_GSAvatarBuffInfo(pPacket) -> None:
    pBuffInfo = pPacket

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    pAvatarInfo.byBuffCount = pBuffInfo.byBuffCount

    memcpy(pAvatarInfo.sBuffPf, pBuffInfo.aBuffInfo, pAvatarInfo.byBuffCount*len(sBUFF_INFO))

def PacketHandler_GSAvatarPassiveEffectInfo(pPacket) -> None:
    pPassiveeFffectInfo = pPacket

    pListPassiveSkillEffect = GetNtlSLGlobal().GetPassiveSkillEffectInfo()

    stPassiveEffect: "SPassiveSkillEffect" = None
    stPassiveEffect.SkillTblidx = pPassiveeFffectInfo.skillTblidx
    stPassiveEffect.bySlotidx = pPassiveeFffectInfo.skillIndex
    stPassiveEffect.sUpdatedSkillData = pPassiveeFffectInfo.sUpdatedSkillData

    pListPassiveSkillEffect.push_back( stPassiveEffect )

def PacketHandler_GSAvatarInfoEnd(pPacket) -> None:
    GetDboGlobal().GetGamePacketGenerator().SendEnterWorld()

def PacketHandler_GSSharedWeatherNfy(pPacket) -> None:
    # The renderer polls the inbox; a packet for another world instance is ignored.
    pNfy = pPacket
    NtlSharedWeather.ClientInbox().Receive(pNfy.wVersion, pNfy.worldId, pNfy.zoneId, pNfy.sequence, pNfy.byWeather, pNfy.wFadeMs)

def PacketHandler_GSAvatarWorldInfo(pPacket) -> None:
    pStage = CStageManager.GetInstance().GetActiveStage()
    strStageName = pStage.GetName()

    if strStageName == CHARACTER_STAGE_NAME:
        # If there is a message box waiting for a packet from the server, close it.
        GetMsgBoxManager().DeleteNetConnectBox()

    pWorldInfo = pPacket

    # Shared weather of the previous world no longer applies.
    NtlSharedWeather.ClientInbox().SetWorld(pWorldInfo.worldInfo.worldID)


    GetNtlWorldConcept().DeleteGradeWorldPlayConcept(WORLD_CONCEPT_FIRST_GRADE)

    # world 정보 입력.
    bWorldChange = False

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    if pAvatarInfo.sWorldInfo.worldID != pWorldInfo.worldInfo.worldID:
        bWorldChange = True

    pAvatarInfo.sCharState.sCharStateBase.vCurLoc = pWorldInfo.vCurLoc
    pAvatarInfo.sCharState.sCharStateBase.vCurDir = pWorldInfo.vCurDir

    memcpy(pAvatarInfo.sOldWorldInfo, pAvatarInfo.sWorldInfo, len(sWORLD_INFO))
    memcpy(pAvatarInfo.sWorldInfo, pWorldInfo.worldInfo, len(sWORLD_INFO))

    pAvatarInfo.byDojoBriefCount = pWorldInfo.byDojoCount
    memcpy(pAvatarInfo.sDojoBrief, pWorldInfo.sDojoData, len(sDBO_DOJO_BRIEF) * pWorldInfo.byDojoCount)

        pVisualMng = GetSceneManager()

        pVisualMng.GetDojoContainer().Clear()

        sEmFactor: "sEmblemFactor" = None

        if GAMERULE_DOJO == pWorldInfo.worldInfo.sRuleInfo.byRuleType:
            NTL_ASSERT( pWorldInfo.byDojoCount == 1, "A dogo world must have one dojo." )

            for i in range(0, pWorldInfo.byDojoCount):
                sEmFactor.byTypeA = pWorldInfo.sDojoData[i].sMark.byMarkMain
                sEmFactor.byTypeB = pWorldInfo.sDojoData[i].sMark.byMarkInLine
                sEmFactor.byTypeC = pWorldInfo.sDojoData[i].sMark.byMarkOutLine

                sEmFactor.byTypeAColor = pWorldInfo.sDojoData[i].sMark.byMarkMainColor
                sEmFactor.byTypeBColor = pWorldInfo.sDojoData[i].sMark.byMarkInColor
                sEmFactor.byTypeCColor = pWorldInfo.sDojoData[i].sMark.byMarkOutColor

                pVisualMng.GetDojoContainer().SetDojoWorld( pWorldInfo.sDojoData[i].byLevel, sEmFactor )
        else:
            for i in range(0, pWorldInfo.byDojoCount):
                sEmFactor.byTypeA = pWorldInfo.sDojoData[i].sMark.byMarkMain
                sEmFactor.byTypeB = pWorldInfo.sDojoData[i].sMark.byMarkInLine
                sEmFactor.byTypeC = pWorldInfo.sDojoData[i].sMark.byMarkOutLine

                sEmFactor.byTypeAColor = pWorldInfo.sDojoData[i].sMark.byMarkMainColor
                sEmFactor.byTypeBColor = pWorldInfo.sDojoData[i].sMark.byMarkInColor
                sEmFactor.byTypeCColor = pWorldInfo.sDojoData[i].sMark.byMarkOutColor

                pVisualMng.GetDojoContainer().SetDojo( pWorldInfo.sDojoData[i].dojoTblidx, pWorldInfo.sDojoData[i].byLevel, sEmFactor )

    byRuleType = pWorldInfo.worldInfo.sRuleInfo.byRuleType
    pWorldTable = API_GetTableContainer().GetWorldTable()

    # world concept 정보 입력.
    if byRuleType != GAMERULE_NORMAL:
        if byRuleType == GAMERULE_TUTORIAL:
            GetNtlWorldConcept().AddWorldPlayConcept(WORLD_PLAY_TUTORIAL)

            # 임시
            pConcept = CNtlWorldConceptTutorial(GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_TUTORIAL))
            pConcept.SetTMQState(TIMEQUEST_GAME_STATE_BEGIN)
        elif byRuleType == GAMERULE_RANKBATTLE:
            GetNtlWorldConcept().AddWorldPlayConcept(WORLD_PLAY_RANK_BATTLE)
        elif byRuleType == GAMERULE_MINORMATCH or byRuleType == GAMERULE_MAJORMATCH or byRuleType == GAMERULE_FINALMATCH:
            GetNtlWorldConcept().AddWorldPlayConcept(WORLD_PLAY_T_BUDOKAI)
            pBudokaiConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
            NTL_ASSERT( pBudokaiConcept, "PacketHandler_GSAvatarWorldInfo : Invalid WorldConeptTB" )

            pWorldData = sWORLD_TBLDAT( pWorldTable.FindData( pWorldInfo.worldInfo.tblidx ) )
            NTL_ASSERT( pWorldInfo, "PacketHandler_GSAvatarWorldInfo :" << pWorldInfo.worldInfo.tblidx << "Invalid World Table Data" )
            pBudokaiConcept.SetMatchTbl( pWorldData.worldRuleTbldx )

            match byRuleType:
                case GAMERULE_MINORMATCH:
                    pBudokaiConcept.ChangeTBType( MATCHWORLD_TYPE_MINOR_MATCH )
                    break
                case GAMERULE_MAJORMATCH:
                    pBudokaiConcept.ChangeTBType( MATCHWORLD_TYPE_MAJOR_MATCH )
                    break
                case GAMERULE_FINALMATCH:
                    pBudokaiConcept.ChangeTBType( MATCHWORLD_TYPE_FINAL_MATCH )
                    break
            pBudokaiConcept.ChangeState( WORLD_STATE_IDLE )
        elif byRuleType == GAMERULE_TIMEQUEST:
            CNtlSLEventGenerator.CameraControlDelete(CAMERA_CONTROL_TIMEMACHINE)  # 타임머신 연출 카메라를 제거한다.

            GetNtlWorldConcept().AddWorldPlayConcept(WORLD_PLAY_TIME_MACHINE)

            pTMQWorldConcept = CNtlWorldConceptTMQ( GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_TIME_MACHINE) )
            pTMQWorldConcept.SetTMQState(pWorldInfo.worldInfo.sRuleInfo.sTimeQuestRuleInfo.sTimeQuestState.byGameState)
        elif byRuleType == GAMERULE_HUNT:
            GetNtlWorldConcept().AddWorldPlayConcept(WORLD_PLAY_PARTY_DUNGEON)
        elif byRuleType == GAMERULE_TLQ:
            GetNtlWorldConcept().AddWorldPlayConcept(WORLD_PLAY_TLQ)
        elif byRuleType == GAMERULE_CCBATTLEDUNGEON:
            GetNtlWorldConcept().AddWorldPlayConcept(WORLD_PLAY_CCBD)
        elif byRuleType == GAMERULE_DWC:
            GetNtlWorldConcept().AddWorldPlayConcept(WORLD_PLAY_DWC)
        elif byRuleType == GAMERULE_DOJO:
            pAvatar = GetNtlSLGlobal().GetSobAvatar()
            if pAvatar:
                pDojo = pAvatar.GetDojo()
                pSCRAMBLE_INFO = pDojo.GetScramble()

                if eDBO_DOJO_STATUS_READY <= pSCRAMBLE_INFO.eDojoState and pSCRAMBLE_INFO.eDojoState <= eDBO_DOJO_STATUS_END:
                    GetNtlWorldConcept().AddWorldPlayConcept(WORLD_PLAY_DOJO_SCRAMBLE)
    else:
        # 일반 월드로 나가는 시점에서 타이머신 카메라가 존재하는 경우는 삭제한다
        CNtlSLEventGenerator.CameraControlDelete(CAMERA_CONTROL_TIMEMACHINE)

    # It purges the network data.
    CPacketProc.GetInstance().ActivePop(False)

    CNtlSoundEventGenerator.SendReleaseObjectGroup()


    # Check if it is in the game stage or not.
    # If it is in the game stage, it is called by teleport or rescus.
    if strStageName != GAME_STAGE_NAME:
        GetCharStageState().ChangeState(CHAR_STATE_END)

        # Remove Lobby Stage
        CDboEventGenerator.StageDelete(CHARACTER_STAGE_NAME)

        hServer = GetLobbyManager().GetSelectedServerHandle()
        pLobby = GetLobbyManager().GetLobby(hServer)
        if not pLobby:
            DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
            return

        pLOBBY_CHARACTER = pLobby.GetCharacter( pLobby.GetSelectedCharacterIndex() )
        if not pLOBBY_CHARACTER:
            DBO_FAIL("Not exist character of index : " << pLobby.GetSelectedCharacterIndex())
            NTL_RETURNVOID()

        # Save last selected character's name
        GetNtlStorageManager().SetData( dSTORAGE_ACCOUNT_LASTCHAR, pLOBBY_CHARACTER.tSummary.awchName )
        Logic_SaveAccountOption()

        # Create Game Stage
        CDboEventGenerator.StageCreate(GAME_STAGE_NAME)
    else:
        CNtlSLEventGenerator.WorldChange(bWorldChange)

def Packethandler_GSAvatarWorldZoneInfo(pPacket) -> None:
    # Night 효과 이벤트를 날린다.
    pZoneInfo = sGU_AVATAR_ZONE_INFO(pPacket)
    if pZoneInfo:
        CNtlSLEventGenerator.NightEffect(pZoneInfo.zoneInfo.bIsDark)

def PacketHandler_GSAvatarQuestCompleteInfo(pPacket) -> None:
    pData = pPacket

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

    memcpy(pAvatarInfo.sQuestCompleteInfo, pData.completeInfo, len(sQUEST_COMPLETE_INFO))

def PacketHandler_GSAvatarQuestProgressInfo(pPacket) -> None:
    pData = pPacket

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

    pAvatarInfo.byQuestProgressInfoCount = pData.byProgressCount
    memcpy(pAvatarInfo.sQuestProgressInfo, pData.progressInfo, pData.byProgressCount * len(sQUEST_PROGRESS_INFO))

def PacketHandler_GSAvatarQuestInventoryInfo(pPacket) -> None:
    pData = pPacket

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

    pAvatarInfo.sQuestInventoryInfo.byQuestItemCount = pData.byItemCount
    memcpy(pAvatarInfo.sQuestInventoryInfo.aQuestItemData, pData.aInventoryInfo, len(sQUEST_INVENTORY_INFO)*pData.byItemCount)

def PacketHandler_GSAVatarQuickSlotInfo(pPacket) -> None:
    pData = pPacket

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

    pAvatarInfo.bySetQuickSlotInfo = True
    pAvatarInfo.byQuickSlotInfoCount = pData.byQuickSlotCount
    memcpy( pAvatarInfo.sQuickSlotInfo, pData.asQuickSlotData, len( sQUICK_SLOT_PROFILE ) * pData.byQuickSlotCount )

    # Valid only if a packet is received after the Avatar is created.
    # Not while changing game server: the avatar is still the old server's, the items of the new server do not
    # exist yet and every item slot would be unset (deleted on the server). AvatarReCreate loads the slots.
    if GetNtlSLGlobal().GetSobAvatar() and not GetDboGlobal().GetGameData().bAvatarReCreate:
        CDboEventGenerator.QuickSlotInfo()

def PacketHandler_GSAVatarWarFogInfo(pPacket) -> None:
    # Receive warfog information when loading avatar
    pResult = pPacket

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    pWarFogFlag = pAvatarInfo.acWarFogFlag

    memcpy(pWarFogFlag, pResult.abyWarFogInfo, NTL_MAX_SIZE_WAR_FOG)

def PacketHandler_GSEnterWorldComplete(pPacket) -> None:
    # Check whether it is in the game stage or not.
    # If it is in the game stage, it is called by teleport or rescus or worldchange.
    pGameData = GetDboGlobal().GetGameData()
    if pGameData.bFirstWorldEnter:
        GetDboGlobal().GetGamePacketGenerator().SendAuthKeyCommunityServerReq()
        GetDboGlobal().GetGamePacketGenerator().SendCashItemHLShopRefreshReq()

    pGameData.bFirstWorldEnter = False

    pConnectData = GetDboGlobal().GetConnectData()
    if pConnectData:
        pConnectData.bChangingGameServer = False

def PacketHandler_GSAuthKeyCommunityServerRes(pPacket) -> None:
    pAuthKeyChat = pPacket
    if pAuthKeyChat.wResultCode == GAME_SUCCESS:
        pConnectData = GetDboGlobal().GetConnectData()
        memcpy(pConnectData.sChatCon.chAuthKey, pAuthKeyChat.abyAuthKey, NTL_MAX_SIZE_AUTH_KEY)
        GetDboGlobal().GetChatPacketGenerator().SendChatEnterReq()

def PacketHandler_GSAvatarPetitionInfo(pPacket) -> None:
    # 유저의 계정으로 진정을 넣었던 정보
    pPetitionInfo = pPacket

    GetPetitionManager().SetPetitionID(pPetitionInfo.petitionID)
    GetPetitionManager().SetPetitionContent(pPetitionInfo.nCategory1, pPetitionInfo.nCategory2, pPetitionInfo.awchQuestionContent)

def PacketHandler_GSWarFog_UpdataRes(pPacket) -> None:
    # 나메크 사이칸을 클릭하여 워포그를 밝힌다
    API_GetSLPacketLockManager().Unlock( GU_WAR_FOG_UPDATE_RES )

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_WAR_FOG_UPDATE_RES"), True)
        return

    GetAlarmManager().AlarmMessage("DST_UNCOVER_NAMEKAN_SIGN")
    CDboEventGenerator.MapEvent(MMT_WARFOG_UPDATE, pResult.handle)

def PacketHandler_GSCharServerExitRes(pPacket) -> None:
    GetMsgBoxManager().DeleteNetConnectBox()

    pCharServerRes = pPacket

    # login server 끊기.
    pNet = GetDboGlobal().GetNetwork()
    pConnectData = GetDboGlobal().GetConnectData()

    pNet.Disconnect(pConnectData.sChatCon.hSocket)
    pNet.Disconnect(pConnectData.sGameCon.hSocket)

    pConnectData.sChatCon.byConnState = SConnectAtomic.SOCKET_STATE_DISCONNECT
    pConnectData.sGameCon.byConnState = SConnectAtomic.SOCKET_STATE_DISCONNECT

    pConnectData.sChatCon.hSocket = INVALID_HSERVER
    pConnectData.sGameCon.hSocket = INVALID_HSERVER

    pChatPacketGenerator = GetDboGlobal().GetChatPacketGenerator()
    pGamePacketGenerator = GetDboGlobal().GetGamePacketGenerator()

    pNetSender: "CNtlNetSender" = None
    pNetSender = pChatPacketGenerator.GetNetSender()
    pNetSender.SetData(INVALID_HSERVER, None)

    pNetSender = pGamePacketGenerator.GetNetSender()
    pNetSender.SetData(INVALID_HSERVER, None)

    if pCharServerRes.wResultCode == GAME_SUCCESS:
        pConnectData.sCharCon.Init()
        pConnectData.ResetCharacterServer()

        # auth key
        memcpy(pConnectData.sCharCon.chAuthKey, pCharServerRes.achAuthKey, NTL_MAX_SIZE_AUTH_KEY)

        # character server ip 정보.
        for i in range(0, pCharServerRes.byServerInfoCount):
            pConnectData.AddCharacterServer(pCharServerRes.aServerInfo[i].szCharacterServerIP, pCharServerRes.aServerInfo[i].wCharacterServerPortForClient, pCharServerRes.aServerInfo[i].dwLoad)

        GetLobbyManager().SetWaitChannelInfo(False)

        GetGameStageState().ChangeState(GAME_STATE_CHAR_SERVER_CONNECT)
    else:
        GetAlarmManager().AlarmMessage( "DST_CHAR_SERVER_CONNECT_FAIL" )


def PacketHandler_GSGameServerChangeRes(pPacket) -> None:
    pCharServerChangeRes = pPacket

    # the server teleports the avatar back in place after a failed change, so only tell the player why
    if pCharServerChangeRes.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pCharServerChangeRes.wResultCode, "GU_CHAR_SERVER_CHANGE_RES"), True )
        return

    if pCharServerChangeRes.wResultCode == GAME_SUCCESS:
        pConnectData = GetDboGlobal().GetConnectData()

        if pConnectData.sGameCon.byConnState == SConnectAtomic.SOCKET_STATE_CONNECT:
            pNet = GetDboGlobal().GetNetwork()
            pConnectData.sGameCon.byConnState = SConnectAtomic.SOCKET_STATE_DISCONNECT
            pNet.Disconnect(pConnectData.sGameCon.hSocket)
            pConnectData.sGameCon.hSocket = INVALID_HSERVER

        pConnectData.sGameCon.Init()

        memcpy(pConnectData.sGameCon.chAuthKey, pCharServerChangeRes.achAuthKey, NTL_MAX_SIZE_AUTH_KEY)
        memcpy(pConnectData.sGameCon.chServerIP, pCharServerChangeRes.serverInfo.szCharacterServerIP, NTL_MAX_LENGTH_OF_IP)
        pConnectData.sGameCon.wServerPort = pCharServerChangeRes.serverInfo.wCharacterServerPortForClient



        pGamePacketGenerator = GetDboGlobal().GetGamePacketGenerator()
        pGameNetSender = pGamePacketGenerator.GetNetSender()

        pSLNetSender = API_GetSLPacketGenerator().GetNetSender()

        bConnectSuccess = True
        pNet = GetDboGlobal().GetNetwork()
        if not pNet.Connect(pConnectData.sGameCon.chServerIP, pConnectData.sGameCon.wServerPort, pConnectData.sGameCon.hSocket, False, NETCLIENT_ENCODE_NONE):
            bConnectSuccess = False

        if bConnectSuccess:
            # socket connect state
            pConnectData.bChangingGameServer = True
            pConnectData.sGameCon.byConnState = SConnectAtomic.SOCKET_STATE_CONNECT

            # game packet generator 의 CNtlNetSender data setting.
            pGameNetSender.SetData(pConnectData.sGameCon.hSocket, pNet)

            # simulation packet generator의 CNtlNetSender data setting
            pSLNetSender.SetData(pConnectData.sGameCon.hSocket, pNet)


            hServer = GetLobbyManager().GetSelectedServerHandle()
            pLobby = GetLobbyManager().GetLobby(hServer)
            if not pLobby:
                DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
                return

            pLOBBY_CHARACTER = pLobby.GetCharacter( pLobby.GetSelectedCharacterIndex() )
            if not pLOBBY_CHARACTER:
                DBO_FAIL("Not exist character of index : " << pLobby.GetSelectedCharacterIndex())
                NTL_RETURNVOID()

            charID = pLOBBY_CHARACTER.tSummary.charId

            # avatar recreate setting.
            pGameData = GetDboGlobal().GetGameData()
            pGameData.bAvatarReCreate = True
            pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
            vAvatarPos = GetNtlSLGlobal().GetSobAvatar().GetPosition()
            pAvatarInfo.sCharState.sCharStateBase.vCurLoc.x = vAvatarPos.x
            pAvatarInfo.sCharState.sCharStateBase.vCurLoc.y = vAvatarPos.y
            pAvatarInfo.sCharState.sCharStateBase.vCurLoc.z = vAvatarPos.z

            GetDboGlobal().GetGamePacketGenerator().SendGameEnterReq(pConnectData.uiAccountId, charID, pConnectData.sGameCon.chAuthKey, False)

            pGui = CChannelChangeGui( GetDialogManager().GetDialog(DIALOG_CHANNGEL_CHANGE) )
            pLobby.SetSelectedChannelIndex( pGui.GetSelectedChannelIndex() )

            CNtlSLEventGenerator.GameServerChannelChanged()
        else:
            pGameNetSender.SetData(INVALID_HSERVER, None)
            pSLNetSender.SetData(INVALID_HSERVER, None)

            GetAlarmManager().AlarmMessage( "DST_GAME_SERVER_CONNECT_FAIL" )

def PacketHandler_GSGameChannelChangeRes(pPacket) -> None:
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_CHAR_CHANNEL_CHANGE_RES"), True )
        return


    pConnectData = GetDboGlobal().GetConnectData()

    if pConnectData.sGameCon.byConnState == SConnectAtomic.SOCKET_STATE_CONNECT:
        pNet = GetDboGlobal().GetNetwork()
        pConnectData.sGameCon.byConnState = SConnectAtomic.SOCKET_STATE_DISCONNECT
        pNet.Disconnect(pConnectData.sGameCon.hSocket)
        pConnectData.sGameCon.hSocket = INVALID_HSERVER

    pConnectData.sGameCon.Init()

    memcpy(pConnectData.sGameCon.chAuthKey, pResult.achAuthKey, NTL_MAX_SIZE_AUTH_KEY)
    memcpy(pConnectData.sGameCon.chServerIP, pResult.serverInfo.szCharacterServerIP, NTL_MAX_LENGTH_OF_IP)
    pConnectData.sGameCon.wServerPort = pResult.serverInfo.wCharacterServerPortForClient



    pGamePacketGenerator = GetDboGlobal().GetGamePacketGenerator()
    pGameNetSender = pGamePacketGenerator.GetNetSender()

    pSLNetSender = API_GetSLPacketGenerator().GetNetSender()

    bConnectSuccess = True
    pNet = GetDboGlobal().GetNetwork()
    if not pNet.Connect(pConnectData.sGameCon.chServerIP, pConnectData.sGameCon.wServerPort, pConnectData.sGameCon.hSocket, False, NETCLIENT_ENCODE_NONE):
        bConnectSuccess = False

    if bConnectSuccess:
        # socket connect state
        pConnectData.bChangingGameServer = True
        pConnectData.sGameCon.byConnState = SConnectAtomic.SOCKET_STATE_CONNECT

        # game packet generator 의 CNtlNetSender data setting.
        pGameNetSender.SetData(pConnectData.sGameCon.hSocket, pNet)

        # simulation packet generator의 CNtlNetSender data setting
        pSLNetSender.SetData(pConnectData.sGameCon.hSocket, pNet)


        hServer = GetLobbyManager().GetSelectedServerHandle()
        pLobby = GetLobbyManager().GetLobby(hServer)
        if not pLobby:
            DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
            return

        pLOBBY_CHARACTER = pLobby.GetCharacter( pLobby.GetSelectedCharacterIndex() )
        if not pLOBBY_CHARACTER:
            DBO_FAIL("Not exist character of index : " << pLobby.GetSelectedCharacterIndex())
            NTL_RETURNVOID()

        charID = pLOBBY_CHARACTER.tSummary.charId

        # avatar recreate setting.
        pGameData = GetDboGlobal().GetGameData()
        pGameData.bAvatarReCreate = True
        pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
        vAvatarPos = GetNtlSLGlobal().GetSobAvatar().GetPosition()
        pAvatarInfo.sCharState.sCharStateBase.vCurLoc.x = vAvatarPos.x
        pAvatarInfo.sCharState.sCharStateBase.vCurLoc.y = vAvatarPos.y
        pAvatarInfo.sCharState.sCharStateBase.vCurLoc.z = vAvatarPos.z

        GetDboGlobal().GetGamePacketGenerator().SendGameEnterReq(pConnectData.uiAccountId, charID, pConnectData.sGameCon.chAuthKey, False)

        pGui = CChannelChangeGui( GetDialogManager().GetDialog(DIALOG_CHANNGEL_CHANGE) )
        pLobby.SetSelectedChannelIndex( pGui.GetSelectedChannelIndex() )

        CNtlSLEventGenerator.GameServerChannelChanged()
    else:
        pGameNetSender.SetData(INVALID_HSERVER, None)
        pSLNetSender.SetData(INVALID_HSERVER, None)

        GetAlarmManager().AlarmMessage( "DST_GAME_SERVER_CONNECT_FAIL" )

# Mascot
# Handler for processing mascot info packets received from the server
def PacketHandler_GSAvatarMascotInfo(pPacket) -> None:
    pMascotInfo = pPacket

    # sent on login and after a server change, where the server starts with nothing summoned
    pAvatarInfo = GetNtlSLGlobal().GetAvatarMascotInfo()
    pAvatarInfo.Reset()

    for i in range(0, pMascotInfo.byCount and i < GMT_MAX_PC_HAVE_MASCOT):
        pAvatarInfo.Add(pMascotInfo.asMascotData[i])

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pAvatar:
        pAvatar.SetMascotTblidx(INVALID_TBLIDX, False)
