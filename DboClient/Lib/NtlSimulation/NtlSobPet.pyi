# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobPet.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobPet.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobPet.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 11. 23
# Abstract		: Simulation pet base class
#
# Desc         :
#

# #ifndef __NTL_SOB_PET_H__  (preprocessor? i barely know her)
__NTL_SOB_PET_H__ = True

from NtlSLServerDeclear import *  # noqa: F403 (it is fine)
from NtlSobFeelingActor import *  # noqa: F403 (it is fine)
from NtlSkillContainer import *  # noqa: F403 (it is fine)

CNtlBeCharData = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobPet(CNtlSobFeelingActor):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)

    self.m_pBeData: "CNtlBeCharData" = None
    /** character behavior data */

    self.m_SkillContainer: "CNtlPetSkillContainer" = None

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

    def GetSkillContainer(self) -> "CNtlPetSkillContainer": ...

def GetBehaviorData(self) -> None:
    return void(m_pBeData)

def GetSkillContainer(self) -> "CNtlPetSkillContainer":
    return &m_SkillContainer


# #endif
