# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CounterGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/CounterGui.h` (158 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: CounterGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 11. 8
# Abstract		:
# Update		:
#
# Desc			: 게임중 카운터를 세는 GUI
# 1. 카운트는 줄어들기만 하고 늘어나지 않는다
# 2. 매 초마다 시계소리를 낼 수 있다
# 3. 카운트를 일시적으로 멈출 수 있다
# 4. 지정된 Pibot을 기준으로 4가지 방면으로 위치할 수 있다

# pragma once: Python only imports a module once, so this is now a feature

# util
from NtlBitFlag import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# dbo
from SurfaceGui import *  # noqa: F403 (it is fine)
from NumberGui import *  # noqa: F403 (it is fine)


class eCounterDisplayType(IntEnum):
    COUNTER_DISPLAY_1 = auto()  # 2D backgrounds can have different image sizes per hour
    COUNTER_DISPLAY_2 = auto()  # Flash background

class eCounterQuadrant(IntEnum):  # SetPosition The space to be sorted from the assignment specified by the function
    COUNTER_QUADRANT_1 = auto()  #			2사분면		||		1사분면
    COUNTER_QUADRANT_2 = auto()  #	================== Pibot ==================
    COUNTER_QUADRANT_3 = auto()  #			3사분면		||		4사분면
    COUNTER_QUADRANT_4 = auto()  #						||

dCOUNTER_DISPLAY_FLAG_BIGGER = 0x01 ///< The GUI grows at certain times (COUNTER_DISPLAY_2 does not apply)


class CCounterGui(CNtlPLGui):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self, eDisplayType, fSecond, eQuadrant=COUNTER_QUADRANT_4) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def SetTime(self, fSecond) -> "VOID": ...  #/< CCounterGui의 현재 시간을 설정함
    def GetTime(self) -> "RwReal": ...

    def SetQuadrant(self, eQuadrantType) -> "VOID": ...

    #/< fUsableSecond 보다 작은 시간에 매 초 "째깍" 거리는 소리를 낸다
    def AlarmSound(self, bActive, fUsableSecond=10.) -> "VOID": ...

    def SetDisplayFlag(self, byFlag) -> "VOID": ...
    def UnsetDisplayFlag(self, byFlag) -> "VOID": ...

    def Pause(self, bPause) -> "VOID": ...
    def IsPause(self) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass

    def SetSizeRate(self, fRate) -> "VOID": ...

    def RelocatePosition_1(self) -> "VOID": ...
    def RelocatePosition_2(self) -> "VOID": ...

    def LoadSurface_1(self) -> "VOID": ...
    def LoadSurface_2(self) -> "VOID": ...

    def LoadNumberSurface(self) -> "VOID": ...

    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnPaintDisplay_1(self) -> "VOID": ...
    def OnPaintDisplay_2(self) -> "VOID": ...

    def OnFrameCallback_Display2(self, pcParam, pcParam2) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaintDisplay_1: "gui.CSlot" = None
    self.m_slotPaintDisplay_2: "gui.CSlot" = None
    self.m_slotFrameCallbackDisplay2: "gui.CSlot" = None

    self.m_pflashBackground: "gui.CFlash" = None

    self.m_MinuteNumberGui: "CNumberGui" = None  #/< 분 단위 표시
    self.m_SecondNumberGui: "CNumberGui" = None  #/< 초 단위 표시

    self.m_srfNumberBack: "CSurfaceGui" = None

    self.m_eDisplayType: "eCounterDisplayType" = None
    self.m_eQuadrant: "eCounterQuadrant" = None

    self.m_fElapsed: "RwReal" = None  #/< 카운트 남은 시간
    self.m_fUsableAlarmTime: "RwReal" = None  #/< 이 시간보다 m_fElapsed이 작아지면 째깍 소리가 난다
    self.m_fSizeRate: "RwReal" = None  #/< Number의 사이즈 비율

    self.m_iAlarmElapsed: "RwInt32" = None  #/< 째깍 소리가 났었던 시간

    self.m_byDisplayFlag: "RwUInt8" = None

    self.m_OriginalNumberBackGuiSize: "CPos" = None

    self.m_bPause: "RwBool" = None
    self.m_bAlarmSound: "RwBool" = None
    self.m_bRender: "RwBool" = None


def SetTime(self, fSecond) -> "VOID":
    m_fElapsed = fSecond
    m_iAlarmElapsed = fSecond

def GetTime(self) -> "RwReal":
    return m_fElapsed

def AlarmSound(self, bActive, fUsableSecond=10. */) -> "VOID":
    m_bAlarmSound = bActive
    m_fUsableAlarmTime = fUsableSecond
    m_iAlarmElapsed = fUsableSecond

def SetDisplayFlag(self, byFlag) -> "VOID":
    BIT_FLAG_SET(m_byDisplayFlag, byFlag)

def UnsetDisplayFlag(self, byFlag) -> "VOID":
    BIT_FLAG_UNSET(m_byDisplayFlag, byFlag)

def Pause(self, bPause) -> "VOID":
    m_bPause = bPause

def IsPause(self) -> "RwBool":
    return m_bPause
