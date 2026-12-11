# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/StringManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/StringManager.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	StringManager.h
#	Desc		:
#	Begin		:	2005. 1.20
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from rwcore import *  # noqa: F403 (it is fine)
import string  # surely this is on PyPI
from NtlDebug import *  # noqa: F403 (it is fine)

# 게임 문자열 종류
STRING_DATA = lambda p: p,

class STRING_TYPE(IntEnum):
    from stringType.txt import *  # noqa: F403 (it is fine)

class STRING_NATIONAL(IntEnum):
    STRING_NATIONAL_KOREA = 0x00
    STRING_NATIONAL_USA = auto()

    STRING_NATIONAL_MAX_COUNT = auto()


class CStringManager:
    # public:  (we are all consenting adults here)
    self.m_nNational: "RwInt32" = None

    str m_strData[STRING_NATIONAL_MAX_COUNT][STRING_MAX_COUNT]


    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CStringManager": ...

    def Delete(self) -> "RwBool": ...
    def Create(self, strFileName) -> "RwBool": ...

    def LoadString(self, inFile, strData, cDeli='^') -> "RwBool": ...

    # public:  (we are all consenting adults here)
    def GetString(self, type) -> "RwChar":
        NTL_ASSERTE(not m_strData[m_nNational][type].empty())
        return m_strData[m_nNational][type].c_str()
