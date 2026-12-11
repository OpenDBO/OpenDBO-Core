# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/PetitionSatisfactionGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/PetitionSatisfactionGui.cpp` (153 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from PetitionSatisfactionGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# cleint
from DialogManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from PetitionManager import *  # noqa: F403 (it is fine)

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    ,m_iSelectedIndex(CUSTOMERSATISFACTION_INVALID)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CPetitionSatisfaction::Create" )

    if not CNtlPLGui.Create("gui\\PetitionSatisfaction.rsr", "gui\\PetitionSatisfaction.srf", "gui\\PetitionSatisfaction.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_QUICKSLOT)

    # 다이얼로그 제목
    m_pDialogName = (gui.CStaticBox*)GetComponent( "stbDialogName" )
    m_pDialogName.SetPosition(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y)
    m_pDialogName.SetText( GetDisplayStringManager().GetString("DST_PETITION_SATISFACTION_TITLE") )

    # 안내 메세지
    m_pMessage = (gui.CStaticBox*)GetComponent( "stbComment" )
    m_pMessage.SetText( GetDisplayStringManager().GetString("DST_PETITION_SATISFACTION_COMMENT") )

    # 만족도 텍스트
    m_pToggleText[0] = (gui.CStaticBox*)GetComponent( "stbGreat" )
    m_pToggleText[0].SetText( GetDisplayStringManager().GetString("DST_PETITION_SATISFACTION_GREAT") )

    m_pToggleText[1] = (gui.CStaticBox*)GetComponent( "stbGood" )
    m_pToggleText[1].SetText( GetDisplayStringManager().GetString("DST_PETITION_SATISFACTION_GOOD") )

    m_pToggleText[2] = (gui.CStaticBox*)GetComponent( "stbNotBad" )
    m_pToggleText[2].SetText( GetDisplayStringManager().GetString("DST_PETITION_SATISFACTION_NOT_BAD") )

    m_pToggleText[3] = (gui.CStaticBox*)GetComponent( "stbBad" )
    m_pToggleText[3].SetText( GetDisplayStringManager().GetString("DST_PETITION_SATISFACTION_BAD") )

    m_pToggleText[4] = (gui.CStaticBox*)GetComponent( "stbWorst" )
    m_pToggleText[4].SetText( GetDisplayStringManager().GetString("DST_PETITION_SATISFACTION_WORST") )

    # 닫기 버튼
    m_pCloseButton = (gui.CButton*)GetComponent( "ExitButton" )
    m_slotCloseButton = m_pCloseButton.SigClicked().Connect(self, CPetitionSatisfaction.OnClicked_CloseButton)

    # 만족도 선택 라디오 버튼
    m_pRadioButton[0] = (gui.CButton*)GetComponent( "btnGreat" )
    m_pRadioButton[0].SetToggleMode(True)
    m_slotRadioButton[0] = m_pRadioButton[0].SigToggled().Connect(self, CPetitionSatisfaction.OnClicked_RadioToggleButton)

    m_pRadioButton[1] = (gui.CButton*)GetComponent( "btnGood" )
    m_pRadioButton[1].SetToggleMode(True)
    m_slotRadioButton[1] = m_pRadioButton[1].SigToggled().Connect(self, CPetitionSatisfaction.OnClicked_RadioToggleButton)

    m_pRadioButton[2] = (gui.CButton*)GetComponent( "btnNotBad" )
    m_pRadioButton[2].SetToggleMode(True)
    m_slotRadioButton[2] = m_pRadioButton[2].SigToggled().Connect(self, CPetitionSatisfaction.OnClicked_RadioToggleButton)

    m_pRadioButton[3] = (gui.CButton*)GetComponent( "btnBad" )
    m_pRadioButton[3].SetToggleMode(True)
    m_slotRadioButton[3] = m_pRadioButton[3].SigToggled().Connect(self, CPetitionSatisfaction.OnClicked_RadioToggleButton)

    m_pRadioButton[4] = (gui.CButton*)GetComponent( "btnWorst" )
    m_pRadioButton[4].SetToggleMode(True)
    m_slotRadioButton[4] = m_pRadioButton[4].SigToggled().Connect(self, CPetitionSatisfaction.OnClicked_RadioToggleButton)

    # 만족도 보내기 버튼
    m_pSendButton = (gui.CButton*)GetComponent( "btnSend" )
    m_pSendButton.SetText( GetDisplayStringManager().GetString("DST_PETITION_SEND") )
    m_slotSendButton = m_pSendButton.SigClicked().Connect(self, CPetitionSatisfaction.OnClicked_SendButton)

    m_petitionID = GetPetitionManager().GetPetitionID()
    m_GMID = GetPetitionManager().GetChattingGMID()

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CPetitionSatisfaction::Destroy")

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def OnClicked_CloseButton(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog(DIALOG_PETITION_SATISFACTION)

def OnClicked_RadioToggleButton(self, pComponent, bToggled) -> "VOID":
    for i in range(0, dTEMP_GG):
        if m_pRadioButton[i] == pComponent:
            m_pRadioButton[i].SetDown(True)
            m_iSelectedIndex = i
        else:
            m_pRadioButton[i].SetDown(False)

def OnClicked_SendButton(self, pComponent) -> "VOID":
    if m_iSelectedIndex == CUSTOMERSATISFACTION_INVALID:
        return

    GetDboGlobal().GetChatPacketGenerator().SendPetitionSatisfaction(m_petitionID, m_iSelectedIndex)
    GetDialogManager().CloseDialog(DIALOG_PETITION_SATISFACTION)

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)

    if not bOpen:
        CDboEventGenerator.PetitionPostEvent(PETITON_FINISH_RESEARCH_SATISFACTION)

    return 1
