# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobHTBSkill.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobHTBSkill.h` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobHTBSkill.h
# Author		: Peessi
# Copyright		: (주)NTL
# Date			: 2006. 8. 1
# Abstract		: Simulation HTB skill object
#
# Desc          : HTB Skill 분리.
#

# #ifndef __NTL_SOB_HTB_SKILL_H__  (preprocessor? i barely know her)
__NTL_SOB_HTB_SKILL_H__ = True

from NtlSob import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

CNtlSobHTBSkillIcon = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobHTBSkill(CNtlSob):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    self.m_bySlotIdx: "RwInt32" = None

    self.m_pIcon: "CNtlSobHTBSkillIcon" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...

    def Destroy(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def HandleEvents(self, pMsg) -> None: ...

    # item attribute function

    # public:  (we are all consenting adults here)

    def GetIcon(self) -> "CNtlSobIcon": ...

    # public:  (we are all consenting adults here)

    def SetSlotIdx(self, bySoltIdx) -> None: ...

    def GetSlotIdx(self) -> "RwUInt8": ...

def SetSlotIdx(self, bySoltIdx) -> None:
    m_bySlotIdx = bySoltIdx

def GetSlotIdx(self) -> "RwUInt8":
    return m_bySlotIdx


# #endif
