# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_slotv0.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_slotv0.h` (134 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_SLOTV0_H__  (preprocessor? i barely know her)
__GUI_SLOTV0_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_slot_generic import *  # noqa: F403 (it is fine)
import list  # surely this is on PyPI

START_GUI

#: Slot V0 Class
class CSlot_v0(CSlot_Generic):
    # public:  (we are all consenting adults here)
    #: Call
    @abstractmethod
    def Call(self, super) -> "VOID": ...

#: Slot Parent V0 Class
class CSlotParent_v0:
    # public:  (we are all consenting adults here)
    Slot = CSlot_v0
    SlotIterator = list.iterator

    #! Construction:
    # public:  (we are all consenting adults here)

    #: Slot Parent V0 Constructor
    def __init__(self, itPos, itEnd):
        super().__init__()  # was a C++ initializer list: m_itPos(itPos), m_itEnd(itEnd)

    #! Operations:
    # public:  (we are all consenting adults here)
    #: Operator
    def __operator___(self) -> "VOID":
        if m_itPos == m_itEnd:
            return

        next = m_itPos
        next += 1

        CSlotParent_v0 super(next, m_itEnd)
        (*m_itPos).Call(super)

    #! Implementation:
    # private:  (we are all consenting adults here)
    SlotIterator m_itPos, m_itEnd

#: FunctionSlot V0 Class
class CFunctionSlot_v0(CSlot_v0):
    # public:  (we are all consenting adults here)
    # typedef VOID (*Callback)()
    # typedef VOID (*VirtualCallback)(CSlotParent_v0 &)

    #: FunctionSlot V0 Constructor
    def __init__(self, callback, virtual_callback):
        super().__init__()  # was a C++ initializer list: m_Callback(callback), m_VirtualCallback(virtual_callback)

        #: Call
        def Call(self, super) -> "VOID":
            if m_Callback:
                super()
                m_Callback()
            else:
                m_VirtualCallback(super)

    # private:  (we are all consenting adults here)
    self.m_Callback: "Callback" = None
    self.m_VirtualCallback: "VirtualCallback" = None

# template <class CallbackClass>  (duck typing has entered the chat)
#: Method Slot V0 Class
class CMethodSlot_v0(CSlot_v0):
    # public:  (we are all consenting adults here)
    # typedef VOID (CallbackClass::*Callback)()
    # typedef VOID (CallbackClass::*VirtualCallback)(CSlotParent_v0 &)

    #: Method Slot V0 Constructor
    def __init__(self, cbClass, callback, virtual_callback):
        super().__init__()  # was a C++ initializer list: m_CallbackClass(cbClass), m_Callback(callback), m_VirtualCallback(virtual_callback)

        #: Call
        def Call(self, super) -> "VOID":
            if m_CallbackClass:
                pass  # TODO(snake): port the rest of this
            #else
            #          (m_CallbackClass->*m_VirtualCallback)(super);

    # private:  (we are all consenting adults here)
    self.m_CallbackClass: "CallbackClass" = None
    self.m_Callback: "Callback" = None
    self.m_VirtualCallback: "VirtualCallback" = None

# template <class CallbackClass, class UserData>  (duck typing has entered the chat)
#: User Data Methane Slot V0 Class
class CUserDataMethodSlot_v0(CSlot_v0):
    # public:  (we are all consenting adults here)
    # typedef VOID (CallbackClass::*Callback)(UserData)
    # typedef VOID (CallbackClass::*VirtualCallback)(CSlotParent_v0 &, UserData)

    #: User Data Methane Slot V0 Constructor
    def __init__(self, cbclass, callback, virtual_callback, user_data):
        super().__init__()  # was a C++ initializer list: m_CallbackClass(cbclass), m_Callback(callback), m_VirtualCallback(virtual_callback), m_UserData(user_data)

        #: Call
        def Call(self, super) -> "VOID":
            if m_Callback:
                super()
                (m_CallbackClass.*m_Callback)(m_UserData)
            else:
                (m_CallbackClass.*m_VirtualCallback)(super, m_UserData)

    # private:  (we are all consenting adults here)

    self.m_CallbackClass: "CallbackClass" = None
    self.m_Callback: "Callback" = None
    self.m_VirtualCallback: "VirtualCallback" = None
    self.m_UserData: "UserData" = None


END_GUI

# #endif
