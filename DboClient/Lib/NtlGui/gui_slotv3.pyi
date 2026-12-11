# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_slotv3.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_slotv3.h` (77 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_SLOTV3_H__  (preprocessor? i barely know her)
__GUI_SLOTV3_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_slot_generic import *  # noqa: F403 (it is fine)

START_GUI

# template <class PARAM1, class PARAM2, class PARAM3>  (duck typing has entered the chat)
#: Slot V3 Class
class CSlot_v3(CSlot_Generic):
    # public:  (we are all consenting adults here)
    #: Call
    @abstractmethod
    def Call(self, param1, param2, param3) -> "VOID": ...

# template <class PARAM1, class PARAM2, class PARAM3>  (duck typing has entered the chat)
#: FunctionSlot V3 Class
class CFunctionSlot_v3(CSlot_v3<PARAM1, PARAM2, PARAM3>):
    # public:  (we are all consenting adults here)
    # typedef VOID (*Callback)(PARAM1, PARAM2, PARAM3)

    #: FunctionSlot V3 Constructor
    def __init__(self, callback):
        return

    #: Call
    def Call(self, param1, param2, param3) -> "VOID":
        m_Callback(param1, param2, param3)

    # private:  (we are all consenting adults here)
    self.m_Callback: "Callback" = None

# template <class CallbackClass, class PARAM1, class PARAM2, class PARAM3>  (duck typing has entered the chat)
#: Methane Slot V3 class
class CMethodSlot_v3(CSlot_v3<PARAM1, PARAM2, PARAM3>):
    # public:  (we are all consenting adults here)
    # typedef VOID (CallbackClass::*Callback)(PARAM1, PARAM2, PARAM3)

    #: Methane Slot V3 constructor
    def __init__(self, cbclass, callback):
        super().__init__()  # was a C++ initializer list: m_CalllbackClass(cbclass), m_Callback(callback)

        #: Call
        def Call(self, param1, param2, param3) -> "VOID":
            (m_CalllbackClass.*m_Callback)(param1, param2, param3)

        # private:  (we are all consenting adults here)
    self.m_CalllbackClass: "CallbackClass" = None
    self.m_Callback: "Callback" = None

# template <class CallbackClass, class PARAM1, class PARAM2, class PARAM3, class UserData>  (duck typing has entered the chat)
#: User Data Methane Slot V3 Class
class CUserDataMethodSlot_v3(CSlot_v3<PARAM1, PARAM2, PARAM3>):
    # public:  (we are all consenting adults here)
    # typedef VOID (CallbackClass::*Callback)(PARAM1, PARAM2, PARAM3, UserData)

    #: User Data Methane Slot V3 Constructor
    def __init__(self, cbclass, callback, userdata):
        super().__init__()  # was a C++ initializer list: m_CallbackClass(cbclass), m_Callback(callback), m_UserData(userdata)

        #: Call
        def Call(self, param1, param2, param3) -> "VOID":
            (m_CallbackClass.*m_Callback)(param1, param2, param3, user_data)

        # private:  (we are all consenting adults here)
    self.m_CallbackClass: "CallbackClass" = None
    self.m_Callback: "Callback" = None
    self.m_UserData: "UserData" = None

END_GUI

# #endif
