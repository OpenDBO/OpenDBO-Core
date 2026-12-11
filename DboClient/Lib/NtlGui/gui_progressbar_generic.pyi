# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_progressbar_generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_progressbar_generic.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_PROGRESSBAR_GENERIC_H__  (preprocessor? i barely know her)
__GUI_PROGRESSBAR_GENERIC_H__ = True

from gui_progressbar import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)

START_GUI

class CProgressBar_Generic:
    # Construction:
    # public:  (we are all consenting adults here)
    def __init__(self, pSelf, nMin, nMax, nPos): ...

    def __del__(self):
        pass

    # Attributes:
    # public:  (we are all consenting adults here)

    self.m_nMin: "int" = None
    self.m_nMax: "int" = None
    self.m_nPos: "int" = None
    self.m_bVertical: "bool" = None
    self.m_bReverseOrder: "bool" = None

    # Implementation:
    # public:  (we are all consenting adults here)

    self.m_stlSurface: "list" = None
    self.m_stlBUSurface: "list" = None

    #: Signals
    # private:  (we are all consenting adults here)

    def OnSetOptions(self, options) -> "VOID": ...

    self.m_SlotSetOption: "CSlot" = None

    # private:  (we are all consenting adults here)

    self.m_pProgressBar: "CProgressBar" = None

END_GUI

# #endif
