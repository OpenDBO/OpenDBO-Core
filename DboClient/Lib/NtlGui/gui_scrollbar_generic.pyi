# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_scrollbar_generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_scrollbar_generic.h` (118 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_SCROLLBAR_GENERIC_H__  (preprocessor? i barely know her)
__GUI_SCROLLBAR_GENERIC_H__ = True

from gui_signals import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)
from rectangle import *  # noqa: F403 (it is fine)
from position import *  # noqa: F403 (it is fine)
from key import *  # noqa: F403 (it is fine)

START_GUI

CScrollBar = object  # forward declaration (python: "what is a forward declaration")
CButton = object  # forward declaration (python: "what is a forward declaration")
CInputDevice = object  # forward declaration (python: "what is a forward declaration")
CComponent = object  # forward declaration (python: "what is a forward declaration")
CComponentOptions = object  # forward declaration (python: "what is a forward declaration")

class CScrollBar_Generic:
    # Construction:
    # public:  (we are all consenting adults here)
    def __init__(self, self, nMin, nMax, nValue, bOrientation, bTracking): ...
    def __del__(self): ...

    # Attributes:
    # public:  (we are all consenting adults here)

    def GetRange(self, arg1) -> "int": ...

    self.m_nMinValue: "int" = None  # slider bar min value
    self.m_nMaxValue: "int" = None  # slider bar max value
    self.m_nCurValue: "int" = None  # slider bar current value

    self.m_bTracking: "bool" = None
    self.m_bVertical: "bool" = None  # ver or hor
    self.m_bFixedLength: "bool" = None

    self.m_bDragging: "bool" = None

    self.m_rtRectSlider: "CRectangle" = None  # slider bar rectangle

    self.m_nButtonWidth: "int" = None
    self.m_nButtonHeight: "int" = None

    self.m_nMinSliderLength: "int" = None
    self.m_nFixedSliderLength: "int" = None

    # Operations:
    # public:  (we are all consenting adults here)

    def SetSliderPosition(self, rect) -> "VOID": ...
    def SetSliderSize(self, nWidth, nHeight) -> "VOID": ...
    def SetVertical(self, bEnable) -> "VOID": ...
    def SetRange(self, nMinValue, nMaxValue) -> "VOID": ...
    def SetMinValue(self, nValue) -> "VOID": ...
    def SetMaxValue(self, nValue) -> "VOID": ...
    def SetValue(self, nValue, bUsingSlider=False, bDoCallBack=True) -> "VOID": ...

    # Signals:
    # public:  (we are all consenting adults here)

    self.m_SigValueChanged: "CSignal_v1<int>" = None
    self.m_SlgSliderPressed: "CSignal_v0" = None
    self.m_SigSliderMoved: "CSignal_v1<int>" = None
    self.m_SigSliderReleased: "CSignal_v0" = None

    # Slots:
    # private:  (we are all consenting adults here)

    self.m_SlotSetOptions: "CSlot" = None
    #	CSlot m_SlotTimer;
    CSlot m_SlotMouseDown,m_SlotMouseUp,m_SlotMouseMove
    CSlot m_SlotButtonDecrease, m_SlotButtonIncrease
    CSlot m_SlotChildAdd, m_SlotChildRemove
    self.m_SlotResize: "CSlot" = None
    self.m_SlotAlpha: "CSlot" = None


    # Callbacks:
    # private:  (we are all consenting adults here)

    def OnSetOptions(self, options) -> "VOID": ...
    def OnChildAdd(self, pChild) -> "VOID": ...
    def OnChildRemove(self, child) -> "VOID": ...
    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnResize(self, nOldWidth, nOldHeight) -> "VOID": ...
    def OnMouseMove(self, nKey, nX, nY) -> "VOID": ...
    def OnTimerScroll(self, arg1) -> "VOID": ...
    def OnSetAlpha(self, ucAlpha) -> "VOID": ...

    # Implementation:
    # private:  (we are all consenting adults here)

    def CalculateSlider(self, arg1) -> "VOID": ...
    def CalculateSliderPosition(self, rect) -> "int": ...

    #	CL_LayoutManager layout;
    self.m_pScrollbar: "CScrollBar" = None

    self.m_bMouseCaptured: "bool" = None
    self.m_nCaptureLaseOffset: "int" = None

    #	CTimer m_TimerScroll;
    self.m_nScrollDelta: "int" = None

    self.m_bInitialized: "bool" = None

    # public:  (we are all consenting adults here)

    self.m_stlSliderSurface: "list" = None
    self.m_stlLayoutSurface: "list" = None

END_GUI

# #endif
