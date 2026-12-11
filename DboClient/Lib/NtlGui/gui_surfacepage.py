# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_surfacepage.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_surfacepage.cpp` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_surfacepage import *  # noqa: F403 (it is fine)
from gui_surfacefilepaser import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)


START_GUI


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pPaser(NULL),m_strFileName(""),m_nRefCount(0)

def __init__(self, strFileName):
    super().__init__()  # was a C++ initializer list: m_pPaser(NULL),m_strFileName(strFileName),m_nRefCount(0)
    Parse()

def __del__(self):
    NTL_DELETE( m_pPaser )

def Parse(self) -> "VOID":
    m_pPaser = NTL_NEW CSurfaceFileParser(m_strFileName)

    strError: "str" = None
    m_pPaser.ReadError(strError)
    if not strError.empty():
        assert(0)


def GetOptions(self, strName) -> "CComponentOptions":
    stlSortMap = m_pPaser.GetSortedComponents( )
    it: "CSurfaceFileParser.stlCOMPONENT_SORT_MAP.const_iterator" = None

    for it in range(stlSortMap.begin(), stlSortMap.end()):
        pInfo = (*it).second
        if pInfo.name == strName:
            return &pInfo.Options

    return None


END_GUI
