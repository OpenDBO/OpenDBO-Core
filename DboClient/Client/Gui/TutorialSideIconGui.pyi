# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TutorialSideIconGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TutorialSideIconGui.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: TutorialSideIconGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 1. 22
# Abstract		:
#
# Desc			: 튜토리얼 사이드 아이콘을 누르면 사이드 뷰를 보여주는 것이
# 아니라 튜토리얼을 종료할 것인지 묻는 메세지 박스를 띄운다

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# dbo
from SideIconGui import *  # noqa: F403 (it is fine)

class CTutorialSideIconGui(CSideIconBase):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def OnSideViewClosed(self) -> "VOID": ...
    def OnIconButtonClicked(self, pComponent) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotIconButton: "gui.CSlot" = None

    self.m_pIconButton: "gui.CButton" = None


class CTutorialSideViewGui(CSideViewBase):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def OnPressESC(self) -> "VOID": ...
    def OnSideViewOpen(self, pData) -> "VOID": ...
    def OnSideViewClose(self) -> "VOID": ...
    def OnSideViewLocate(self, rectSideIcon) -> "VOID": ...
