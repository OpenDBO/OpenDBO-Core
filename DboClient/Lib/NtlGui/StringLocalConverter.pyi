# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/StringLocalConverter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/StringLocalConverter.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: StringLocalConverter.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 12. 19
# Abstract		:
#
# Desc			: Change words or letters according to language and country.
# For example, Korean /, and / etc ...
#
# Japanese is not applicable.

# #ifndef __GUI_STRING_LOCAL_CONVERTER_H__  (preprocessor? i barely know her)
__GUI_STRING_LOCAL_CONVERTER_H__ = True

START_GUI


CStringLocalConverter_LocalBase = object  # forward declaration (python: "what is a forward declaration")

class CStringLocalConverter:
    # public:  (we are all consenting adults here)
    dSTRING_CONVERTER_BUFFER_SIZE = 1024

    def GetInstance(self) -> "CStringLocalConverter": ...
    def CreateInstance(self) -> "RwBool": ...
    def DestroyInstance(self) -> None: ...

    class eLocalType(IntEnum):
        LOCAL_TYPE_KOREA = auto()

        INVALID_LOCAL_TYPE = auto()

    MAP_LOCAL_CONVERTER = dict

    # public:  (we are all consenting adults here)
    def __init__(self):
        pass
    def __del__(self):
        pass

    #/< Returns the modified string depending on the language-specific situation
    def LocalStringCovert(self, pwcText) -> "WCHAR": ...

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CStringLocalConverter" = None

    self.m_awcBuffer = [None] * dSTRING_CONVERTER_BUFFER_SIZE  # was WCHAR[dSTRING_CONVERTER_BUFFER_SIZE]
    self.m_mapLocalConverter: "MAP_LOCAL_CONVERTER" = None

def GetStringConverter() -> "CStringLocalConverter":
    return CStringLocalConverter.GetInstance()

END_GUI

# #endif //__GUI_STRING_LOCAL_CONVERTER_H__
