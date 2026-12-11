# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CharSelectGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/CharSelectGui.cpp` (460 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from CharSelectGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# sound
from NtlSoundManager import *  # noqa: F403 (it is fine)
from GUISoundDefine import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

from NtlStorageManager import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from CharStageState import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from CharSelecterGui import *  # noqa: F403 (it is fine)
from ChannelSelectGui import *  # noqa: F403 (it is fine)
from CharInfoGui import *  # noqa: F403 (it is fine)
from CharAccountGui import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from LobbyManager import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    dEDGE_ADJUST = 4
    dCHANNEL_HEIGHT_BUTTON_GAP = 23
    dCHANNEL_HEIGHT_GAP = 23

    dCHANNEL_BUTTON_X = 26
    dCHANNEL_BUTTON_START_Y = 107
    dCHANNEL_TEXT__CHANNEL_NUM_X = 32
    dCHANNEL_TEXT__CHANNEL_STATE_X = 120
    dCHANNEL_TEXT_START_Y = 112
    dCHANNEL_GAUGE_X = 85
    dCHANNEL_GAUGE_START_Y = 115
    dCHANNEL_GAUGE_BACK_X = 85
    dCHANNEL_GAUGE_BACK_START_Y = 115

    dMAX_VISIBLE_COUNT = 9


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    def m_byRotationState(arg0) -> ",":
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION("CCharSelectGui::Create")

    if not CNtlPLGui.Create("", "gui\\CharSelect.srf", "gui\\CharSelect.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    rect: "CRectangle" = None

    # Left rotate button
    m_pLeftRotButton = (gui.CButton*)GetComponent("LeftRotButton")
    m_pLeftRotButton.SetClickSound(GSD_SYSTEM_CHARACTER_ROTATE)
    m_slotPressLeftButton = m_pLeftRotButton.SigPressed().Connect(self, CCharSelectGui.OnPress_LeftTurnButton)
    m_slotReleaseLeftButton = m_pLeftRotButton.SigReleased().Connect(self, CCharSelectGui.OnRelease_TurnButton)

    # Right rotate button
    m_pRightRotButton = (gui.CButton*)GetComponent("RightRotButton")
    m_pRightRotButton.SetClickSound(GSD_SYSTEM_CHARACTER_ROTATE)
    m_slotPressRightButton = m_pRightRotButton.SigPressed().Connect(self, CCharSelectGui.OnPress_RightTurnButton)
    m_slotReleaseRightButton = m_pRightRotButton.SigReleased().Connect(self, CCharSelectGui.OnRelease_TurnButton)

    # Start game button
    m_pGameStartButton = (gui.CButton*)GetComponent("btnGameStart")
    m_pGameStartButton.SetTextFocusColor(INFOCOLOR_LOBBY_FOC)
    m_pGameStartButton.SetTextDownColor(INFOCOLOR_LOBBY_DOWN)
    m_pGameStartButton.SetText(GetDisplayStringManager().GetString("DST_LOBBY_GAME_START"))
    m_slotGameStartButton = m_pGameStartButton.SigClicked().Connect(self, CCharSelectGui.OnClickedGameStartButton)

    # Exit button
    m_pExitButton = (gui.CButton*)GetComponent("btnExit")
    m_pExitButton.SetTextFocusColor(INFOCOLOR_LOBBY_FOC)
    m_pExitButton.SetTextDownColor(INFOCOLOR_LOBBY_DOWN)
    m_pExitButton.SetText(GetDisplayStringManager().GetString("DST_LOBBY_EXIT"))
    m_slotExitButton = m_pExitButton.SigClicked().Connect(self, CCharSelectGui.OnClickedExitButton)

    # Account information GUI
    m_pAccountGui = NTL_NEW CAccountGui("AccountGui")
    m_pAccountGui.Create()
    m_pAccountGui.SetPosition(dEDGE_ADJUST, 48)

    # Character information GUI
    m_pCharacterInfoGui = NTL_NEW CCharacterInfoGui("CharacterInfoGui")
    m_pCharacterInfoGui.Create()
    m_pCharacterInfoGui.SetPosition(dEDGE_ADJUST, 238)

    # Character Selector GUI
    m_pCharSelecterGui = NTL_NEW CCharSelecterGui("CharacterInfoGui")
    m_pCharSelecterGui.Create()

    # Channel Select GUI
    m_pChannelSelectGui = NTL_NEW CChannelSelectGui("ChannelSelectGui")
    m_pChannelSelectGui.Create()

    LocateComponent(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())

    # default value
    m_tMouseRol.bPressLeft = False
    m_tMouseRol.iOldX = 0

    # sig
    m_slotMouseDown = m_pThis.SigMouseDown().Connect(self, CCharSelectGui.OnMouseDown)
    m_slotMouseUp = m_pThis.SigMouseUp().Connect(self, CCharSelectGui.OnMouseUp)
    m_slotMouseMove = m_pThis.SigMouseMove().Connect(self, CCharSelectGui.OnMouseMove)
    m_slotCaptureWheelMove = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect(self, CCharSelectGui.OnCaptureWheelMove)
    m_slotCaptureMouseUp = GetNtlGuiManager().GetGuiManager().SigCaptureMouseUp().Connect(self, CCharSelectGui.OnCaptureMouseUp)

    LinkMsg(g_EventCharStageStateEnter)
    LinkMsg(g_EventCharStageStateExit)
    LinkMsg(g_EventResize)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CCharSelectGui::Destroy")

    if m_pAccountGui:
        m_pAccountGui.Destroy()
        NTL_DELETE(m_pAccountGui)

    if m_pCharacterInfoGui:
        m_pCharacterInfoGui.Destroy()
        NTL_DELETE(m_pCharacterInfoGui)

    if m_pCharSelecterGui:
        m_pCharSelecterGui.Destroy()
        NTL_DELETE(m_pCharSelecterGui)

    if m_pChannelSelectGui:
        m_pChannelSelectGui.Destroy()
        NTL_DELETE(m_pChannelSelectGui)

    UnLinkMsg(g_EventCharStageStateEnter)
    UnLinkMsg(g_EventCharStageStateExit)
    UnLinkMsg(g_EventResize)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SwitchDialog(self, bShow) -> "VOID":
    m_pAccountGui.Show(bShow)
    m_pCharacterInfoGui.Show(bShow)
    m_pCharSelecterGui.Show(bShow)

    Show(bShow)

def GetSelectedChannelIndex(self) -> "RwUInt8":
    if not m_pChannelSelectGui:
        return INVALID_BYTE

    return m_pChannelSelectGui.GetSelectedChannelIndex()

def EnableButtons(self, bEnable) -> "VOID":
    m_pLeftRotButton.ClickEnable(bEnable)
    m_pRightRotButton.ClickEnable(bEnable)
    m_pGameStartButton.ClickEnable(bEnable)
    m_pExitButton.ClickEnable(bEnable)

def LocateComponent(self, iWidth, iHeight) -> "VOID":
    m_pThis.SetPosition(CRectangle(0, 0, iWidth, iHeight))

    m_pCharSelecterGui.SetPosition(iWidth - m_pCharSelecterGui.GetWidth() - dEDGE_ADJUST, 48)
    m_pChannelSelectGui.SetPosition((iWidth - m_pCharSelecterGui.GetWidth()) / 2, (iHeight - m_pCharSelecterGui.GetHeight()) / 2)

    m_pGameStartButton.SetPosition((iWidth - m_pGameStartButton.GetWidth()) / 2, iHeight - 75)
    m_pExitButton.SetPosition(iWidth - 185, iHeight - 70)

    iButtonCenterX = iWidth / 2
    m_pLeftRotButton.SetPosition(iButtonCenterX - 206, iHeight - 194)
    m_pRightRotButton.SetPosition(iButtonCenterX + 206 - m_pRightRotButton.GetWidth(), iHeight - 194)

def OnPress_LeftTurnButton(self, pComponent) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_SELECT_IDLE:
        return

    m_byRotationState = ER_TURN_LEFT
    CDboEventGenerator.LobbyEvent(LMT_ROTATION_LEFT, 100.0)

def OnPress_RightTurnButton(self, pComponent) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_SELECT_IDLE:
        return

    m_byRotationState = ER_TURN_RIGHT
    CDboEventGenerator.LobbyEvent(LMT_ROTATION_RIGHT, 100.0)

def OnRelease_TurnButton(self, pComponent) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_SELECT_IDLE:
        return

    m_byRotationState = ER_STOP
    CDboEventGenerator.LobbyEvent(LMT_ROTATION_STOP)

def OnClickedGameStartButton(self, pComponent) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_SELECT_IDLE:
        return


    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return

    byCharIndex = pLobby.GetSelectedCharacterIndex()

    if False == Logic_IsUsableIndex(byCharIndex, NTL_MAX_COUNT_USER_CHAR_SLOT, INVALID_BYTE) or pLobby.GetCharacterCount() == 0:
        # 캐릭터를 선택하십시요
        GetAlarmManager().AlarmMessage("DST_LOBBY_MUST_CHOICE_CHAR")
        return

    pLOBBY_CHARACTER = pLobby.GetCharacter(byCharIndex)
    if not pLOBBY_CHARACTER:
        DBO_FAIL("Not exist character of index : " << byCharIndex)
        return

    if pLOBBY_CHARACTER.bReservatedDelete:
        GetAlarmManager().AlarmMessage("DST_LOBBY_RESERVATED_CHAR")
        return

    if pLOBBY_CHARACTER.tSummary.bNeedNameChange:
        GetAlarmManager().AlarmMessage("DST_LOBBY_CAN_NOT_USE_CHAR_UNTIL_RENAME")
        return

    # Open channel dialog
    m_pChannelSelectGui.Show(True)
    m_pChannelSelectGui.GetDialog().Popup(True)

def OnClickedExitButton(self, pComponent) -> "VOID":
    # I go back to the lobby.
    GetDboGlobal().GetLobbyPacketGenerator().SendCharDisconnectReq(0)
    GetCharStageState().ReservateState(CHAR_STATE_RETURN_LOGIN)
    GetCharStageState().ChangeState(CHAR_STATE_SELECT_EXIT)

def OnMouseDown(self, key) -> "VOID":
    if key.m_nID != UD_LEFT_BUTTON:
        return

    m_tMouseRol.bPressLeft = True
    m_tMouseRol.iOldX = key.m_fX

def OnMouseUp(self, key) -> "VOID":
    if key.m_nID != UD_LEFT_BUTTON:
        return

    m_tMouseRol.bPressLeft = False

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    if not m_tMouseRol.bPressLeft:
        return

    if m_tMouseRol.iOldX == nX:
        return

    fDeltaAngle = (nX - m_tMouseRol.iOldX) * 1.5
    CDboEventGenerator.LobbyEvent(LMT_ROTATION, fDeltaAngle)

    m_tMouseRol.iOldX = nX

def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> "VOID":
    if not IsShow():
        return

    if sDelta < 0:
        CDboEventGenerator.LobbyEvent(LMT_ZOOM_OUT)
    else:
        CDboEventGenerator.LobbyEvent(LMT_ZOOM_IN)

def OnCaptureMouseUp(self, key) -> "VOID":
    if key.m_nID != UD_LEFT_BUTTON:
        return

    m_tMouseRol.bPressLeft = False

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CCharSelectGui::HandleEvents")

    if msg.Id == g_EventCharStageStateEnter:
        pEvent = SDboEventCharStageStateEnter(msg.pData)

        if pEvent.byState == CHAR_STATE_SELECT_IDLE:
            EnableButtons(True)
        else:
            EnableButtons(False)

        if pEvent.byState == CHAR_STATE_SELECT_ENTER:
            hServer = GetLobbyManager().GetSelectedServerHandle()
            pLobby = GetLobbyManager().GetLobby(hServer)
            if not pLobby:
                DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
                NTL_RETURNVOID()

            # 캐릭터 모델 바꾸기
            if pLobby.GetCharacterCount() > 0:
                if pLobby.GetSelectedCharacterIndex() != INVALID_BYTE:
                    # 현재 서버에서 선택된 캐릭터가 있다
                    CDboEventGenerator.LobbyEvent(LMT_SELECT_CHARACTER, pLobby.GetSelectedCharacterIndex())
                elif not pLobby.IsLoadedLastCharacter():
                    # 마지막으로 접속했던 캐릭터 찾기
                    strFinalCharName = GetNtlStorageManager().GetStringData(dSTORAGE_ACCOUNT_LASTCHAR)
                    awcBuffer = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
                    .MultiByteToWideChar(GetACP(), 0, strFinalCharName.c_str(), -1, awcBuffer, NTL_MAX_SIZE_CHAR_NAME + 1)

                    for i in range(0, pLobby.GetCharacterCount()):
                        pLOBBY_CHARACTER = pLobby.GetCharacter(i)
                        if not pLOBBY_CHARACTER:
                            continue

                        if wcscmp(pLOBBY_CHARACTER.tSummary.awchName, awcBuffer) == 0:
                            pLobby.SetLoadedLastCharacter(True)
                            pLobby.SetSelectedCharacterIndex(i)
                            CDboEventGenerator.LobbyEvent(LMT_SELECT_CHARACTER, i)
                            break

                    if not pLobby.IsLoadedLastCharacter():
                        # 마지막으로 접속했던 캐릭터의 정보를 제대로 찾지 못했다
                        pLobby.SetSelectedCharacterIndex(0)
                        CDboEventGenerator.LobbyEvent(LMT_SELECT_CHARACTER, 0)
                else:
                    # 마지막으로 접속했던 캐릭터의 정보가 없다
                    pLobby.SetSelectedCharacterIndex(0)
                    CDboEventGenerator.LobbyEvent(LMT_SELECT_CHARACTER, 0)
            else:
                # 캐릭터가 없다
                pLobby.SetSelectedCharacterIndex(INVALID_BYTE)
                CDboEventGenerator.LobbyEvent(LMT_SELECT_CHARACTER, INVALID_BYTE)

            SwitchDialog(True)
    elif msg.Id == g_EventCharStageStateExit:
        pEvent = SDboEventCharStageStateExit(msg.pData)
        if pEvent.byState == CHAR_STATE_SELECT_EXIT:
            eReservateState = GetCharStageState().GetReservateState()

            if eReservateState == CHAR_STATE_SUCCESS_ENTER_GAME or eReservateState == CHAR_STATE_RETURN_LOGIN or eReservateState == CHAR_STATE_IMMEDIATLY_RETURN_LOGIN_ENTER:
                CDboEventGenerator.LobbyEvent(LMT_DESTORY_LOBBY_WORLD)
            else:
                SwitchDialog(False)

            m_byRotationState = ER_STOP
            CDboEventGenerator.LobbyEvent(LMT_ROTATION_FOREWARD)
    elif msg.Id == g_EventResize:
        pEvent = SNtlPLEventResize(msg.pData)
        LocateComponent(pEvent.iWidht, pEvent.iHeight)

    NTL_RETURNVOID()
