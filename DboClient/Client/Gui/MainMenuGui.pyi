# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/MainMenuGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/MainMenuGui.h` (127 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: MainMenuGui.h
# Desc: MainMenu
#
# 2006.5.4 Peessi@hitel.net
#
# To Be Desired:
#
#//////////////////////////////////////////////////////////////////////////////
# #ifndef __MAINMENU_GUI_H__  (preprocessor? i barely know her)
__MAINMENU_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)

CMainMenuGui = object  # forward declaration (python: "what is a forward declaration")
CMainMenuButtonGui = object  # forward declaration (python: "what is a forward declaration")

class CMainMenuGroup:
    # public:  (we are all consenting adults here)
    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def OnCaptureMouseDown(self, key) -> "VOID": ...

    self.m_slotCaptureMouseDown: "gui.CSlot" = None

    self.m_pMainMenuGui: "CMainMenuGui" = None
    self.m_pMainMenuButtonGui: "CMainMenuButtonGui" = None

class CMainMenuGui(CNtlPLGui):
    # public:  (we are all consenting adults here)
    #! Constructor & Destructor
    def __init__(self, arg1): ...
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    # private:  (we are all consenting adults here)
    #! Callback
    def OnClickedHelp(self, pComponent) -> "VOID": ...
    def OnClickedSystem(self, pComponent) -> "VOID": ...
    def OnClickedInven(self, pComponent) -> "VOID": ...
    def OnClickedStatus(self, pComponent) -> "VOID": ...
    def OnClickedQuest(self, pComponent) -> "VOID": ...
    def OnClickedSkill(self, pComponent) -> "VOID": ...
    def OnClickedCommunity(self, pComponent) -> "VOID": ...
    def OnClickedPartySearch(self, pComponent) -> "VOID": ...
    def OnClickedRankBoard(self, pComponent) -> "VOID": ...
    def OnClickedMascot(self, pComponent) -> "VOID": ...
    def OnClickedFriendList(self, pComponent) -> "VOID": ...
    def OnClickedChannelChange(self, pComponent) -> "VOID": ...
    def OnClickedLogin(self, pComponent) -> "VOID": ...
    def OnClickedExit(self, pComponent) -> "VOID": ...
    def OnCaptureMouseDown(self, key) -> "VOID": ...

    self.m_slotClickedHelp: "gui.CSlot" = None
    self.m_slotClickedSystem: "gui.CSlot" = None
    self.m_slotClickedStatus: "gui.CSlot" = None
    self.m_slotClickedInven: "gui.CSlot" = None
    self.m_slotClickedQuest: "gui.CSlot" = None
    self.m_slotClickedSkill: "gui.CSlot" = None
    self.m_slotClickedCommunity: "gui.CSlot" = None
    self.m_slotClickedPartySearch: "gui.CSlot" = None
    self.m_slotClickedRankBoard: "gui.CSlot" = None
    self.m_slotClickedMascot: "gui.CSlot" = None
    self.m_slotClickedFriendList: "gui.CSlot" = None
    self.m_slotClickedChannelChange: "gui.CSlot" = None
    self.m_slotClickedLogin: "gui.CSlot" = None
    self.m_slotClickedExit: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None

    #! Variables
    self.m_pbtnHelp: "gui.CButton" = None
    self.m_pbtnSystem: "gui.CButton" = None
    self.m_pbtnStatus: "gui.CButton" = None
    self.m_pBtnInven: "gui.CButton" = None
    self.m_pbtnQuest: "gui.CButton" = None
    self.m_pbtnSkill: "gui.CButton" = None
    self.m_pbtnCommunity: "gui.CButton" = None
    self.m_pbtnPartySearch: "gui.CButton" = None
    self.m_pbtnRankBoard: "gui.CButton" = None
    self.m_pbtnMascot: "gui.CButton" = None
    self.m_pbtnFriendList: "gui.CButton" = None
    self.m_pbtnChannelChange: "gui.CButton" = None
    self.m_pbtnLogin: "gui.CButton" = None
    self.m_pbtnExit: "gui.CButton" = None

class CMainMenuButtonGui(CNtlPLGui):
    # public:  (we are all consenting adults here)
    #! Constructor & Destructor
    def __init__(self, arg1): ...
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    # private:  (we are all consenting adults here)
    #! Event
    def OnClickedMain(self, pComponent) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    self.m_slotPaint: "gui.CSlot" = None

    self.m_slotClickedMain: "gui.CSlot" = None

    #! Variables
    self.m_pbtnMain: "gui.CButton" = None

# #endif
