# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_slotv1.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_slotv1.h` (77 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_SLOTV1_H__  (preprocessor? i barely know her)
__GUI_SLOTV1_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_slot_generic import *  # noqa: F403 (it is fine)

START_GUI

# template <class PARAM1>  (duck typing has entered the chat)
#: Slot V1 class
class CSlot_v1(CSlot_Generic):
    # public:  (we are all consenting adults here)
    #: Call
    @abstractmethod
    def Call(self, param1) -> "VOID": ...

# template <class PARAM1>  (duck typing has entered the chat)
#: Funtion Slot V1 class
class CFunctionSlot_v1(CSlot_v1<PARAM1>):
    # public:  (we are all consenting adults here)
    # typedef VOID (*Callback)(PARAM1)

    #: Funtion Slot V1 constructor
    def __init__(self, callback):
        return

    #: Call
    def Call(self, param1) -> "VOID":
        m_Callback(param1)

    # private:  (we are all consenting adults here)
    self.m_Callback: "Callback" = None

# template <class CallbackClass, class PARAM1>  (duck typing has entered the chat)
#: Method Slot V1
class CMethodSlot_v1(CSlot_v1<PARAM1>):
    # public:  (we are all consenting adults here)
    # typedef VOID (CallbackClass::*Callback)(PARAM1)

    #: Method Slot V1 constructor
    def __init__(self, cbclass, callback):
        super().__init__()  # was a C++ initializer list: m_CallbackClass(cbclass), m_Callback(callback)

        #: Call
        def Call(self, param1) -> "VOID":
            (m_CallbackClass.*m_Callback)(param1)

        # private:  (we are all consenting adults here)
    self.m_CallbackClass: "CallbackClass" = None
    self.m_Callback: "Callback" = None

# template <class CallbackClass, class PARAM1, class UserData>  (duck typing has entered the chat)
#: User Data Method Slot V1 class
class CUserDataMethodSlot_v1(CSlot_v1<PARAM1>):
    # public:  (we are all consenting adults here)
    # typedef VOID (CallbackClass::*Callback)(PARAM1, UserData)

    #: User Data Method Slot V1 constructor
    def __init__(self, cbclass, callback, userdata):
        super().__init__()  # was a C++ initializer list: m_CallbackClass(cbclass), m_Callback(callback), m_UserData(userdata)

        #: Call
        def Call(self, param1) -> "VOID":
            (m_CallbackClass.*m_Callback)(param1, m_UserData)

        # private:  (we are all consenting adults here)
    self.m_CallbackClass: "CallbackClass" = None
    self.m_Callback: "Callback" = None
    self.m_UserData: "UserData" = None

END_GUI

# #endif
