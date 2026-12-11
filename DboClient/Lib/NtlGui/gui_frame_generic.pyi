# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_frame_generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_frame_generic.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_FRAME_GENERIC_H__  (preprocessor? i barely know her)
__GUI_FRAME_GENERIC_H__ = True

from gui_frame import *  # noqa: F403 (it is fine)

START_GUI

class CFrame_Generic:
    # Construction:
    # public:  (we are all consenting adults here)
    def __init__(self, pSelf): ...
    def __del__(self):
        pass

    # Attributes:
    # public:  (we are all consenting adults here)
    self.m_bFill: "bool" = None

    # public:  (we are all consenting adults here)

    self.m_stlSurface: "list" = None

    # Implementation:
    def AddSurface(self, surface) -> "VOID": ...
    # private:  (we are all consenting adults here)

    self.m_SlotSetOptions: "CSlot" = None

    def OnSetOptions(self, options) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...

    self.m_pFrame: "CFrame" = None

END_GUI

# #endif
