# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GMPopupGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/GMPopupGui.cpp` (557 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from GMPopupGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlWorldConceptTB import *  # noqa: F403 (it is fine)
from NtlWorldConcept import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

# dbo
from DialogPriority import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DialogDefine import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)


dVISIBLE_LIST_COUNT = 5
dBUTTON_START_Y = 16
dBUTTON_GAP_Y = 24

dCAMERA_LOC_COUNT = 3
dCAMERA_MOVE_COUNT = 4

dPORTAL_LOCATION_WORLD = L"World"
dPORTAL_LOCATION_HELIPORT = L"Budokai gate"


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_ePopupType(INVALID_POPUP)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CGMPopupGui::Create" )

    if not CNtlPLGui.Create("gui\\Observer.rsr", "gui\\GMPopup.srf", "gui\\GMPopup.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority( dDIALOGPRIORITY_QUICKSLOT )

    m_pScrollbar = (gui.CScrollBar*)GetComponent("scbScroll")

    # sig
    m_slotServerScrollChanged = m_pScrollbar.SigValueChanged().Connect( self, CGMPopupGui.OnScrollChanged )
    m_slotServerScrollSliderMoved = m_pScrollbar.SigSliderMoved().Connect( self, CGMPopupGui.OnScrollChanged )
    m_slotCaptureWheelMove = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect( self, CGMPopupGui.OnCaptureWheelMove )

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CGMPopupGui::Destroy")

    RemoveAllMenu()

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def RefreshList(self, iOffset) -> "VOID":
    uiCount = 0
    iY = dBUTTON_START_Y
    it = m_listButtons.begin()

    while True:  # was: for(; it != m_listButtons.end() ; ++it)  TODO(snake): figure out what this loop does
        pPopButton = *it

        if iOffset <= uiCount and uiCount < iOffset + dVISIBLE_LIST_COUNT:
            pPopButton.pButton.SetPosition(7, iY)
            pPopButton.pButton.Show(True)

            iY += dBUTTON_GAP_Y
        else:
            pPopButton.pButton.Show(False)

        uiCount += 1

def AddButton(self, pPopButton, pwcText) -> "gui.CButton":
    rect: "CRectangle" = None
    rect.SetRectWH(7, 0, 131, 23)
    pPopButton.pButton = NTL_NEW gui.CButton(rect, "", GetNtlGuiManager().GetSurfaceManager().GetSurface( "gui\\GMPopup.srf", "srfBtnButtonUp" ), GetNtlGuiManager().GetSurfaceManager().GetSurface( "gui\\GMPopup.srf", "srfBtnButtonDown" ), GetNtlGuiManager().GetSurfaceManager().GetSurface( "gui\\GMPopup.srf", "srfBtnButtonUp" ), GetNtlGuiManager().GetSurfaceManager().GetSurface( "gui\\GMPopup.srf", "srfBtnButtonUp" ), NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_DISABLE_COLOR, GUI_BUTTON_DOWN_COORD_X, GUI_BUTTON_DOWN_COORD_Y, m_pThis, GetNtlGuiManager().GetSurfaceManager() )

    pPopButton.pButton.SetText(pwcText)
    pPopButton.slotButton = pPopButton.pButton.SigClicked().Connect(self, CGMPopupGui.OnClicked_Buttons)

    # 반환하지 않아도 되지만 그냥 ;;
    return pPopButton.pButton

def AddCancelButton(self) -> "VOID":
    pPopButton = NTL_NEW sPopButton
    pPopButton.pButton = AddButton(pPopButton, GetDisplayStringManager().GetString("DST_LOBBY_CANCLE2") )
    pPopButton.uiCount = 100  # 의미 없다
    pPopButton.bCancelButton = True
    m_listButtons.push_back(pPopButton)

def RemoveAllMenu(self) -> "VOID":
    it = m_listButtons.begin()
    while True:  # was: for(; it != m_listButtons.end() ; ++it)  TODO(snake): figure out what this loop does
        pPopButton = *it
        NTL_DELETE(pPopButton.pButton)
        NTL_DELETE(pPopButton)
    m_listButtons.clear()
    m_pScrollbar.SetMaxValue(0)
    m_pScrollbar.SetRange(0, m_pScrollbar.GetMaxValue())

def SetBudokaiInfo(self, byMatchType, byMatchWorldType, byMatchDepth, byStateCount, aStateList) -> "VOID":
    m_BudokaiButtonInfo.byMatchType = byMatchType
    m_BudokaiButtonInfo.byMatchWorldType = byMatchWorldType
    m_BudokaiButtonInfo.byMatchDepth = byMatchDepth
    m_BudokaiButtonInfo.byStateCount = byStateCount
    memcpy(m_BudokaiButtonInfo.aStateList, aStateList, len(sBUDOKAI_GM_MATCH_PROGRESS_STATE)*byStateCount)

def PopupType(self, eType) -> "VOID":
    if eType >= INVALID_POPUP:
        DBO_FAIL("Invalid type")
        return

    RemoveAllMenu()

    m_ePopupType = eType

    match m_ePopupType:
        case POPUP_PORTAL:
            SetMenu_Portal()
            break
        case POPUP_CAMERA_LOC:
            SetMenu_CameraLoc()
            break
        case POPUP_CAMERA_MOVE:
            SetMenu_CameraMove()
            break
        case POPUP_PLAYER_INFO:
            SetMenu_PlayerInfo()
            break
        case POPUP_BUDOKAI_TEAM:
            SetMenu_BudokaiTeam()
            break
        case POPUP_BUDOKAI_INDIVIDIAUL:
            SetMenu_BudokaiIndividual()
            break
        case _:
            DBO_FAIL("Invalid Pop type")
            return

def SetMenu_Portal(self) -> "VOID":
    dADDITIONAL_LOCATION = 3

    WCHAR awcBuffer[dADDITIONAL_LOCATION][32] = [L"Budokai Team", L"Budokai Individual", L"Leave Budokai"]
    bTenkaichibudokai = False
    pWORLD_INFO = Logic_GetActiveWorldInfo()
    uiCount = 0

    # 천하제일 무도회장 혹은 본래의 월드로....
    if pWORLD_INFO.sRuleInfo.byRuleType == GAMERULE_MINORMATCH or pWORLD_INFO.sRuleInfo.byRuleType == GAMERULE_MAJORMATCH or pWORLD_INFO.sRuleInfo.byRuleType == GAMERULE_FINALMATCH or pWORLD_INFO.sRuleInfo.byRuleType == GAMERULE_TEINKAICHIBUDOKAI:
        bTenkaichibudokai = True

    pPopButton = NTL_NEW sPopButton

    if bTenkaichibudokai:
        pPopButton.pButton = AddButton(pPopButton, dPORTAL_LOCATION_WORLD )
    else:
        pPopButton.pButton = AddButton(pPopButton, dPORTAL_LOCATION_HELIPORT )

    pPopButton.uiCount = uiCount
    pPopButton.bCancelButton = False
    m_listButtons.push_back(pPopButton)

    uiCount += 1

    # 기타 지역
    for i in range(0, dADDITIONAL_LOCATION):
        pPopButtonNew = NTL_NEW sPopButton

        pPopButtonNew.pButton = AddButton(pPopButtonNew, awcBuffer[i])
        pPopButtonNew.uiCount = uiCount
        pPopButtonNew.bCancelButton = False

        m_listButtons.push_back(pPopButtonNew)

        uiCount += 1

    AddCancelButton()

    m_pScrollbar.SetMaxValue(m_listButtons.size() - dVISIBLE_LIST_COUNT)
    m_pScrollbar.SetRange(0, m_pScrollbar.GetMaxValue())
    RefreshList(0)

def SetMenu_CameraLoc(self) -> "VOID":
    awcBuffer = L""

    for i in range(0, dCAMERA_LOC_COUNT):
        pPopButton = NTL_NEW sPopButton

        swprintf_s(awcBuffer, 32, L"Camera Loc %d", i)

        pPopButton.pButton = AddButton(pPopButton, awcBuffer)
        pPopButton.uiCount = i
        pPopButton.bCancelButton = False

        m_listButtons.push_back(pPopButton)

    AddCancelButton()

    m_pScrollbar.SetMaxValue(m_listButtons.size() - dVISIBLE_LIST_COUNT)
    m_pScrollbar.SetRange(0, m_pScrollbar.GetMaxValue())
    RefreshList(0)

def SetMenu_CameraMove(self) -> "VOID":
    awcBuffer = L""

    for i in range(0, dCAMERA_MOVE_COUNT):
        pPopButton = NTL_NEW sPopButton

        swprintf_s(awcBuffer, 32, L"Camera move %d", i)

        pPopButton.pButton = AddButton(pPopButton, awcBuffer)
        pPopButton.uiCount = i
        pPopButton.bCancelButton = False

        m_listButtons.push_back(pPopButton)

    AddCancelButton()

    m_pScrollbar.SetMaxValue(m_listButtons.size() - dVISIBLE_LIST_COUNT)
    m_pScrollbar.SetRange(0, m_pScrollbar.GetMaxValue())
    RefreshList(0)

def SetMenu_PlayerInfo(self) -> "VOID":
    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_T_BUDOKAI) )
    if not pTBWorldConcept:
        AddCancelButton()
        m_pScrollbar.SetMaxValue(m_listButtons.size() - dVISIBLE_LIST_COUNT)
        m_pScrollbar.SetRange(0, m_pScrollbar.GetMaxValue())
        RefreshList(0)
        return

    pMap_TBMembers = pTBWorldConcept.GetMembers()
    if not pMap_TBMembers:
        AddCancelButton()
        m_pScrollbar.SetMaxValue(m_listButtons.size() - dVISIBLE_LIST_COUNT)
        m_pScrollbar.SetRange(0, m_pScrollbar.GetMaxValue())
        RefreshList(0)
        return

    it = pMap_TBMembers.begin()

    while True:  # was: for(; it != pMap_TBMembers->end() ; ++it)  TODO(snake): figure out what this loop does
        pBudokaiMember = it.second
        pPopButton = NTL_NEW sPopButton

        pPopButton.pButton = AddButton(pPopButton, pBudokaiMember.wstrName.c_str())
        pPopButton.hPlayer = pBudokaiMember.hSerial
        pPopButton.bCancelButton = False

        m_listButtons.push_back(pPopButton)

    AddCancelButton()

    m_pScrollbar.SetMaxValue(m_listButtons.size() - dVISIBLE_LIST_COUNT)
    m_pScrollbar.SetRange(0, m_pScrollbar.GetMaxValue())
    RefreshList(0)

