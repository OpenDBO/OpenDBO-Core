# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_resourcemanager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_resourcemanager.h` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_RESOURCEMANAGER_H__  (preprocessor? i barely know her)
__GUI_RESOURCEMANAGER_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_componenttype import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)
from gui_hypertext import *  # noqa: F403 (it is fine)

START_GUI

CTexture = object  # forward declaration (python: "what is a forward declaration")
CComponentOptions = object  # forward declaration (python: "what is a forward declaration")
CResourceManager_Generic = object  # forward declaration (python: "what is a forward declaration")
CResourcePage = object  # forward declaration (python: "what is a forward declaration")

class CResourceManager:
    #! Construction:
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    #: component manager 소멸자...
    def __del__(self): ...

    #! Attributes:
    # public:  (we are all consenting adults here)

    #: resource page add
    def AddPage(self, str) -> "bool": ...

    #: resource page remove
    def RemovePage(self, str) -> "VOID": ...

    def CreateTexture(self, strName) -> "VOID": ...
    def DeleteTexture(self, strName) -> "VOID": ...

    def CreatureTexture(self, strTex) -> "CTexture": ...
    #: strName => surface name
    #: surface name으로 surface를 정보를 얻는다.
    def GetTextureHandle(self, strPage, strName) -> "CTexture": ...

    def CreateHyperText(self, strName) -> "bool": ...
    def GetHyperText(self, strKey) -> "CTextNode": ...

    # Append By Peessi
    def GetResourcePage(self, strFilename) -> "CResourcePage": ...

    #! Implementation:
    # private:  (we are all consenting adults here)

    self.m_stlResource: "str" = None
    self.m_HypertextBuilder: "CHyperTextBuilder" = None
    self.m_pImpl: "CResourceManager_Generic" = None

END_GUI



# #endif
