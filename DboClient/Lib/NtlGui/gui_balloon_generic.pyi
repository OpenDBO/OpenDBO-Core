# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_balloon_generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_balloon_generic.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_BALLOON_GENERIC_H__  (preprocessor? i barely know her)
__GUI_BALLOON_GENERIC_H__ = True

START_GUI

CDynamicOutline = object  # forward declaration (python: "what is a forward declaration")

class CBalloon_Generic:
    # public:  (we are all consenting adults here)
    #! Constructor & Destructor:
    def __init__(self, pSelf, bLeft): ...
    def __del__(self, arg1): ...

    #! Operations:
    def SetOrigin(self, nScreenX, nScreenY, bLeft) -> "VOID": ...
    def SetOriginNow(self, nScreenX, nScreenY, bLeft) -> "VOID": ...

    def CalcRect(self, arg1) -> "VOID": ...

    def SetBalloonColor(self, ucRed, ucGreen, ucBlue) -> "VOID": ...

    #! Callbacks:
    def OnSetOption(self, options) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnSetAlpha(self, ucAlpha) -> "VOID": ...
    def OnSetColor(self, ucRed, ucGreen, ucBlue) -> "VOID": ...

    self.m_SlotSetOption: "CSlot" = None
    self.m_SlotMove: "CSlot" = None
    self.m_SlotPaint: "CSlot" = None
    self.m_SlotSetAlpha: "CSlot" = None
    self.m_SlotSetColor: "CSlot" = None

    # public:  (we are all consenting adults here)
    #! Variables:
    self.m_pOutline: "CDynamicOutline" = None

    self.m_ptTailLT: "CPos" = None  # Tail의 Screen Left Top 좌표.
    self.m_fTailFactor: "FLOAT" = None  # Tail이 어느곳에 찍히는지 계수. ( 0 ~ 1 )

    self.m_nMarginX: "INT" = None  # 텍스트가 찍히는 여백.
    self.m_nMarginY: "INT" = None

    self.m_pBalloon: "CBalloon" = None  # Reference Pointer.

END_GUI

# #endif//__GUI_BALLOON_GENERIC_H__
