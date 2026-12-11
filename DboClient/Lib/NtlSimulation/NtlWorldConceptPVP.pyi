# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptPVP.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptPVP.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlWorldConceptController import *  # noqa: F403 (it is fine)

CNtlPLCharacter = object  # forward declaration (python: "what is a forward declaration")
CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")

#
# \ingroup NtlSimulation
# \brief PVP를 할때의 제어 클래스
# \date 2007-06-14
# \author agebreak
class CNtlWorldConceptPVP(CNtlWorldConceptController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsedTime) -> None: ...
    def ChangeState(self, iState) -> None: ...

    #---- PVP 관련 메소드
    def SetFreePvPTarget(self, hTarget) -> None: ...  #/< PVP 타겟을 설정한다.
    def GetFreePvPTarget(self) -> "SERIAL_HANDLE": ...  #/< 현재 설정된 PVP Target의 Serail ID를 반환한다.

    def SetFreePvPReferPos(self, vPos) -> None: ...
    def GetFreePvPReferPos(self) -> "RwV3d": ...

    def CreateFreePvPMark(self) -> None: ...  #/< PVP 마크(현재는 심판)을 생성한다.
    def DestroyFreePvPMark(self) -> None: ...  #/< PVP 마크를 제거한다.

    def SetPvpName(self, hTarget) -> None: ...

    # protected:  (we are all consenting adults here)
    #/ PVP 관련 정보 구조체
    @dataclass  # was a struct
    class FreeBattleInfo:
        self.pCharacter: "CNtlPLCharacter" = None
        self.pBoundEffect: "CNtlPLEntity" = None
        self.hFreePvPTarget: "SERIAL_HANDLE" = None
        self.vFreePvPPos: "RwV3d" = None

    # protected:  (we are all consenting adults here)
    self.m_FreeBattleInfo: "FreeBattleInfo" = None  #/< PVP 관련 구조체


# 인라인 함수들

def SetFreePvPTarget(self, hTarget) -> None:
    m_FreeBattleInfo.hFreePvPTarget = hTarget

def GetFreePvPTarget(self) -> "SERIAL_HANDLE":
    return m_FreeBattleInfo.hFreePvPTarget

def SetFreePvPReferPos(self, vPos) -> None:
    m_FreeBattleInfo.vFreePvPPos = vPos

def GetFreePvPReferPos(self) -> "RwV3d":
    return m_FreeBattleInfo.vFreePvPPos
