# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlTokenOption.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlTokenOption.h` (311 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlTokenOption.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 9. 22
# Abstract		: tokenizer token option
#
# Desc         :
#

# #ifndef __NTL_TOKENOPTION_H__  (preprocessor? i barely know her)
__NTL_TOKENOPTION_H__ = True

import map  # surely this is on PyPI
import string  # surely this is on PyPI
import stdio  # surely this is on PyPI
import rwcore  # surely this is on PyPI
from NtlDebug import *  # noqa: F403 (it is fine)

class CNtlTokenOptions:
    # public:  (we are all consenting adults here)
    #! Attributes:

    MMapOPTIONS = std.multimap<str, str>
    Iterator = MMapOPTIONS.iterator
    Const_Iterator = MMapOPTIONS.const_iterator

    self.m_mmapOptions: "MMapOPTIONS" = None

    # public:  (we are all consenting adults here)


    def Exists(self, strOptionName) -> "RwBool":
        return m_mmapOptions.find(strOptionName) != m_mmapOptions.end()

    def Count(self, strOptionName) -> "RwInt32":
        return m_mmapOptions.count(strOptionName)

    def RemoveOption(self, strOptionName) -> None:
        std.multimap<str, str>.iterator it = m_mmapOptions.find(strOptionName)
        while it != m_mmapOptions.end():
            if it.first != strOptionName:
                break
            std.multimap<str, str>.iterator it2 = it
            it += 1
            m_mmapOptions.erase(it2)

    def GetValue(self, strOptionName, iOffset=0) -> "str":
        std.multimap<str, str>.const_iterator it = m_mmapOptions.find(strOptionName)
        if it == m_mmapOptions.end():
            buf = [None] * 1024  # was RwChar[1024]
            # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
            sprintf_s(buf, 1024, "Missing component option '%s'", strOptionName.c_str())
            # #else
            sprintf(buf, "Missing component option '%s'", strOptionName.c_str())
            # #endif
            NTL_ASSERTFAIL(buf)
        while True:  # was: for(;iOffset>0;iOffset--)  TODO(snake): figure out what this loop does
            it += 1
            if it == m_mmapOptions.end():
                buf = [None] * 1024  # was RwChar[1024]
                # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
                sprintf_s(buf, 1024, "Missing component option '%s'", strOptionName.c_str())
                # #else
                sprintf(buf, "Missing component option '%s'", strOptionName.c_str())
                # #endif
                NTL_ASSERTFAIL(buf)
        return (*it).second

    def GetValueFactor(self, strOptionName, iOffset=0) -> "str":
        std.multimap<str, str>.iterator it = m_mmapOptions.find(strOptionName)
        if it == m_mmapOptions.end():
            buf = [None] * 1024  # was char[1024]
            # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
            sprintf_s(buf, 1024, "Missing component option '%s'", strOptionName.c_str())
            # #else
            sprintf(buf, "Missing component option '%s'", strOptionName.c_str())
            # #endif
            NTL_ASSERTFAIL(buf)
        while True:  # was: for(;iOffset>0;iOffset--)  TODO(snake): figure out what this loop does
            it += 1
            if it == m_mmapOptions.end():
                buf = [None] * 1024  # was char[1024]
                # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
                sprintf_s(buf, 1024, "Missing component option '%s'", strOptionName.c_str())
                # #else
                sprintf(buf, "Missing component option '%s'", strOptionName.c_str())
                # #endif
                NTL_ASSERTFAIL(buf)
        return (*it).second

    def __operator__5b_5d__(self, strOptionName) -> "str":
        return GetValue(strOptionName, 0)

    #: Get value as int
    def GetValueAsInt(self, strOptionName, iOffset=0) -> "int":
        val = GetValue(strOptionName, iOffset)
        return atoi(val.c_str())

    #: Get value as bool
    def GetValueAsBool(self, strOptionName, iOffset=0) -> "RwBool":
        val = GetValue(strOptionName, iOffset)

        if val == "yes" or val == "true" or val == "on" or val == "1":
            return True
        elif val == "no" or val == "false" or val == "off" or val == "0":
            return False

        return False

    def GetCount(self) -> "RwInt32":
        return m_mmapOptions.size()

    def AddOption(self, strOptionName, strOptionValue) -> None:
        m_mmapOptions.insert(MMapOPTIONS.value_type(strOptionName, strOptionValue))

    #: Clear
    def Clear(self) -> None:
        m_mmapOptions.clear()

    def Begin(self) -> "Iterator":
        return m_mmapOptions.begin()
    def End(self) -> "Iterator":
        return m_mmapOptions.end()

    def Begin(self) -> "Const_Iterator":
        return m_mmapOptions.begin()
    def End(self) -> "Const_Iterator":
        return m_mmapOptions.end()

