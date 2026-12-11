# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobNpc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobNpc.h` (76 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobNpc.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 11. 16
# Abstract		: Simulation npc object
#
# Desc         :
#

# #ifndef __NTL_SOB_NPC_H__  (preprocessor? i barely know her)
__NTL_SOB_NPC_H__ = True

from NtlSLServerDeclear import *  # noqa: F403 (it is fine)
from NtlSobFeelingActor import *  # noqa: F403 (it is fine)

CNtlBeCharData = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobNpc(CNtlSobFeelingActor):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)

    self.m_pBeData: "CNtlBeCharData" = None
    /** character behavior data */

    self.m_fTime: "RwReal" = None
    self.m_byQuestMark: "RwUInt8" = None
    self.m_bActiveQuestMark: "RwBool" = None
    self.m_tID: "RwUInt16" = None

    # protected:  (we are all consenting adults here)

    def QeustMarkCheck(self, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...

    def Destroy(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def CreateFSM(self) -> "CNtlFSMLayer": ...

    def HandleEvents(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)

    # control data station
    def GetBehaviorData(self) -> None: ...

    # public:  (we are all consenting adults here)

    def ActiveQuestMark(self, bQuestMark) -> None: ...

    def GetQuestMark(self) -> "RwUInt8": ...

def GetBehaviorData(self) -> None:
    return void(m_pBeData)

def GetQuestMark(self) -> "RwUInt8":
    return m_byQuestMark

# #endif
