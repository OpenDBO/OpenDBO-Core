# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ChatOptionGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/ChatOptionGui.cpp` (295 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from ChatOptionGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from ChatGui import *  # noqa: F403 (it is fine)
from DialogPriority import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)

dENABLE_COLOR = RGB(255, 255, 104)
dDISABLE_COLOR = RGB(168, 168, 168)

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, pChatGui) -> "RwBool":
    NTL_FUNCTION( "CChatOptionGui::Create" )

    if not CNtlPLGui.Create("", "gui\\ChatOption.srf", "gui\\ChatOption.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_CHATTING_OPTION)

    m_pChatGui = pChatGui

    # 닫기 버튼
    m_pCloseButton = (gui.CButton*)GetComponent("btnClose")
    m_slotCloseButton = m_pCloseButton.SigClicked().Connect(self, CChatOptionGui.OnClicked_CloseButton)

    # 타이틀
    m_pTitle = (gui.CStaticBox*)GetComponent("stbTitle")
    m_pTitle.SetTextColor(dENABLE_COLOR)
    m_pTitle.SetText( GetDisplayStringManager().GetString("DST_CHAT_OPTION_GUI_TITLE") )


    # 일반
    m_pShoutcut[CHAT_TYPE_GENERAL] = (gui.CStaticBox*)GetComponent("stbShortcutGeneral")
    m_pShoutcutExplain[CHAT_TYPE_GENERAL] = (gui.CStaticBox*)GetComponent("stbShortcutGeneralExplain")
    m_pChatTypeButton[CHAT_TYPE_GENERAL] = (gui.CButton*)GetComponent("btnGeneral")
    m_pToggleQuickButton[CHAT_TYPE_GENERAL] = (gui.CButton*)GetComponent("btnToggleGeneral")

    m_pShoutcut[CHAT_TYPE_GENERAL].SetText( GetDisplayStringManager().GetString("DST_CHAT_SHORT_CUT_GENERAL") )
    m_pShoutcutExplain[CHAT_TYPE_GENERAL].SetText( GetDisplayStringManager().GetString("DST_CHAT_MODE_GENERAL") )


    # 거래
    m_pShoutcut[CHAT_TYPE_TRADE] = (gui.CStaticBox*)GetComponent("stbShortcutTrade")
    m_pShoutcutExplain[CHAT_TYPE_TRADE] = (gui.CStaticBox*)GetComponent("stbShortcutTradeExplain")
    m_pChatTypeButton[CHAT_TYPE_TRADE] = (gui.CButton*)GetComponent("btnTrade")
    m_pToggleQuickButton[CHAT_TYPE_TRADE] = (gui.CButton*)GetComponent("btnToggleTrade")

    m_pShoutcut[CHAT_TYPE_TRADE].SetText( GetDisplayStringManager().GetString("DST_CHAT_SHORT_CUT_TRADE") )
    m_pShoutcutExplain[CHAT_TYPE_TRADE].SetText( GetDisplayStringManager().GetString("DST_CHAT_MODE_TRADE") )

    # find party
    m_pShoutcut[CHAT_TYPE_FIND_PARTY] = (gui.CStaticBox*)GetComponent("stbShortcutFindParty")
    m_pShoutcutExplain[CHAT_TYPE_FIND_PARTY] = (gui.CStaticBox*)GetComponent("stbShortcutFindPartyExplain")
    m_pChatTypeButton[CHAT_TYPE_FIND_PARTY] = (gui.CButton*)GetComponent("btnFindParty")
    m_pToggleQuickButton[CHAT_TYPE_FIND_PARTY] = (gui.CButton*)GetComponent("btnToggleFindParty")

    m_pShoutcut[CHAT_TYPE_FIND_PARTY].SetText(GetDisplayStringManager().GetString("DST_CHAT_SHORT_CUT_FIND_PARTY"))
    m_pShoutcutExplain[CHAT_TYPE_FIND_PARTY].SetText(GetDisplayStringManager().GetString("DST_CHAT_MODE_FIND_PARTY"))


    # 유파
    m_pShoutcut[CHAT_TYPE_GUILD] = (gui.CStaticBox*)GetComponent("stbShortcutGuild")
    m_pShoutcutExplain[CHAT_TYPE_GUILD] = (gui.CStaticBox*)GetComponent("stbShortcutGuildExplain")
    m_pChatTypeButton[CHAT_TYPE_GUILD] = (gui.CButton*)GetComponent("btnGuild")
    m_pToggleQuickButton[CHAT_TYPE_GUILD] = (gui.CButton*)GetComponent("btnToggleGuild")

    m_pShoutcut[CHAT_TYPE_GUILD].SetText( GetDisplayStringManager().GetString("DST_CHAT_SHORT_CUT_GUILD") )
    m_pShoutcutExplain[CHAT_TYPE_GUILD].SetText( GetDisplayStringManager().GetString("DST_CHAT_MODE_GUILD") )


    # 파티
    m_pShoutcut[CHAT_TYPE_PARTY] = (gui.CStaticBox*)GetComponent("stbShortcutParty")
    m_pShoutcutExplain[CHAT_TYPE_PARTY] = (gui.CStaticBox*)GetComponent("stbShortcutPartyExplain")
    m_pChatTypeButton[CHAT_TYPE_PARTY] = (gui.CButton*)GetComponent("btnParty")
    m_pToggleQuickButton[CHAT_TYPE_PARTY] = (gui.CButton*)GetComponent("btnToggleParty")

    m_pShoutcut[CHAT_TYPE_PARTY].SetText( GetDisplayStringManager().GetString("DST_CHAT_SHORT_CUT_PARTY") )
    m_pShoutcutExplain[CHAT_TYPE_PARTY].SetText( GetDisplayStringManager().GetString("DST_CHAT_MODE_PARTY") )


    # 귓속말
    m_pShoutcut[CHAT_TYPE_WHISPER] = (gui.CStaticBox*)GetComponent("stbShortcutWhisper")
    m_pShoutcutExplain[CHAT_TYPE_WHISPER] = (gui.CStaticBox*)GetComponent("stbShortcutWhisperExplain")
    m_pChatTypeButton[CHAT_TYPE_WHISPER] = (gui.CButton*)GetComponent("btnWhisper")
    m_pToggleQuickButton[CHAT_TYPE_WHISPER] = (gui.CButton*)GetComponent("btnToggleWhisper")

    m_pShoutcut[CHAT_TYPE_WHISPER].SetText( GetDisplayStringManager().GetString("DST_CHAT_SHORT_CUT_WHISPER") )
    m_pShoutcutExplain[CHAT_TYPE_WHISPER].SetText( GetDisplayStringManager().GetString("DST_CHAT_MODE_WHISPER") )


    # Shout
    m_pShoutcut[CHAT_TYPE_SHOUT] = (gui.CStaticBox*)GetComponent("stbShortcutShout")
    m_pShoutcutExplain[CHAT_TYPE_SHOUT] = (gui.CStaticBox*)GetComponent("stbShortcutShoutExplain")
    m_pChatTypeButton[CHAT_TYPE_SHOUT] = (gui.CButton*)GetComponent("btnShout")
    m_pToggleQuickButton[CHAT_TYPE_SHOUT] = (gui.CButton*)GetComponent("btnToggleShout")

    m_pShoutcut[CHAT_TYPE_SHOUT].SetText( GetDisplayStringManager().GetString("DST_CHAT_SHORT_CUT_SHOUT") )
    m_pShoutcutExplain[CHAT_TYPE_SHOUT].SetText( GetDisplayStringManager().GetString("DST_CHAT_MODE_SHOUT") )


    for i in range(0, NUM_NET_CHAT_TYPE):
        m_pToggleQuickButton[i].SetToggleMode(True)
        m_slotChatTypeButton[i] = m_pChatTypeButton[i].SigClicked().Connect(self, CChatOptionGui.OnClicked_ChatTypeButton)
        m_slotToggleQuickButton[i] = m_pToggleQuickButton[i].SigToggled().Connect(self, CChatOptionGui.OnClicked_ToggleQuickButton)

    # Command (Help)
    m_pstbCommandShortcutExplain = (gui.CStaticBox*)GetComponent("stbCommandShortcutExplain")
    m_pCommand = (gui.CStaticBox*)GetComponent("stbCommandExplain")
    m_pCommandButton = (gui.CButton*)GetComponent("btnCommand")

    m_pstbCommandShortcutExplain.SetText(L"/?")

    m_pCommand.SetText( GetDisplayStringManager().GetString("DST_CHAT_SHORT_CUT_COMMAND") )
    m_pCommandButton.SetToolTip( GetDisplayStringManager().GetString("DST_CHAT_SHORT_CUT_COMMAND") )
    m_slotCommand = m_pCommandButton.SigClicked().Connect(self, CChatOptionGui.OnClicked_CommandButton)


    EnableCatting(CHAT_TYPE_GENERAL, True)
    EnableCatting(CHAT_TYPE_TRADE, True)
    EnableCatting(CHAT_TYPE_FIND_PARTY, True)
    EnableCatting(CHAT_TYPE_GUILD, False)
    EnableCatting(CHAT_TYPE_PARTY, False)
    EnableCatting(CHAT_TYPE_WHISPER, False)
    EnableCatting(CHAT_TYPE_SHOUT, True)


    Show(False)

    LinkMsg(g_EventPartyUpdateValue)
    LinkMsg(g_EventNotifyGuild)
    LinkMsg(g_EventGameServerChangeOut)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CChatOptionGui::Destroy")

    UnLinkMsg(g_EventPartyUpdateValue)
    UnLinkMsg(g_EventNotifyGuild)
    UnLinkMsg(g_EventGameServerChangeOut)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def EnableCatting(self, eType, bEnable) -> "VOID":
    if False == Logic_IsUsableIndex(eType, NUM_NET_CHAT_TYPE):
        DBO_FAIL("Invalid chat type")
        return

    if bEnable:
        m_pShoutcut[eType].SetTextColor(dENABLE_COLOR, True)
        m_pShoutcutExplain[eType].SetTextColor(dENABLE_COLOR, True)
        m_pToggleQuickButton[eType].Show(True)
    else:
        if False == m_pChatGui.GetLastSentWhisperName().empty():
            return

        m_pShoutcut[eType].SetTextColor(dDISABLE_COLOR, True)
        m_pShoutcutExplain[eType].SetTextColor(dDISABLE_COLOR, True)

        m_pToggleQuickButton[eType].Show(False)
        m_pToggleQuickButton[eType].SetDown(False)
        m_pChatGui.ShowChatButton(eType, False)

    m_pChatTypeButton[eType].ClickEnable(bEnable)

def OnClicked_CloseButton(self, pComponent) -> "VOID":
    SwitchDialog(False)

def OnClicked_ChatTypeButton(self, pComponent) -> "VOID":
    for i in range(0, NUM_NET_CHAT_TYPE):
        if m_pChatTypeButton[i] == pComponent:
            m_pChatGui.SetChatType(i)
            SwitchDialog(False)
            break

def OnClicked_ToggleQuickButton(self, pComponent, bToggled) -> "VOID":
    for i in range(0, NUM_NET_CHAT_TYPE):
        if m_pToggleQuickButton[i] == pComponent:
            m_pChatGui.ShowChatButton(i, bToggled)
            break

def OnClicked_CommandButton(self, pComponent) -> "VOID":
    GetAlarmManager().AlarmMessage("DST_CHAT_HELP_TEXT")

def SwitchDialog(self, bOpen) -> "VOID":
    if bOpen:
        RaiseLinked()
        Show(True)
    else:
        Show(False)

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CChatOptionGui::HandleEvents")

    if msg.Id == g_EventPartyUpdateValue:
        pEvent = SNtlEventPartyUpdate(msg.pData)

        if pEvent.iMessage == PMT_PARTY_CREATE:
            EnableCatting(CHAT_TYPE_PARTY, True)
        elif pEvent.iMessage == PMT_PARTY_LEAVE:
            EnableCatting(CHAT_TYPE_PARTY, False)
    elif msg.Id == g_EventNotifyGuild:
        pEvent = SNtlEventNotifyGuild( msg.pData )

        if pEvent.iMessage == SLGE_GUILD_INFO:
            EnableCatting(CHAT_TYPE_GUILD, True)
        elif pEvent.iMessage == SLGE_DISBAND:
            EnableCatting(CHAT_TYPE_GUILD, False)
    elif msg.Id == g_EventGameServerChangeOut:
        EnableCatting(CHAT_TYPE_PARTY, False)
        EnableCatting(CHAT_TYPE_GUILD, False)

    NTL_RETURNVOID()
