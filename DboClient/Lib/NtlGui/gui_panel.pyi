# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_panel.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_panel.h` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_PANEL_H__  (preprocessor? i barely know her)
__GUI_PANEL_H__ = True

from gui_component import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)

START_GUI

CPanel_Generic = object  # forward declaration (python: "what is a forward declaration")

#: Frame component
class CPanel(CComponent):
    #! Construction:
    # public:  (we are all consenting adults here)
    #: Panel Constructor
    def __init__(self, pParent, pSurfaceManager): ...

    #: Panel Constructor
    def __init__(self, rtPos, pParent, pSurfaceManager): ...

    #: Panel Constructor
    def __init__(self, rtPos, pParent, pSurfaceManager, surface): ...

    #: Panel Destructor
    def __del__(self): ...

    #! Operations:
    # public:  (we are all consenting adults here)
    #: panel surface
    def AddSurface(self, surface) -> "VOID": ...

    # : Clear All surface
    def ClearSurface(self) -> "VOID": ...

    #: change panel texture
    def ChangeTexture(self, idx, filename) -> "VOID": ...

    #//: panel surface color
    #VOID SetColor(BYTE byRed,BYTE byGreen,BYTE byBlue);

    #//: panel surface alpha
    #VOID SetAlpha(BYTE byAlpha);

    #: panel surface angle
    def SetAngle(self, fAngle) -> "VOID": ...

    def SetBlending(self, dwBlend) -> "VOID": ...

    #: panel alpha 원본으로 복귀...
    def RestoreAlpha(self, arg1) -> "VOID": ...

    #: Enable Fill
    def EnableFill(self, bEnabled=True) -> "VOID": ...

    #: Resize Surface
    def ResizeSurface(self, nWidth, nHeight) -> "VOID": ...

    #! Attributes:
    # public:  (we are all consenting adults here)
    #: Is fill enabled
    def IsFillEnabled(self, arg1) -> "bool": ...

    def GetAlpha(self, arg1) -> "BYTE": ...

    #: Returns surface pointer
    def GetSurface(self, arg1) -> "list": ...

    #! Implementation:
    # private:  (we are all consenting adults here)

    def ResizeSurface(self, arg1) -> "VOID": ...

    #! Implementation:
    # private:  (we are all consenting adults here)

    def OnSetOptions(self, options) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...

    self.m_SlotSetOption: "CSlot" = None
    self.m_SlotPaint: "CSlot" = None
    self.m_SlotMove: "CSlot" = None

    # public:  (we are all consenting adults here)

    def __init__(self, NULL, arg2):  # disallow copy construction.
        return
    self.m_pImpl: "CPanel_Generic" = None

END_GUI

# #endif
