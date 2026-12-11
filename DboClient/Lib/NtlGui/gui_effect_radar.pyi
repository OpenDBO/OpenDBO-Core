# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_effect_radar.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_effect_radar.h` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#//////////////////////////////////////////////////////////////////////////////
# Name: class gui::CRadarEffect
# Desc: Effect that is displayed by turning clockwise or counterclockwise according to time
#
# 2006.06.15 Peessi@hitel.net
#
# To Be Desired:
#	1. I did not think about the whole structure because of lack of time.
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __GUI_RADAR_EFFECT__  (preprocessor? i barely know her)
__GUI_RADAR_EFFECT__ = True

START_GUI

class CRadarEffect:
    # public:  (we are all consenting adults here)
    # typedef VOID (CRadarEffect::*CalcProc)( FLOAT fGradient, BOOL bFirst )
    class AnonymousEnum7710(IntEnum):
        NUM_TRIANGLE = 8

    #! Constructor & Destructor
    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    #! Attribute
    def IsWork(self, arg1) -> "BOOL":
        return m_bShow

    #! Opration
    def SetPosition(self, nPosX, nPosY) -> "VOID": ...
    def SetSurface(self, surface) -> "VOID": ...

    # bDirClock : TRUE 시계방향으로 회전. bFill : TRUE -> 진행에 따라 채워짐.
    def StartProc(self, fEffectTime, bDirClock=True, bFill=False) -> "BOOL": ...
    def EndProc(self) -> None: ...

    def Update(self, fCurrentTime) -> "VOID": ...
    def Render(self, arg1) -> "VOID": ...

    def GetWidth(self) -> "INT":
        return m_nWidth
    def GetHeight(self) -> "INT":
        return m_nHeight

    def SetClippingMode(self, bClipping) -> "VOID": ...
    def SetClippingRect(self, rtRect) -> "VOID": ...

    def GetEffectTime(self) -> "float":
        return m_fEffectTime
    def GetUpdateElapsedTime(self) -> "float":
        return m_fUpdateElapsedTime

    # private:  (we are all consenting adults here)
    #! Implementation
    def CalcProc0(self, fGradient, bFirst) -> "VOID": ...
    def CalcProc1(self, fGradient, bFirst) -> "VOID": ...
    def CalcProc2(self, fGradient, bFirst) -> "VOID": ...
    def CalcProc3(self, fGradient, bFirst) -> "VOID": ...
    def CalcProc4(self, fGradient, bFirst) -> "VOID": ...
    def CalcProc5(self, fGradient, bFirst) -> "VOID": ...
    def CalcProc6(self, fGradient, bFirst) -> "VOID": ...
    def CalcProc7(self, fGradient, bFirst) -> "VOID": ...

    def GetRelativeValue(self, fValue, fComparison) -> "FLOAT": ...

    def SetAttribute(self, bDirClock, bFill) -> "VOID": ...

    #! Viriables
    self.m_triOriginal = [None] * NUM_TRIANGLE  # was TriSnapShot[NUM_TRIANGLE]
    self.m_triSnapShot = [None] * NUM_TRIANGLE  # was TriSnapShot[NUM_TRIANGLE]
    self.m_pTexture: "CTexture" = None

    self.m_fpCalcProc = [None] * NUM_TRIANGLE  # was CalcProc[NUM_TRIANGLE]

    self.m_fUpdateElapsedTime: "FLOAT" = None
    self.m_fEffectTime: "FLOAT" = None
    self.m_nState: "INT" = None

    self.m_nWidth: "INT" = None
    self.m_nHeight: "INT" = None
    self.m_fUVWidth: "FLOAT" = None
    self.m_fUVHeight: "FLOAT" = None

    self.m_rtClipping: "CRectangle" = None
    self.m_bClipping: "RwBool" = None

    self.m_bShow: "BOOL" = None
    self.m_bRotDirClock: "BOOL" = None  # 회전방향.
    self.m_bClockDirFill: "BOOL" = None  # 시계방향 기준으로 TRUE : 텍스쳐가 펼쳐진다. FALSE : 텍스쳐가 사라진다.

END_GUI

# #endif//__GUI_RADAR_EFFECT__
