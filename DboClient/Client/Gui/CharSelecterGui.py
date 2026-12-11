# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CharSelecterGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/CharSelecterGui.cpp` (581 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from CharSelecterGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DialogDefine import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from CharStageState import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DialogDefine import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from LobbyManager import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    dHEIGHT_GAP = 58

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    def m_byFocusIndex(arg0) -> ",":
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION("CCharSelecterGui::Create")

    if not CNtlPLGui.Create("", "gui\\CharSelecter.srf", "gui\\CharSelecter.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    rect: "CRectangle" = None

    # Background top
    m_Background.SetType(CWindowby3.WT_HORIZONTAL)
    m_Background.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface("CharMakePart.srf", "srfBackgroundUp"))
    m_Background.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface("CharMakePart.srf", "srfBackgroundCenter"))
    m_Background.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface("CharMakePart.srf", "srfBackgroundBottom"))
    m_Background.SetSize(233, 605)

    # Title text surface
    m_srfInfoBack.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("CharSelect_CharInfo.srf", "srfBar"))


    rect.SetRect(52, 6, 172, 26)
    m_pTitleStatic = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT)
    m_pTitleStatic.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pTitleStatic.SetText(GetDisplayStringManager().GetString("DST_LOBBY_CHARACTER_LIST"))


    iStartButtonY = 50
    iNameY = 65
    for i in range(0, NTL_MAX_COUNT_USER_CHAR_SLOT):
        rect.SetRectWH(13, iStartButtonY, 198, 54)

        m_CharSlot[i].pButton[CHAR_STATE_NORMAL] = (gui.CButton*) NTL_NEW gui.CButton(rect, "", GetNtlGuiManager().GetSurfaceManager().GetSurface("CharSelecter.srf", "srfCharSlotBtnUp"), GetNtlGuiManager().GetSurfaceManager().GetSurface("CharSelecter.srf", "srfCharSlotBtnDown"), GetNtlGuiManager().GetSurfaceManager().GetSurface("CharSelecter.srf", "srfCharSlotBtnFoc"), GetNtlGuiManager().GetSurfaceManager().GetSurface("CharSelecter.srf", "srfCharSlotBtnFoc"), NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_UP_COLOR, GUI_BUTTON_DOWN_COORD_X, GUI_BUTTON_DOWN_COORD_Y, m_pThis, GetNtlGuiManager().GetSurfaceManager())

        m_CharSlot[i].pButton[CHAR_STATE_RESERVATED_DEL] = (gui.CButton*) NTL_NEW gui.CButton(rect, "", GetNtlGuiManager().GetSurfaceManager().GetSurface("CharSelecter.srf", "srfCharReservatedDelSlotBtnUp"), GetNtlGuiManager().GetSurfaceManager().GetSurface("CharSelecter.srf", "srfCharReservatedDelSlotBtnDown"), GetNtlGuiManager().GetSurfaceManager().GetSurface("CharSelecter.srf", "srfCharReservatedDelSlotBtnFoc"), GetNtlGuiManager().GetSurfaceManager().GetSurface("CharSelecter.srf", "srfCharReservatedDelSlotBtnFoc"), NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_UP_COLOR, GUI_BUTTON_DOWN_COORD_X, GUI_BUTTON_DOWN_COORD_Y, m_pThis, GetNtlGuiManager().GetSurfaceManager())

        for j in range(0, NUM_CHAR_STATE):
            m_CharSlot[i].m_slotButton[j] = m_CharSlot[i].pButton[j].SigClicked().Connect(self, CCharSelecterGui.OnClickCharButton)
            m_CharSlot[i].m_slotButtonMove[j] = m_CharSlot[i].pButton[j].SigMouseMove().Connect(self, CCharSelecterGui.OnMouseButtonMove)
            m_CharSlot[i].m_slotButtonLeave[j] = m_CharSlot[i].pButton[j].SigMouseLeave().Connect(self, CCharSelecterGui.OnMouseButtonLeave)

        # "New character" text
        rect.SetRectWH(60, iNameY, 120, 25)
        m_CharSlot[i].m_pTextStatic = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER)
        m_CharSlot[i].m_pTextStatic.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        m_CharSlot[i].m_pTextStatic.SetText(GetDisplayStringManager().GetString("DST_LOBBY_CHARACTER_MAKE"))
        m_CharSlot[i].m_pTextStatic.Enable(False)

        # 캐릭터 이름
        rect.SetRectWH(75, iNameY, 120, 14)
        m_CharSlot[i].pName = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER)
        m_CharSlot[i].pName.CreateFontStd(DEFAULT_FONT, 105, DEFAULT_FONT_ATTR)
        m_CharSlot[i].pName.SetTextColor(RGB(255, 255, 255))
        m_CharSlot[i].pName.Clear()
        m_CharSlot[i].pName.Enable(False)

        # 캐릭터 레벨
        rect.SetRectWH(0, iNameY + 17, 200, 14)
        m_CharSlot[i].pLevel = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_RIGHT)
        m_CharSlot[i].pLevel.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        m_CharSlot[i].pLevel.SetTextColor(RGB(255, 255, 255))
        m_CharSlot[i].pLevel.Enable(False)

        # New Character 서페이스
        m_CharSlot[i].srfNewCharacter.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("CharSelecter.srf", "srfNewCharacter"))

        # New Character 서페이스 포커스
        m_CharSlot[i].srfNewCharacterFoc.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("CharSelecter.srf", "srfNewCharacter_Foc"))

        iNameY += dHEIGHT_GAP
        iStartButtonY += dHEIGHT_GAP

    # 캐릭터 삭제 버튼
    m_pCharDelButton = (gui.CButton*)GetComponent("btnCharDel")
    m_pCharDelButton.SetText(GetDisplayStringManager().GetString("DST_LOBBY_DEL_CHAR"))
    m_slotCharDelButton = m_pCharDelButton.SigClicked().Connect(self, CCharSelecterGui.OnClickDelCharButton)

    # 캐릭터 복구 버튼
    m_pCharRecoveryButton = (gui.CButton*)GetComponent("btnCharRecovery")
    m_pCharRecoveryButton.SetText(GetDisplayStringManager().GetString("DST_LOBBY_RECOVERY_CHAR_INFO"))
    m_slotCharRecoveryButton = m_pCharRecoveryButton.SigClicked().Connect(self, CCharSelecterGui.OnClickRecoveryCharButton)

    rect.SetRectWH(0, 0, 0, 0)
    m_pPostPaintDummy = NTL_NEW gui.CFrame(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager())


    GetNtlGuiManager().AddUpdateFunc(self)


    # sig
    m_slotPaint = m_pThis.SigPaint().Connect(self, CCharSelecterGui.OnPaint)
    m_slotPostPaint = m_pPostPaintDummy.SigPaint().Connect(self, CCharSelecterGui.OnPostPaint)

    LinkMsg(g_EventLobbyMessage)
    LinkMsg(g_EventCharStageStateEnter)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CCharSelecterGui::Destroy")

    GetNtlGuiManager().RemoveUpdateFuncWithoutRefCheck(self)

    UnLinkMsg(g_EventLobbyMessage)
    UnLinkMsg(g_EventCharStageStateEnter)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = None

    for i in range(0, NTL_MAX_COUNT_USER_CHAR_SLOT):
        if not m_CharSlot[i].m_bHaveChar:
            continue

        if CHAR_STATE_RESERVATED_DEL != m_CharSlot[i].m_byState:
            continue

        # 꼭 필요한 경우만 딱 한번 로비 정보를 가져오기 위해
        if not pLobby:
            pLobby = GetLobbyManager().GetLobby(hServer)

        if not pLobby:
            continue

        pLOBBY_CHARACTER = pLobby.GetCharacter(i)
        if not pLOBBY_CHARACTER:
            continue

        if not pLOBBY_CHARACTER.bReservatedDelete:
            continue

        fTime_util_Deletion = pLOBBY_CHARACTER.fTime_util_Deletion

        if fTime_util_Deletion < 60:
            m_CharSlot[i].pLevel.Format(L"%s %d %s", GetDisplayStringManager().GetString("DST_LOBBY_LEFT_DELETE_TIME"), fTime_util_Deletion, GetDisplayStringManager().GetString("DST_TIME_SECOND"))
        elif fTime_util_Deletion < (60 * 60):
            fTime_util_Deletion /= 60
            fTime_util_Deletion += 1
            m_CharSlot[i].pLevel.Format(L"%s %d %s", GetDisplayStringManager().GetString("DST_LOBBY_LEFT_DELETE_TIME"), fTime_util_Deletion, GetDisplayStringManager().GetString("DST_TIME_MINUTE"))
        elif fTime_util_Deletion < (60 * 60 * 24):
            fTime_util_Deletion /= 60
            fTime_util_Deletion /= 60
            m_CharSlot[i].pLevel.Format(L"%s %d %s", GetDisplayStringManager().GetString("DST_LOBBY_LEFT_DELETE_TIME"), fTime_util_Deletion, GetDisplayStringManager().GetString("DST_TIME_AN_HOUR"))
        else:
            fTime_util_Deletion /= 60
            fTime_util_Deletion /= 60
            fTime_util_Deletion /= 24
            m_CharSlot[i].pLevel.Format(L"%s %d %s", GetDisplayStringManager().GetString("DST_LOBBY_LEFT_DELETE_TIME"), fTime_util_Deletion, GetDisplayStringManager().GetString("DST_TIME_DAY"))

