# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_dialog_generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_dialog_generic.h` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_DIALOG_GENERIC_H__  (preprocessor? i barely know her)
__GUI_DIALOG_GENERIC_H__ = True

from gui_dialog import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)

START_GUI

class CDialog_Generic:
    # public:  (we are all consenting adults here)
    # Construction & Destruction
    def __init__(self, pSelf, bDynamic): ...
    def __del__(self): ...

    # Operation:
    def AddSurface(self, surface) -> "VOID": ...

    # Attributes:

    # Implementation:
    def CreateDynamicOutline(self, arg1) -> "VOID": ...
    def DeleteDynamicOutline(self, arg1) -> "VOID": ...

    def ResizeSurface(self, arg1) -> "VOID": ...

    #! CallBack
    def OnResize(self, nOldCX, nOldCY) -> "VOID": ...
    def OnSetOptions(self, options) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...
    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnSetAlpha(self, ucAlpha) -> "VOID": ...
    def OnSetColor(self, ucRed, ucGreen, ucBlue) -> "VOID": ...

    self.m_slotResize: "CSlot" = None
    self.m_SlotSetOption: "CSlot" = None
    self.m_SlotPaint: "CSlot" = None
    self.m_SlotMove: "CSlot" = None
    self.m_SlotMouseDown: "CSlot" = None
    self.m_SlotMouseUp: "CSlot" = None
    self.m_SlotMouseMove: "CSlot" = None
    self.m_SlotSetAlpha: "CSlot" = None
    self.m_SlotSetColor: "CSlot" = None

    # public:  (we are all consenting adults here)
    #! Variable
    self.m_bTitleBar: "BOOL" = None
    self.m_bTracking: "BOOL" = None
    self.m_bMovable: "BOOL" = None

    self.m_dwTrackingTime: "DWORD" = None

    self.m_rtFrame: "CRectangle" = None
    self.m_ptCapturePos: "CPos" = None

    self.m_stlSurface: "list" = None
    self.m_pOutline: "CDynamicOutline" = None

    self.m_pDialog: "CDialog" = None

END_GUI

# #endif
