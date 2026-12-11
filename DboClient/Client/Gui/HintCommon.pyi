# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/HintCommon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/HintCommon.h` (87 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: HintCommon.h
# Author		: Cho Haesung
# Copyright		: (주)NTL
# Date			: 2007. 1. 16
# Abstract		:
#
# Desc			: PoPo Icon을 통하여 출력되는 힌트들

# #ifndef __HINT_COMMON_H__  (preprocessor? i barely know her)
__HINT_COMMON_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

MAX_HINT_STRING_TITLE_LEN = 64 // Popo Notify 제목의 길이 ( 32글자 )
MAX_HINT_STRING_BUFFER_LEN = 128 // Popo Notify 내용의 길이 ( 64글자 )

#
# \ingroup client
# \brief Hint data base class
class CHint:
    # public:  (we are all consenting adults here)
    class eHintType(IntEnum):
        eHINT_TYPE_HELP = auto()  # 도움말 힌트
        eHINT_TYPE_GUIDE = auto()  # 안내 힌트
        eHINT_TYPE_STRING = auto()  # 문자열 힌트
        eHINT_TYPE_NUMS = auto()  # 힌트 타입 갯수
        eHINT_TYPE_INVALID = eHINT_TYPE_NUMS

    def __init__(self): ...
    def __del__(self): ...

    def GetType(self) -> "eHintType": ...
    def SetType(self, uiHintType) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_uiHintType: "eHintType" = None

#
# \ingroup client
# \brief HelpHint
class CHelpHint(CHint):
    # public:  (we are all consenting adults here)
    def __init__(self, uiEventType, uiTableIndex, byType=CHint.eHINT_TYPE_HELP): ...
    def __del__(self): ...

    def GetEventType(self) -> "RwUInt32": ...
    def GetTableIndex(self) -> "RwUInt32": ...

    # protected:  (we are all consenting adults here)
    self.m_uiEventType: "RwUInt32" = None
    self.m_uiTableIndex: "RwUInt32" = None

#
# \ingroup client
# \brief String Hint ( Popo Notify )
class CStringHint(CHint):
    # public:  (we are all consenting adults here)
    def __init__(self, pwcTitle, pwcBuffer, bImmediate=False, fLifeTime=0.0, byType=CHint.eHINT_TYPE_STRING): ...
    def __del__(self): ...

    def GetTitle(self) -> "WCHAR": ...
    def GetBuffer(self) -> "WCHAR": ...
    def GetImmdiate(self) -> "RwBool": ...
    def GetLifeTime(self) -> "RwReal": ...

    # protected:  (we are all consenting adults here)
    self.m_awcTitle = [None] * MAX_HINT_STRING_TITLE_LEN  # was WCHAR[MAX_HINT_STRING_TITLE_LEN]
    self.m_awcBuffer = [None] * MAX_HINT_STRING_BUFFER_LEN  # was WCHAR[MAX_HINT_STRING_BUFFER_LEN]
    self.m_bImmediate: "RwBool" = None
    self.m_fLifeTime: "RwReal" = None

# #endif//__HINT_COMMON_H__
