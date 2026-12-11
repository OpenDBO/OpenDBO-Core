# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GMChatGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/GMChatGui.cpp` (202 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
TODO: rewrite in Rust (phase 2).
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
    m_pThis.SetPriority(dDIALOGPRIORITY_QUICKSLOT)

    # 다이얼로그 제목
    m_pDialogName = (gui.CStaticBox*)GetComponent( "stbDialogName" )
    m_pDialogName.SetPosition(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y)
    awcBuffer = L""
    pwcTitle = GetDisplayStringManager().GetString("DST_PETITION_GM_CHAT_TITLE")
    swprintf_s(awcBuffer, 256, L"%s : %s", pwcTitle, GetPetitionManager().GetChattingGMName() )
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
    m_pInput.SetCaretSize(dINPUTBOX_CARET_WIDTH, dINPUTBOX_CARET_HEIGHT)

    # 배경
    m_BackPanel.SetType(CWindowby3.WT_VERTICAL)
    m_BackPanel.SetSurface( 0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "GMChat.srf", "srfBackPanelLeft" ) )
    m_BackPanel.SetSurface( 1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "GMChat.srf", "srfBackPanelCenter" ) )
    m_BackPanel.SetSurface( 2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "GMChat.srf", "srfBackPanelRight" ) )
    m_BackPanel.SetSize(269, 305)
    m_BackPanel.SetPositionfromParent(12, 45)

    # 인풋 배경
    m_InputBack.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GMChat.srf", "srfInputBack" ) )
    m_InputBack.SetPositionfromParent(12, 359)

    # sig
    m_slotGotFocus = m_pInput.SigGotFocus().Connect( self, CGMChatGui.OnGotFocus )
    m_slotLostFocus = m_pInput.SigLostFocus().Connect( self, CGMChatGui.OnLostFocus )
    m_slotReturn = m_pInput.SigReturnPressed().Connect( self, CGMChatGui.OnInputReturn )
    m_slotIMEChange = m_pInput.SigIMEChanged().Connect( self, CGMChatGui.OnIMEChange )
    m_slotCaptureWheelMove = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect( self, CGMChatGui.OnCaptureWheelMove )
    m_slotMove = m_pThis.SigMove().Connect( self, CGMChatGui.OnMove )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CGMChatGui.OnPaint )

    # Surface들을 위치시키기 위해
    rtScreen = m_pThis.GetScreenRect()
    OnMove(rtScreen.left, rtScreen.top)

    Show(False)

    LinkMsg(g_EventResize)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CGMChatGui::Destroy")

    if GetNtlGuiManager().GetGuiManager().GetFocus() == m_pInput:
        GetNtlGuiManager().GetGuiManager().SetFocus( GetNtlGuiManager().GetGuiManager() )

    UnLinkMsg(g_EventResize)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SetGMText(self, pwcText) -> "VOID":
    if not pwcText:
        return

    m_pOutDisplay.Format(dGM_TEXT_COLOR, L"%s : %s", GetPetitionManager().GetChattingGMName(), pwcText)

def OnGotFocus(self) -> "VOID":
    GetDboGlobal().GetGameData().bChatMode = True

def OnLostFocus(self) -> "VOID":
    GetDboGlobal().GetGameData().bChatMode = False

def OnInputReturn(self) -> "VOID":
    if m_pInput.GetLength() == 0:
        return

    GMID = GetPetitionManager().GetChattingGMID()

    GetDboGlobal().GetChatPacketGenerator().SendPetitionChatUserSayReq(GMID, m_pInput.GetText() )

    m_pOutDisplay.Format(L"%s : %s", Logic_GetAvatarName(), m_pInput.GetText() )

    m_pInput.Clear()

def OnIMEChange(self, uiIMEState) -> "VOID":
    if uiIMEState == 0:
        m_pIME.SetText( GetDisplayStringManager().GetString( "DST_CHAT_IME_ENG" ) )
    else:
        m_pIME.SetText( GetDisplayStringManager().GetString( "DST_CHAT_IME_KOR" ) )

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

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    m_BackPanel.SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_InputBack.SetPositionbyParent(rtScreen.left, rtScreen.top)

def OnPaint(self) -> "VOID":
    m_BackPanel.Render()
    m_InputBack.Render()

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)
    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CGMChatGui::HandleEvents")

    if msg.Id == g_EventResize:
        Logic_LocateDialog_in_CleintRect(self, True)

    NTL_RETURNVOID()
