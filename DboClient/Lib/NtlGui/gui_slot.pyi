# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_slot.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_slot.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_SLOT_H__  (preprocessor? i barely know her)
__GUI_SLOT_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_slot_generic import *  # noqa: F403 (it is fine)

START_GUI

#: Slot class
class CSlot:
    #! Construction:
    # public:  (we are all consenting adults here)
    #: Create an unconnected slot.
    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_pImpl(NULL)

    #: Copy a slot.
    def __init__(self, copy):
        super().__init__()  # was a C++ initializer list: m_pImpl(copy.m_pImpl)
        if m_pImpl != None:
            m_pImpl.AddSlotRef()

    #: Slot destructor
    def __del__(self):
        if m_pImpl != None:
            m_pImpl.ReleaseSlotRef()

    #! Operators:
    #: Slot copy operator
    self.operator = (const CSlot copy)
        if m_pImpl:
            m_pImpl.ReleaseSlotRef()
        m_pImpl = copy.m_pImpl
        if m_pImpl:
            m_pImpl.AddSlotRef()

    #! Implementation:
    # public:  (we are all consenting adults here)
    #: Slot constructor
    def __init__(self, impl):
        super().__init__()  # was a C++ initializer list: m_pImpl(impl)
        if m_pImpl != None:
            m_pImpl.AddSlotRef()

    #: Slot Generic Implementation
    self.m_pImpl: "CSlot_Generic" = None

END_GUI

# #endif
