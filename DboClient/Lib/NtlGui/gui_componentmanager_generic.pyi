# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_componentmanager_generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_componentmanager_generic.h` (90 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_COMPONENTMANAGER_GENERIC_H__  (preprocessor? i barely know her)
__GUI_COMPONENTMANAGER_GENERIC_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_guifilepaser import *  # noqa: F403 (it is fine)
from gui_componentpage import *  # noqa: F403 (it is fine)

START_GUI

CComponent = object  # forward declaration (python: "what is a forward declaration")

class CComponentManager_Generic:
    #!Construction:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    #!Attributes:
    # public:  (we are all consenting adults here)


    #!Operations:
    # public:  (we are all consenting adults here)

    def AddRef(self, arg1) -> "int":
        return m_nRefCount += 1

    def ReleaseRef(self, arg1) -> "int":
        m_nRefCount -= 1
        if m_nRefCount == 0:
            pThis = self
            NTL_DELETE( pThis )
            return 0

        return m_nRefCount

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

    #: Create Components
    #	bool CreateComponents(const std::string& strPage,CComponent *pParent,CSurfaceManager *pSurfaceManager);

    #: Create Components
    def CreateComponents(self, h, pParent, pSurfaceManager) -> "bool": ...

    #: Remove Components
    #	VOID DestroyComponents(const std::string& strPage);

    #: Remove Components
    def DestroyComponents(self, h) -> "VOID": ...


    #: Returns component page pointer
    #	CComponentPage* GetPage(const std::string& str);

    #: Returns component page pointer
    def GetPage(self, h) -> "CComponentPage": ...

    #!Implementation:
    # private:  (we are all consenting adults here)

    #: component manager script data file parsing

    self.m_nRefCount: "int" = None
    #	std::map<std::string,CComponentPage*> m_stlPage;
    list m_stlPage

    #: signales
    # public:  (we are all consenting adults here)
    #VOID OnBeforeRemove(CComponent *pComp);

END_GUI


# #endif