def SetMenu_BudokaiTeam(self) -> "VOID":
    awcBuffer = L""

    for i in range(0, m_BudokaiButtonInfo.byStateCount):
        match m_BudokaiButtonInfo.aStateList[i].byProgressState:
            case BUDOKAI_GM_MATCH_PROGRESS_STATE_READY:
                swprintf_s(awcBuffer, 32, L"(Ready)Team %d", i)
                break
            case BUDOKAI_GM_MATCH_PROGRESS_STATE_RUN:
                swprintf_s(awcBuffer, 32, L"(Run)Team %d", i)
                break
            case BUDOKAI_GM_MATCH_PROGRESS_STATE_FINISHED:
                swprintf_s(awcBuffer, 32, L"(Finish)Team %d", i)
                break
            case _:
                DBO_FAIL("Invalid budokai progress type : " << m_BudokaiButtonInfo.aStateList[i].byProgressState)
                continue

        pPopButton = NTL_NEW sPopButton

        pPopButton.pButton = AddButton(pPopButton, awcBuffer)
        pPopButton.uiCount = i
        pPopButton.bCancelButton = False

        if m_BudokaiButtonInfo.aStateList[i].byProgressState == BUDOKAI_GM_MATCH_PROGRESS_STATE_FINISHED:
            pPopButton.pButton.ClickEnable(False)

        m_listButtons.push_back(pPopButton)

    AddCancelButton()

    m_pScrollbar.SetMaxValue(m_listButtons.size() - dVISIBLE_LIST_COUNT)
    m_pScrollbar.SetRange(0, m_pScrollbar.GetMaxValue())
    RefreshList(0)

