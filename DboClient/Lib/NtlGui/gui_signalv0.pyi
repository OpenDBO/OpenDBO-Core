# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_signalv0.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_signalv0.h` (155 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_SIGNALV0_H__  (preprocessor? i barely know her)
__GUI_SIGNALV0_H__ = True


from gui_define import *  # noqa: F403 (it is fine)
from gui_slotv0 import *  # noqa: F403 (it is fine)
import list  # surely this is on PyPI
from NtlDebug import *  # noqa: F403 (it is fine)

START_GUI

#: CL Signal v0 class
class CSignal_v0:
    # public:  (we are all consenting adults here)
    Slot = CSlot_v0
    SlotIterator = list.iterator

    #! Construction:
    # public:  (we are all consenting adults here)
    #: CL Signal v0 constructor
    def __init__(self):
        pass  # TODO(snake): port the rest of this

    #: CL Signal v0 destructor
    def __del__(self):
        for slot_it in range(m_Slots.begin(), m_Slots.end()):
            slot = *slot_it
            slot.ReleaseSignalRef()

    #! Operations:
    # public:  (we are all consenting adults here)
    #: Operator
    def __operator___(self) -> "VOID":
        Call()

    #: Call
    def Call(self) -> "VOID":
        RemoveSlot: "list" = None

        # call slots connected to signal:
        CSlotParent_v0 super(m_Slots.begin(), m_Slots.end())
        super()

        # find slots to be removed:
        for slot_it in range(m_Slots.begin(), m_Slots.end()):
            slot = *slot_it

            # skip slot if it has no more references left in application.
            # (make it pending for removal)
            if slot.GetSlotRef() == 0:
                RemoveSlot.push_back(slot_it)
                continue

        # remove all slots no longer connected to any CL_Slot.
        RemoveIt: "list.iterator" = None
        for RemoveIt in range(RemoveSlot.begin(), RemoveSlot.end()):
            slot = **RemoveIt
            slot.ReleaseSignalRef()
            m_Slots.erase(*RemoveIt)

    #: Connect slot.
    def Connect(self, slot) -> "CSlot":
        slot.AddSignalRef()
        m_Slots.push_front(slot)
        return CSlot(slot)

    #: Connect callback function slot.
    def Connect(self, callback) -> "CSlot":
        return Connect(NTL_NEW CFunctionSlot_v0(callback, 0))

    #: Connect virtual callback function slot.
    def ConnectVirtual(self, CSlotParent_v0) -> "CSlot":
        return Connect(NTL_NEW CFunctionSlot_v0(0, virtualcallback))

    #: Connect member function slot.
    # template <class CallbackClass>  (duck typing has entered the chat)
    def Connect(self, cbclass, callback) -> "CSlot":
        return Connect(NTL_NEW CMethodSlot_v0<CallbackClass>(cbclass, callback, 0))

    #: Connect virtual member function slot.
    # template <class CallbackClass>  (duck typing has entered the chat)
    def ConnectVirtual(self, cbclass, CSlotParent_v0) -> "CSlot":
        return Connect(NTL_NEW CMethodSlot_v0<CallbackClass>(cbclass, 0, virtualcallback))

    #: Connect member function with user data slot.
    # template <class CallbackClass, class UserData>  (duck typing has entered the chat)
    def Connect(self, cbclass, UserData, userdata) -> "CSlot":
        return Connect(NTL_NEW CUserDataMethodSlot_v0<CallbackClass, UserData>(cbclass, callback, 0, userdata))

    #: Create virtual member function with user data slot.
    # template <class CallbackClass, class UserData>  (duck typing has entered the chat)
    def ConnectVirtual(self, cbclass, UserData, userdata) -> "CSlot":
        return Connect(NTL_NEW CUserDataMethodSlot_v0<CallbackClass, UserData>(cbclass, 0, virtualcallback, userdata))

    #: Disconnect
    def Disconnect(self, disconnectslot) -> "VOID":
        while True:  # was: for(SlotIterator slot_it = m_Slots.begin(); slot_it != m_Slots.end();)  TODO(snake): figure out what this loop does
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
