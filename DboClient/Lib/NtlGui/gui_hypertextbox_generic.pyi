# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_hypertextbox_generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_hypertextbox_generic.h` (86 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_HYPERTEXTBOX_GENERIC_H__  (preprocessor? i barely know her)
__GUI_HYPERTEXTBOX_GENERIC_H__ = True

from gui_hypertextbox import *  # noqa: F403 (it is fine)
from gui_hypertextbox_item import *  # noqa: F403 (it is fine)

START_GUI

class CHyperTextBox_Generic:
    # public:  (we are all consenting adults here)

    def __init__(self, pSelf, dwStyle): ...

    def __init__(self, pSelf, nRow, nColumn, nInterval, dwStyle): ...
    def __del__(self): ...

    self.m_pHyperTextBox: "CHyperTextBox" = None

    self.m_stlSurface: "list" = None
    self.m_TextSurface: "CSurface" = None

    self.m_vecFont: "list" = None
    self.m_hFont: "HFONT" = None
    self.m_strKey: "str" = None
    self.m_dwStyle: "DWORD" = None  # scroll bar is vertival ro horizen
    self.m_dwTextColor: "COLORREF" = None  # default text color
    self.m_dwTextBkColor: "COLORREF" = None  # default text background color
    self.m_nBkMode: "int" = None  # default text backgrond mode;
    int m_nRow,m_nColumn  # 시작할 row,colum 좌표.
    self.m_nInterval: "int" = None  # 라인 간격.
    self.m_nBlank: "int" = None  # 한라인에 blank로 채워질 수 있는 blank 갯수.

    def Clear(self, arg1) -> "VOID": ...
    #-------------------------------------------------------------------------
    #: font Create
    def CreateFont(self, szFaceName, nHeight, nAttributes=0) -> "VOID": ...

    def SetTextKey(self, key) -> "VOID": ...
    def TextOut(self, arg1) -> "VOID": ...

    # signals
    # public:  (we are all consenting adults here)

    CSignal_v1<CNode*> m_SigNode

    # callback function
    # private:  (we are all consenting adults here)

    def OnSetOptions(self, options) -> "VOID": ...
    def OnScrollValueChange(self, nValue) -> "VOID": ...
    def OnScrollMove(self, nValue) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...
    def OnResize(self, nOldW, nOldH) -> "VOID": ...
    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseWheel(self, nFlags, shDelta, ptPos) -> "VOID": ...

    self.m_SlotSetOptions: "CSlot" = None
    self.m_SlotScrollValueChange: "CSlot" = None
    self.m_SlotScrollMove: "CSlot" = None
    self.m_SlotMove: "CSlot" = None
    self.m_SlotResize: "CSlot" = None
    self.m_SlotMouseDown: "CSlot" = None
    self.m_SlotMouseWheel: "CSlot" = None

    # private:  (we are all consenting adults here)

    #-------------------------------------------------------------------------

    self.m_vecItem: "list" = None

    def CreatureTexture(self, nWidth, nHeight) -> "VOID": ...
    def CascadeTexture(self, arg1) -> "VOID": ...
    def NodePasing(self, pText) -> "VOID": ...
    def DrawItem(self, arg1) -> "VOID": ...

END_GUI

# #endif
