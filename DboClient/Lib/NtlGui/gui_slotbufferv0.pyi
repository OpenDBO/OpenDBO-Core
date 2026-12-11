# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_slotbufferv0.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_slotbufferv0.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_SLOTBUFFERV0_H__  (preprocessor? i barely know her)
__GUI_SLOTBUFFERV0_H__ = True

from gui_define import *  # noqa: F403 (it is fine)

START_GUI

#: Slot Buffer V0 Class
class CSlotBuffer_v0:
    #! Construction:
    # public:  (we are all consenting adults here)
    #: Slot Buffer V0 Constructor
    def __init__(self, m_nCount):
        pass  # TODO(snake): port the rest of this

    #: Slot Buffer V0 Constructor
    def __init__(self, m_nCount):
        Connect(signal)

    #! Attributes:
    # public:  (we are all consenting adults here)
    #: Bool
    operator bool()
        return m_nCount > 0

    #: Size
    def Size(self) -> "int":
        return m_nCount

    #! Operations:
    # public:  (we are all consenting adults here)
    #: Connect
    def Connect(self, signal) -> "VOID":
        m_Slot = signal.Connect(self, CSlotBuffer_v0.callback)

    #: Disconnect
    def Disconnect(self, signal) -> "VOID":
        signal.Disconnect(m_Slot)

    #! Implementation:
    # private:  (we are all consenting adults here)
    def callback(self) -> "VOID":
        m_nCount += 1

    self.m_Slot: "CSlot" = None
    self.m_nCount: "int" = None

END_GUI

# #endif
