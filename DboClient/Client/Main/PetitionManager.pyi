# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/PetitionManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Main/PetitionManager.h` (78 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: PetitionManager.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 10. 16
# Abstract		:
#
# Desc			: 게임중 발생하는 유저의 진정에 관한 일을 맡아 한다

# pragma once: Python only imports a module once, so this is now a feature

# share
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlPetition import *  # noqa: F403 (it is fine)

class CPetitionManager:
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sPetitionInfo:
        self.petitionID: "PETITIONID" = None
        self.iCategory: "RwInt32" = None
        self.iCategory2: "RwInt32" = None
        self.wstrPetitionContent: "str" = None

    @dataclass  # was a struct
    class sGMChat:
        self.GMID: "ACCOUNTID" = None
        self.wstrGMName: "str" = None
        self.bGMChatting: "RwBool" = None
        self.bNeedSatsifaction: "RwBool" = None

    def CreateInstance(self) -> "RwBool": ...
    def DestroyInstance(self) -> None: ...

    def GetInstance(self) -> "CPetitionManager":
        return m_pInstance

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def FinishPetition(self) -> None: ...

    def StartGMChatting(self, petitionID, GMID, pwcName, bNeedSatsifaction) -> None: ...
    def EndGMChatting(self) -> None: ...

    def SetPetitionID(self, petitionID) -> None: ...
    def SetPetitionContent(self, iCategory, iCategory2, pwcText) -> None: ...

    def GetPetitionID(self) -> "PETITIONID": ...
    def GetCategory(self) -> "RwInt32": ...
    def GetCategory2(self) -> "RwInt32": ...
    def GetPetitionContent(self) -> "WCHAR": ...

    def GetChattingGMID(self) -> "ACCOUNTID": ...
    def GetChattingGMName(self) -> "WCHAR": ...

    def HavePetition(self) -> "RwBool": ...
    def IsGMChatting(self) -> "RwBool": ...
    def IsNeedSatisfation(self) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CPetitionManager" = None

    self.m_Petition: "sPetitionInfo" = None
    self.m_GMChat: "sGMChat" = None

def GetPetitionManager(arg0) -> "CPetitionManager":
    return CPetitionManager.GetInstance()
