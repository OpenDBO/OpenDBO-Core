# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DBODirectorIndicate.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/DBODirectorIndicate.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DBODirectorIndicate
# Author		: agebreak
# Copyright	: (주)NTL
# Date			: 2007. 11. 20
# Abstract		:
#
# Desc         : TS/TMQ에 사용되는 방향 지시 시스템 구현 클래스
#
# pragma once: Python only imports a module once, so this is now a feature

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlPLFadeController import *  # noqa: F403 (it is fine)

CNtlPLCharacter = object  # forward declaration (python: "what is a forward declaration")
CNtlInstanceEffect = object  # forward declaration (python: "what is a forward declaration")

#/ TS/TMQ에 사용되는 방향 지시 시스템 구현 클래스
class CDBODirectorIndicate:
    # public:  (we are all consenting adults here)
    def __init__(self, pPLCharacter): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destory(self) -> "VOID": ...
    def Update(self, fElapsedTime) -> "RwBool": ...
    def HandleEvents(self, pMsg) -> "VOID": ...
    def SetCharacter(self, pPLCharacter) -> "VOID":
        m_pCharacter = pPLCharacter

    # protected:  (we are all consenting adults here)
    def CreateDirector(self) -> "RwBool": ...  #/< 방향 지시 오브젝트를 생성한다.
    def CreateTargetEffect(self) -> "RwBool": ...  #/< 타게팅 이펙트를 생성한다.
    def CalcDistance(self) -> "RwBool": ...  #/< 거리를 계산한다.
    def UpdateDirection(self) -> "VOID": ...  #/< 오브젝트의 방향을 업데이트한다.
    def SetVisibleEffect(self, bVisible) -> "VOID": ...  #/< 이펙트들의 표현 유무를 설정한다.
    def SetTargetEffectPos(self, vPos) -> "VOID": ...  #/< 타겟 이펙트를 타겟 위치에 위치시킨다.

    # protected:  (we are all consenting adults here)
    self.m_pCharacter: "CNtlPLCharacter" = None  #/< 플레이어 캐릭터
    self.m_pDirectorEffect: "CNtlInstanceEffect" = None  #/< 방향 지시를 표시하는 이펙트
    self.m_pTargetEffect: "CNtlInstanceEffect" = None  #/< 타겟을 나타내는 이펙트
    self.m_vTargetPos: "RwV3d" = None  #/< 타겟의 위치
    self.m_bUpdate: "RwBool" = None  #/< 업데이트 유무 플래그
