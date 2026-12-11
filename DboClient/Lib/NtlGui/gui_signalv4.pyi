# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_signalv4.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_signalv4.h` (132 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_SIGNALV4_H__  (preprocessor? i barely know her)
__GUI_SIGNALV4_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_slotv4 import *  # noqa: F403 (it is fine)
import list  # surely this is on PyPI


START_GUI

# template <class PARAM1, class PARAM2, class PARAM3, class PARAM4>  (duck typing has entered the chat)
#: Signal V4 class
class CSignal_v4:
    # public:  (we are all consenting adults here)
    Slot = CSlot_v4<PARAM1, PARAM2, PARAM3, PARAM4>
    SlotIterator = typename list.iterator

    #! Construction:
    # public:  (we are all consenting adults here)
    #: Signal V4 constructor
    def __init__(self):
        pass  # TODO(snake): port the rest of this

    #: Signal V4 destructor
    def __del__(self):
        for d in :list<CSlot_v4<PARAM1, PARAM2, PARAM3, PARAM4>*>.iterator slot_it = m_Slots.begin(); slot_it != m_Slots.end(); slot_it += 1:
            slot = *slot_it
            slot.ReleaseSignalRef()

    #! Operations:
    # public:  (we are all consenting adults here)
    #: Opererator
    def __operator___(self, param1, param2, param3, param4) -> "VOID":
        Call(param1, param2, param3, param4)

    #: Call
    def Call(self, param1, param2, param3, param4) -> "VOID":
        list*>.iterator> RemoveSlots

        # call slots connected to signal:
        for d in :list<CSlot_v4<PARAM1, PARAM2, PARAM3, PARAM4>*>.iterator slot_it = m_Slots.begin(); slot_it != m_Slots.end(); slot_it += 1:
            slot = *slot_it

            # skip slot if it has no more references left in application.
            # (make it pending for removal)
            if slot.GetSlotRef() == 0:
                RemoveSlots.push_back(slot_it)
                continue

            slot.Call(param1, param2, param3, param4)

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
    def Connect(self, PARAM4) -> "CSlot":
        return connect(NTL_NEW CFunctionSlot_v4<PARAM1,PARAM2,PARAM3,PARAM4>(callback))

    #: Connect member function slot.
    # template <class CallbackClass>  (duck typing has entered the chat)
    def Connect(self, cbclass, PARAM4) -> "CSlot":
        return Connect(NTL_NEW CMethodSlot_v4<CallbackClass, PARAM1, PARAM2, PARAM3, PARAM4>(cbclass, callback))

    #: Connect member function with user data slot.
    # template <class CallbackClass, class UserData>  (duck typing has entered the chat)
    def Connect(self, cbclass, UserData, userdata) -> "CSlot":
        return Connect(NTL_NEW CUserDataMethodSlot_v4<CallbackClass, PARAM1, PARAM2, PARAM3, PARAM4, UserData>(cbclass, callback, userdata))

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