def SetPosition(self, iXPos, iYPos) -> "VOID":
    m_pThis.SetPosition(iXPos, iYPos)

    iStartX = iXPos
    iStartY = iYPos

    m_Background.SetPosition(iStartX, iStartY)

    iSlotY = 50
    for i in range(0, NTL_MAX_COUNT_USER_CHAR_SLOT):
        m_CharSlot[i].SetPosition(iStartX + 15, iStartY + iSlotY)
        iSlotY += dHEIGHT_GAP

    m_srfInfoBack.SetPosition(iStartX + 11, iStartY + iSlotY + 5)

def SelectSlot(self, byIndex) -> "VOID":
    for i in range(0, NTL_MAX_COUNT_USER_CHAR_SLOT):
        if byIndex != INVALID_BYTE and byIndex == i:
            for j in range(0, NUM_CHAR_STATE):
                m_CharSlot[i].pButton[j].ClickEnable(False)
                m_CharSlot[i].pButton[j].ClickEnable(False)
        else:
            for j in range(0, NUM_CHAR_STATE):
                m_CharSlot[i].pButton[j].ClickEnable(True)
                m_CharSlot[i].pButton[j].ClickEnable(True)

def SetDelButton(self) -> "VOID":
    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return

    byCharIndex = pLobby.GetSelectedCharacterIndex()

    if Logic_IsUsableIndex(byCharIndex, NTL_MAX_COUNT_USER_CHAR_SLOT, INVALID_BYTE) and pLobby.GetCharacterCount() > 0:
        pLOBBY_CHARACTER = pLobby.GetCharacter(byCharIndex)
        if pLOBBY_CHARACTER:
            if pLOBBY_CHARACTER.bReservatedDelete:
                m_pCharDelButton.Show(False)
                m_pCharRecoveryButton.Show(True)

                return

    m_pCharDelButton.Show(True)
    m_pCharRecoveryButton.Show(False)

