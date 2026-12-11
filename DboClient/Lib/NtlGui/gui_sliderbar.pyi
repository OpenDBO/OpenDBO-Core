# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_sliderbar.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_sliderbar.h` (194 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_SLIDERBAR_H__  (preprocessor? i barely know her)
__GUI_SLIDERBAR_H__ = True

from gui_component import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)

START_GUI

CComponentOptions = object  # forward declaration (python: "what is a forward declaration")
CSliderBar_Generic = object  # forward declaration (python: "what is a forward declaration")

#: SliderBar component
class CSliderBar(CComponent):

    #! Construction:
    # public:  (we are all consenting adults here)

    #: ScrollBar Constructor
    def __init__(self, parent, pSurfaceManager): ...

    def __init__(self, rtPos, nMin, nMax, bOrientation, pParent, pSurfaceManager): ...

    def __init__(self, rtPos, bOrientation, pParent, pSurfaceManager): ...

    #: SliderBar Destructor
    def __del__(self): ...

    #! Attributes:
    # public:  (we are all consenting adults here)

    #: Returns the orientation of the scroll bar.
    #- Return true if sliderbar is vertical, false otherwise.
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

    #: Returns layout surface
    def GetSurface(self, arg1) -> "list": ...

    #: Returns slider surface
    def GetSurfaceSlider(self, arg1) -> "list": ...

    #! Operations:
    # public:  (we are all consenting adults here)
    #: Sets the length-mode of the slider.
    #- If enable is true, the slider is constant in size. (See set_slider_length()).
    #- If enable is false, the slider is resized automatically based on the range.
    def SetFixedLengthMode(self, bEnable=True) -> "VOID": ...

    #: Sets the current slider size
    def SetSliderSize(self, nWidth, nHeight) -> "VOID": ...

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
    def SetValue(self, nValue) -> "VOID": ...

    #: Increases current value with step.
    def Increase(self, nStep=1) -> "VOID": ...

    #: Decreases current value with step.
    def Decrease(self, nStep=1) -> "VOID": ...

    #: Layout surface
    def AddSurface(self, surface) -> "VOID": ...

    #: Slider surface
    def AddSurfaceSlider(self, surface) -> "VOID": ...

    #! Signals:
    # public:  (we are all consenting adults here)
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

    #! Implementation:

    # public:  (we are all consenting adults here)

    #: thumb track or slider bar를 잡고 이동했을 경우 호출되는 function
    def SliderMovePaint(self, arg1) -> "VOID": ...

    # private:  (we are all consenting adults here)

    def ResizeSurface(self, arg1) -> "VOID": ...
    def ResizeSurfaceSlider(self, arg1) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! callback function:
    def OnSetOptions(self, options) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnResize(self, nOldWidth, nOldHeight) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...

    self.m_SlotSetOption: "CSlot" = None
    self.m_SlotPaint: "CSlot" = None
    self.m_SlotResize: "CSlot" = None
    self.m_SlotMove: "CSlot" = None

    self.m_nScrollDelta: "int" = None

    #: slider bar rendering position 계산.
    def CalculateSliderPaint(self, arg1) -> "CRectangle": ...

    def __init__(self, NULL, arg2):  # disallow copy construction.
        return
    self.m_pImpl: "CSliderBar_Generic" = None

END_GUI

# #endif