def SetMenu_BudokaiIndividual(self) -> "VOID":
    awcBuffer = L""

    for i in range(0, m_BudokaiButtonInfo.byStateCount):
        match m_BudokaiButtonInfo.aStateList[i].byProgressState:
            case BUDOKAI_GM_MATCH_PROGRESS_STATE_READY:
                swprintf_s(awcBuffer, 32, L"(Ready)Indiv %d", i)
                break
            case BUDOKAI_GM_MATCH_PROGRESS_STATE_RUN:
                swprintf_s(awcBuffer, 32, L"(Run)Indiv %d", i)
                break
            case BUDOKAI_GM_MATCH_PROGRESS_STATE_FINISHED:
                swprintf_s(awcBuffer, 32, L"(Finish)Indiv %d", i)
                break
            case _:
                DBO_FAIL("Invalid budokai progress type : " << m_BudokaiButtonInfo.aStateList[i].byProgressState)
                continue

        pPopButton = NTL_NEW sPopButton

        swprintf_s(awcBuffer, 32, L"Individual %d", i)

        pPopButton.pButton = AddButton(pPopButton, awcBuffer)
        pPopButton.uiCount = i
        pPopButton.bCancelButton = False

        if m_BudokaiButtonInfo.aStateList[i].byProgressState == BUDOKAI_GM_MATCH_PROGRESS_STATE_FINISHED:
            pPopButton.pButton.ClickEnable(False)

        m_listButtons.push_back(pPopButton)

    AddCancelButton()

    m_pScrollbar.SetMaxValue(m_listButtons.size() - dVISIBLE_LIST_COUNT)
    m_pScrollbar.SetRange(0, m_pScrollbar.GetMaxValue())
    RefreshList(0)

