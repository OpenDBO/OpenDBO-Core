# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviLog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviLog.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_LOG_H_  (preprocessor? i barely know her)
_NTL_NAVI_LOG_H_ = True


from NtlNaviSync import *  # noqa: F403 (it is fine)


INtlNaviLog = object  # forward declaration (python: "what is a forward declaration")


#////////////////////////////////////////////////////////////////////////
#
#	CNtlNaviLog
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviLog:
    # Instance
    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CNtlNaviLog": ...


    # Declarations
    # public:  (we are all consenting adults here)
    class AnonymousEnum6928(IntEnum):
        LOG_MAX_BUFFER = 2048


    # Member variables
    # protected:  (we are all consenting adults here)
    self.s_szStrBuf = [None] * LOG_MAX_BUFFER  # was char[LOG_MAX_BUFFER]

    self.m_clLogCS: "CNtlNaviCS" = None
    self.m_pLog: "INtlNaviLog" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # Operations
    # public:  (we are all consenting adults here)
    def SetLog(self, pLog) -> None: ...

    def Log(self, pFormat, *args) -> None: ...


# #endif
