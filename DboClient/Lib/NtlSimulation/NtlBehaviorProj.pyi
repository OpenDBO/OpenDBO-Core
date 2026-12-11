# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorProj.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorProj.h` (283 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlBehaviorProj.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 2. 27
# Abstract		: projectile behavior class
#
# Desc         :
#

# #ifndef __NTL_BEHAVIOR_PROJ_H__  (preprocessor? i barely know her)
__NTL_BEHAVIOR_PROJ_H__ = True

from NtlBehaviorBase import *  # noqa: F403 (it is fine)
from NtlBehaviorData import *  # noqa: F403 (it is fine)

class CNtlBehaviorProjectile(CNtlBehaviorBase):
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass

    def IsExplosion(self) -> "RwBool":
        return False

#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlBehaviorProjBall(CNtlBehaviorProjectile):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    self.m_fTargetHeight: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Update(self, fElapsed) -> None: ...

#/////////////////////////////////////////////////////////////////////////////////////////////

#
# \ingroup NtlSimulation
# \brief 휘어서 상대의 뒤를 공격하는 Projectile
#
# \date 2008-10-16
# \author agebreak
class CNtlBehaviorProjMagare(CNtlBehaviorProjectile):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)
    class EMagareStatus(IntEnum):
        MAGARE_GO = auto()
        MAGARE_MAGARE = auto()

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Update(self, fElapsed) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_eStatus: "EMagareStatus" = None  #/< 현재 상태
    self.m_fTotalAngle: "RwReal" = None  #/< 회전한 총 각도


#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlBehaviorProjBeam(CNtlBehaviorProjectile):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Update(self, fElapsed) -> None: ...

#/////////////////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////////////////

class CNtlBehaviorProjHisshidan(CNtlBehaviorProjectile):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    self.m_fTargetHeight: "RwReal" = None
    self.m_bAngleUse: "RwBool" = None
    self.m_fAngleX: "RwReal" = None
    self.m_fAngleY: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Update(self, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)

    def SetAngle(self, fAngleX, fAngleY) -> None: ...

#/////////////////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////////////////

@dataclass  # was a struct
class _SHisshidanPieceSutff:
    self.fAngleX: "RwReal" = None
    self.fAngleY: "RwReal" = None
    self.pEffName: "RwChar" = None

class CHisshidanPiece:
    # public:  (we are all consenting adults here)

    self.m_pActor: "CNtlSobActor" = None
    self.m_vPos: "RwV3d" = None
    self.m_vCurrDir: "RwV3d" = None
    self.m_fSpeed: "RwReal" = None
    self.m_fIncSpeed: "RwReal" = None
    self.m_fTargetHeight: "RwReal" = None
    self.m_matTrans: "RwMatrix" = None

    self.m_pEffect: "CNtlPLEntity" = None

    self.m_bExplosion: "RwBool" = None
    self.m_bFinish: "RwBool" = None

    # private:  (we are all consenting adults here)

    def UpdateVisual(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self, pActor, vPos, vCurrDir, pEffName, bExplosion) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def IsFinish(self) -> "RwBool": ...

class CNtlBehaviorProjMultiHisshidan(CNtlBehaviorProjectile):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    ListPieceStuff = list
    ListPiece = list

    self.m_fTargetHeight: "RwReal" = None

    self.m_listPieceStuff: "ListPieceStuff" = None
    self.m_listPiece: "ListPiece" = None

    self.m_bExplosion: "RwBool" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def SetPieceStuff(self, listPieceStuff) -> None: ...

    def Enter(self) -> None: ...
    def Update(self, fElapsed) -> None: ...

    def IsExplosion(self) -> "RwBool": ...

#/////////////////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////////////////

# 마공 포위탄에 쓴다.
class CNtlBehaviorProjHelljone(CNtlBehaviorProjectile):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    class AnonymousEnum839(IntEnum):
        PROJ_HELLJONE_WAIT = auto()
        PROJ_HELLJONE_LOOP = auto()

    self.m_fTargetHeight: "RwReal" = None
    self.m_vCreateOffset: "RwV3d" = None
    self.m_fDelayTime: "RwReal" = None
    self.m_fCurrTime: "RwReal" = None
    self.m_fSeqTime: "RwReal" = None
    self.m_fBasePos: "RwV3d" = None
    self.m_byHelljoneState: "RwUInt8" = None
    self.m_pSeq: "CNtl2DTimeSequence" = None

    def UpdateWait(self, fElapsed) -> None: ...
    def UpdateLoop(self, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Update(self, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)

    def SetCreateTargetOffset(self, vOffset) -> None: ...
    def SetDelayTime(self, fDelayTime) -> None: ...


#/////////////////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////////////////

# drain skill에서 target의 energy를 흡수한다.
class CNtlBehaviorProjSteal(CNtlBehaviorProjectile):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    class AnonymousEnum3286(IntEnum):
        PROJ_STEAL_WAIT = auto()
        PROJ_STEAL_LOOP = auto()

    self.m_fTargetHeight: "RwReal" = None
    self.m_fWaitTime: "RwReal" = None
    self.m_byStealState: "RwUInt8" = None

    def UpdateWait(self, fElapsed) -> None: ...
    def UpdateLoop(self, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)

    self.m_ffIncSpeed: "RwReal" = None
    self.m_fWaitCheckTime: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Update(self, fElapsed) -> None: ...

# #endif
