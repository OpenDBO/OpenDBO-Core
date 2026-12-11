# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SideDialogControlGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/SideDialogControlGui.cpp` (369 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from SideDialogControlGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# dbo
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from SideDialogManager import *  # noqa: F403 (it is fine)
from SideDialogMiniGui import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    dCOUNT_USABLE_LEFT_AND_RIGHT_BUTTON = 2
    dMAX_BUTTON_VISILE = 6

    dBUTTON_START_X = 17
    dBUTTON_GAP = 1

    dADD_BUTTON = lambda ButtonType, ComponentName, Tooltip, SideDialogType: None
    { \
    m_aButtonType[ButtonType].pButton = (gui.CButton*)GetComponent( ComponentName ); \
    m_aButtonType[ButtonType].pButton.SetToolTip(Tooltip); \
    m_aButtonType[ButtonType].uiSideDialogType = SideDialogType
    \
    m_aButtonType[ButtonType].slotButton = m_aButtonType[ButtonType].pButton.SigClicked().Connect(self, CSideDialogControlGui.OnClick_ButtonType); \


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_byVisibleStart(1)
,m_pSideDialogMiniGui(None)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CSideDialogControlGui::Create" )

    if not CNtlPLGui.Create("", "gui\\SideDialogControl.srf", "gui\\SideDialogControl.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_SIDE_DIALOG)

    # 왼쪽 버튼
    m_pLeftButton = (gui.CButton*)GetComponent( "btnLeft" )
    m_slotLeftButton = m_pLeftButton.SigClicked().Connect(self, CSideDialogControlGui.OnClick_LeftButton)

    # 오른쪽 버튼
    m_pRightButton = (gui.CButton*)GetComponent( "btnRight" )
    m_slotRightButton = m_pRightButton.SigClicked().Connect(self, CSideDialogControlGui.OnClick_RightButton)


    dADD_BUTTON(BUTTONTYPE_TMQ, "btnTMQ", GetDisplayStringManager().GetString("DST_SIDEDLG_TITLE_TMQINFO"), SDIALOG_TMQ_STATUS)
    dADD_BUTTON(BUTTONTYPE_PCVIEW, "btnPCView", GetDisplayStringManager().GetString("DST_SIDEDLG_TITLE_TARGETITEMINFO"), SDIALOG_SCOUTER_PC_VIEWER)
    dADD_BUTTON(BUTTONTYPE_RANKBATTLE, "btnRankBattle", GetDisplayStringManager().GetString("DST_SIDEDLG_TITLE_RANKBATTLEINFO"), SDIALOG_RANKBATTLE_INFO)
    dADD_BUTTON(BUTTONTYPE_QUESTINDICATE, "btnQuestIndicate", GetDisplayStringManager().GetString("DST_SIDEDLG_TITLE_QUESTINDICATOR"), SDIALOG_QUEST_INDICATOR)
    dADD_BUTTON(BUTTONTYPE_BUDOKAI_MINOR, "btnBudokaiMinor", GetDisplayStringManager().GetString("DST_BUDOKAI_REQUEST_MINOR"), SDIALOG_BUDOKAI_MINORMATCH_INFO)
    dADD_BUTTON(BUTTONTYPE_BUDOKAI_MAJOR, "btnBudokaiMajor", GetDisplayStringManager().GetString("DST_BUDOKAI_REQUEST_MAJOR"), SDIALOG_BUDOKAI_MAJORMATCH_INFO)
    dADD_BUTTON(BUTTONTYPE_BUDOKAI_FINAL, "btnBudokaiFinal", GetDisplayStringManager().GetString("DST_BUDOKAI_REQUEST_FINAL"), SDIALOG_BUDOKAI_FINALMATCH_INFO)
    dADD_BUTTON(BUTTONTYPE_BUDOKAI_FINAL, "btnDojoScramble", GetDisplayStringManager().GetString("DST_DOJO_SCRAMBLE_TITLE"), SDIALOG_SCRAMBLE_STATUS)

    dADD_BUTTON(BUTTONTYPE_CCBD, "btnCCBD", GetDisplayStringManager().GetString("DST_CCBD"), SDIALOG_CCBD_STATUS)
    dADD_BUTTON(BUTTONTYPE_DWC, "btnDWC", GetDisplayStringManager().GetString("DST_DWC_TITLE"), SDIALOG_DWC_STATUS)


    m_pSideDialogMiniGui = NTL_NEW CSideDialogMiniGui("SideDialogMini")
    if not m_pSideDialogMiniGui.Create():
        m_pSideDialogMiniGui.Destroy()
        NTL_DELETE(m_pSideDialogMiniGui)
        NTL_RETURN(False)
    CNtlPLGuiManager.GetInstance().AddGui(m_pSideDialogMiniGui)

    m_slotMove = m_pThis.SigMove().Connect( self, CSideDialogControlGui.OnMove )

    LinkMsg(g_EventSideDialog)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CSideDialogControlGui::Destroy")

    m_listEnableButton.clear()

    if m_pSideDialogMiniGui:
        CNtlPLGuiManager.GetInstance().RemoveGui(m_pSideDialogMiniGui)
        m_pSideDialogMiniGui.Destroy()
        NTL_DELETE(m_pSideDialogMiniGui)

    UnLinkMsg(g_EventSideDialog)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SelectButtonType(self, uiDialogType) -> "RwBool":
    it = m_listEnableButton.begin()
    while True:  # was: for(; it != m_listEnableButton.end() ; ++it)  TODO(snake): figure out what this loop does
        pButtonType = *it
        if pButtonType.uiSideDialogType == uiDialogType:
            if GetSideDialogManager().OpenDialog(pButtonType.uiSideDialogType):
                m_pSideDialogMiniGui.Inactive()
                return True
            else:
                return False

    return False

def ArrangeButtons(self, bOpenStartIndex=False */) -> "VOID":
    if m_listEnableButton.size() < dCOUNT_USABLE_LEFT_AND_RIGHT_BUTTON:
        byCount = 0
        it = m_listEnableButton.begin()
        while True:  # was: for(; it != m_listEnableButton.end() ; ++it)  TODO(snake): figure out what this loop does
            byCount += 1

            # 화면에 보이는 버튼중 첫 번째에 해당하는 다이얼로그를 연다
            if m_byVisibleStart == byCount:
                if bOpenStartIndex:
                    pButtonType = *it
                    GetSideDialogManager().OpenDialog(pButtonType.uiSideDialogType)

                break

        GetDialogManager().CloseDialog(DIALOG_SIDEDIALOG_CONTROLLER)
    else:
        byCount = 0
        iButtonX = dBUTTON_START_X
        it = m_listEnableButton.begin()
        while True:  # was: for(; it != m_listEnableButton.end() ; ++it)  TODO(snake): figure out what this loop does
            byCount += 1

            pButtonType = *it
            if m_byVisibleStart <= byCount and byCount <= dMAX_BUTTON_VISILE:
                # 화면에 보이는 버튼중 첫 번째에 해당하는 다이얼로그를 연다
                if m_byVisibleStart == byCount:
                    if bOpenStartIndex:
                        GetSideDialogManager().OpenDialog(pButtonType.uiSideDialogType)

                pButtonType.pButton.SetPosition(iButtonX, 0)
                pButtonType.pButton.Show(True)

                iButtonX += pButtonType.pButton.GetWidth() + dBUTTON_GAP
            else:
                pButtonType.pButton.Show(False)

        GetDialogManager().OpenDialog(DIALOG_SIDEDIALOG_CONTROLLER)

    if m_listEnableButton.size() > dMAX_BUTTON_VISILE:
        m_pLeftButton.Show(True)
        m_pRightButton.Show(True)
    else:
        m_pLeftButton.Show(False)
        m_pRightButton.Show(False)

def AddButton(self, uiSideDialogType) -> "VOID":
    # 이미 등록이 되어 있으면 리턴
    it = m_listEnableButton.begin()
    while True:  # was: for(; it != m_listEnableButton.end() ; ++it)  TODO(snake): figure out what this loop does
        pButtonType = *it
        if pButtonType.uiSideDialogType == uiSideDialogType:
            return

    for i in range(0, NUM_BUTTONTYPE):
        if m_aButtonType[i].uiSideDialogType == uiSideDialogType:
            m_listEnableButton.push_back(m_aButtonType[i])

            # 현재 Add되는 것이 표시되니 기존의 최소화된 다이얼로그는 표시할 필요가 없다
            m_pSideDialogMiniGui.Inactive()
            break

    ArrangeButtons()

def DelButton(self, uiSideDialogType) -> "VOID":
    byCount = 0
    it = m_listEnableButton.begin()
    while True:  # was: for(; it != m_listEnableButton.end() ; ++it)  TODO(snake): figure out what this loop does
        byCount += 1

        pButtonType = *it
        if pButtonType.uiSideDialogType == uiSideDialogType:
            if m_byVisibleStart > byCount:
                m_byVisibleStart -= 1

            if m_listEnableButton.size() - m_byVisibleStart > dMAX_BUTTON_VISILE:
                m_byVisibleStart -= 1

            pButtonType.pButton.Show(False)
            m_listEnableButton.erase(it)

            if m_pSideDialogMiniGui.GetSideDialogType() == uiSideDialogType:
                m_pSideDialogMiniGui.Inactive()

            ArrangeButtons(True)

            return

def OnClick_LeftButton(self, pComponent) -> "VOID":
    if m_byVisibleStart > 1:
        m_byVisibleStart -= 1
        m_pSideDialogMiniGui.Inactive()
        ArrangeButtons()

def OnClick_RightButton(self, pComponent) -> "VOID":
    if m_byVisibleStart + dMAX_BUTTON_VISILE < (m_listEnableButton.size() + 1):
        m_byVisibleStart += 1
        m_pSideDialogMiniGui.Inactive()
        ArrangeButtons()

def OnClick_ButtonType(self, pComponent) -> "VOID":
    for i in range(0, NUM_BUTTONTYPE):
        if m_aButtonType[i].pButton == pComponent:
            if GetSideDialogManager().OpenDialog(m_aButtonType[i].uiSideDialogType):
                m_pSideDialogMiniGui.Inactive()

def OnMove(self, iOldX, iOldY) -> "VOID":
    m_pSideDialogMiniGui.SetPosition(GetDboGlobal().GetScreenWidth() - m_pSideDialogMiniGui.GetWidth() - dDIALOG_CLEINT_EDGE_GAP, GetPosition().bottom)

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        if m_listEnableButton.size() < dCOUNT_USABLE_LEFT_AND_RIGHT_BUTTON:
            return -1

        Show(True)
    else:
        Show(False)

    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CSideDialogControlGui::HandleEvents")

    if msg.Id == g_EventSideDialog:
        pEvent = SDBoEventSideDialog( msg.pData )

        match pEvent.byMessage:
            case SDIALOG_MESSAGE_CONTROLLER_ADD_BUTTON:
                AddButton(pEvent.uiExData)
                break
            case SDIALOG_MESSAGE_CONTROLLER_DEL_BUTTON:
                DelButton(pEvent.uiExData)
                break
            case SDIALOG_MESSAGE_MINIMIZE:
                for i in range(0, NUM_BUTTONTYPE):
                    if m_aButtonType[i].uiSideDialogType == pEvent.uiSrcSDialog:
                        # 사이드 다이얼로그 공통 최소화 GUI를 보여준다
                        m_pSideDialogMiniGui.Active(m_aButtonType[i].uiSideDialogType, m_aButtonType[i].pButton.GetToolTip().c_str())
                        break
                break
            case SDIALOG_MESSAGE_INACTIVE:
                m_pSideDialogMiniGui.Inactive()
                break

    NTL_RETURNVOID()