def OnClicked_Buttons(self, pComponent) -> "VOID":
    it = m_listButtons.begin()

    while True:  # was: for(; it != m_listButtons.end() ; ++it)  TODO(snake): figure out what this loop does
        pPopButton = *it

        if pPopButton.pButton != pComponent:
            continue

        if pPopButton.bCancelButton == False:
            match m_ePopupType:
                case POPUP_PORTAL:
                    if pPopButton.uiCount == 0:
                        wstrText = pPopButton.pButton.GetTextComponent().GetText()

                        if wcscmp(wstrText.c_str(), dPORTAL_LOCATION_HELIPORT) == 0:
                            GetDboGlobal().GetGamePacketGenerator().SendGMBudokaiServerEnterReq()
                        elif wcscmp(wstrText.c_str(), dPORTAL_LOCATION_WORLD) == 0:
                            GetDboGlobal().GetGamePacketGenerator().SendGMBudokaiServerLeaveReq()
                    elif pPopButton.uiCount == 1:
                        if GetDboGlobal().GetGamePacketGenerator().SendGMBudokaiMatchProgressInfoReq(BUDOKAI_MATCH_TYPE_TEAM):
                            CDboEventGenerator.ObserverMenu(OBSERVER_TENKAICHI_MATCH_DATA_REQ)
                    elif pPopButton.uiCount == 2:
                        if GetDboGlobal().GetGamePacketGenerator().SendGMBudokaiMatchProgressInfoReq(BUDOKAI_MATCH_TYPE_INDIVIDIAUL):
                            CDboEventGenerator.ObserverMenu(OBSERVER_TENKAICHI_MATCH_DATA_REQ)
                    elif pPopButton.uiCount == 3:
                        GetDboGlobal().GetGamePacketGenerator().SendGMBudokaiMatchArenaLeaveReq()

                    break
                case POPUP_CAMERA_LOC:
                    CNtlSLEventGenerator.CameraObserver(E_OBSERVER_TYPE_STATIC, pPopButton.uiCount)
                    break
                case POPUP_CAMERA_MOVE:
                    CNtlSLEventGenerator.CameraObserver(E_OBSERVER_TYPE_NODE, pPopButton.uiCount)
                    break
                case POPUP_PLAYER_INFO:
                    CDboEventGenerator.ObserverMenu(OBSERVER_SHOW_PLAYER_INFO, pPopButton.hPlayer)
                    break
                case POPUP_BUDOKAI_TEAM:
                    case POPUP_BUDOKAI_INDIVIDIAUL:
                        GetDboGlobal().GetGamePacketGenerator().SendGMBudokaiMatchArenaEnterReq(m_BudokaiButtonInfo.byMatchType, m_BudokaiButtonInfo.byMatchWorldType, m_BudokaiButtonInfo.byMatchDepth, m_BudokaiButtonInfo.aStateList[pPopButton.uiCount].byMatchIndex)
                        break
                case _:
                    DBO_FAIL("Invalid popup type")
                    break

    CDboEventGenerator.ObserverMenuPost(OBSERVER_SELECT_POPUPMENU)

def OnScrollChanged(self, iOffset) -> "VOID":
    RefreshList(iOffset)

def OnCaptureWheelMove(self, iFlag, sDelta, pos) -> "VOID":
    if not IsShow():
        return

    if m_pThis.GetParent().GetChildComponentReverseAt( pos.x, pos.y ) != m_pThis:
        return

    if m_pThis.PosInRect( pos.x, pos.y ) != gui.CComponent.INRECT:
        return

    iValue = m_pScrollbar.GetValue()
    iMaxValue = m_pScrollbar.GetMaxValue()

    if sDelta < 0:
        iValue += 1
    else:
        iValue -= 1

    if iValue < 0:
        iValue = 0
    elif iValue > iMaxValue:
        iValue = iMaxValue

    m_pScrollbar.SetValue( iValue )

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        Show(True)
    else:
        Show(False)
        m_ePopupType = INVALID_POPUP
        RemoveAllMenu()

    return 1
