# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_staticbox_generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_staticbox_generic.h` (122 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_STATICBOX_GENERIC_H__  (preprocessor? i barely know her)
__GUI_STATICBOX_GENERIC_H__ = True

from gui_staticbox import *  # noqa: F403 (it is fine)
from gui_outputbox_item import *  # noqa: F403 (it is fine)
from gui_staticbox_item import *  # noqa: F403 (it is fine)

START_GUI

CFont = object  # forward declaration (python: "what is a forward declaration")

class CStaticBox_Generic:
    # public:  (we are all consenting adults here)

    LIST_SURFACE = list
    LIST_SURFACE_IT = list.iterator
    LIST_ITEM = list
    LIST_ITEM_IT = list.iterator


    def __init__(self, pSelf, dwStyle, bDynamic): ...
    def __del__(self, arg1): ...

    self.m_pStaticBox: "CStaticBox" = None

    self.m_stlSurface: "LIST_SURFACE" = None
    self.m_TextSurface: "CSurface" = None

    self.m_pFont: "CGuiFont" = None
    self.m_dwStyle: "DWORD" = None
    self.m_Color: "COLORREF" = None
    self.m_nBkMode: "INT" = None
    self.m_BkColor: "COLORREF" = None
    self.m_nEffectMode: "INT" = None
    self.m_effectColor: "COLORREF" = None
    self.m_nEffectValue: "INT" = None
    self.m_strFont: "str" = None
    self.m_nFontH: "INT" = None
    self.m_nFontAttribute: "INT" = None
    self.m_bDynamic: "BOOL" = None  # Dynamically adjust window size.
    self.m_nMaxCX: "INT" = None  # Dynamic시 최대 폭
    self.m_nMaxCY: "INT" = None  # Dynamic시 최대 높이.
    self.m_nMinCX: "INT" = None  # Dynamic시 최소 폭.
    self.m_nMinCY: "INT" = None  # Dynamic시 최소 높이.
    self.m_nTextureWidth: "INT" = None
    self.m_nTextureHeight: "INT" = None
    self.m_nMarginX: "INT" = None
    self.m_nMarginY: "INT" = None
    self.m_nLineSpace: "INT" = None  # Line.

    self.m_ucAlpha: "BYTE" = None  # Alpha저장값.
    self.m_ucTexturePosOffset: "BYTE" = None  # Shadow, Outline등으로 인해 발생되는 택스쳐 여분의 사이즈.
    self.m_ucTextureSizeOffset: "BYTE" = None

    self.m_listItem: "LIST_ITEM" = None
    self.m_pBuffer: "CUniBuffer" = None

    # private:  (we are all consenting adults here)

    def AdjustRectToString(self, arg1) -> "VOID": ...
    def StringDetect(self, arg1) -> "VOID": ...
    def GetStartPosX(self, pBuffer) -> "INT": ...
    def GetStartPosY(self, nTotLine, nCurrLine) -> "INT": ...
    def ItemClear(self, arg1) -> "VOID": ...

    def CalcCurrentHeight(self, nTotalLine) -> "INT": ...
    def GetTextRegionWidth(self, arg1) -> "INT": ...
    def GetTextRegionHeight(self, arg1) -> "INT": ...

    def SetTextTexturePos(self, rect) -> "VOID": ...

    # public:  (we are all consenting adults here)

    #-------------------------------------------------------------------------
    #: font Create
    def CreateFont(self, pFaceName, nHeight, nAttributes=0) -> "VOID": ...
    def CreateFont(self, arg1) -> "VOID": ...

    def Clear(self, arg1) -> "VOID": ...

    def SetText(self, text) -> "VOID": ...
    def SetText(self, text) -> "VOID": ...
    def AddText(self, text) -> "VOID": ...
    def AddText(self, text) -> "VOID": ...

    def SetMargin(self, nMarginX, nMarginY) -> "VOID": ...  # Font생성후 Margin조정시. 생성전에는 자동으로 입력된다.
    def SetEffectMode(self, nEffectMode, bSurfaceChange=True) -> "VOID": ...
    def SetEffectValue(self, nEffectValue, bSurfaceChange=True) -> "VOID": ...

    def DrawItem(self, arg1) -> "VOID": ...

    def Render(self, arg1) -> "VOID": ...

    def SetTextSurface(self, rcScreen) -> "VOID": ...

    def GetFitWidthToString(self, arg1) -> "INT": ...  # 텍스트 자체의 길이 + Margin의 값으로 리사이즈.
    def GetFitHeightToString(self, arg1) -> "INT": ...

    def Redraw(self, arg1) -> "VOID": ...

    # callback function
    # private:  (we are all consenting adults here)

    def OnSetOptions(self, options) -> "VOID": ...
    def OnScrollChange(self, nValue) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...
    def OnResize(self, nOldCX, nOldCY) -> "VOID": ...
    def OnSetAlpha(self, ucAlpha) -> "VOID": ...
    def OnSetColor(self, ucRed, ucGreen, ucBlue) -> "VOID": ...

    self.m_SlotSetOptions: "CSlot" = None
    self.m_SlotMove: "CSlot" = None
    self.m_SlotResize: "CSlot" = None
    self.m_SlotSetAlpha: "CSlot" = None
    self.m_SlotSetColor: "CSlot" = None

END_GUI

# #endif
