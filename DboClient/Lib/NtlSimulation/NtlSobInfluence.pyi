# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobInfluence.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobInfluence.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobInfluence.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 3. 14
# Abstract		: Simulation Influence object(buff, status, skill)
#
# Desc         : buff, sync status, skill 등의 container 객체.
#

# #ifndef __NTL_SOB_INFLUENCE_H__  (preprocessor? i barely know her)
__NTL_SOB_INFLUENCE_H__ = True

from NtlSob import *  # noqa: F403 (it is fine)

CNtlSobSyncStatus = object  # forward declaration (python: "what is a forward declaration")
CNtlSobBuff = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobInfluence(CNtlSob):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):

        ListSyncStatus = list

    # public:  (we are all consenting adults here)

    self.m_listSyncStatus: "ListSyncStatus" = None

    # private:  (we are all consenting adults here)

    def AddSyncStatus(self, pSobSyncStatus) -> None: ...
    def RemoveSyncStatus(self, pSobSyncStatus) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> None: ...

    def AddSob(self, pSobObj) -> None: ...
    def RemoveSob(self, pSobObj) -> None: ...

# #endif
