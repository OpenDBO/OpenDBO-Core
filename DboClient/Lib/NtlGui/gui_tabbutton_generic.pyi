# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_tabbutton_generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_tabbutton_generic.h` (103 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_TABBUTTON_GENERIC_H__  (preprocessor? i barely know her)
__GUI_TABBUTTON_GENERIC_H__ = True

START_GUI

CTabButton_Item = object  # forward declaration (python: "what is a forward declaration")

class CTabButton_Generic:
    # public:  (we are all consenting adults here)
    #! Enum
    class SURFACETYPE(IntEnum):
        LEFT = auto()
        CENTER = auto()
        RIGHT = auto()
        SEL_LEFT = auto()
        SEL_CENTER = auto()
        SEL_RIGHT = auto()
        FOC_LEFT = auto()
        FOC_CENTER = auto()
        FOC_RIGHT = auto()
        LINE = auto()
        NUM_TYPE = auto()

    #! Constructor & Destructor
    def __init__(self, pSelf): ...
    def __del__(self, arg1): ...

    #! Attributes
    def AvailableIndexRange(self, nIndex) -> "BOOL": ...

    def GetSelectedTabIndex(self, arg1) -> "INT": ...
    def GetTabCount(self, arg1) -> "INT": ...

    #! Operations
    def SelectTab(self, nIndex, bDoCallBack) -> "VOID": ...
    def EnableTab(self, nIndex, bEnable) -> "VOID": ...
    def ChangeTabText(self, nIndex, strText) -> "VOID": ...
    def ChangeTabText(self, nIndex, wstrText) -> "VOID": ...

    def AddTab(self, strTabText) -> "INT": ...
    def AddTab(self, wstrTabText) -> "INT": ...
    def ClearTab(self, arg1) -> "VOID": ...

    def CalcTabRect(self, arg1) -> "VOID": ...  # 각 Component의 크기를 조절.

    def InitLine(self, arg1) -> "VOID": ...  # Line을 Component Size에 맞춤.

    def ApplyAttribute(self, arg1) -> "VOID": ...  # 생성되어 있는 Tab의 속성들을 다시 적용함.

    # public:  (we are all consenting adults here)
    #! Implements
    def AvailableWidthCheck(self, arg1) -> "VOID": ...  # 현재 UI에 표시할 만한 사이즈가 충분한지.

    #! Signals
    self.m_SigSelected: "CSignal_v1<INT>" = None
    self.m_SigSelectChanged: "CSignal_v2<INT,INT>" = None

    # public:  (we are all consenting adults here)
    #! Callbacks
    def OnSetOptions(self, options) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...

    self.m_slotSetOptions: "CSlot" = None
    self.m_slotMove: "CSlot" = None
    self.m_slotPaint: "CSlot" = None

    #! variables
    list m_vecTabItem

    self.m_TextColor: "COLORREF" = None
    self.m_SelTextColor: "COLORREF" = None
    self.m_FocTextColor: "COLORREF" = None
    self.m_DisableTextColor: "COLORREF" = None
    self.m_ucTextAlpha: "BYTE" = None
    self.m_ucSelTextAlpha: "BYTE" = None
    self.m_ucFocTextAlpha: "BYTE" = None
    self.m_ucDisableTextAlpha: "BYTE" = None

    self.m_strFontname: "str" = None
    self.m_dwFontHeight: "DWORD" = None
    self.m_dwFontAttr: "DWORD" = None
    self.m_dwTextStyle: "DWORD" = None

    self.m_Surface = [None] * NUM_TYPE  # was CSurface[NUM_TYPE]

    self.m_bLeftOriented: "BOOL" = None

    self.m_nTextMarginX: "INT" = None
    self.m_nTextMarginY: "INT" = None
    self.m_nUnselWidth: "INT" = None  # 선택되지 않은 버튼의 폭
    self.m_nMarginWidth: "INT" = None  # 남는 폭.

    self.m_nSelectedIndex: "INT" = None

    self.m_strFocusSound: "str" = None
    self.m_strClickSound: "str" = None

    self.m_pTabButton: "CTabButton" = None

def AvailableIndexRange(self, nIndex) -> "BOOL":
    if nIndex >= 0 and nIndex < m_vecTabItem.size():
        return True

    return False

END_GUI

# #endif//__GUI_TABBUTTON_GENERIC_H__
