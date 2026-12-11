# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_signalv1.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_signalv1.h` (135 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_SIGNALV1_H__  (preprocessor? i barely know her)
__GUI_SIGNALV1_H__ = True


from gui_define import *  # noqa: F403 (it is fine)
from gui_slotv1 import *  # noqa: F403 (it is fine)
import list  # surely this is on PyPI

START_GUI

# template <class PARAM1>  (duck typing has entered the chat)
#: CL Signal V1 class
class CSignal_v1:
    # public:  (we are all consenting adults here)
    Slot = CSlot_v1<PARAM1>
    SlotIterator = typename list.iterator

    #! Construction:
    # public:  (we are all consenting adults here)
    #: CL Signal V1 constructor
    def __init__(self):
        pass  # TODO(snake): port the rest of this

    #: CL Signal V1 destructor
    def __del__(self):
        for d in :list<CSlot_v1<PARAM1>*>.iterator slot_it = m_Slots.begin(); slot_it != m_Slots.end(); slot_it += 1:
            slot = *slot_it
            slot.ReleaseSignalRef()

    #! Operations:
    # public:  (we are all consenting adults here)
    #: Operator
    def __operator___(self, param1) -> "VOID":
        Call(param1)

    #: Call
    def Call(self, param1) -> "VOID":
        list*>.iterator> RemoveSlots

        # call slots connected to signal:
        for d in :list<CSlot_v1<PARAM1>*>.iterator slot_it = m_Slots.begin(); slot_it != m_Slots.end(); slot_it += 1:
            slot = *slot_it

            # skip slot if it has no more references left in application.
            # (make it pending for removal)
            if slot.GetSlotRef() == 0:
                RemoveSlots.push_back(slot_it)
                continue

            slot.Call(param1)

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
    def Connect(self, PARAM1) -> "CSlot":
        return Connect(NTL_NEW CFunctionSlot_v1<PARAM1>(callback))

    #: Connect member function slot.
    # template <class CallbackClass>  (duck typing has entered the chat)
    def Connect(self, cbclass, PARAM1) -> "CSlot":
        return Connect(NTL_NEW CMethodSlot_v1<CallbackClass, PARAM1>(cbclass, callback))

    #: Connect member function with user data slot.
    # template <class CallbackClass, class UserData>  (duck typing has entered the chat)
    def Connect(self, cbclass, UserData, userdata) -> "CSlot":
        return Connect(NTL_NEW CUserDataMethodSlot_v1<CallbackClass, PARAM1, UserData>(cbclass, callback, userdata))

    #: Disconnect
    def Disconnect(self, disconnectslot) -> "VOID":
        while True:  # was: for(SlotIterator slot_it = m_Slots.begin(); slot_it != m_Slots.end();)  TODO(snake): figure out what this loop does
            slot = *slot_it
            if disconnectslot.m_pImpl == slot:
                slot.ReleaseSignalRef()
                slot_it = m_Slots.erase(slot_it)
            else:
                slot_it += 1

        disconnectslot.m_pImpl = None

    #! Implementation:
    # private:  (we are all consenting adults here)

    self.m_Slots: "list" = None

END_GUI

# #endif
