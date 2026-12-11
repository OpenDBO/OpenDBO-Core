# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActPortal.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActPortal.h` (77 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTPORTAL_H_  (preprocessor? i barely know her)
_DBO_TSACTPORTAL_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Portal action


class CDboTSActPortal(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_ePortalType: "ePORTAL_TYPE" = None
    self.m_uiWorldIdx: "int" = None
    float m_fPosX, m_fPosY, m_fPosZ
    float m_fDirX, m_fDirY, m_fDirZ

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_PORTAL

    def GetPotalType(self) -> "ePORTAL_TYPE": ...
    def SetPotalType(self, ePotalType) -> None: ...

    def GetWorldIdx(self) -> "int": ...
    def SetWorldIdx(self, uiWorldIdx) -> None: ...

    def GetPosition(self, fPosX, fPosY, fPosZ) -> None: ...
    def SetPosition(self, fPosX, fPosY, fPosZ) -> None: ...

    def GetDirection(self, fDirX, fDirY, fDirZ) -> None: ...
    def SetDirection(self, fDirX, fDirY, fDirZ) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetPotalType(self) -> "ePORTAL_TYPE":
    return m_ePortalType

def GetWorldIdx(self) -> "int":
    return m_uiWorldIdx

def GetPosition(self, fPosX, fPosY, fPosZ) -> None:
    fPosX = m_fPosX
    fPosY = m_fPosY
    fPosZ = m_fPosZ

def GetDirection(self, fDirX, fDirY, fDirZ) -> None:
    fDirX = m_fDirX
    fDirY = m_fDirY
    fDirZ = m_fDirZ


# #endif
