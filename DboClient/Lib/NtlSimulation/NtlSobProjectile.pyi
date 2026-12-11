# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobProjectile.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobProjectile.h` (128 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobProjectile.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 12. 08
# Abstract		: Simulation projectile object
#
# Desc         : 발사체 오브젝트로서, 화살, 폭탄, 미사일, 마법 발사체에 해당한다.
# 간단한 상태 머신을 가지고 있다.
# 자신의 owner serial를 기억하고 있다.
# 발사체는 범위 공격, 타겟 공격, 관통 스타일이 존재하며, 타겟 공격의 경우에는
# target을 따라갈 수 도 있다.

# #ifndef __NTL_SOB_PROJECTILE_H__  (preprocessor? i barely know her)
__NTL_SOB_PROJECTILE_H__ = True

from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlBehaviorData import *  # noqa: F403 (it is fine)

CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")
CNtlBehaviorBase = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobProjectile(CNtlSobActor):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)

    # attribute
    self.m_fSpeed: "RwReal" = None
    /** speed */
    self.m_bLeftHand: "RwBool" = None
    /** left hand */
    self.m_vDest: "RwV3d" = None
    /** dest position */
    self.m_fTargetLocHeight: "RwReal" = None
    /** target position offset */
    self.m_listHitStuff: "list" = None
    /** hit list */
    list m_listBehavior
    /** behavior list */

    self.m_bDamageProc: "RwBool" = None
    /** projectile의 damage procedure */
    self.m_bFinish: "RwBool" = None
    /** projectile의 life flag */


    # transform
    self.m_matTrans: "RwMatrix" = None

    # protected:  (we are all consenting adults here)

    # update
    def UpdateBehavior(self, fElapsed) -> "RwBool": ...
    def UpdateVisual(self) -> None: ...

    # event handler
    def CreateEventHandler(self, pMsg) -> None: ...

    # damage proc
    def DamageProc(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...

    def Destroy(self) -> None: ...

    def CreateFSM(self) -> "CNtlFSMLayer": ...

    def CreateSobInfluence(self) -> "CNtlSobInfluence": ...

    def Update(self, fElapsed) -> None: ...

    def IsFinish(self) -> "RwBool": ...

    def HandleEvents(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)

    def SetSpeed(self, fSpeed) -> None: ...
    def GetSpeed(self) -> "RwReal": ...

    def SetLeftHand(self, bLeftHand) -> None: ...
    def GetLeftHand(self) -> "RwBool": ...

    def SetDestPositin(self, pDest) -> None: ...
    def GetDestPosition(self) -> "RwV3d": ...

    def AddHit(self, sHit) -> None: ...
    def GetHitCount(self) -> "RwInt32": ...
    def GetHitTargetHeight(self) -> "RwReal": ...

    def AddBehavior(self, pBehavior) -> None: ...
    def GetBehaviorCount(self) -> "RwInt32": ...

def SetSpeed(self, fSpeed) -> None:
    m_fSpeed = fSpeed

def GetSpeed(self) -> "RwReal":
    return m_fSpeed

def SetLeftHand(self, bLeftHand) -> None:
    m_bLeftHand = bLeftHand

def GetLeftHand(self) -> "RwBool":
    return m_bLeftHand

def SetDestPositin(self, pDest) -> None:
    RwV3dAssignMacro(m_vDest, pDest)

def GetDestPosition(self) -> "RwV3d":
    return m_vDest


# #endif
