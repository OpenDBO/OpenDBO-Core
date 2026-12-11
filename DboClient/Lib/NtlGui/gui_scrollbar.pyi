# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_scrollbar.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_scrollbar.h` (222 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# Name: class gui::CScrollBar
# Desc: Text를 표현한다.
#
# Created by jhssugi@ntl-inc.com
#
# To Be Desired :
#	1. Code cleanup.
#//////////////////////////////////////////////////////////////////////////////
# #ifndef __GUI_SCROLLBAR_H__  (preprocessor? i barely know her)
__GUI_SCROLLBAR_H__ = True

from gui_component import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)

START_GUI

CButton = object  # forward declaration (python: "what is a forward declaration")
CComponentOptions = object  # forward declaration (python: "what is a forward declaration")
CScrollBar_Generic = object  # forward declaration (python: "what is a forward declaration")

#: ScrollBar component
class CScrollBar(CComponent):
    # public:  (we are all consenting adults here)
    #! Construction:

    #: ScrollBar Constructor
    def __init__(self, parent, pSurfaceManager): ...

    def __init__(self, rtPos, nMin, nMax, bOrientation, pParent, pSurfaceManager): ...

    def __init__(self, rtPos, bOrientation, pParent, pSurfaceManager): ...

    #: ScrollBar Destructor
    def __del__(self): ...

    #! Attributes:

    #: Returns the orientation of the scroll bar.
    #- Return true if scrollbar is vertical, false otherwise.
    def IsVertical(self, arg1) -> "bool": ...

    #: Returns true if tracking is enabled, or false if tracking is disabled.
    #: Tracking is initially enabled. See set_tracking for more info on tracking.
    def IsTracking(self, arg1) -> "bool": ...

    #: Returns the current slider position
    def GetSliderPosition(self, arg1) -> "CRectangle": ...

    #: Returns the current layout position

    def GetLayoutPosition(self, arg1) -> "CRectangle": ...

    #: Returns the current min value.
    def GetMinValue(self, arg1) -> "int": ...

    #: Returns the current max value.
    def GetMaxValue(self, arg1) -> "int": ...

    #: Returns the range (delta max-min).
    def GetRange(self, arg1) -> "int": ...

    #: Returns the current range control value.
    def GetValue(self, arg1) -> "int": ...

    #: Returns true if the user has clicked the mouse on the slider and is currently dragging it, or false if not.
    def IsDraggingSlider(self, arg1) -> "bool": ...

    #: Returns true if this is a fixed length slider, false otherwise.
    def IsFixedLengthSlider(self, arg1) -> "bool": ...

    #: Returns the scroll bar slider rectangle.
    def GetSliderRect(self, arg1) -> "CRectangle": ...

    #: Returns the minimum size of the slider.
    #: Only usable in variable-length sliders.
    def GetMinSliderLength(self, arg1) -> "int": ...

    #: Returns increase button pointer
    def GetIncreaseButton(self, arg1) -> "CButton": ...

    #: Returns decrease button pointer
    def GetDecreaseButton(self, arg1) -> "CButton": ...

    #: Returns slider surface
    def GetSurfaceSlider(self, arg1) -> "list": ...

    #: Returns layout surface
    def GetSurfaceLayout(self, arg1) -> "list": ...


    #! Operations:

    #: Sets the length-mode of the slider.
    #- If enable is true, the slider is constant in size. (See set_slider_length()).
    #- If enable is false, the slider is resized automatically based on the range.
    def SetFixedLengthMode(self, bEnable=True) -> "VOID": ...

    #: Sets the current slider size
    def SetSliderSize(self, nWidth, nHeight) -> "VOID": ...

    #: Sets the Button size
    def SetButtonSize(self, nWidth, nHeight) -> "VOID": ...

    #: Sets the current size of the slider.
    #: Only usable in fixed-length sliders.
    def SetSliderLength(self, nLength) -> "VOID": ...

    #: Sets the minimum size of the slider.
    #: Only usable in variable-length sliders.
    def SetMinSliderLength(self, nLength) -> "VOID": ...

    #: Sets the scroll bar orientation to vertical if enable is true, horizontal otherwise.
    def SetVertical(self, bEnable=True) -> "VOID": ...

    #: Enables scroll bar tracking if enable is true, or disables tracking if enable is false.
    #: <p>If tracking is enabled (the default), the scroll bar emits the
    #: sig_value_changed() signal while the slider is being dragged. If tracking is
    #: disabled, the scroll bar emits the sig_value_changed() only when the user
    #: releases the mouse button after moving the slider.</p>
    def SetTracking(self, bEnable=True) -> "VOID": ...

    #: Sets the range between min_value and max_value.
    #: If max_value is smaller than min_value, max_value is set to min_value.
    def SetRange(self, nMinValue, nMaxValue) -> "VOID": ...

    #: Sets the range to start from value.
    #: If current maximum value is less than the minvalue, maxvalue is set to minvalue.
    def SetMinValue(self, nValue) -> "VOID": ...

    #: Sets the range to end at value.
    #: If current maximum value is less than the minvalue, maxvalue is set to minvalue.
    def SetMaxValue(self, nValue) -> "VOID": ...

    #: Sets the range controls value to value and forces it to be within the legal range.
    def SetValue(self, nValue, bDoCallBack=True) -> "VOID": ...

    #: Increases current value with step.
    def Increase(self, nStep=1) -> "VOID": ...

    #: Decreases current value with step.
    def Decrease(self, nStep=1) -> "VOID": ...

    #: Slider surface
    def AddSurfaceSlider(self, surface) -> "VOID": ...

    #: Layout surface
    def AddSurfaceLayout(self, surface) -> "VOID": ...

    #! Signals:

    #: This signal is emitted when the scroll bar value has changed, with the new scroll bar value as an argument.
    #: See set_tracking() for specifics on this signal.
    def SigValueChanged(self, arg1) -> "CSignal_v1<int>": ...

    #: This signal is emitted when the user presses the slider with the mouse.
    def SigSliderPressed(self, arg1) -> "CSignal_v0": ...

    #: This signal is emitted when the slider is moved by the user, with the new scroll bar value as an argument.
    #: This signal is emitted even when tracking is turned off.
    def SigSliderMoved(self, arg1) -> "CSignal_v1<int>": ...

    #: This signal is emitted when the user releases the slider with the mouse.
    def SigSliderReleased(self, arg1) -> "CSignal_v0": ...

    #:
    def ResizeSurfaceSlider(self, arg1) -> "VOID": ...
    def ResizeSurfaceLayout(self, arg1) -> "VOID": ...
    def ResizeButton(self, arg1) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation:

    #: thumb track or slider bar를 잡고 이동했을 경우 호출되는 function
    def SliderMovePaint(self, arg1) -> "VOID": ...


    # private:  (we are all consenting adults here)
    #! callback function:
    def OnSetOptions(self, options) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnStartScroll(self, pComponent, nDelta) -> "VOID": ...
    def OnStopScroll(self, pComponent) -> "VOID": ...
    def OnResize(self, nOldWidth, nOldHeight) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...

    self.m_SlotSetOption: "CSlot" = None
    self.m_SlotPaint: "CSlot" = None
    self.m_SlotResize: "CSlot" = None
    self.m_SlotIncPressed: "CSlot" = None
    self.m_SlotDecPressed: "CSlot" = None
    self.m_SlotIncReleased: "CSlot" = None
    self.m_SlotDecReleased: "CSlot" = None
    self.m_SlotMove: "CSlot" = None

    self.m_nScrollDelta: "int" = None
    self.m_pBtnInc: "CButton" = None
    self.m_pBtnDec: "CButton" = None

    #: slider bar rendering position 계산.
    def CalculateSliderPaint(self, arg1) -> "CRectangle": ...

    def __init__(self, NULL, arg2):  # disallow copy construction.
        return
    self.m_pImpl: "CScrollBar_Generic" = None

    # friend class CScrollBar_Generic  (python has no friends)

END_GUI

# #endif
