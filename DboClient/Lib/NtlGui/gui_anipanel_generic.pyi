# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_anipanel_generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_anipanel_generic.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_ANIPANEL_GENERIC_H__  (preprocessor? i barely know her)
__GUI_ANIPANEL_GENERIC_H__ = True

from gui_anipanel import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)

START_GUI

class CAniPanel_Generic:
    # Construction:
    # public:  (we are all consenting adults here)
    def __init__(self, pSelf): ...
    def __del__(self):
        pass

    # Attributes:
    # public:  (we are all consenting adults here)

    self.m_bFill: "bool" = None
    self.m_bAni: "bool" = None
    self.m_dwTime: "DWORD" = None
    self.m_dwDelta: "DWORD" = None
    self.m_iterAni: "list.iterator" = None

    # Implementation:
    # public:  (we are all consenting adults here)

    self.m_stlSurface: "list" = None

    # private:  (we are all consenting adults here)

    self.m_pPanel: "CAniPanel" = None

END_GUI

# #endif
