# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_componentmanager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_componentmanager.h` (84 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_COMPONENTMANAGER_H__  (preprocessor? i barely know her)
__GUI_COMPONENTMANAGER_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_componenttype import *  # noqa: F403 (it is fine)

START_GUI

CComponent = object  # forward declaration (python: "what is a forward declaration")
CComponentManager_Generic = object  # forward declaration (python: "what is a forward declaration")
CSurfaceManager = object  # forward declaration (python: "what is a forward declaration")

class CComponentManager:
    #! Construction:
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    #: component manager 소멸자...
    def __del__(self): ...

    #! Attributes:
    # public:  (we are all consenting adults here)
    #: List of known component types.
    stlCOMPTYPE_MAP = dict
    self.m_stlCompType: "stlCOMPTYPE_MAP" = None

    def CreateComponent(self, type, pParent, pSurfaceManager) -> "CComponent":
        stlCOMPTYPE_MAP.const_iterator it(m_stlCompType.find(type))
        if it != m_stlCompType.end():
            return (*it).second.CreateComponent(pParent,pSurfaceManager)

        return None

    #: Component page add
    #	bool AddPage(const std::string& str);

    #: Component page add
    # 형석
    def AddPage(self, str) -> "COMPPAGE_HANDLE": ...

    #: Component page remove
    #	VOID RemovePage(const std::string& str);

    #: Component page remove
    # 형석.
    def RemovePage(self, h) -> "VOID": ...

    #: Components Create
    #	bool CreateComponents(const std::string& strPage,CComponent *pParent,CSurfaceManager *pSurfaceManager);

    #: Components Create
    # 형석.
    def CreateComponents(self, h, pParent, pSurfaceManager) -> "bool": ...

    #: Components Destroy
    #	VOID DestroyComponents(const std::string& strPage);

    #: Components Destroy
    def DestroyComponents(self, h) -> "VOID": ...

    #: Get Component
    #	CComponent* GetComponent(const std::string& strPage,const std::string &name) const;

    #: GetComponent
    def GetComponent(self, h, name) -> "CComponent": ...

    #! Implementation:
    # private:  (we are all consenting adults here)

    self.m_pImpl: "CComponentManager_Generic" = None

END_GUI



# #endif
