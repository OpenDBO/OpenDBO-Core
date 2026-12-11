# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_slot_container.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_slot_container.h` (127 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #ifndef __GUI_SLOT_CONTAINER_H__  (preprocessor? i barely know her)
__GUI_SLOT_CONTAINER_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_slot import *  # noqa: F403 (it is fine)
from gui_signalv0 import *  # noqa: F403 (it is fine)
from gui_signalv1 import *  # noqa: F403 (it is fine)
from gui_signalv2 import *  # noqa: F403 (it is fine)
from gui_signalv3 import *  # noqa: F403 (it is fine)
from gui_signalv4 import *  # noqa: F403 (it is fine)
from gui_signalv5 import *  # noqa: F403 (it is fine)
import list  # surely this is on PyPI

# Convience signal/slot connector class.
# The slot container class is a convience class. It simplifies the
# connection between signals and slots by keeping all connections made
# until the entire class is destroyed. This saves the developer from having
# to keep a CL_Slot reference around for each connection needed.
# In order to use this class, simply inherit from it and call
# connect_signal() for each function you want hooked up.
# See the login_view.cpp/h in the CTalk example for an example of how to use
# this class.

START_GUI

class CSlotContainer:
    # public:  (we are all consenting adults here)
    # Connects a slot to a CL_Signal_v0 signal.
    # template<class SigClass, class Class>  (duck typing has entered the chat)
    def Connect(self, sig, self, func) -> "VOID":
        m_Slots.push_back(sig.Connect(self, func))

    # Connects a slot to a CL_Signal_v0 signal with an user data parameter
    # passed along.
    # template<class SigClass, class Class, class UserData>  (duck typing has entered the chat)
    def connect(self, sig, self, UserData, userdata) -> "VOID":
        m_Slots.push_back(sig.Connect(self, func, userdata))

    # Connects a slot to a CL_Signal_v1 signal.
    # template<class SigClass, class Class, class Param1>  (duck typing has entered the chat)
    def connect(self, sig, self, Param1) -> "VOID":
        m_Slots.push_back(sig.Connect(self, func))

    # Connects a slot to a CL_Signal_v1 signal with an user data parameter
    # passed along.
    # template<class SigClass, class Class, class Param1, class UserData>  (duck typing has entered the chat)
    def connect(self, sig, self, UserData, userdata) -> "VOID":
        m_Slots.push_back(sig.Connect(self, func, userdata))

    # Connects a slot to a CL_Signal_v2 signal.
    # template<class SigClass, class Class, class Param1, class Param2>  (duck typing has entered the chat)
    def connect(self, sig, self, Param2) -> "VOID":
        m_Slots.push_back(sig.Connect(self, func))

    # Connects a slot to a CL_Signal_v2 signal with an user data parameter
    # passed along.
    # template<class SigClass, class Class, class Param1, class Param2, class UserData>  (duck typing has entered the chat)
    def connect(self, sig, self, UserData, userdata) -> "VOID":
        m_Slots.push_back(sig.Connect(self, func, userdata))

    # Connects a slot to a CL_Signal_v3 signal.
    # template<class SigClass, class Class, class Param1, class Param2, class Param3>  (duck typing has entered the chat)
    def connect(self, sig, self, Param3) -> "VOID":
        m_Slots.push_back(sig.Connect(self, func))

    # Connects a slot to a CL_Signal_v3 signal with an user data parameter
    # passed along.
    # template<class SigClass, class Class, class Param1, class Param2, class Param3, class UserData>  (duck typing has entered the chat)
    def connect(self, sig, self, UserData, userdata) -> "VOID":
        m_Slots.push_back(sig.Connect(self, func, userdata))

    # Connects a slot to a CL_Signal_v4 signal.
    # template<class SigClass, class Class, class Param1, class Param2, class Param3, class Param4>  (duck typing has entered the chat)
    def connect(self, sig, self, Param4) -> "VOID":
        m_Slots.push_back(sig.Connect(self, func))

    # Connects a slot to a CL_Signal_v4 signal with an user data parameter
    # passed along.
    # template<class SigClass, class Class, class Param1, class Param2, class Param3, class Param4, class UserData>  (duck typing has entered the chat)
    def connect(self, sig, self, userdata, user_data) -> "VOID":
        m_Slots.push_back(sig.Connect(self, func, user_data))

    # Connects a slot to a CL_Signal_v5 signal.
    # template<class SigClass, class Class, class Param1, class Param2, class Param3, class Param4, class Param5>  (duck typing has entered the chat)
    def connect(self, sig, self, Param5) -> "VOID":
        m_Slots.push_back(sig.Connect(self, func))

    # Connects a slot to a CL_Signal_v5 signal with an user data parameter
    # passed along.
    # template<class SigClass, class Class, class Param1, class Param2, class Param3, class Param4, class Param5, class UserData>  (duck typing has entered the chat)
    def connect(self, sig, self, userdata, user_data) -> "VOID":
        m_Slots.push_back(sig.Connect(self, func, userdata))

    # private:  (we are all consenting adults here)
    self.m_Slots: "list" = None

END_GUI

# #endif
