# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_effect_flicker.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_effect_flicker.h` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# Name: class gui::CFlickerEffect
# Desc: Flashing effect over time
#
# 2007.02.01 Peessi@hitel.net
#
# To Be Desired:
#	1. I did not think about the whole structure because of lack of time.
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __GUI_EFFECT_FLICKER_H__  (preprocessor? i barely know her)
__GUI_EFFECT_FLICKER_H__ = True

START_GUI

class CFlickerEffect:
    # public:  (we are all consenting adults here)
    #! Enum
    class TYPE_BITFLAG(IntEnum):
        TYPE_NONE = 0x00
        TYPE_ALPHA = 0x01
        TYPE_COLOR = 0x02
        TYPE_SIZE = 0x04

    #! Constructor & Destructor
    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    #! Attribute
    def IsWork(self, arg1) -> "BOOL":
        return m_bRun

    def SetCenterPos(self, nPosX, nPosY) -> "VOID": ...

    def SetSurface(self, surface) -> "VOID": ...
    def GetSurface(self, arg1) -> "CSurface":
        return m_surSurface

    def SetTime(self, fLifeTime, fPulseTime) -> "VOID":
        m_fLifeTime = fLifeTime
        m_fPulseTime = fPulseTime

    def SetAlpha(self, ucBeginAlpha, ucEndAlpha) -> "VOID":
        m_ucBeginAlpha = ucBeginAlpha
        m_ucEndAlpha = ucEndAlpha
        m_dwTypeFlag |= TYPE_ALPHA
    def SetColor(self, uiBeginColor, uiEndColor) -> "VOID":
        m_uiBeginColor = uiBeginColor
        m_uiEndColor = uiEndColor
        m_dwTypeFlag |= TYPE_COLOR
    def SetSize(self, nBeginWidth, nEndWidth, nBeginHeight, nEndHeight) -> "VOID":
        m_nBeginWidth = nBeginWidth
        m_nEndWidth = nEndWidth
        m_nBeginHeight = nBeginHeight
        m_nEndHeight = nEndHeight
        m_dwTypeFlag |= TYPE_SIZE

    def SetCurrentPulseTime(self, fCurrentPulseTime) -> "VOID":
        m_fCurrentPulseTime = fCurrentPulseTime
    def GetCurrentPulseTime(self, arg1) -> "FLOAT":
        return m_fCurrentPulseTime

    def SetBeginState(self, bState) -> "VOID":
        m_bBeginState = bState
    def GetState(self, arg1) -> "BOOL":
        return m_bBeginState

    def SetRenderTop(self, bRenderTop) -> "VOID":
        m_bRenderTop = bRenderTop

    #! Operation
    def StartProc(self, bRepeat=False) -> "VOID":
        m_bRun = True
        m_bRepeat = bRepeat
        Reset()
    def EndProc(self, arg1) -> "VOID":
        m_bRun = False

    def Reset(self, arg1) -> "VOID":  # 처음부터...
        m_fCurrentTime = m_fCurrentPulseTime = 0.0
        m_bBeginState = True
    def ResetAttribute(self, arg1) -> "VOID":
        m_dwTypeFlag = 0
        m_surSurface.m_SnapShot = m_surSurface.m_Original

    def Update(self, fElapsedTime) -> "VOID": ...
    def Render(self, arg1) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def Init(self, arg1) -> "VOID": ...

    def ApplyAlpha(self, arg1) -> "VOID": ...
    def ApplyColor(self, arg1) -> "VOID": ...
    def ApplySize(self, arg1) -> "VOID": ...

    #! Variables
    self.m_surSurface: "CSurface" = None

    self.m_fLifeTime: "FLOAT" = None  # 0.0f면 무한대
    self.m_fPulseTime: "FLOAT" = None
    self.m_fCurrentTime: "FLOAT" = None
    self.m_fCurrentPulseTime: "FLOAT" = None

    self.m_bRenderTop: "bool" = None

    self.m_ucBeginAlpha: "BYTE" = None
    self.m_ucEndAlpha: "BYTE" = None
    self.m_uiBeginColor: "DWORD" = None
    self.m_uiEndColor: "DWORD" = None
    self.m_nBeginWidth: "INT" = None
    self.m_nEndWidth: "INT" = None
    self.m_nBeginHeight: "INT" = None
    self.m_nEndHeight: "INT" = None

    self.m_nInitPosX: "INT" = None
    self.m_nInitPosY: "INT" = None
    self.m_nVaryWidth: "INT" = None
    self.m_nVaryHeight: "INT" = None

    self.m_dwTypeFlag: "DWORD" = None

    self.m_bRun: "BOOL" = None
    self.m_bRepeat: "BOOL" = None
    self.m_bBeginState: "BOOL" = None

END_GUI

# #endif//__GUI_EFFECT_FLICKER_H__
