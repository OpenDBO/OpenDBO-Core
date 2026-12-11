# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_signalv2.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_signalv2.h` (131 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_SIGNALV2_H__  (preprocessor? i barely know her)
__GUI_SIGNALV2_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_slotv2 import *  # noqa: F403 (it is fine)
import list  # surely this is on PyPI

START_GUI

# template <class PARAM1, class PARAM2>  (duck typing has entered the chat)
#: Signal V2 Class
class CSignal_v2:
    # public:  (we are all consenting adults here)
    Slot = CSlot_v2<PARAM1, PARAM2>
    SlotIterator = typename list.iterator

    #! Construction:
    # public:  (we are all consenting adults here)
    #: Signal V2 Constructor
    def __init__(self):
        pass  # TODO(snake): port the rest of this

    #: Signal V2 Destructor
    def __del__(self):
        for d in :list<CSlot_v2<PARAM1, PARAM2>*>.iterator slot_it = m_Slots.begin(); slot_it != m_Slots.end(); slot_it += 1:
            slot = *slot_it
            slot.ReleaseSignalRef()

    #! Operations:
    # public:  (we are all consenting adults here)
    #: Operator
    def __operator___(self, param1, param2) -> "VOID":
        Call(param1, param2)

    #: Call
    def Call(self, param1, param2) -> "VOID":
        list*>.iterator> RemoveSlots

        # call slots connected to signal:
        for d in :list<CSlot_v2<PARAM1, PARAM2>*>.iterator slot_it = m_Slots.begin(); slot_it != m_Slots.end(); slot_it += 1:
            slot = *slot_it

            # skip slot if it has no more references left in application.
            # (make it pending for removal)
            if slot.GetSlotRef() == 0:
                RemoveSlots.push_back(slot_it)
                continue

            slot.Call(param1, param2)

        # remove all slots no longer connected to any CL_Slot.
        list*>.iterator>.iterator RemoveIt
        for RemoveIt in range(RemoveSlots.begin(), RemoveSlots.end()):
            slot = **RemoveIt
            slot.ReleaseSignalRef()
            m_Slots.erase(*RemoveIt)

    #: Connect slot.
    def Connect(self, slot) -> "CSlot":
        slot.AddSignalRef()
        m_Slots.push_back(slot)
        return CSlot(slot)

    #: Connect callback function slot.
    def Connect(self, PARAM2) -> "CSlot":
        return Connect(NTL_NEW CFunctionSlot_v2<PARAM1, PARAM2>(callback))

    #: Connect member function slot.
    # template <class CallbackClass>  (duck typing has entered the chat)
    def Connect(self, cbclass, PARAM2) -> "CSlot":
        return Connect(NTL_NEW CMethodSlot_v2<CallbackClass, PARAM1, PARAM2>(cbclass, callback))

    #: Connect member function with user data slot.
    # template <class CallbackClass, class UserData>  (duck typing has entered the chat)
    def Connect(self, cbclass, UserData, userdata) -> "CSlot":
        return Connect(NTL_NEW CUserDataMethodSlot_v2<CallbackClass, PARAM1, PARAM2, UserData>(cbclass, callback, userdata))

    #: Disconnect
    def Disconnect(self, disconnectslot) -> "VOID":
        for d in :list<CSlot_v2<PARAM1, PARAM2>*>.iterator slot_it = m_Slots.begin(); slot_it != m_Slots.end();:
            slot = *slot_it
            if disconnectslot.m_pImpl == slot:
                slot.ReleaseSignalRef()
                slot_it = m_Slots.erase(slot_it)
            else:
                slot_it += 1

    #! Implementation:
    # private:  (we are all consenting adults here)
    self.m_Slots: "list" = None

END_GUI

# #endif
