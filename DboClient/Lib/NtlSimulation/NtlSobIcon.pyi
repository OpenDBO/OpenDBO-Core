# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobIcon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobIcon.h` (77 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobIcon.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 3. 07
# Abstract		: Simulation icon object
#
# Desc         :
#

# #ifndef __NTL_SOB_ICON_H__  (preprocessor? i barely know her)
__NTL_SOB_ICON_H__ = True

from NtlSob import *  # noqa: F403 (it is fine)

class CNtlSobIcon(CNtlSob):
    # public:  (we are all consenting adults here)
    class AnonymousEnum9995(IntEnum):
        ICON_STATE_NOTUSEABLE = auto()
        ICON_STATE_USEABLE = auto()
        ICON_STATE_COOLING = auto()
        ICON_STATE_DISABLED = auto()

    # protected:  (we are all consenting adults here)

    self.m_pSobObj: "CNtlSob" = None
    /** icon 을 소유하는 객체의 pointer => CNtlSobSkill, CNtlSobItem 등등*/
    self.m_pImage: "void" = None

    def __init__(self): ...

    self.m_byIconState: "RwUInt8" = None
    self.m_fCoolTime: "RwReal" = None
    self.m_fMaxCoolTime: "RwReal" = None
    self.m_wErrorMsg: "WORD" = None  #/< 에러 메시지 변수

    self.m_fCollingUpdateFactor: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __del__(self): ...

    def SetSobObj(self, pSobObj) -> None: ...
    def GetSobObj(self) -> "CNtlSob": ...
    def CreateImage(self, pFileName) -> None: ...
    def GetImage(self) -> None:
        return m_pImage

    def IsDragAndDropPossible(self) -> "RwBool":
        return False
    def IsUsePossible(self) -> "RwBool":
        return False

    def Update(self, fElapsed) -> None: ...
    def Use(self, hTargetSerialId, param1=0, param2=0, param3=False) -> "RwBool":
        return False
    def CanUse(self, hTargetSerialId) -> "RwBool":
        return False

    def SetIconState(self, byIconState, fCoolTIme=0.0) -> None: ...
    def SetIconState(self, byIconState, fMaxCoolTime, fCoolTime) -> None: ...
    def GetIconState(self) -> "RwUInt8":
        return m_byIconState

    def GetCoolingTime(self) -> "RwReal":
        return m_fCoolTime
    def GetMaxCoolingTime(self) -> "RwReal":
        return m_fMaxCoolTime

    def SetCoolingUpdateFactor(self, fFactor) -> None: ...

    def GetErrorMsg(self) -> "WORD":
        return m_wErrorMsg

def GetSobObj(self) -> "CNtlSob":
    return m_pSobObj

# #endif
