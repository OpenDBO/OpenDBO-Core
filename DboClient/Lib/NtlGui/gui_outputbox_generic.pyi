# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_outputbox_generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_outputbox_generic.h` (112 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_OUTPUTBOX_GENERIC_H__  (preprocessor? i barely know her)
__GUI_OUTPUTBOX_GENERIC_H__ = True

from gui_outputbox import *  # noqa: F403 (it is fine)
from gui_outputbox_item import *  # noqa: F403 (it is fine)

START_GUI

CFont = object  # forward declaration (python: "what is a forward declaration")
COutputBox_Item = object  # forward declaration (python: "what is a forward declaration")

class COutputBox_Generic:
    # public:  (we are all consenting adults here)
    #! Construction & Desstruction
    def __init__(self, pSelf, nMaxLine, nMarginX, nMarginY, bDynamicScrollBar, bScrollBarLeft, dwStyle): ...
    def __del__(self, arg1): ...

    #! Opreations
    def Clear(self, arg1) -> "VOID": ...

    def CreateFont(self, pFaceName, nHeight, nAttributes=0) -> "VOID": ...
    def CreateFont(self, arg1) -> "VOID": ...

    def AddText(self, text, dwTextColor, nEffectMode, dwEffectColor, nEffectValue) -> "VOID": ...
    def AddText(self, text, dwTextColor, nEffectMode, dwEffectColor, nEffectValue) -> "VOID": ...

    def AddSurface(self, surface) -> "VOID": ...

    def PrevLine(self, arg1) -> "VOID": ...
    def NextLine(self, arg1) -> "VOID": ...
    def FirstLine(self, arg1) -> "VOID": ...
    def LastLine(self, arg1) -> "VOID": ...

    def SetLine(self, nLine) -> None: ...

    def SetScrollBarLeft(self, bScrollBarLeft) -> "VOID": ...

    #! Implementation
    def StringDetect(self, arg1) -> "VOID": ...

    def AddOriginalItem(self, text, dwTextColor, nEffectMode, dwEffectColor, nEffectValue) -> "VOID": ...
    def AddCrudeItem(self, pItem) -> "VOID": ...
    def AddDrawItem(self, pItem) -> "VOID": ...

    def VisibleLineCount(self, arg1) -> "VOID": ...

    def PopItem(self, arg1) -> "VOID": ...

    def DrawItem(self, arg1) -> "VOID": ...

    #! callback function
    def OnSetOptions(self, options) -> "VOID": ...
    def OnScrollChange(self, nValue) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...
    def OnResize(self, nOldX, nOldY) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...

    self.m_SlotSetOptions: "CSlot" = None
    self.m_SlotScrollMove: "CSlot" = None
    self.m_SlotScrollChange: "CSlot" = None
    self.m_SlotMove: "CSlot" = None
    self.m_SlotPaint: "CSlot" = None
    self.m_SlotResize: "CSlot" = None

    # public:  (we are all consenting adults here)
    #! Variables
    self.m_stlSurface: "list" = None
    self.m_TextSurface: "CSurface" = None

    self.m_pFont: "CGuiFont" = None  # font
    self.m_dwStyle: "DWORD" = None  # scroll bar is vertival ro horizen
    self.m_dwTextColor: "COLORREF" = None  # Default Text color
    self.m_dwBkColor: "COLORREF" = None  # Default Text back ground color
    self.m_nBkMode: "INT" = None  # Default Text back ground mode
    self.m_dwTextEffectColor: "COLORREF" = None  # Default Text Effect color
    self.m_nTextEffectMode: "INT" = None  # Default Text Effect mode;
    self.m_nTextEffectValue: "INT" = None  # Default Text Effect Value;
    self.m_nMaxLine: "INT" = None  # max text line count
    INT m_nMarginX,m_nMarginY  # X,Y 여백.
    self.m_nInterval: "INT" = None
    self.m_nScrollLine: "INT" = None  # 문자열을 찍을 시작 line.
    self.m_nRowLimit: "INT" = None  # 화면에 출력한 라인의 갯수.
    self.m_strFont: "str" = None  # font 이름.
    self.m_nFontH: "INT" = None  # font 높이.
    self.m_nFontAttribute: "INT" = None  # font attribute

    self.m_bScrollbarLeftLine: "bool" = None  # scrollbar left in line
    self.m_nScrollBarWidth: "INT" = None  # Scrollbar Width
    self.m_nScrollBarMarginTop: "INT" = None  # Scrollbar MarginTop
    self.m_nScrollBarMarginBottom: "INT" = None  # Scrollbar MarginBottom
    self.m_bDynamicScrollBar: "bool" = None
    self.m_bNeedDrawItem: "bool" = None  # Texture에 DrawItem()을 다시 해야 된다는 것을 알림

    self.m_nDrawItemNum: "INT" = None
    self.m_nDrawOffset: "INT" = None  # 미리 선언된 예약 부분에서 얼마나 offset되어야 하는지에 대한 부분

    list m_listDrawItem
    list m_listCrudeItem  # LineFeed를 하지 않는 Item

    list m_listOriginalItem  # 원래대로의 자료

    list.iterator m_itDrawItem  # DrawItem의 인덱스 반복자
    # private:  (we are all consenting adults here)
    self.m_pOutputBox: "COutputBox" = None

END_GUI

# #endif
