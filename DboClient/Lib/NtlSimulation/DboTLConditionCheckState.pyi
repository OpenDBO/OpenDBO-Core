# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTLConditionCheckState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTLConditionCheckState.h` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DboTLConditionCheckState.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 4. 29
# Abstract		:
#
# Desc          : 튜토리얼중 유저의 연습 상태의 상태를 관리한다
#

# #ifndef __NTL_TL_CONDITION__CHECK_STATE_H__  (preprocessor? i barely know her)
__NTL_TL_CONDITION__CHECK_STATE_H__ = True

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)


class CDboConditionCheckBase:
    # public:  (we are all consenting adults here)
    def Update(self, fElapsed) -> "VOID":
        pass
    def HandleEvents(self, pMsg) -> "VOID":
        pass


class CDboConditionCheck_MouseDrag(CDboConditionCheckBase):
    # public:  (we are all consenting adults here)
    def __init__(self, f):
        pass  # TODO(snake): port the rest of this

    def Update(self, fElapsed) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_fYaw: "RwReal" = None

class CDboConditionCheck_CheckPoint(CDboConditionCheckBase):
    # public:  (we are all consenting adults here)
    def HandleEvents(self, pMsg) -> "VOID": ...

class CDboConditionCheck_Mob_Target(CDboConditionCheckBase):
    # public:  (we are all consenting adults here)
    def HandleEvents(self, pMsg) -> "VOID": ...

class CDboConditionCheck_Mob_NormalAttack(CDboConditionCheckBase):
    # public:  (we are all consenting adults here)
    def HandleEvents(self, pMsg) -> "VOID": ...

class CDboConditionCheck_Mob_SkillAttack(CDboConditionCheckBase):
    # public:  (we are all consenting adults here)
    def HandleEvents(self, pMsg) -> "VOID": ...

# #endif