def EnableButtons(self, bEnable) -> "VOID":
    m_pCharDelButton.ClickEnable(bEnable)
    m_pCharRecoveryButton.ClickEnable(bEnable)

def OnClickCharButton(self, pComponent) -> "VOID":
    for i in range(0, NTL_MAX_COUNT_USER_CHAR_SLOT):
        if False == Logic_IsUsableIndex(m_CharSlot[i].m_byState, NUM_CHAR_STATE):
            continue

        if m_CharSlot[i].pButton[m_CharSlot[i].m_byState] == pComponent:
            if m_CharSlot[i].m_bHaveChar:
                hServer = GetLobbyManager().GetSelectedServerHandle()
                pLobby = GetLobbyManager().GetLobby(hServer)
                if not pLobby:
                    DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
                    return

                pLobby.SetSelectedCharacterIndex(i)

                # Change character model
                CDboEventGenerator.LobbyEvent(LMT_SELECT_CHARACTER, i)
            else:
                # Go to the character making screen
                GetCharStageState().ReservateState(CHAR_STATE_MAKE_ENTER)
                GetCharStageState().ChangeState(CHAR_STATE_SELECT_EXIT)

                # CDboEventGenerator::LobbyEvent(15, 0.0, v5[22]);

            break

def OnClickDelCharButton(self, pComponent) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_SELECT_IDLE:
        return

    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return

    byCharIndex = pLobby.GetSelectedCharacterIndex()

    if False == Logic_IsUsableIndex(byCharIndex, NTL_MAX_COUNT_USER_CHAR_SLOT, INVALID_BYTE) or pLobby.GetCharacterCount() == 0:
        return

    # Do you want to erase the character
    GetAlarmManager().AlarmMessage("DST_LOBBY_DEL_CHARACTER")

