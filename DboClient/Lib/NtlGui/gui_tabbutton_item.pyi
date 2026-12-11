# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_tabbutton_item.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_tabbutton_item.h` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_TABBUTTON_ITEM_H__  (preprocessor? i barely know her)
__GUI_TABBUTTON_ITEM_H__ = True

START_GUI

CTabButton_Generic = object  # forward declaration (python: "what is a forward declaration")

class CTabButton_Item:
    # public:  (we are all consenting adults here)
    #! Enum
    class SURFACEPART(IntEnum):
        LEFT = auto()
        CENTER = auto()
        RIGHT = auto()
        NUM_PART = auto()

    #! Constructor & Destructor
    def __init__(self, pGeneric, nIndex, strTab): ...
    def __init__(self, pGeneric, nIndex, wstrTab): ...
    def __del__(self, arg1): ...

    #! Attribute
    def GetItemWidth(self, arg1) -> "INT": ...

    def SetText(self, pText) -> "VOID": ...
    def SetText(self, pText) -> "VOID": ...
    def SetTextMargin(self, nX, nY) -> "VOID": ...
    def SetTextColor(self, color) -> "VOID": ...

    #! Operation
    def SetPosition(self, nX) -> "VOID": ...

    def Enable(self, bEnable) -> "VOID": ...  # 클릭가능여부.
    def Focus(self, bFocus) -> "VOID": ...  # 포커스 상태.
    def Select(self, arg1) -> "VOID": ...  # 선택 상태.
    def Release(self, arg1) -> "VOID": ...  # 기본 상태.

    #! Implements
    def SetSurface(self, leftSurface, centerSurface, rightSurface) -> "VOID": ...
    def ApplyAttribute(self, bTextRedraw=True) -> "VOID": ...

    #! Call by TabButton Generic
    def Paint(self, arg1) -> "VOID": ...

    #! Callback
    def OnMouseEnter(self, pComponent) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...

    self.m_slotMouseEnter: "CSlot" = None
    self.m_slotMouseLeave: "CSlot" = None
    self.m_slotMouseDown: "CSlot" = None
    self.m_slotMouseUp: "CSlot" = None
    self.m_slotMove: "CSlot" = None

    #! Variables
    self.m_nIndex: "INT" = None
    self.m_pText: "CStaticBox" = None
    self.m_Surfaces = [None] * NUM_PART  # was CSurface[NUM_PART]

    self.m_bFocus: "BOOL" = None

    self.m_pGeneric: "CTabButton_Generic" = None

END_GUI

# #endif//__GUI_TABBUTTON_ITEM_H__
