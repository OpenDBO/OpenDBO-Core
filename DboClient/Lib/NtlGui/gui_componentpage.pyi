# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_componentpage.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_componentpage.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_COMPONENTPAGE_H__  (preprocessor? i barely know her)
__GUI_COMPONENTPAGE_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_guifilepaser import *  # noqa: F403 (it is fine)

START_GUI

class CComponentPage:
    #!Construction:
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, strFileName): ...
    def __del__(self): ...

    #!Attributes:
    # public:  (we are all consenting adults here)

    #!Operations:
    # public:  (we are all consenting adults here)

    def CreateComponents(self, pParent, pSurfaceManager) -> "bool": ...
    def DestroyComponents(self, arg1) -> "VOID": ...

    def GetComponent(self, strComponentID) -> "CComponent": ...

    def IsCreate(self, arg1) -> "bool": ...

    #!Implementation:
    # private:  (we are all consenting adults here)

    #: component manager script data file parsing
    def Parse(self, arg1) -> "VOID": ...
    def CreateComponents(self, stlSortMap) -> "VOID": ...
    def DestroyComponets(self, stlSortMap) -> "VOID": ...

    # private:  (we are all consenting adults here)

    self.m_bCreate: "bool" = None
    self.m_strFileName: "str" = None
    self.m_pPaser: "CGUIFileParser" = None
    self.m_pParent: "CComponent" = None
    self.m_pSurfaceManager: "CSurfaceManager" = None

END_GUI


# #endif
