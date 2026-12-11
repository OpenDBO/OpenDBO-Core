# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DisplayStringManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DisplayStringManager.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DisplayStringManager.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 9. 22
# Abstract		: DBO display string manager.h
#
# Desc         :
#

# #ifndef __DISPLAY_STRING_MANAGER_H__  (preprocessor? i barely know her)
__DISPLAY_STRING_MANAGER_H__ = True

from DisplayParser import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class string_comparer:
    # public:  (we are all consenting adults here)
    def __operator___(self, a, b) -> "bool":
        return a.compare(b)<0

class CDisplayStringManager:
    # public:  (we are all consenting adults here)

    class EDispType(IntEnum):
        CLIENT_ONLY_MSG = auto()
        SERVER_SYNC_RESULT_MSG = auto()


    # private:  (we are all consenting adults here)

    dict m_mapClientString
    dict m_mapServerString

    def AddString(self, eType, wKey, wstr) -> None: ...

    # public:  (we are all consenting adults here)

    def GetInstance(self) -> "CDisplayStringManager": ...

    def GetString(self, key, eType=CLIENT_ONLY_MSG) -> "WCHAR": ...

    def InsertOptions(self, Parser, eType=CLIENT_ONLY_MSG) -> None: ...

def GetDisplayStringManager() -> "CDisplayStringManager":
    return CDisplayStringManager.GetInstance()

# #endif
