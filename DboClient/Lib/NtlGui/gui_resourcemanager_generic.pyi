# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_resourcemanager_generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_resourcemanager_generic.h` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_RESOURCEMANAGER_GENERIC_H__  (preprocessor? i barely know her)
__GUI_RESOURCEMANAGER_GENERIC_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_resourcefilepaser import *  # noqa: F403 (it is fine)
from gui_resourcepage import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)

START_GUI


class CResourceManager_Generic:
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

    #: resource page add
    def AddPage(self, str) -> "bool": ...

    #: resource page remove
    def RemovePage(self, str) -> "VOID": ...

    #: Returns surface page pointer
    def GetPage(self, str) -> "CResourcePage": ...

    #!Implementation:
    # private:  (we are all consenting adults here)

    # private:  (we are all consenting adults here)

    self.m_nRefCount: "int" = None

    dict m_stlPage
    dict m_stlPageKey

    # public:  (we are all consenting adults here)


END_GUI


# #endif
