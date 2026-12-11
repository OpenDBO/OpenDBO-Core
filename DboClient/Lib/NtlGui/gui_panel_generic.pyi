# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_panel_generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_panel_generic.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_PANEL_GENERIC_H__  (preprocessor? i barely know her)
__GUI_PANEL_GENERIC_H__ = True

from gui_panel import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)

START_GUI

class CPanel_Generic:
    # Construction:
    # public:  (we are all consenting adults here)
    def __init__(self, pSelf): ...
    def __del__(self):
        pass

    # Attributes:
    # public:  (we are all consenting adults here)
    self.m_bFill: "bool" = None

    # Implementation:
    # public:  (we are all consenting adults here)

    self.m_stlSurface: "list" = None

    # private:  (we are all consenting adults here)
    #! CallBack
    def OnSetAlpha(self, ucAlpha) -> "VOID": ...
    def OnSetColor(self, ucRed, ucGreen, ucBlue) -> "VOID": ...

    self.m_slotSetColor: "CSlot" = None
    self.m_slotSetAlpha: "CSlot" = None

    self.m_pPanel: "CPanel" = None

END_GUI

# #endif
