# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_outputbox.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_outputbox.h` (175 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# Name: class gui:COutputBox
# Desc: Text를 표현한다.
#
# Created by jhssugi@ntl-inc.com
# 2006.04.10 Peessi@hitel.net
#			  - ScrollBar의 사이즈 조절 가능
#			  - Text마다 다른` 색으로 출력할 수 있도록.
#
# 2007.05.11 Peessi@hitel.net
#			  - 임의로 스크롤바를 안보이게 하는 함수를 넣었으나 다이나믹스크롤 모드
#			    에서는 다시 보일 수 있다. ( 시간 관계상 )
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __GUI_OUTPUTBOX_H__  (preprocessor? i barely know her)
__GUI_OUTPUTBOX_H__ = True

from gui_component import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)

START_GUI

OUTPUTBOX_SCROLLBAR_SIZE = 16

COutputBox_Generic = object  # forward declaration (python: "what is a forward declaration")

#: OutputBox component
class COutputBox(CComponent):
    # public:  (we are all consenting adults here)
    #! Construction:
    #: OutputBox Constructor
    def __init__(self, pParent, pSurfaceManager, dwStyle=0): ...
    def __init__(self, rtRect, pParent, pSurfaceManager, nMarginX=0, nMarginY=0, nScrollSize=OUTPUTBOX_SCROLLBAR_SIZE, bDynamicScrollBar=False, bScrollBarLeft=False, dwStyle=0): ...

    #: OutputBox Destructor
    def __del__(self): ...

    #! Attributes:
    #: Returns the maximum permitted length of the text.
    def GetMaxLine(self, arg1) -> "INT": ...

    #: Returns the Total count of Current Object.
    def GetCurrentLineCount(self, arg1) -> "INT": ...

    #: Returns the Row Index of Top line.
    def GetRowIndexOfTopLine(self, arg1) -> "INT": ...

    #: Returns the count of visible line.
    def GetVisibleLineCount(self, arg1) -> "INT": ...

    #: Returns the surface used.
    def GetSurface(self, arg1) -> "list": ...

    #: Return the vertical scroll bar poINTer
    def GetVerticalScrollBar(self, arg1) -> "CScrollBar": ...

    #! Operations:
    #: font를 생성한다.
    def CreateFontStd(self, pFaceName, nHeight, nAttributes=0) -> "VOID": ...

    #: Sets the line edit text to text, clears the selection and moves the cursor to the end of the line.
    #: If necessary the text is truncated to get_max_length().
    def AddText(self, text) -> "VOID": ...
    def AddText(self, text, textcolor) -> "VOID": ...
    def AddText(self, text, textcolor, nEffectMode, effectcolor, nEffectValue) -> "VOID": ...

    #: Sets the line edit text to text, clears the selection and moves the cursor to the end of the line.
    #: unicode
    #: If necessary the text is truncated to get_max_length().
    def AddText(self, text) -> "VOID": ...
    def AddText(self, text, textcolor) -> "VOID": ...
    def AddText(self, text, textcolor, nEffectMode, effectcolor, nEffectValue) -> "VOID": ...

    #: Sets the line edit contents to a plain text containing the prINTed value of num.
    def AddText(self, number) -> "VOID": ...
    def AddText(self, number, textcolor) -> "VOID": ...
    def AddText(self, number, textcolor, nEffectMode, effectcolor, nEffectValue) -> "VOID": ...

    #: Sets the line edit contents to a plain text containing format string.
    def Format(self, format, *args) -> "VOID": ...
    def Format(self, textcolor, format, *args) -> "VOID": ...
    def Format(self, textcolor, nEffectMode, effectcolor, nEffectValue, format, *args) -> "VOID": ...

    def Format(self, format, *args) -> "VOID": ...
    def Format(self, textcolor, format, *args) -> "VOID": ...
    def Format(self, textcolor, nEffectMode, effectcolor, nEffectValue, format, *args) -> "VOID": ...

    #: Set the maximum length of the text in the editor.
    def SetMaxLine(self, nLine) -> "VOID": ...

    #: Set the row
    def SetMarginX(self, nMarginX) -> "VOID": ...

    #: Set the Column
    def SetMarginY(self, nMarginY) -> "VOID": ...

    #: Set Line Interval
    def SetLineSpace(self, nLineSpace) -> "VOID": ...

    #: Set the text color
    def SetTextColor(self, color) -> "VOID": ...

    #: Set the text background color
    def SetBkColor(self, color) -> "VOID": ...

    #: Set the text effect color
    def SetTextEffectColor(self, color) -> "VOID": ...

    #: Set the text effect value
    def SetTextEffectValue(self, nValue) -> "VOID": ...

    #: Get the text color
    def GetTextColor(self, arg1) -> "COLORREF": ...

    #: Get the text background color
    def GetBkColor(self, arg1) -> "COLORREF": ...

    #: Get the text effect color
    def GetTextEffectColor(self, arg1) -> "COLORREF": ...

    #: Set Back ground mode
    def SetBkMode(self, nBkMode) -> "VOID": ...

    #: Set Text Effect mode
    def SetTextEffectMode(self, nMode) -> "VOID": ...

    #: Syntactic sugar for set_text("").
    def Clear(self, arg1) -> "VOID": ...

    #: Sets the surface.
    def AddSurface(self, Surface) -> "VOID": ...

    #: Scrollbar Show
    def ShowScrollBar(self, bShow) -> "VOID": ...

    #: Control Line
    def PrevLine(self, arg1) -> "VOID": ...
    def NextLine(self, arg1) -> "VOID": ...
    def FirstLine(self, arg1) -> "VOID": ...
    def LastLine(self, arg1) -> "VOID": ...

    def SetLine(self, nLine) -> None: ...

    def SetScrollBarLeftLine(self, bScrollBarLeft) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation:
    def CalcSubRect(self, pSBRect, nScrollSize, bScrollBarLeft) -> "VOID": ...
    def CalcSubRect(self, pSBRect, nScrollSize, nScrollMarginTop, nScrollMarginBottom, bScrollBarLeft) -> "VOID": ...


    #! Callbacks:
    def OnSetOptions(self, options) -> "VOID": ...
    def ResizeScrollBar(self) -> "VOID": ...

    self.m_SlotSetOptions: "CSlot" = None

    # protected:  (we are all consenting adults here)
    #! Variables
    self.m_pSBVer: "CScrollBar" = None
    self.m_pImpl: "COutputBox_Generic" = None

    #! Etc
    def __init__(self, NULL, arg2):  # disallow copy construction.
        return
    # friend class COutputBox_Generic  (python has no friends)

END_GUI

# #endif
