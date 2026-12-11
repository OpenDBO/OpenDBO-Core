# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_tooltip_generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_tooltip_generic.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_TOLL_TIP_GENERIC_H__  (preprocessor? i barely know her)
__GUI_TOLL_TIP_GENERIC_H__ = True

START_GUI

CDynamicOutline = object  # forward declaration (python: "what is a forward declaration")

class CToolTip_Generic:
    # public:  (we are all consenting adults here)
    #! Constructors & Destructors:
    def __init__(self, pSelf): ...
    def __del__(self, arg1): ...

    #! Operations:
    def CalcRect(self, arg1) -> "VOID": ...
    def UpdateMousePt(self, arg1) -> "VOID": ...
    def SetTextPosition(self, arg1) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation:
    def Render(self, arg1) -> "VOID": ...

    #! Callbacks:
    def OnSetOption(self, options) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...

    self.m_SlotSetOption: "CSlot" = None
    self.m_SlotPaint: "CSlot" = None
    self.m_SlotMove: "CSlot" = None

    # public:  (we are all consenting adults here)
    #! Variables
    self.m_pOutline: "CDynamicOutline" = None

    self.m_nMarginX: "INT" = None  # 텍스트가 찍히는 여백.
    self.m_nMarginY: "INT" = None

    self.m_nMouseMarginX: "INT" = None  # 마우스 포인터로부터의 여백.
    self.m_nMouseMarginY: "INT" = None  # Right, Bottom방향으로. 반대는

    self.m_pOwner: "CComponent" = None  # 소유자의 포인터.

    # private:  (we are all consenting adults here)
    self.m_pToolTip: "CToolTip" = None  # Reference Pointer.

END_GUI

# #endif//__GUI_TOLL_TIP_GENERIC_H__
