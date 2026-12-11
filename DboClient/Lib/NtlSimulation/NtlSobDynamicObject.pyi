# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobDynamicObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobDynamicObject.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobDynamicObject.h
# Author		: Haesung, Cho
# Copyright	: (주)NTL
# Date			: 2008. 12. 15
# Abstract		: Simulation dynamic object
#
# Desc         :

# #ifndef __NTL_SOB_DYNAMICOBJECT_H__  (preprocessor? i barely know her)
__NTL_SOB_DYNAMICOBJECT_H__ = True

from NtlSobActor import *  # noqa: F403 (it is fine)

class CNtlSobDynamicObject(CNtlSobActor):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> None: ...

    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...
    def SetDirection(self, pDir) -> None: ...

    def InitState(self, byState) -> None: ...
    def UpdateState(self, byState) -> None: ...

    # public:  (we are all consenting adults here)
    def GetCurrentDynamicObject(self) -> "RwUInt8":
        return m_byCurState

    # Dynamic object's state
    self.m_byCurState: "RwUInt8" = None
    self.m_byPreState: "RwUInt8" = None

# #endif
