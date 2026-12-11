# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GMSatisfactionGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/GMSatisfactionGui.cpp` (164 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from GMChatGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# cleint
from DialogManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from PetitionManager import *  # noqa: F403 (it is fine)

dGM_TEXT_COLOR = RGB(255, 219, 71)

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CGMChatGui::Create" )

    if not CNtlPLGui.Create("gui\\GMChat.rsr", "gui\\GMChat.srf", "gui\\GMChat.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_CHATTING)

    # 다이얼로그 제목
    m_pDialogName = (gui.CStaticBox*)GetComponent( "stbDialogName" )
    m_pDialogName.SetPosition(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y)
    awcBuffer = L""
    swprintf_s(awcBuffer, 256, L"GM 대화창 : ", GetPetitionManager().GetChattingGMName() )
    m_pDialogName.SetText( awcBuffer )

    # 대화내용
    m_pOutDisplay = (gui.COutputBox*)GetComponent( "outputDisplay" )
    m_pOutDisplay.SetLineSpace(CHAT_DISP_LINE_GAP)
    m_pOutDisplay.SetMaxLine(CHAT_DISP_MAX_LINE)

    # IME 상태
    m_pIME = (gui.CStaticBox*)GetComponent( "stbIME" )
    OnIMEChange( m_pInput.GetCurrentIMEState() )

    # 유저 인풋창
    m_pInput = (gui.CInputBox*)GetComponent( "inbChat" )

    # sig
    m_slotGotFocus = m_pInput.SigGotFocus().Connect( self, CGMChatGui.OnGotFocus )
    m_slotLostFocus = m_pInput.SigLostFocus().Connect( self, CGMChatGui.OnLostFocus )
    m_slotReturn = m_pInput.SigReturnPressed().Connect( self, CGMChatGui.OnInputReturn )
    m_slotIMEChange = m_pInput.SigIMEChanged().Connect( self, CGMChatGui.OnIMEChange )
    m_slotCaptureWheelMove = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect( self, CGMChatGui.OnCaptureWheelMove )

    Show(True)

    LinkMsg(g_EventResize)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CGMChatGui::Destroy")

    UnLinkMsg(g_EventResize)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SetGMText(self, pwcText) -> "VOID":
    if not pwcText:
        return

    m_pOutDisplay.AddText( pwcText, dGM_TEXT_COLOR )

def OnGotFocus(self) -> "VOID":
    GetDboGlobal().GetGameData().bChatMode = True

def OnLostFocus(self) -> "VOID":
    GetDboGlobal().GetGameData().bChatMode = False

def OnInputReturn(self) -> "VOID":
    if m_pInput.GetLength() == 0:
        return

    uiGMID = GetPetitionManager().GetChattingGMID()

    GetDboGlobal().GetChatPacketGenerator().SendPetitionChatUserSayReq(uiGMID, m_pInput.GetText() )
    m_pOutDisplay.AddText( m_pInput.GetText() )

    m_pInput.Clear()

def OnIMEChange(self, uiIMEState) -> "VOID":
    if uiIMEState == 0:
        m_pIME.SetText( GetDisplayStringManager().GetString( DST_CHAT_IME_ENG ) )
    else:
        m_pIME.SetText( GetDisplayStringManager().GetString( DST_CHAT_IME_KOR ) )

def OnCaptureWheelMove(self, iFlag, sDelta, pos) -> "VOID":
    if not IsShow():
        return

    if m_pThis.GetParent().GetChildComponentReverseAt( pos.x, pos.y ) != m_pThis:
        return

    if m_pThis.PosInRect( pos.x, pos.y ) != gui.CComponent.INRECT:
        return

    if sDelta < 0:
        m_pOutDisplay.NextLine()
    else:
        m_pOutDisplay.PrevLine()

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)
    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CGMChatGui::HandleEvents")

    if msg.Id == g_EventResize:
        Logic_LocateDialog_in_CleintRect(self, True)

    NTL_RETURNVOID()
