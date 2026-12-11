# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_mdstaticbox_generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_mdstaticbox_generic.h` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_MDSTATICBOX_GENERIC_H__  (preprocessor? i barely know her)
__GUI_MDSTATICBOX_GENERIC_H__ = True

from gui_mdstaticbox import *  # noqa: F403 (it is fine)
from gui_mdstaticbox_item import *  # noqa: F403 (it is fine)

START_GUI

class CMDStaticBox_Generic:
    # public:  (we are all consenting adults here)
    #! Construction & Destruction
    def __init__(self, pSelf): ...
    def __del__(self, arg1): ...

    #! Attributes
    def IsFontAvailable(self, dwIndex) -> "BOOL": ...

    #! Operation
    def SetItem(self, szText, szName, dwFontIndex, dwStyle, colorText, colorEffect, nEffectMode, nEffectValue, nX, bAttachPrevLine) -> "VOID": ...
    def SetItemXY(self, szText, szName, dwFontIndex, nX, nY, dwStyle, colorText, colorEffect, nEffectMode, nEffectValue) -> "VOID": ...
    def DeleteItem(self, szName) -> "VOID": ...
    def ClearItem(self, arg1) -> "VOID": ...
    def DrawText(self, arg1) -> "VOID": ...
    def SetBlankLine(self, nCY=-1) -> "VOID": ...

    def AddFont(self, pFontName, nHeight, nAttributes) -> "INT": ...
    def AddSurface(self, surface) -> "VOID": ...
    # private:  (we are all consenting adults here)
    #! Implementation
    def CalcMaxWidthHeight(self, nCX, nCY, nY, bXY) -> "VOID": ...
    def FixMaxWidthHeight(self, pItem) -> "VOID": ...
    def DetectLineFeed(self, pItem, pPrevItem, bXY) -> "VOID": ...
    def FindItem(self, strName, stdList) -> "list.iterator": ...
    def FindLastItem(self, stdList) -> "CMDStaticBox_Item": ...
    def CreateTexture(self, arg1) -> "VOID": ...
    def RecalcPosition(self, arg1) -> "VOID": ...
    def DrawItem(self, pItem, pPrevItem) -> "VOID": ...
    def DrawXYItem(self, pItem, pPrevChildItem) -> "VOID": ...

    def SetTextTexturePos(self, rect) -> "VOID": ...

    #! Callback
    def OnSetOptions(self, options) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnSetAlpha(self, ucAlpha) -> "VOID": ...
    def OnSetColor(self, ucRed, ucGreen, ucBlue) -> "VOID": ...

    self.m_SlotSetOptions: "CSlot" = None
    self.m_SlotMove: "CSlot" = None
    self.m_SlotPaint: "CSlot" = None
    self.m_SlotSetAlpha: "CSlot" = None
    self.m_SlotSetColor: "CSlot" = None

    # public:  (we are all consenting adults here)
    #! Variables
    self.m_dwStyle: "DWORD" = None  # Default Value, left or center or right
    self.m_colorText: "COLORREF" = None  # Default Value, text color
    self.m_colorBK: "COLORREF" = None  # Default Value, background text color
    self.m_nBkMode: "INT" = None  # Default Value, transparent text
    self.m_colorEffect: "COLORREF" = None  # Default Value
    self.m_nEffectMode: "INT" = None  # Default Value
    self.m_nEffectValue: "INT" = None  # Default Value

    self.m_nMinCX: "INT" = None
    self.m_nMinCY: "INT" = None
    self.m_nMarginX: "INT" = None
    self.m_nMarginY: "INT" = None
    self.m_nInterval: "INT" = None
    self.m_dwDefaultFont: "DWORD" = None

    self.m_nCursorX: "INT" = None  # 다음에 찍힐 수 있는 좌표.
    self.m_nCursorY: "INT" = None
    self.m_nMaxWidth: "INT" = None
    self.m_nMaxHeight: "INT" = None
    self.m_nTotalItemCY: "INT" = None

    self.m_nTextureWidth: "INT" = None
    self.m_nTextureHeight: "INT" = None

    #INT			m_nBlankIndexCount;
    self.m_nLineCount: "INT" = None

    self.m_TextSurface: "CSurface" = None

    self.m_listSurface: "list" = None
    list m_vecFont

    self.m_uniBuffer: "CUniBuffer" = None

    # private:  (we are all consenting adults here)
    self.m_pMDStaticBox: "CMDStaticBox" = None
    list m_listItem
    list m_listXYItem

END_GUI

# #endif
