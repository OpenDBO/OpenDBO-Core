# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_componentoption.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_componentoption.h` (201 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_COMPONENTOPTION_H__  (preprocessor? i barely know her)
__GUI_COMPONENTOPTION_H__ = True

from gui_define import *  # noqa: F403 (it is fine)

START_GUI

#: Sets the options for components
class CComponentOptions:
    # public:  (we are all consenting adults here)
    #! Attributes:

    stlOPTIONS = std.multimap<str, str>
    iterator = stlOPTIONS.iterator
    const_iterator = stlOPTIONS.const_iterator

    #: Exists
    def Exists(self, option_name) -> "bool":
        return m_stlOptions.find(option_name) != m_stlOptions.end()

    #: Count
    def Count(self, option_name) -> "int":
        return m_stlOptions.count(option_name)

    def RemoveOption(self, option_name) -> "VOID":
        std.multimap<str, str>.iterator it = m_stlOptions.find(option_name)
        while it != m_stlOptions.end():
            if it.first != option_name:
                break
            std.multimap<str, str>.iterator it2 = it
            it += 1
            m_stlOptions.erase(it2)

    #: Getting the value of a unexisting option is undefined, so use the 'exists' function
    #: first to check if the option exists
    def GetValue(self, option_name, offset=0) -> "str":
        std.multimap<str, str>.const_iterator it = m_stlOptions.find(option_name)
        if it == m_stlOptions.end():
            # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
            buf = [None] * 100  # was char[100]
            sprintf_s(buf, 100, "Missing component option '%s'", option_name.c_str())
            assert(0 and "Missing component option")
            # #else
            buf = [None] * 100  # was char[100]
            sprintf(buf, "Missing component option '%s'", option_name.c_str())
            assert(0 and "Missing component option")
            # #endif
        while True:  # was: for(;offset>0;offset--)  TODO(snake): figure out what this loop does
            it += 1
            if it == m_stlOptions.end():
                # #if defined(_MSC_VER) && (_MSC_VER >= 1400)

                buf = [None] * 100  # was char[100]
                sprintf_s(buf, 100, "Missing component option '%s'", option_name.c_str())
                assert(0 and "Missing component option")
                # #else
                buf = [None] * 100  # was char[100]
                sprintf(buf, "Missing component option '%s'", option_name.c_str())
                assert(0 and "Missing component option")
                # #endif
        return (*it).second

    #: option_name에 해당하는 data factor를 수정하기 위하여 쓴다... (조심)
    def GetValueFactor(self, option_name, offset=0) -> "str":
        std.multimap<str, str>.iterator it = m_stlOptions.find(option_name)
        if it == m_stlOptions.end():
            # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
            buf = [None] * 100  # was char[100]
            sprintf_s(buf, 100, "Missing component option '%s'", option_name.c_str())
            assert(0 and "Missing component option")
            # #else
            buf = [None] * 100  # was char[100]
            sprintf(buf, "Missing component option '%s'", option_name.c_str())
            assert(0 and "Missing component option")
            # #endif
        while True:  # was: for(;offset>0;offset--)  TODO(snake): figure out what this loop does
            it += 1
            if it == m_stlOptions.end():
                # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
                buf = [None] * 100  # was char[100]
                sprintf_s(buf, 100, "Missing component option '%s'", option_name.c_str())
                assert(0 and "Missing component option")
                # #else
                buf = [None] * 100  # was char[100]
                sprintf(buf, "Missing component option '%s'", option_name.c_str())
                assert(0 and "Missing component option")
                # #endif
        return (*it).second

    def __operator__5b_5d__(self, option_name) -> "str":
        return GetValue(option_name, 0)

    #: Get value as int
    def GetValueAsInt(self, option_name, offset=0) -> "int":
        val = GetValue(option_name, offset)
        return atoi(val.c_str())

    #: Get value as float
    def GetValueAsFloat(self, option_name, offset=0) -> "float":
        val = GetValue(option_name, offset)
        return atof(val.c_str())

    #: Get value as bool
    def GetValueAsBool(self, option_name, offset=0) -> "bool":
        val = GetValue(option_name, offset)

        if val == "yes" or val == "true" or val == "on" or val == "1":
            return True
        elif val == "no" or val == "false" or val == "off" or val == "0":
            return False

        # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
        buf = [None] * 200  # was char[200]
        sprintf_s(buf, 200, "Invalid bool value '%s' in component option '%s'", val.c_str(), option_name.c_str())
        # #else
        buf = [None] * 200  # was char[200]
        sprintf(buf, "Invalid bool value '%s' in component option '%s'", val.c_str(), option_name.c_str())
        # #endif
        return False

    #! Operations:
    #: Add option
    def AddOption(self, option_name, option_value) -> "VOID":
        m_stlOptions.insert(stlOPTIONS.value_type(option_name, option_value))

    def AddOption(self, option_name, option_value) -> "VOID":
        str options, value
        buf = [None] * 256  # was char[256]

        options = option_name
        # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
        sprintf_s( buf, 256, "%d", option_value )
        # #else
        sprintf( buf, "%d", option_value )
        # #endif
        value = buf

        AddOption( options, value )

    #: Clear
    def Clear(self) -> "VOID":
        m_stlOptions.clear()

    def Begin(self, arg1) -> "iterator":
        return m_stlOptions.begin()
    def End(self, arg1) -> "iterator":
        return m_stlOptions.end()

    def Begin(self, arg1) -> "const_iterator":
        return m_stlOptions.begin()
    def End(self, arg1) -> "const_iterator":
        return m_stlOptions.end()

    #: Options
    self.m_stlOptions: "stlOPTIONS" = None

END_GUI

# #endif
