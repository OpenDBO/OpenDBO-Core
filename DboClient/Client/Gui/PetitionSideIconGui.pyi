# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/PetitionSideIconGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/PetitionSideIconGui.h` (76 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: PetitionSideIconGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 10. 27
# Abstract		:
#
# Desc			: 유저 진정(Petition) 사이드 아이콘

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# dbo
from Windowby3 import *  # noqa: F403 (it is fine)
from SideIconGui import *  # noqa: F403 (it is fine)

class CPetitionSideIconGui(CSideIconBase, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def OnSideViewClosed(self) -> "VOID": ...
    def OnIconButtonClicked(self, pComponent) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotIconButton: "gui.CSlot" = None

    self.m_pIconButton: "gui.CButton" = None

class CPetitionSideViewGui(CSideViewBase, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def OnPressESC(self) -> "VOID": ...
    def OnSideViewOpen(self, pData) -> "VOID": ...
    def OnSideViewClose(self) -> "VOID": ...
    def OnSideViewLocate(self, rectSideIcon) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...

    def OnExitClicked(self, pComponent) -> "VOID": ...
    def OnCancelClicked(self, pComponent) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotExitButton: "gui.CSlot" = None
    self.m_slotCancelButton: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

    self.m_BackPanel: "CWindowby3" = None  #/< 배경
    self.m_pMessage: "gui.CStaticBox" = None  #/< 메세지
    self.m_pExitButton: "gui.CButton" = None  #/< 닫기 버튼
    self.m_pCancelButton: "gui.CButton" = None  #/< 취소 버튼
