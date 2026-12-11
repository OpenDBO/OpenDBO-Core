# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DojoSideIconGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DojoSideIconGui.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DojoSideIconGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2009. 1. 15
# Abstract		:
#
# Desc			: 도장 사이드 아이콘

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGui import *  # noqa: F403 (it is fine)

# cleint
from SideIconGui import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)


class CDojoSideIconGui(CSideIconBase):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def OnSideViewClosed(self) -> "VOID": ...
    def OnIconButtonClicked(self, pComponent) -> "VOID": ...

    def SetToolTip(self, pwcText) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotIconButton: "gui.CSlot" = None

    self.m_pIconButton: "gui.CButton" = None


class CDojoSideViewGui(CSideViewBase, RWS.CEventHandler):
    @dataclass  # was a struct
    class sDOJO_STATE:
        self.byState: "RwUInt8" = None
        self.tmNextStepTime: "RwUInt64" = None

    MAP_DOJO_STATE = dict

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def OnPressESC(self) -> "VOID": ...
    def OnSideViewOpen(self, pData) -> "VOID": ...
    def OnSideViewClose(self) -> "VOID": ...
    def OnSideViewLocate(self, rectSideIcon) -> "VOID": ...

    def HandleEvents(self, msg) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def Refresh(self, bNotify) -> "VOID": ...

    def OnClicked_ExitButton(self, pComponent) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotExitButton: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

    self.m_BackPanel: "CWindowby3" = None

    self.m_pExitButton: "gui.CButton" = None

    self.m_pMessage: "gui.CStaticBox" = None

    self.m_iViewHeight: "RwInt32" = None
    self.m_fElapsed: "RwReal" = None

    self.m_mapDojoState: "MAP_DOJO_STATE" = None  #/< every dojo taking part in the dojo war event

    self.m_uiShownDojo: "RwUInt32" = None  #/< dojo shown by the side icon
    self.m_byShownState: "RwUInt8" = None
