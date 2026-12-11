# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SideDialogMiniGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/SideDialogMiniGui.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: SideDialogMiniGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 2. 19
# Abstract		:
#
# Desc			: 사이드 다이얼로그가 최소화됬을 때의 공통 GUI

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGui import *  # noqa: F403 (it is fine)


class CSideDialogMiniGui(CNtlPLGui):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def Active(self, uiSideDialogType, pwcDialogName) -> "VOID": ...
    def Inactive(self) -> "VOID": ...

    def GetSideDialogType(self) -> "RwUInt32": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass

    def OnClicked_NormalizeButton(self, pComponent) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotNormalizeButton: "gui.CSlot" = None

    self.m_pNormalizeButton: "gui.CButton" = None
    self.m_pDialogName: "gui.CStaticBox" = None

    self.m_uiSideDialogType: "RwUInt32" = None
