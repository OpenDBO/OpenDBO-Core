# -*- coding: utf-8 -*-
"""
DboClient/Client/Stage/CharStageState.py

Python module, lovingly hand-ported from `DboClient/Client/Stage/CharStageState.cpp` (798 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from CharStageState import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)

from DboGlobal import *  # noqa: F403 (it is fine)
from BackboardGui import *  # noqa: F403 (it is fine)
from CharCreateGui import *  # noqa: F403 (it is fine)
from CharSelectGui import *  # noqa: F403 (it is fine)
from ServerSelectGui import *  # noqa: F403 (it is fine)
from CharGuiGroup import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from MsgBoxManager import *  # noqa: F403 (it is fine)
from LobbyManager import *  # noqa: F403 (it is fine)


class Anonymous:  # namespace (namespaces are just classes if you squint)
    fAlphaElapedTime = .1f
    bTempAlphaTutorial = False

    dGAME_SERVER_CONNECT_TIME = dREMAIN_FOR_SERVER_REPLY - dDELAY_BEFORE_VISIBLE_MESSAGEBOX

    class eGUIAlphaChange(IntEnum):
        GUI_MIN_ALPHA = 10
        GUI_MAX_ALPHA = 255
        GUI_FADE_IN_TIME = 1  # FADE IN 시간(단위 : 초)
        GUI_FADE_OUT_TIME = 1  # FADE OUT 시간(단위 : 초)

CCharStageState* CCharStageState.m_pInstance = None

def CreateInstance(self) -> None:
    NTL_ASSERT(m_pInstance == None, "CCharStageState::CreateInstance, Already instance created")
    m_pInstance = NTL_NEW CCharStageState

def DestroyInstance(self) -> None:
    NTL_DELETE(m_pInstance)

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_eState(CHAR_STATE_NONE)
    ,m_eReservateState(CHAR_STATE_NONE)
,m_pTurnOverBackboard(None)
,m_pCharCreateGui(None)
,m_pCharSelectGui(None)
,m_pServerSelectGui(None)
,m_fElapedTime(0.)
,m_bReadyModel(False)
,m_bReadyWorld(False)
,m_bShowMessageBox(False)
,m_bSendGameEnterPacket(False)
    NTL_ASSERT(m_pInstance == None, "CCharStageState::CCharStageState")
    m_pInstance = self

    for i in range(0, CHAR_MAX_STATE):
        m_fnUpdate[i] = None

    m_fnUpdate[CHAR_STATE_SERVER_INFORMAION] = CCharStageState.FuncUpdateInformation
    m_fnUpdate[CHAR_STATE_SERVER_ENTER] = CCharStageState.FuncUpdateServerEnter
    m_fnUpdate[CHAR_STATE_SERVER_IDLE] = CCharStageState.FuncUpdateServerIdle
    m_fnUpdate[CHAR_STATE_SERVER_CHANGE] = CCharStageState.FuncUpdateServerChange
    m_fnUpdate[CHAR_STATE_SERVER_EXIT] = CCharStageState.FuncUpdateServerExit

    m_fnUpdate[CHAR_STATE_MAKE_ENTER] = CCharStageState.FuncUpdateMakeEnter
    m_fnUpdate[CHAR_STATE_MAKE_IDLE] = CCharStageState.FuncUpdateMakeIdle
    m_fnUpdate[CHAR_STATE_MAKE_EXIT] = CCharStageState.FuncUpdateMakeExit
    m_fnUpdate[CHAR_STATE_MAKE_REQUEST] = CCharStageState.FuncUpdateMakeRequest

    m_fnUpdate[CHAR_STATE_SELECT_INFOMATION] = CCharStageState.FuncUpdateSelectInfomation
    m_fnUpdate[CHAR_STATE_SELECT_INFOMATION_FROM_SERVER_LIST] = CCharStageState.FuncUpdateSelectInfomationFromServerList
    m_fnUpdate[CHAR_STATE_SELECT_ENTER] = CCharStageState.FuncUpdateSelectEnter
    m_fnUpdate[CHAR_STATE_SELECT_IDLE] = CCharStageState.FuncUpdateSelectIdle
    m_fnUpdate[CHAR_STATE_SELECT_DEL_CHAR] = CCharStageState.FuncUpdateSelectDelChar
    m_fnUpdate[CHAR_STATE_SELECT_RECOVERY_CHAR] = CCharStageState.FuncUpdateSelectRecoveryChar
    m_fnUpdate[CHAR_STATE_SELECT_RENAME_REQ] = CCharStageState.FuncUpdateSelectRenameReq
    m_fnUpdate[CHAR_STATE_SELECT_EXIT] = CCharStageState.FuncUpdateSelectExit

    m_fnUpdate[CHAR_STATE_RETURN_LOGIN] = CCharStageState.FuncUpdateReturnLogin

    m_fnUpdate[CHAR_STATE_GAME_SERVER_WAIT_CHECK_REQ] = CCharStageState.FuncUpdateGameServerWaitCheckReq
    m_fnUpdate[CHAR_STATE_CHARACTER_SELECT_REQ] = CCharStageState.FuncUpdateCharacterSelectReq
    m_fnUpdate[CHAR_STATE_SUCCESS_ENTER_GAME] = CCharStageState.FuncUpdateSuccessEnterGame
    m_fnUpdate[CHAR_STATE_WAITING_GAME_SERVER_RESPONSE] = CCharStageState.FuncUpdateWaitingGameServerResponse
    m_fnUpdate[CHAR_STATE_FAIL_ENTER] = CCharStageState.FuncUpdateFailEnter

    m_fnUpdate[CHAR_STATE_IMMEDIATLY_RETURN_LOGIN_ENTER] = CCharStageState.FuncUpdateImmediatelyReturnLoginEnter
    m_fnUpdate[CHAR_STATE_IMMEDIATLY_RETURN_LOGIN_IDLE] = CCharStageState.FuncUpdateImmediatelyReturnLoginIdle
    m_fnUpdate[CHAR_STATE_IMMEDIATLY_RETURN_LOGIN_EXIT] = CCharStageState.FuncUpdateImmediatelyReturnLoginExit

    m_fnUpdate[CHAR_STATE_READY_ENTER_TUTORIAL] = CCharStageState.FuncUpdateReadyEnterTutorial
    m_fnUpdate[CHAR_STATE_WAIT_FOR_TUTORIAL] = CCharStageState.FuncUpdateWaitforTutorial
    m_fnUpdate[CHAR_STATE_WAIT_CANCEL] = CCharStageState.FuncUpdateWaitCancel

    m_fnUpdate[CHAR_STATE_WAIT_GAME_SERVER_CONNECT] = CCharStageState.FuncUpdateWaitGameServerConnect
    m_fnUpdate[CHAR_STATE_CANCEL_WAIT_GAME_SERVER_CONNECT] = CCharStageState.FuncUpdateCancelWaitGameServerConnect

    m_fnUpdate[CHAR_STATE_END] = CCharStageState.FuncUpdateStateEnd

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetInstance(self) -> "CCharStageState":
    return m_pInstance

def RegisterGUI(self, pGuiGroup) -> None:
    m_pTurnOverBackboard = pGuiGroup.m_pTurnOverBackboard
    m_pCharCreateGui = pGuiGroup.m_pCharCreate
    m_pCharSelectGui = pGuiGroup.m_pCharSelect
    m_pServerSelectGui = pGuiGroup.m_pServerSelect

def FuncUpdateInformation(self, fElapsed) -> None:
    if GetLobbyManager().IsWaitingServerListInfo():
        m_fElapedTime += fElapsed

        if m_fElapedTime > CDT_WAITFOR_SERVER_REPLY:
            # 서버로부터 응답이 없습니다
            GetAlarmManager().AlarmMessage( "DST_LOBBY_NO_RELPY_SERVER" )

        m_pServerSelectGui.SwitchDialog(False)
    else:
        ChangeState(CHAR_STATE_SERVER_IDLE)

def FuncUpdateServerEnter(self, fElapsed) -> None:
    byAlpha = UpdateAlpha(fElapsed, True)

    m_pTurnOverBackboard.SetAlpha((GUI_MAX_ALPHA - byAlpha))

    if byAlpha == GUI_MAX_ALPHA:
        ChangeState(CHAR_STATE_SERVER_IDLE)

def FuncUpdateServerIdle(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def FuncUpdateServerChange(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def FuncUpdateServerExit(self, fElapsed) -> None:
    byAlpha = UpdateAlpha(fElapsed, False)

    m_pTurnOverBackboard.SetAlpha((GUI_MAX_ALPHA - byAlpha))

    if byAlpha == GUI_MIN_ALPHA:
        if m_eReservateState != CHAR_STATE_NONE:
            ChangeState(m_eReservateState)
        else:
            # Return to character selection screen
            ChangeState(CHAR_STATE_SELECT_ENTER)

def FuncUpdateMakeEnter(self, fElapsed) -> None:
    if not m_bReadyWorld:
        return

    byAlpha = UpdateAlpha(fElapsed, True)

    m_pTurnOverBackboard.SetAlpha((GUI_MAX_ALPHA - byAlpha))

    if byAlpha == GUI_MAX_ALPHA:
        ChangeState(CHAR_STATE_MAKE_IDLE)

def FuncUpdateMakeIdle(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def FuncUpdateMakeExit(self, fElapsed) -> None:
    byAlpha = UpdateAlpha(fElapsed, False)

    m_pTurnOverBackboard.SetAlpha((GUI_MAX_ALPHA - byAlpha))

    if byAlpha == GUI_MIN_ALPHA:
        if m_eReservateState != CHAR_STATE_NONE:
            ChangeState(m_eReservateState)
        else:
            ChangeState(CHAR_STATE_SELECT_ENTER)

def FuncUpdateMakeRequest(self, fElapsed) -> None:
    m_fElapedTime += fElapsed

    if m_fElapedTime > CDT_WAITFOR_SERVER_REPLY:
        # 서버로 부터 응답이 없습니다
        GetAlarmManager().AlarmMessage( "DST_LOBBY_NO_RELPY_SERVER" )

def FuncUpdateSelectInfomation(self, fElapsed) -> None:
    m_fElapedTime += fElapsed

    if m_fElapedTime > CDT_WAITFOR_SERVER_REPLY:
        # 서버로 부터 응답이 없습니다
        GetAlarmManager().AlarmMessage( "DST_LOBBY_NO_RELPY_SERVER" )

def FuncUpdateSelectInfomationFromServerList(self, fElapsed) -> None:
    m_fElapedTime += fElapsed

    if m_fElapedTime > CDT_WAITFOR_SERVER_REPLY:
        # 서버로 부터 응답이 없습니다
        GetAlarmManager().AlarmMessage( "DST_LOBBY_NO_RELPY_SERVER" )

        GetLobbyManager().SetWaitChannelInfo(False)

        ChangeState(CHAR_STATE_SERVER_IDLE)

def FuncUpdateSelectEnter(self, fElapsed) -> None:
    if GetLobbyManager().IsWaitingChannelInfo():
        m_fElapedTime += fElapsed

        if m_fElapedTime > CDT_WAITFOR_SERVER_REPLY:
            # 서버로 부터 응답이 없습니다
            GetAlarmManager().AlarmMessage( "DST_LOBBY_NO_RELPY_SERVER" )

        m_pCharSelectGui.SwitchDialog(False)
    elif m_bReadyWorld and m_bReadyModel:
        byAlpha = UpdateAlpha(fElapsed, True)

        m_pTurnOverBackboard.SetAlpha((GUI_MAX_ALPHA - byAlpha))

        if byAlpha == GUI_MAX_ALPHA:
            ChangeState(CHAR_STATE_SELECT_IDLE)

def FuncUpdateSelectIdle(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def FuncUpdateSelectDelChar(self, fElapsed) -> None:
    m_fElapedTime += fElapsed

    if m_fElapedTime > CDT_WAITFOR_SERVER_REPLY:
        # 서버로 부터 응답이 없습니다
        GetAlarmManager().AlarmMessage( "DST_LOBBY_NO_RELPY_SERVER" )

def FuncUpdateSelectRecoveryChar(self, fElapsed) -> None:
    m_fElapedTime += fElapsed

    if m_fElapedTime > CDT_WAITFOR_SERVER_REPLY:
        # 서버로 부터 응답이 없습니다
        GetAlarmManager().AlarmMessage( "DST_LOBBY_NO_RELPY_SERVER" )

def FuncUpdateSelectRenameReq(self, fElapsed) -> None:
    m_fElapedTime += fElapsed

    if m_fElapedTime > CDT_WAITFOR_SERVER_REPLY:
        # 서버로 부터 응답이 없습니다
        GetAlarmManager().AlarmMessage( "DST_LOBBY_NO_RELPY_SERVER" )

def FuncUpdateSelectExit(self, fElapsed) -> None:
    byAlpha = UpdateAlpha(fElapsed, False)

    if False == bTempAlphaTutorial:
        m_pTurnOverBackboard.SetAlpha((GUI_MAX_ALPHA - byAlpha))

    if byAlpha == GUI_MIN_ALPHA:
        ChangeState(m_eReservateState)

def FuncUpdateReturnLogin(self, fElapsed) -> None:
    # Log Stage to Login Stage
    CDboEventGenerator.StageDelete(CHARACTER_STAGE_NAME)
    CDboEventGenerator.StageCreate(LOGIN_STAGE_NAME)

    # Clear lobby information
    GetLobbyManager().ClearLobby()

    ChangeState(CHAR_STATE_END)

def FuncUpdateGameServerWaitCheckReq(self, fElapsed) -> None:
    m_fElapedTime += fElapsed

    if m_fElapedTime >= dDELAY_BEFORE_VISIBLE_MESSAGEBOX and not m_bShowMessageBox:
        m_bShowMessageBox = True
        GetAlarmManager().AlarmMessage( "DST_SERVER_CONNECTING", False, None, dGAME_SERVER_CONNECT_TIME )

    if m_fElapedTime > dREMAIN_FOR_SERVER_REPLY:
        m_bShowMessageBox = False

        # No response from server
        GetAlarmManager().AlarmMessage( "DST_LOBBY_NO_RELPY_SERVER" )

def FuncUpdateCharacterSelectReq(self, fElapsed) -> None:
    m_fElapedTime += fElapsed

    if m_fElapedTime >= dDELAY_BEFORE_VISIBLE_MESSAGEBOX and not m_bShowMessageBox:
        m_bShowMessageBox = True
        GetAlarmManager().AlarmMessage( "DST_SERVER_CONNECTING", False, None, dGAME_SERVER_CONNECT_TIME )

    if m_fElapedTime > dREMAIN_FOR_SERVER_REPLY:
        m_bShowMessageBox = False

        # 서버로 부터 응답이 없습니다
        GetAlarmManager().AlarmMessage( "DST_LOBBY_NO_RELPY_SERVER" )

def FuncUpdateSuccessEnterGame(self, fElapsed) -> None:
    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return

    pLOBBY_CHARACTER = pLobby.GetCharacter( pLobby.GetSelectedCharacterIndex() )
    if not pLOBBY_CHARACTER:
        DBO_FAIL("Not exist character of index : " << pLobby.GetSelectedCharacterIndex())
        return

    pConnectData = GetDboGlobal().GetConnectData()
    charID = pLOBBY_CHARACTER.tSummary.charId

    GetDboGlobal().GetGamePacketGenerator().SendGameEnterReq(pConnectData.uiAccountId, charID, pConnectData.sGameCon.chAuthKey, False)

    ChangeState(CHAR_STATE_WAITING_GAME_SERVER_RESPONSE)

def FuncUpdateWaitingGameServerResponse(self, fElapsed) -> None:
    m_fElapedTime += fElapsed

    if m_fElapedTime >= dDELAY_BEFORE_VISIBLE_MESSAGEBOX and not m_bShowMessageBox:
        m_bShowMessageBox = True
        GetAlarmManager().AlarmMessage( "DST_SERVER_CONNECTING", False, None, dGAME_SERVER_CONNECT_TIME )

    if m_fElapedTime > dREMAIN_FOR_SERVER_REPLY:
        m_bShowMessageBox = False

        # 서버로 부터 응답이 없습니다
        GetAlarmManager().AlarmMessage( "DST_LOBBY_NO_RELPY_SERVER" )

def FuncUpdateFailEnter(self, fElapsed) -> None:
    m_fElapedTime += fElapsed

    if m_fElapedTime > CDT_IMMEDIATLY_RETURN_LOGIN_MESSAGE:
        # 서버로 부터 응답이 없습니다
        GetAlarmManager().AlarmMessage( "DST_LOBBY_NO_RELPY_SERVER" )

def FuncUpdateImmediatelyReturnLoginEnter(self, fElapsed) -> None:
    # 로비 정보 지우기
    GetLobbyManager().ClearLobby()

    ChangeState(CHAR_STATE_IMMEDIATLY_RETURN_LOGIN_IDLE)

def FuncUpdateImmediatelyReturnLoginIdle(self, fElapsed) -> None:
    m_fElapedTime += fElapsed

    if m_fElapedTime > CDT_IMMEDIATLY_RETURN_LOGIN_MESSAGE:
        ChangeState(CHAR_STATE_IMMEDIATLY_RETURN_LOGIN_EXIT)

def FuncUpdateImmediatelyReturnLoginExit(self, fElapsed) -> None:
    if m_pCharCreateGui.IsShow():
        ChangeState(CHAR_STATE_MAKE_IDLE)
    elif m_pCharSelectGui.IsShow():
        ChangeState(CHAR_STATE_SELECT_IDLE)
    elif m_pServerSelectGui.IsShow():
        ChangeState(CHAR_STATE_SERVER_IDLE)

def FuncUpdateReadyEnterTutorial(self, fElapsed) -> None:
    byAlpha = UpdateAlpha(fElapsed, False)

    m_pTurnOverBackboard.SetAlpha((GUI_MAX_ALPHA - byAlpha))

    if byAlpha == GUI_MIN_ALPHA:
        # 서버로 튜토리얼 진입 패킷을 보낸다
        if not m_bSendGameEnterPacket:
            hServer = GetLobbyManager().GetSelectedServerHandle()
            pLobby = GetLobbyManager().GetLobby(hServer)
            if not pLobby:
                DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
                return

            pLOBBY_CHARACTER = pLobby.GetCharacter( pLobby.GetSelectedCharacterIndex() )
            if not pLOBBY_CHARACTER:
                DBO_FAIL("Not exist character of index : " << pLobby.GetSelectedCharacterIndex())
                return

            pConnectData = GetDboGlobal().GetConnectData()
            charID = pLOBBY_CHARACTER.tSummary.charId

            GetDboGlobal().GetGamePacketGenerator().SendGameEnterReq(pConnectData.uiAccountId, charID, pConnectData.sGameCon.chAuthKey, True)

            m_bSendGameEnterPacket = True

    if m_fElapedTime >= dDELAY_BEFORE_VISIBLE_MESSAGEBOX and not m_bShowMessageBox:
        m_bShowMessageBox = True
        GetAlarmManager().AlarmMessage( "DST_SERVER_CONNECTING", False, None, dGAME_SERVER_CONNECT_TIME )

    if m_fElapedTime > dREMAIN_FOR_SERVER_REPLY:
        m_bShowMessageBox = False

        # 서버로 부터 응답이 없습니다
        GetAlarmManager().AlarmMessage( "DST_LOBBY_NO_RELPY_SERVER" )

def FuncUpdateWaitforTutorial(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this


def FuncUpdateWaitCancel(self, fElapsed) -> None:
    m_fElapedTime += fElapsed

    if m_fElapedTime >= dDELAY_BEFORE_VISIBLE_MESSAGEBOX and not m_bShowMessageBox:
        m_bShowMessageBox = True
        GetAlarmManager().AlarmMessage( "DST_SERVER_CONNECTING", False, None, dGAME_SERVER_CONNECT_TIME )

    if m_fElapedTime > dREMAIN_FOR_SERVER_REPLY:
        m_bShowMessageBox = False

        # 서버로 부터 응답이 없습니다
        GetAlarmManager().AlarmMessage( "DST_LOBBY_NO_RELPY_SERVER" )

def FuncUpdateWaitGameServerConnect(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this


def FuncUpdateCancelWaitGameServerConnect(self, fElapsed) -> None:
    m_fElapedTime += fElapsed

    if m_fElapedTime >= dDELAY_BEFORE_VISIBLE_MESSAGEBOX and not m_bShowMessageBox:
        m_bShowMessageBox = True
        GetAlarmManager().AlarmMessage( "DST_SERVER_CONNECTING", False, None, dGAME_SERVER_CONNECT_TIME )

    if m_fElapedTime > dREMAIN_FOR_SERVER_REPLY:
        m_bShowMessageBox = False

        # 서버로 부터 응답이 없습니다
        GetAlarmManager().AlarmMessage( "DST_LOBBY_NO_RELPY_SERVER" )

def FuncUpdateStateEnd(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this


def Update(self, fElapsed) -> None:
    if m_fnUpdate[m_eState]:
        (self.*m_fnUpdate[m_eState])(fElapsed)

def EnterState(self, eState) -> None:
    if eState == CHAR_STATE_SERVER_IDLE or eState == CHAR_STATE_MAKE_IDLE or eState == CHAR_STATE_SELECT_IDLE:
        GetMsgBoxManager().DeleteNetConnectBox()

    m_bSendGameEnterPacket = False

    # 새로운 상태 설정
    m_eState = eState

    # 업데이트 타임
    m_fElapedTime = 0.

    match m_eState:
        case CHAR_STATE_SERVER_ENTER:
            m_pTurnOverBackboard.SetAlpha(GUI_MAX_ALPHA)
            m_pTurnOverBackboard.SetColor(0, 0, 0)
            m_pTurnOverBackboard.Show(True)

            pConData = GetDboGlobal().GetConnectData()

            # request character & channel info
            if pConData.byLastServerFarmID == INVALID_SERVERFARMID:
                m_bReadyWorld = False
            else:
                m_bReadyWorld = True

            CDboEventGenerator.LobbyEvent(LMT_ZOOM_DEFUALT)

            break
        case CHAR_STATE_MAKE_ENTER:
            m_pTurnOverBackboard.SetAlpha(GUI_MAX_ALPHA)
            m_pTurnOverBackboard.SetColor(0, 0, 0)
            m_pTurnOverBackboard.Show(True)

            m_bReadyWorld = False
            m_bReadyModel = False

            CDboEventGenerator.LobbyEvent(LMT_ZOOM_DEFUALT)

            break
        case CHAR_STATE_SELECT_ENTER:
            # 캐릭터 내용 UI 갱신
            CDboEventGenerator.LobbyEvent(LMT_UPDATE_CHARACTER_LIST)

            m_pTurnOverBackboard.SetAlpha(GUI_MAX_ALPHA)
            m_pTurnOverBackboard.SetColor(0, 0, 0)
            m_pTurnOverBackboard.Show(True)

            hServer = GetLobbyManager().GetSelectedServerHandle()
            pLobby = GetLobbyManager().GetLobby(hServer)
            if not pLobby:
                DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
                return

            if pLobby.GetCharacterCount() > 0:
                m_bReadyModel = False
            else:
                m_bReadyModel = True

            m_bReadyWorld = False

            break
        case CHAR_STATE_SELECT_EXIT:
            if False == GetDboGlobal().IsEnterTutorial():
                bTempAlphaTutorial = True

                m_pTurnOverBackboard.SetAlpha(GUI_MIN_ALPHA)
                m_pTurnOverBackboard.SetColor(0, 0, 0)
                m_pTurnOverBackboard.Show(True)
            else:
                bTempAlphaTutorial = False

            break
        case CHAR_STATE_MAKE_EXIT:
            case CHAR_STATE_SERVER_EXIT:
                case CHAR_STATE_IMMEDIATLY_RETURN_LOGIN_ENTER:
                    case CHAR_STATE_WAIT_GAME_SERVER_CONNECT:
                        case CHAR_STATE_READY_ENTER_TUTORIAL:
                            case CHAR_STATE_CANCEL_WAIT_GAME_SERVER_CONNECT:
                                m_pTurnOverBackboard.SetAlpha(GUI_MIN_ALPHA)
                                m_pTurnOverBackboard.SetColor(0, 0, 0)
                                m_pTurnOverBackboard.Show(True)

                                break
        case CHAR_STATE_WAITING_GAME_SERVER_RESPONSE:
            case CHAR_STATE_WAIT_CANCEL:
                case CHAR_STATE_RETURN_LOGIN:
                    case CHAR_STATE_END:
                        m_pTurnOverBackboard.SetAlpha(GUI_MAX_ALPHA)
                        m_pTurnOverBackboard.SetColor(0, 0, 0)
                        m_pTurnOverBackboard.Show(True)

                        break
        case CHAR_STATE_GAME_SERVER_WAIT_CHECK_REQ:
            case CHAR_STATE_CHARACTER_SELECT_REQ:
                case CHAR_STATE_SUCCESS_ENTER_GAME:
                    case CHAR_STATE_WAIT_FOR_TUTORIAL:
                        break
        case _:
            m_pTurnOverBackboard.Show(False)
            break

    CDboEventGenerator.CharStageStateEnter( eState)

def ExitState(self, eState) -> None:
    CDboEventGenerator.CharStageStateExit( m_eState)

def ReservateState(self, eState) -> None:
    m_eReservateState = eState

def ChangeState(self, eState) -> None:
    m_bShowMessageBox = False

    ExitState(m_eState)

    EnterState(eState)

    if m_eReservateState == eState:
        m_eReservateState = CHAR_STATE_NONE

    if eState == CHAR_STATE_SELECT_ENTER:
        CDboEventGenerator.LobbyEvent(LMT_ZOOM_FROM_FAR_TO_DEFUALUT)

def GetCurrentState(self) -> "ECharacterStageState":
    return m_eState

def GetReservateState(self) -> "ECharacterStageState":
    return m_eReservateState

def GetSelectedChannelIndex(self) -> "RwUInt8":
    if not m_pCharSelectGui:
        return INVALID_BYTE

    return m_pCharSelectGui.GetSelectedChannelIndex()

def IsState(self, eState) -> "RwBool":
    if m_eState == eState:
        return True

    return False

def UpdateAlpha(self, fElaped, bPlusAlpha) -> "RwUInt8":
    fRate: "RwReal" = None
    byAlpha: "RwUInt8" = None

    m_fElapedTime += fElaped

    if bPlusAlpha:
        fRate = m_fElapedTime / GUI_FADE_IN_TIME

        if fRate > 1.0:
            fRate = 1.0

        byAlpha = ((GUI_MAX_ALPHA - GUI_MIN_ALPHA) * fRate + GUI_MIN_ALPHA)
    else:
        fRate = m_fElapedTime / GUI_FADE_OUT_TIME

        if fRate > 1.0:
            fRate = 1.0

        byAlpha = (GUI_MAX_ALPHA - (GUI_MAX_ALPHA - GUI_MIN_ALPHA) * fRate)

    return byAlpha
