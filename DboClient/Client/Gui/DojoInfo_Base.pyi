# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DojoInfo_Base.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DojoInfo_Base.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DojoInfo_Base.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2009. 1. 16
# Abstract		:
#
# Desc			: 도장 정보 창의 탭 상위 클래스

# pragma once: Python only imports a module once, so this is now a feature

# shared
from NtlSharedType import *  # noqa: F403 (it is fine)

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentatione
from NtlPLGui import *  # noqa: F403 (it is fine)

class CDojoInfo_Base:
    # public:  (we are all consenting adults here)
    def __del__(self, arg1):
        pass

    @abstractmethod
    def Create(self, pParent) -> "RwBool": ...
    @abstractmethod
    def Update(self, fElapsed) -> "VOID": ...
    @abstractmethod
    def Destroy(self) -> "VOID": ...

    @abstractmethod
    def Clear(self) -> "VOID": ...
    @abstractmethod
    def ActiveTab(self, bActive) -> "VOID": ...

    @abstractmethod
    def OnMouseDown(self, key) -> "VOID": ...
    @abstractmethod
    def OnMouseUp(self, key) -> "VOID": ...
    @abstractmethod
    def OnMove(self, nX, nY) -> "VOID": ...
    @abstractmethod
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    @abstractmethod
    def OnMouseLeave(self, pComponent) -> "VOID": ...

    @abstractmethod
    def OnPaint(self) -> "VOID": ...

    @abstractmethod
    def SwitchDialog(self, bOpen, uiDojoTableIndex=INVALID_TBLIDX) -> "VOID": ...
    @abstractmethod
    def HandleEvents(self, msg) -> "VOID": ...
