# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CommunityBase.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/CommunityBase.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: CCommunityBase.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2007. 3. 13
# Abstract		:
#
# Desc			: 커뮤니티 다이얼로그의 관련 탭 base class

# pragma once: Python only imports a module once, so this is now a feature

from NtlPLGui import *  # noqa: F403 (it is fine)

class CCommunityBase:
    # public:  (we are all consenting adults here)
    def __del__(self, arg1):
        pass

    @abstractmethod
    def Create(self, pParent) -> "RwBool": ...
    @abstractmethod
    def Destroy(self) -> "VOID": ...

    @abstractmethod
    def SwitchDialog(self, bOpen) -> "VOID": ...

    @abstractmethod
    def Clear(self) -> "VOID": ...
    @abstractmethod
    def ActiveTab(self, bActive) -> "VOID": ...

    @abstractmethod
    def HandleEvents(self, msg) -> "VOID": ...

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
