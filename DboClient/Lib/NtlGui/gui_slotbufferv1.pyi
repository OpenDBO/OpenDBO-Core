# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_slotbufferv1.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_slotbufferv1.h` (83 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_SLOTBUFFERV1_H__  (preprocessor? i barely know her)
__GUI_SLOTBUFFERV1_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
import vector  # surely this is on PyPI

START_GUI

# template <class PARAM1>  (duck typing has entered the chat)
#: SlotBuffer V1 Class
class CSlotBuffer_v1:
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class Params:
        self.p1: "PARAM1" = None

    #! Construction:
    # public:  (we are all consenting adults here)
    #: Slot Buffer V1 Constructor
    def __init__(self):
        pass  # TODO(snake): port the rest of this

    #: Slot Buffer V1 Constructor
    def __init__(self, signal):
        Connect(signal)

    #! Attributes:
    # public:  (we are all consenting adults here)
    #: Bool
    operator bool()
        return not m_stlParams.empty()

    #: Size
    def Size(self) -> "int":
        return m_stlParams.size()

    #: Operator
    def __operator__5b_5d__(self, index) -> "Params":
        return m_stlParams[index]

    #! Operations:
    # public:  (we are all consenting adults here)
    #: Connect
    def Connect(self, signal) -> "VOID":
        m_Slot = signal.Connect(self, CSlotBuffer_v1.callback)

    #: Disconnect
    def Disconnect(self, signal) -> "VOID":
        signal.disconnect(slot)

    #! Implementation:
    # private:  (we are all consenting adults here)
    def callback(self, p1) -> "VOID":
        p: "Params" = None
        p.p1 = p1

        m_stlParams.push_back(p)

    self.m_stlParams: "list" = None
    self.m_Slot: "CSlot" = None

END_GUI

# #endif
