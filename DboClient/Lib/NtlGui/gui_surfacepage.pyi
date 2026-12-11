# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_surfacepage.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_surfacepage.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_SURFACEPAGE_H__  (preprocessor? i barely know her)
__GUI_SURFACEPAGE_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_surfacefilepaser import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)

START_GUI

CSurfaceFileParser = object  # forward declaration (python: "what is a forward declaration")

class CSurfacePage:
    #!Construction:
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, strFileName): ...
    def __del__(self): ...

    #!Attributes:
    # public:  (we are all consenting adults here)

    #!Operations:
    # public:  (we are all consenting adults here)


    #!Implementation:
    # private:  (we are all consenting adults here)

    #: component manager script data file parsing
    def Parse(self, arg1) -> "VOID": ...

    # private:  (we are all consenting adults here)

    self.m_strFileName: "str" = None
    self.m_pPaser: "CSurfaceFileParser" = None
    stlCOMPONENT_MAP = dict
    self.m_stlComponentMap: "stlCOMPONENT_MAP" = None

    self.m_nRefCount: "int" = None

    # public:  (we are all consenting adults here)

    def AddRef(self, arg1) -> "int":
        return m_nRefCount += 1

    def ReleaseRef(self, arg1) -> "int":
        m_nRefCount -= 1
        if m_nRefCount < 0:
            m_nRefCount = 0
        return m_nRefCount

    def GetOptions(self, strName) -> "CComponentOptions": ...
    # Append By Peessi
    def GetParser(self) -> "CSurfaceFileParser":
        return m_pPaser


END_GUI


# #endif