def OnClickRecoveryCharButton(self, pComponent) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_SELECT_IDLE:
        return

    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return

    byCharIndex = pLobby.GetSelectedCharacterIndex()

    if False == Logic_IsUsableIndex(byCharIndex, NTL_MAX_COUNT_USER_CHAR_SLOT, INVALID_BYTE) or pLobby.GetCharacterCount() == 0:
        return

    # Do you want to recover your character?
    GetAlarmManager().AlarmMessage("DST_LOBBY_RECOVERY_CHAR")

def OnMouseButtonMove(self, nFlags, nX, nY) -> "VOID":
    for i in range(0, NTL_MAX_COUNT_USER_CHAR_SLOT):
        if False == Logic_IsUsableIndex(m_CharSlot[i].m_byState, NUM_CHAR_STATE):
            continue

        if m_CharSlot[i].pButton[m_CharSlot[i].m_byState].HasMouseOver():
            m_byFocusIndex = i
            break
        else:
            m_byFocusIndex = INVALID_BYTE

def OnMouseButtonLeave(self, pComponent) -> "VOID":
    m_byFocusIndex = INVALID_BYTE

def OnPaint(self) -> "VOID":
    m_Background.Render()
    m_srfInfoBack.Render()

def OnPostPaint(self) -> "VOID":
    for i in range(0, NTL_MAX_COUNT_USER_CHAR_SLOT):
        # 아예 그리지 않는 것이 아니라 빈칸 이미지를 그릴지 말지를 결정한다
        if i == m_byFocusIndex:
            m_CharSlot[i].Render(True)
        else:
            m_CharSlot[i].Render(False)

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CCharCreateGuiGui::HandleEvents")

    if msg.Id == g_EventLobbyMessage:
        pEvent = SDboEventLobbyMessage(msg.pData)
        match pEvent.byMessage:
            case LMT_UPDATE_CHARACTER_LIST:
                case LMT_RENAME_CHARACTER:
                    rect: "CRectangle" = None
                    acBuffer = L""
                    hServer = GetLobbyManager().GetSelectedServerHandle()
                    pLobby = GetLobbyManager().GetLobby(hServer)
                    if not pLobby:
                        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
                        NTL_RETURNVOID()

                    for i in range(0, NTL_MAX_COUNT_USER_CHAR_SLOT):
                        if i < pLobby.GetCharacterCount():
                            pLOBBY_CHARACTER = pLobby.GetCharacter(i)
                            if not pLOBBY_CHARACTER:
                                DBO_FAIL("Not exist character of index : " << i)
                                continue

                            # 캐릭터 이름
                            m_CharSlot[i].pName.SetText(pLOBBY_CHARACTER.tSummary.awchName)

                            # 캐릭터 레벨
                            if pLOBBY_CHARACTER.bReservatedDelete:
                                m_CharSlot[i].pLevel.SetTextColor(RGB(255, 79, 79))
                                m_CharSlot[i].m_byState = CHAR_STATE_RESERVATED_DEL

                                m_CharSlot[i].pButton[CHAR_STATE_NORMAL].Show(False)
                                m_CharSlot[i].pButton[CHAR_STATE_RESERVATED_DEL].Show(True)
                            else:
                                swprintf_s(acBuffer, 20, L"%d Lv", pLOBBY_CHARACTER.tSummary.byLevel)
                                m_CharSlot[i].pLevel.SetTextColor(RGB(255, 255, 255))
                                m_CharSlot[i].pLevel.SetText(acBuffer)
                                m_CharSlot[i].m_byState = CHAR_STATE_NORMAL

                                m_CharSlot[i].pButton[CHAR_STATE_NORMAL].Show(True)
                                m_CharSlot[i].pButton[CHAR_STATE_RESERVATED_DEL].Show(False)

                            # 캐릭터 종족
                            m_CharSlot[i].srfRace.GetRect(rect)

                            match pLOBBY_CHARACTER.tSummary.byRace:
                                case RACE_HUMAN:
                                    if pLOBBY_CHARACTER.bReservatedDelete:
                                        m_CharSlot[i].srfRace.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("CharSelecter.srf", "srfHuman_Del"))
                                    else:
                                        m_CharSlot[i].srfRace.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("CharSelecter.srf", "srfHuman"))
                                    break
                                case RACE_NAMEK:
                                    if pLOBBY_CHARACTER.bReservatedDelete:
                                        m_CharSlot[i].srfRace.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("CharSelecter.srf", "srfNamek_Del"))
                                    else:
                                        m_CharSlot[i].srfRace.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("CharSelecter.srf", "srfNamek"))
                                    break
                                case RACE_MAJIN:
                                    if pLOBBY_CHARACTER.bReservatedDelete:
                                        m_CharSlot[i].srfRace.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("CharSelecter.srf", "srfMajin_Del"))
                                    else:
                                        m_CharSlot[i].srfRace.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("CharSelecter.srf", "srfMajin"))
                                    break
                                case _:
                                    DBO_FAIL("LMT_UPDATE_CHARACTER_LIST, Invalid race type : " << pLOBBY_CHARACTER.tSummary.byRace)
                                    break

                            m_CharSlot[i].srfRace.SetRectWH(rect.left, rect.top, m_CharSlot[i].srfRace.GetWidth(), m_CharSlot[i].srfRace.GetHeight())
                            m_CharSlot[i].m_bHaveChar = True
                            m_CharSlot[i].m_pTextStatic.Show(False)
                        else:
                            m_CharSlot[i].pName.Clear()
                            m_CharSlot[i].pLevel.Clear()
                            m_CharSlot[i].m_bHaveChar = False
                            m_CharSlot[i].m_byState = CHAR_STATE_NORMAL

                            m_CharSlot[i].pButton[CHAR_STATE_NORMAL].Show(True)
                            m_CharSlot[i].pButton[CHAR_STATE_RESERVATED_DEL].Show(False)
                            m_CharSlot[i].m_pTextStatic.Show(True)

                    SetDelButton()

                    break
            case LMT_SELECT_CHARACTER:
                SetDelButton()
                SelectSlot(pEvent.fValue)
                break
    elif msg.Id == g_EventCharStageStateEnter:
        pEvent = SDboEventCharStageStateEnter(msg.pData)

        if pEvent.byState == CHAR_STATE_SELECT_IDLE:
            EnableButtons(True)
        else:
            EnableButtons(False)

    NTL_RETURNVOID()
