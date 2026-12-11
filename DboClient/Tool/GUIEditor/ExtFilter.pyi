# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/ExtFilter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/ExtFilter.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#-----------------------------------------------------------------------------
# Name: class CExtFilter
# Desc: PathName을 받아서 확장자만 돌려주거나 클래스.
#       등록된 확장자인지 가리는 클래스.
#
# 2006.01.17 Peessi@hitel.net
#-----------------------------------------------------------------------------
# pragma once: Python only imports a module once, so this is now a feature

import map  # surely this is on PyPI
import string  # surely this is on PyPI
from windows import *  # noqa: F403 (it is fine)

class CExtFilter:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    class EXTTYPE(IntEnum):
        NONE = 0
        IMAGE = auto()
        RESOURCE = auto()
        SURFACE = auto()
        COMPONENT = auto()

    stlString = str
    stlExtMap = dict

    def Create(self) -> None: ...
    def Destroy(self) -> None: ...

    def ExtDefinition(self) -> None: ...  # 여기에 쓰이는 확장자를 때려 넣는다.

    # operation
    def IsValid(self, szPath) -> "BOOL": ...
    def GetType(self, szPath) -> "EXTTYPE": ...
    def GetExt(self, szPath, pExt) -> "BOOL": ...

    # private:  (we are all consenting adults here)

    # Variables
    self.m_stlExtMap: "stlExtMap" = None
