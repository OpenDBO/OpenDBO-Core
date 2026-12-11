# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GuildNoticeGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/GuildNoticeGui.cpp` (171 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from GuildNoticeGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# dbo
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, eNoticeType) -> "RwBool":
    NTL_FUNCTION( "CGuildNoticeGui::Create" )

    if not CNtlPLGui.Create("", "gui\\GuildNotice.srf", "gui\\GuildNotice.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())


    m_eNoticeType = eNoticeType


    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    # 뒷 배경
    m_srfBackboard.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "GuildNotice.srf", "srfBackboardLeft" ) )
    m_srfBackboard.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "GuildNotice.srf", "srfBackboardCenter" ) )
    m_srfBackboard.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "GuildNotice.srf", "srfBackboardRight" ) )
    m_srfBackboard.SetSize(277, 208)
    m_srfBackboard.SetPositionfromParent(0, 0)

    m_pTitle = (gui.CStaticBox*)GetComponent("stbTitle")

    if NOTICE_TYPE_GUILD == m_eNoticeType:
        m_pTitle.SetText(GetDisplayStringManager().GetString("DST_GUILD_NOTICE_TITLE"))
    elif NOTICE_TYPE_DOJO == m_eNoticeType:
        m_pTitle.SetText(GetDisplayStringManager().GetString("DST_DOJO_INFO_NOTICE_INPUT"))

    m_pExitButton = (gui.CButton*)GetComponent("btnExit")
    m_pOKButton = (gui.CButton*)GetComponent("btnOK")
    m_pCancelButton = (gui.CButton*)GetComponent("btnCancel")

    m_pOKButton.SetText(GetDisplayStringManager().GetString("DST_LOBBY_OK"))
    m_pCancelButton.SetText(GetDisplayStringManager().GetString("DST_LOBBY_CANCLE2"))

    m_slotExitButton = m_pExitButton.SigClicked().Connect(self, CGuildNoticeGui.OnClicked_CancelButton)
    m_slotOKButton = m_pOKButton.SigClicked().Connect(self, CGuildNoticeGui.OnClicked_OKButton)
    m_slotCancelButton = m_pCancelButton.SigClicked().Connect(self, CGuildNoticeGui.OnClicked_CancelButton)

    # 공지 입력란
    m_pNoticeInput = (gui.CInputBox*)GetComponent("NoticeInput")
    m_pNoticeInput.SetMultilineMode(True)
    m_pNoticeInput.SetMaxLength(NTL_MAX_LENGTH_OF_GUILD_NOTICE)
    m_pNoticeInput.SetCaretSize(dINPUTBOX_CARET_WIDTH, dINPUTBOX_CARET_HEIGHT)
    m_slotReturnInput = m_pNoticeInput.SigReturnPressed().Connect(self, CGuildNoticeGui.OnReturn_NoticeInput)


    m_slotMove = m_pThis.SigMove().Connect( self, CGuildNoticeGui.OnMove )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CGuildNoticeGui.OnPaint )

    LinkMsg(g_EventPostDialog)

    Show(True)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CGuildNoticeGui::Destroy")

    UnLinkMsg(g_EventPostDialog)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Active(self, bOpen) -> "VOID":
    RaiseTop()
    Show(bOpen)

def SetInputFocus(self) -> "VOID":
    m_pNoticeInput.SetFocus()

def OnReturn_NoticeInput(self) -> "VOID":
    OnClicked_OKButton(None)

def OnClicked_OKButton(self, pComponent) -> "VOID":
    pwcText = m_pNoticeInput.GetText()
    if not pwcText:
        return

    iLength = wcslen(pwcText)

    if iLength == 0 or iLength > NTL_MAX_LENGTH_OF_GUILD_NOTICE:
        return


    if NOTICE_TYPE_GUILD == m_eNoticeType:
        if GetDboGlobal().GetChatPacketGenerator().SendGuild_Notice_Req(iLength, pwcText):
            Enable(False)
    elif NOTICE_TYPE_DOJO == m_eNoticeType:
        if GetDboGlobal().GetChatPacketGenerator().SendDojo_NoticeChangeReq(iLength, pwcText):
            Enable(False)

def OnClicked_CancelButton(self, pComponent) -> "VOID":
    Enable(False)
    CDboEventGenerator.DialogPostEvent(DIALOGEVENT_CLOSE_GUILD_NOTICE)

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    m_srfBackboard.SetPositionbyParent(rtScreen.left, rtScreen.top)

def OnPaint(self) -> "VOID":
    m_srfBackboard.Render()

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CGuildNoticeGui::HandleEvents")

    if msg.Id == g_EventPostDialog:
        pEvent = msg.pData

        if pEvent.iType == DIALOGEVENT_FAIL_CLOSE_GUILD_NOTICE:
            Enable(True)

    NTL_RETURNVOID()
