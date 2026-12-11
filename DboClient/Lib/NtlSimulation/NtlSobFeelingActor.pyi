# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobFeelingActor.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobFeelingActor.h` (101 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobFeelingActor.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2007. 04. 09
# Abstract		: Simulation object에서 감정을 느끼는 object
#
# Desc         :
#

# #ifndef __NTL_SOB_FEELING_ACTOR_H__  (preprocessor? i barely know her)
__NTL_SOB_FEELING_ACTOR_H__ = True

from NtlSobActor import *  # noqa: F403 (it is fine)

CNtlInventoryBase = object  # forward declaration (python: "what is a forward declaration")
CNtlBuffContainer = object  # forward declaration (python: "what is a forward declaration")
CNtlPetBuffer = object  # forward declaration (python: "what is a forward declaration")

NTL_MAX_HAVE_PET = 5

class CNtlPetBuffer:
    # private:  (we are all consenting adults here)

    self.m_hPet = [None] * NTL_MAX_HAVE_PET  # was SERIAL_HANDLE[NTL_MAX_HAVE_PET]

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def SetSerialId(self, byIdx, hSerialId) -> None: ...
    def GetSerialId(self, byIdx) -> "SERIAL_HANDLE": ...

    def AddPet(self, hSerialId) -> None: ...
    def RemovePet(self, hSerialId) -> None: ...

    def FindPetFromSkillTable(self, uiTblIdx) -> "SERIAL_HANDLE": ...


#///////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////

class CNtlSobFeelingActor(CNtlSobActor):
    # protected:  (we are all consenting adults here)

    self.m_pBuffContainer: "CNtlBuffContainer" = None
    /** buff container */
    self.m_pPetBuffer: "CNtlPetBuffer" = None
    /** pet buffer */

    # protected:  (we are all consenting adults here)

    def __init__(self): ...

    # public:  (we are all consenting adults here)

    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def ServerChangeOut(self) -> None: ...
    def ServerChangeIn(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def CreateSobInfluence(self) -> "CNtlSobInfluence": ...
    def HandleEvents(self, pMsg) -> None: ...
    def SetPosition(self, pPos) -> None: ...
    def GetBuffContainer(self) -> "CNtlBuffContainer": ...
    def GetPetBuffer(self) -> "CNtlPetBuffer": ...

    #/////////////////////////////////////////////////////
    # event handler
    #/////////////////////////////////////////////////////
    def SobFaintingEventHandler(self, pMsg) -> None: ...
    def SobEquipChangeEventHandler(self, pMsg) -> None: ...
    def SobSubWeaponActiveEventHandler(self, pMsg) -> None: ...
    def SobSubWeaponDeActiveEventHandler(self, pMsg) -> None: ...
    def SobPostEffectEventHandler(self, pMsg) -> None: ...  #/< Post Effect Event를 처리한다.


def GetBuffContainer(self) -> "CNtlBuffContainer":
    return m_pBuffContainer

def GetPetBuffer(self) -> "CNtlPetBuffer":
    return m_pPetBuffer



# #endif
