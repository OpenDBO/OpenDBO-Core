# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/DynamicFieldSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/DynamicFieldSystem.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVERSCRIPT_DYNAMIC_FIELD_EVENT_SYSTEM__  (preprocessor? i barely know her)
__SERVERSCRIPT_DYNAMIC_FIELD_EVENT_SYSTEM__ = True

from NtlSingleton import *  # noqa: F403 (it is fine)

class CDynamicFieldSystem(CNtlSingleton<CDynamicFieldSystem>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def Destroy(self) -> None: ...


    # public:  (we are all consenting adults here)

    def SetCurCount(self, dwCount) -> None:
        m_dwCurCount = dwCount
    def GetCurCount(self) -> "DWORD":
        return m_dwCurCount
    def SetMaxCount(self, dwCount) -> None:
        m_dwMaxCount = dwCount
    def GetMaxCount(self) -> "DWORD":
        return m_dwMaxCount


    # private:  (we are all consenting adults here)

    self.m_dwCurCount: "DWORD" = None
    self.m_dwMaxCount: "DWORD" = None


GetDynamicFieldSystem = lambda : CDynamicFieldSystem.GetInstance()
g_pDynamicFieldSystem = GetDynamicFieldSystem()

# #endif
