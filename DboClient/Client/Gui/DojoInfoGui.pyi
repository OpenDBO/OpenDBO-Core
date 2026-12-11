# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DojoInfoGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DojoInfoGui.h` (90 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DojoInfoGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2009. 1. 15
# Abstract		:
#
# Desc			:

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

# cleint
from Windowby3 import *  # noqa: F403 (it is fine)
from DojoInfo_Info import *  # noqa: F403 (it is fine)
from DojoInfo_Battle import *  # noqa: F403 (it is fine)


class CDojoInfoGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class eTabPage(IntEnum):
        TAB_PAGE_INFO = auto()
        TAB_PAGE_BATTLE = auto()

        NUM_TAB_PAGE = auto()

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def SetPageType(self, iPage) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def OnTabChanged(self, nIndex, nOldIndex) -> "VOID": ...
    def OnClicked_HelpButton(self, pComponent) -> "VOID": ...
    def OnClicked_ExitButton(self, pComponent) -> "VOID": ...

    def OnScrollChanged(self, iOffset) -> "VOID": ...
    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...
    def OnCaptureMouseDown(self, key) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotTabChanged: "gui.CSlot" = None
    self.m_slotHelpButton: "gui.CSlot" = None
    self.m_slotExitButton: "gui.CSlot" = None
    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None

    self.m_pTabButton: "gui.CTabButton" = None
    self.m_pHelpButton: "gui.CButton" = None
    self.m_pExitButton: "gui.CButton" = None
    self.m_pDialogName: "gui.CStaticBox" = None
    self.m_pTabPage = [None] * NUM_TAB_PAGE  # was CDojoInfo_Base[NUM_TAB_PAGE]

    self.m_srf3BackLine: "CWindowby3" = None

    self.m_eTabPage: "eTabPage" = None
    self.m_hNPCSerial: "SERIAL_HANDLE" = None
