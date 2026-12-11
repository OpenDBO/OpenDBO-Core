# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/EventRewardMainGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/EventRewardMainGui.h` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: EventRewardMainGui.h
# Abstract		: reward list of the event manager npc
#
# Desc			: port of the tw CEventRewardMainGui (eventrewardmaingui.frm, dialog 0x8D)
# 12 rewards per page, a click shows the details in CEventRewardSubGui

# #ifndef __EVENTREWARD_MAIN_GUI_H__  (preprocessor? i barely know her)
__EVENTREWARD_MAIN_GUI_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

import map  # surely this is on PyPI
import string  # surely this is on PyPI
import vector  # surely this is on PyPI

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# shared
from NtlSharedType import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

dEVENTREWARD_PAGE_COUNT = 12

# adwSetting[0] of a reward event: who may receive it
dEVENTREWARD_RECEIVER_CHARACTER = 1
dEVENTREWARD_RECEIVER_ACCOUNT = 2

# tw: the text of a reward event is in the etc text table
dEVENTREWARD_TEXT_NAME = lambda tblidx: (((tblidx) + 1000000) * 10)
dEVENTREWARD_TEXT_DESC = lambda tblidx: (dEVENTREWARD_TEXT_NAME(tblidx) + 1)

sEVENT_SYSTEM_TBLDAT = object  # forward declaration (python: "what is a forward declaration")

# the reward event of the event system table, NULL if the table or the event is missing
def Logic_FindEventRewardTbldat(eventTblidx) -> "sEVENT_SYSTEM_TBLDAT": ...

class CEventRewardMainGui(CNtlPLGui, RWS.CEventHandler):
    @dataclass  # was a struct
    class sREWARD:
        self.eventTblidx: "TBLIDX" = None
        self.charId: "CHARACTERID" = None  #/< INVALID_CHARACTERID: a reward of the whole account
        self.bReceived: "RwBool" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def ClearList(self, arg1) -> "VOID": ...
    def EnableList(self, bEnable) -> "VOID": ...
    def SetPage(self, iPage) -> "VOID": ...
    def UpdatePage(self, arg1) -> "VOID": ...

    def OnClickEvent(self, pComponent) -> "VOID": ...
    def OnClickPageLeft(self, pComponent) -> "VOID": ...
    def OnClickPageRight(self, pComponent) -> "VOID": ...
    def OnClickClose(self, pComponent) -> "VOID": ...

    self.m_aslotClickEvent = [None] * dEVENTREWARD_PAGE_COUNT  # was gui.CSlot[dEVENTREWARD_PAGE_COUNT]
    self.m_slotClickPageLeft: "gui.CSlot" = None
    self.m_slotClickPageRight: "gui.CSlot" = None
    self.m_slotClickClose: "gui.CSlot" = None

    self.m_pstbTitle: "gui.CStaticBox" = None
    self.m_apbtnEvent = [None] * dEVENTREWARD_PAGE_COUNT  # was gui.CButton[dEVENTREWARD_PAGE_COUNT]
    self.m_pbtnPageLeft: "gui.CButton" = None
    self.m_pstbPage: "gui.CStaticBox" = None
    self.m_pbtnPageRight: "gui.CButton" = None
    self.m_pbtnClose: "gui.CButton" = None

    self.m_vecReward: "list" = None
    dict m_mapName  #/< receiver names of the character rewards

    self.m_hNPCSerial: "SERIAL_HANDLE" = None
    self.m_iCurPage: "RwInt32" = None  #/< 1 based like tw
    self.m_iPageCount: "RwInt32" = None

# #endif//__EVENTREWARD_MAIN_GUI_H__
