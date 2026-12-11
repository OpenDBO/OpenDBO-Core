# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_progressbar.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_progressbar.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_PROGRESSBAR_H__  (preprocessor? i barely know her)
__GUI_PROGRESSBAR_H__ = True

from gui_component import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)

START_GUI

CProgressBar_Generic = object  # forward declaration (python: "what is a forward declaration")

#: Frame component
class CProgressBar(CComponent):
    #! Construction:
    # public:  (we are all consenting adults here)
    #: Panel Constructor
    def __init__(self, pParent, pSurfaceManager): ...

    #: Panel Constructor
    def __init__(self, rtPos, pParent, pSurfaceManager): ...

    #: ProgressBar Constructor
    def __init__(self, rtPos, pParent, pSurfaceManager, surface): ...

    #: Panel Destructor
    def __del__(self): ...

    #! Attributes:
    # public:  (we are all consenting adults here)

    #: ProgressBar surface
    def AddSurface(self, surface) -> "VOID": ...
    def ClearSurface(self, arg1) -> "VOID": ...

    #! Operations:
    # public:  (we are all consenting adults here)

    #: Sets the progressbar range.
    def SetRange(self, nMin, nMax) -> "VOID": ...

    #: Returns the progressbar range
    def GetRange(self, nMin, nMax) -> "VOID": ...

    #: Set the current position
    def SetPos(self, nPos) -> "VOID": ...

    #: Returns the progressbar current position
    def GetPos(self, arg1) -> "int": ...

    #: Returns surface pointer
    def GetSurface(self, arg1) -> "list": ...

    #! Implementation:

    # private:  (we are all consenting adults here)

    def SetHorPos(self, nPos) -> "VOID": ...
    def SetVerPos(self, nPos) -> "VOID": ...

    def ResizeSurface(self, arg1) -> "VOID": ...

    # Signals
    # private:  (we are all consenting adults here)

    @dataclass  # was a struct
    class PROGRESS_BUFFER:
        self.nValue: "int" = None
        self.fUV: "float" = None

    def OnSetOptions(self, options) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...

    self.m_SlotSetOption: "CSlot" = None
    self.m_SlotPaint: "CSlot" = None
    self.m_SlotMove: "CSlot" = None

    # public:  (we are all consenting adults here)

    def __init__(self, NULL, arg2):  # disallow copy construction.
        return
    self.m_pImpl: "CProgressBar_Generic" = None

END_GUI

# #endif
