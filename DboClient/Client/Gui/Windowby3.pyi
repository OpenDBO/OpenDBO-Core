# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/Windowby3.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/Windowby3.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: CWindowby3.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2006. 12. 8
# Abstract		:
# Update		:
#
# Desc			: 큰 윈도우의 리소스를 수평 혹은 수직으로 3등분한 것을 표현한다
# 스크립트로 미리 사이즈를 지정하지 않았다면 SetRect, SetRectWH,
# SetSize등을 호출한 뒤에 SetPositionfromParent함수를 호출하자

# pragma once: Python only imports a module once, so this is now a feature

from gui_Surface import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)

class CWindowby3:
    # public:  (we are all consenting adults here)
    class AnonymousEnum9490(IntEnum):
        WINDOWS_NUM = 3

    class eWinType(IntEnum):
        WT_VERTICAL = auto()
        WT_HORIZONTAL = auto()

    def __init__(self, false):
        pass
    def __init__(self, windows):
        pass
    def __del__(self):
        pass

    def SetType(self, byWinType) -> "VOID": ...

    def SetRect(self, rect) -> "VOID": ...
    def SetRectWH(self, iPosX, iPosY, iWidth, iHeight) -> "VOID": ...
    def SetSize(self, uiWidth, uiHeight) -> "VOID": ...
    def SetAlpha(self, byAlpha) -> "VOID": ...
    def SetSurface(self, byIndex, surface) -> "VOID": ...  #/< 서페이스 등록
    def SetPosition(self, iPosX, iPosY) -> "VOID": ...  #/< 윈도우의 형태를 유지한체 옮긴다
    def SetPositionfromParent(self, iPosX, iPosY) -> "VOID": ...
    def SetPositionbyParent(self, iParentPosX, iParentPosY) -> "VOID": ...

    def GetPositionX(self) -> "RwInt32": ...
    def GetPositionY(self) -> "RwInt32": ...
    def GetWidth(self) -> "RwInt32": ...
    def GetHeight(self) -> "RwInt32": ...
    def GetPosfromParent(self) -> "CPos": ...

    def Show(self, bShow) -> "VOID": ...
    def Render(self, bTopRender=False) -> "VOID": ...
    def SetClippingRect(self, parentRtClipping) -> "VOID": ...

    def PtInRect(self, iPosX, iPosY) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    self.m_Window = [None] * WINDOWS_NUM  # was CSurfaceGui[WINDOWS_NUM]
    self.m_byWinType: "RwUInt8" = None
    self.m_bSetSize: "RwBool" = None
