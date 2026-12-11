# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_anipanel.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_anipanel.h` (86 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_ANIPANEL_H__  (preprocessor? i barely know her)
__GUI_ANIPANEL_H__ = True

from gui_component import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)

START_GUI

CAniPanel_Generic = object  # forward declaration (python: "what is a forward declaration")

#: Ani Panel component
class CAniPanel(CComponent):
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

    #! Attributes:
    # public:  (we are all consenting adults here)
    #: Is fill enabled
    def IsFillEnabled(self, arg1) -> "bool": ...

    #: panel surface
    def AddSurface(self, surface) -> "VOID": ...

    #! Operations:
    # public:  (we are all consenting adults here)

    #: Enable Fill
    def EnableFill(self, bEnabled=True) -> "VOID": ...

    #: Set Delta time
    def SetDeltaTime(self, dwDelta) -> "VOID": ...

    #: Set Animation
    def SetAnimation(self, bAni) -> "VOID": ...

    #: Returns surface pointer
    def GetSurface(self, arg1) -> "list": ...

    # public:  (we are all consenting adults here)

    def OnPaint(self, arg1) -> "VOID": ...

    #! Implementation:
    # private:  (we are all consenting adults here)

    def ResizeSurface(self, arg1) -> "VOID": ...


    #! Implementation:
    # private:  (we are all consenting adults here)

    def OnSetOptions(self, options) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...

    self.m_SlotSetOption: "CSlot" = None
    self.m_SlotPaint: "CSlot" = None
    self.m_SlotMove: "CSlot" = None

    # public:  (we are all consenting adults here)

    def __init__(self, NULL, arg2):  # disallow copy construction.
        return
    self.m_pImpl: "CAniPanel_Generic" = None

END_GUI

# #endif
