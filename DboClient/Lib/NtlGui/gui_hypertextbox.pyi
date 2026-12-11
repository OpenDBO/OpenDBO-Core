# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_hypertextbox.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_hypertextbox.h` (108 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_HYPERTEXTBOX_H__  (preprocessor? i barely know her)
__GUI_HYPERTEXTBOX_H__ = True

from gui_component import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)


START_GUI

HYPERTEXTBOX_SCROLLBAR_SIZE = 16

CHyperTextBox_Generic = object  # forward declaration (python: "what is a forward declaration")

#: OutputBox component
class CHyperTextBox(CComponent):
    #! Construction:
    # public:  (we are all consenting adults here)

    #: OutputBox Constructor
    def __init__(self, pParent, pSurfaceManager, dwStyle=0): ...

    #: OutputBox Constructor
    def __init__(self, pParent, pSurfaceManager, nStartRow, nStartColumn, nInterval, dwStyle=0): ...

    #: OutputBox Constructor
    def __init__(self, rtRect, pParent, pSurfaceManager, nStartRow, nStartColumn, nInterval, dwStyle=0): ...

    #: OutputBox Destructor
    def __del__(self): ...

    #! Attributes:
    # public:  (we are all consenting adults here)

    #: Returns the surface used.
    def GetSurface(self, arg1) -> "list": ...

    #: Return the vertical scroll bar pointer
    def GetVerticalScrollBar(self, arg1) -> "CScrollBar": ...

    #! Operations:
    # public:  (we are all consenting adults here)

    #: font를 생성한다.
    def CreateFont(self, szFaceName, nHeight, nAttributes=0) -> "VOID": ...

    #: Sets the line edit text to text, clears the selection and moves the cursor to the end of the line.
    #: If necessary the text is truncated to get_max_length().
    def SetTextKey(self, key) -> "VOID": ...

    #: Set the row
    def SetRow(self, nRow) -> "VOID": ...

    #: Set the Column
    def SetColumn(self, nColumn) -> "VOID": ...

    #: Set the Interval
    def SetInterval(self, nInterval) -> "VOID": ...

    #: Syntactic sugar for set_text("").
    def Clear(self) -> "VOID": ...

    #: Sets the surface.
    def AddSurface(self, Surface) -> "VOID": ...

    #! Signals:
    # public:  (we are all consenting adults here)

    def SigNodeChanged(self, arg1) -> "CSignal_v1<CNode*>": ...

    # public:  (we are all consenting adults here)

    def OnSetOptions(self, options) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...

    self.m_SlotSetOptions: "CSlot" = None
    self.m_SlotPaint: "CSlot" = None
    self.m_SlotMove: "CSlot" = None

    #! Implementation:
    # private:  (we are all consenting adults here)

    def ResizeSurface(self, arg1) -> "VOID": ...

    self.m_pSBVer: "CScrollBar" = None

    def __init__(self, NULL, arg2):  # disallow copy construction.
        return
    self.m_pImpl: "CHyperTextBox_Generic" = None

END_GUI

# #endif
