# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMUtil.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMUtil.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlFSMUtil.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 11. 28
# Abstract		: fsm utility
#
# Desc         :
#

# #ifndef __NTL_FSM_UTIL_H__  (preprocessor? i barely know her)
__NTL_FSM_UTIL_H__ = True

CNtlFSMStateBase = object  # forward declaration (python: "what is a forward declaration")
CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")

# 이동이 가능한 상태인가?
def FSMUtil_CanMoveState(pStateBase) -> "RwBool": ...

# 공격이 가능한 상태인가?
def FSMUtil_CanAttackState(pStateBase) -> "RwBool": ...

# 공격을 받을 수 있는 상태인가?
def FSMUtil_CanHurtState(pStateBase) -> "RwBool": ...

# skill을 사용 가능한 상태인가?
def FSMUtil_CanSkillUse(pStateBase) -> "RwBool": ...

# idle 상태인가?
def FSMUtil_IsIdle(pStateBase) -> "RwBool": ...

# 이동 상태인가?
def FSMUtil_IsMove(pStateBase) -> "RwBool": ...

# 개인 상점 상태인가?
def FSMUtil_IsPrivateShopping(pStateBase) -> "RwBool": ...

# charging 상태인가?
def FSMUtil_IsCharging(pStateBase) -> "RwBool": ...

# teleporting 상태인가?
def FSMUtil_IsTeleporting(pStateBase) -> "RwBool": ...

# 버스에 탑승 상태인가?
def FSMUtil_IsOnBus(pStateBase) -> "RwBool": ...

# 탈 것에 탑승 상태인가?
def FSMUtil_IsOnVehicle(pStateBase) -> "RwBool": ...



#
def FSMUtil_IsStandingAdjustMoveClass(pActor) -> "RwBool": ...

def FSMUtil_StandingAdjustMove(pStateBase, pActor) -> "RwBool": ...

# tw: a standing state started, slide the character to the position of its last server state
def FSMUtil_BattleAdjustMove(pActor, bAvatar=False) -> None: ...

# #endif
