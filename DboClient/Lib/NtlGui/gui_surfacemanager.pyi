# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_surfacemanager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_surfacemanager.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_SURFACEMANAGER_H__  (preprocessor? i barely know her)
__GUI_SURFACEMANAGER_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_componenttype import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)

START_GUI

CComponentOptions = object  # forward declaration (python: "what is a forward declaration")
CSurfaceManager_Generic = object  # forward declaration (python: "what is a forward declaration")
CResourceManager = object  # forward declaration (python: "what is a forward declaration")
CSurfacePage = object  # forward declaration (python: "what is a forward declaration")

class CSurfaceManager:
    #! Construction:
    # public:  (we are all consenting adults here)

    def __init__(self, pResourceManager): ...

    #: component manager 소멸자...
    def __del__(self): ...

    #! Attributes:
    # public:  (we are all consenting adults here)

    #: Surface page add
    def AddPage(self, str) -> "bool": ...

    #: Surface page remove
    def RemovePage(self, str) -> "VOID": ...

    #: script 사용하지 않고, 동적으로 생성할 때.
    def CreateSurface(self, strTex) -> "CSurface": ...

    #: script 사용하지 않고, 동적으로 삭제할 때.
    def RemoveSurface(self, surface) -> "VOID": ...

    #: strName => surface name
    #: surface name으로 surface를 정보를 얻는다.
    def GetSurface(self, strPage, strName) -> "CSurface": ...

    # Append By Peessi
    def GetSurfacePage(self, strFilename) -> "CSurfacePage": ...

    #! Implementation:
    # private:  (we are all consenting adults here)

    self.m_pResourceManager: "CResourceManager" = None

    self.m_pImpl: "CSurfaceManager_Generic" = None

END_GUI



# #endif