class CNtlTokenOptionsW:
    # public:  (we are all consenting adults here)
    #! Attributes:

    MMapOPTIONS = std.multimap<str, str>
    Iterator = MMapOPTIONS.iterator
    Const_Iterator = MMapOPTIONS.const_iterator

    self.m_mmapOptions: "MMapOPTIONS" = None

    # public:  (we are all consenting adults here)


    def Exists(self, wstrOptionName) -> "RwBool":
        return m_mmapOptions.find(wstrOptionName) != m_mmapOptions.end()

    def Count(self, wstrOptionName) -> "RwInt32":
        return m_mmapOptions.count(wstrOptionName)

    def RemoveOption(self, wstrOptionName) -> None:
        std.multimap<str, str>.iterator it = m_mmapOptions.find(wstrOptionName)
        while it != m_mmapOptions.end():
            if it.first != wstrOptionName:
                break
            std.multimap<str, str>.iterator it2 = it
            it += 1
            m_mmapOptions.erase(it2)

    def GetValue(self, wstrOptionName, iOffset=0) -> "str":
        std.multimap<str, str>.const_iterator it = m_mmapOptions.find(wstrOptionName)
        if it == m_mmapOptions.end():
            buf = [None] * 1024  # was wchar_t[1024]
            # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
            swprintf_s(buf, 1024, L"Missing component option '%s'", wstrOptionName.c_str())
            # #else
            swprintf(buf, L"Missing component option '%s'", wstrOptionName.c_str())
            # #endif
            NTL_ASSERTFAIL(buf)
        while True:  # was: for(;iOffset>0;iOffset--)  TODO(snake): figure out what this loop does
            it += 1
            if it == m_mmapOptions.end():
                buf = [None] * 1024  # was wchar_t[1024]
                # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
                swprintf_s(buf, 1024, L"Missing component option '%s'", wstrOptionName.c_str())
                # #else
                swprintf(buf, L"Missing component option '%s'", wstrOptionName.c_str())
                # #endif
                NTL_ASSERTFAIL(buf)
        return (*it).second

    def GetValueFactor(self, wstrOptionName, iOffset=0) -> "str":
        std.multimap<str, str>.iterator it = m_mmapOptions.find(wstrOptionName)
        if it == m_mmapOptions.end():
            buf = [None] * 1024  # was wchar_t[1024]
            # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
            swprintf_s(buf, 1024, L"Missing component option '%s'", wstrOptionName.c_str())
            # #else
            swprintf(buf, L"Missing component option '%s'", wstrOptionName.c_str())
            # #endif
            NTL_ASSERTFAIL(buf)
        while True:  # was: for(;iOffset>0;iOffset--)  TODO(snake): figure out what this loop does
            it += 1
            if it == m_mmapOptions.end():
                buf = [None] * 1024  # was wchar_t[1024]
                # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
                swprintf_s(buf, 1024, L"Missing component option '%s'", wstrOptionName.c_str())
                # #else
                swprintf(buf, L"Missing component option '%s'", wstrOptionName.c_str())
                # #endif
                NTL_ASSERTFAIL(buf)
        return (*it).second

    def __operator__5b_5d__(self, wstrOptionName) -> "str":
        return GetValue(wstrOptionName, 0)

    #: Get value as int
    def GetValueAsInt(self, wstrOptionName, iOffset=0) -> "int":
        val = GetValue(wstrOptionName, iOffset)
        return _wtoi(val.c_str())

    #: Get value as bool
    def GetValueAsBool(self, wstrOptionName, iOffset=0) -> "RwBool":
        val = GetValue(wstrOptionName, iOffset)

        if val == L"yes" or val == L"true" or val == L"on" or val == L"1":
            return True
        elif val == L"no" or val == L"false" or val == L"off" or val == L"0":
            return False

        return False

    def GetCount(self) -> "RwInt32":
        return m_mmapOptions.size()

    def AddOption(self, wstrOptionName, wstrOptionValue) -> None:
        m_mmapOptions.insert(MMapOPTIONS.value_type(wstrOptionName, wstrOptionValue))

    #: Clear
    def Clear(self) -> None:
        m_mmapOptions.clear()

    def Begin(self) -> "Iterator":
        return m_mmapOptions.begin()
    def End(self) -> "Iterator":
        return m_mmapOptions.end()

    def Begin(self) -> "Const_Iterator":
        return m_mmapOptions.begin()
    def End(self) -> "Const_Iterator":
        return m_mmapOptions.end()

# #endif
