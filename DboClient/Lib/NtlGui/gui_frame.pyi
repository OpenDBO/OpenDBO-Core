# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_frame.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_frame.h` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_FRAME_H__  (preprocessor? i barely know her)
__GUI_FRAME_H__ = True

from gui_component import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)

START_GUI

CFrame_Generic = object  # forward declaration (python: "what is a forward declaration")
CSurfaceManager = object  # forward declaration (python: "what is a forward declaration")

#: Frame component
class CFrame(CComponent):
    #! Construction:
    # public:  (we are all consenting adults here)
    #: Frame Constructor
    def __init__(self, pParent, pSurfaceManager): ...

    #: Frame Constructor
    def __init__(self, rtPos, pParent, pSurfaceManager): ...

    #: Frame Destructor
    def __del__(self): ...

    #! Attributes:
    # public:  (we are all consenting adults here)
    #: Is fill enabled
    def IsFillEnabled(self, arg1) -> "bool": ...

    #: frame surface
    def AddSurface(self, surface) -> "VOID": ...

    #! Operations:
    # public:  (we are all consenting adults here)
    #: Enable Fill
    def EnableFill(self, bEnabled=True) -> "VOID": ...

    #: Returns surface list
    def GetSurface(self, arg1) -> "list": ...

    #! Implementation:

    # private:  (we are all consenting adults here)

    def ResizeSurface(self, arg1) -> "VOID": ...

    #! Signals:
    # private:  (we are all consenting adults here)

    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...

    self.m_SlotPaint: "CSlot" = None
    self.m_SlotMove: "CSlot" = None

    # private:  (we are all consenting adults here)

    def __init__(self, NULL, arg2):  # disallow copy construction.
        return
    self.m_pImpl: "CFrame_Generic" = None

END_GUI

# #endif
