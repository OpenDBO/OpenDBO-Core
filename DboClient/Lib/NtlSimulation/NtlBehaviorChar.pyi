# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorChar.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorChar.h` (948 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlBehaviorChar.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 2. 9
# Abstract		: character behavior class
#
# Desc         :
#

# #ifndef __NTL_BEHAVIOR_CHAR_H__  (preprocessor? i barely know her)
__NTL_BEHAVIOR_CHAR_H__ = True

from NtlBehaviorBase import *  # noqa: F403 (it is fine)
from NtlBehaviorData import *  # noqa: F403 (it is fine)
from NtlAnimEventData import *  # noqa: F403 (it is fine)

CNtlSobProxySystemEffect = object  # forward declaration (python: "what is a forward declaration")
CNtlPLCharacter = object  # forward declaration (python: "what is a forward declaration")
CNtlSobVehicle = object  # forward declaration (python: "what is a forward declaration")

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlBehaviorCharSpawn(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    class ESpawnType(IntEnum):
        SPAWN_NORMAL = auto()
        SPAWN_SPECIAL = auto()
        SPAWN_TMQ_IN = auto()

    self.m_byType: "RwUInt8" = None
    self.m_bEnterShow: "RwBool" = None
    self.m_bSpawnAnimExist: "RwBool" = None
    self.m_fTime: "RwReal" = None
    self.m_fSpawnDelayTime: "RwReal" = None

    self.m_pVSEAlpha: "CNtlSobProxySystemEffect" = None

    def SetSpawnType(self) -> None: ...

    def SetNormalSpawnAnim(self, fSpawnTime) -> None: ...
    def SetNormalSpawnVisualEffect(self) -> None: ...

    def SetSpecialSpawnVisualEffect(self) -> None: ...

    def EnterNormalSpawn(self) -> None: ...
    def EnterSpecialSpawn(self) -> None: ...
    def EnterTMQInSpawn(self) -> None: ...

    def ExitNormalSpawn(self) -> None: ...
    def ExitTMQInSpawn(self) -> None: ...

    def UpdateNormalSpawn(self, fElapsed) -> None: ...
    def UpdateTMQSpawn(self, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlBehaviorSmoothHeading(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    self.m_fDeltaAngleY: "RwReal" = None
    self.m_fUpdateAngleY: "RwReal" = None

    self.m_bSetAngleX: "bool" = None
    self.m_fDeltaAngleX: "RwReal" = None
    self.m_fUpdateAngleX: "RwReal" = None

    def SetAnim(self, fDeltaAngleY, fDeltaAngleX) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def UpdateData(self) -> None: ...

#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////
# 일반적인 공격.

CNtlBehaviorCharPushFollow = object  # forward declaration (python: "what is a forward declaration")

class CNtlBehaviorCharNormalAttack(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # protected:  (we are all consenting adults here)

    NTL_MAX_HITGROUP = NTL_MAX_NUMBER_OF_SKILL_TARGET
    NTL_MAX_HITNUM = 16

    self.m_vPushDir: "RwV3d" = None
    self.m_iHitGroupNum: "RwInt32" = None
    self.m_iHitNum: "RwInt32" = None
    self.m_iHitIdx: "RwUInt8" = None
    SHitStuff *m_ppHit[NTL_MAX_HITGROUP][NTL_MAX_HITNUM]
    self.m_fHitTime = [None] * NTL_MAX_HITNUM  # was RwReal[NTL_MAX_HITNUM]
    self.m_fAnimTime: "RwReal" = None
    /** attack animation 전체 시간 */
    self.m_fAnimSpeed: "RwReal" = None
    /** attack animation speed */

    self.m_pPushFollow: "CNtlBehaviorCharPushFollow" = None


    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...
    def Delete(self) -> None: ...

    def SetTransform(self, pAttackStuff) -> None: ...
    def SetAnim(self, pAttackStuff) -> None: ...
    def SetAnimNoAttackStuff(self) -> None: ...
    def CalcHitStuff(self, pAttackStuff, byHitGroupIdx) -> None: ...
    def CalcPowerHitNum(self) -> "RwUInt8": ...
    def CalcDamage(self, sTotDamageStuff, byTotHitNum, byPowerHitNum, bPowerHit) -> "SAttackDamageStuff": ...

    def CreatePushFollow(self, bOneStepFollow) -> None: ...
    def DeletePushFollow(self) -> None: ...

    def EventProcPhysicHit(self, pHitStuff, byHitIdx) -> None: ...
    def EventProcProjectileHit(self, pHitStuff, byHitIdx) -> None: ...
    def EventProcHit(self, bOneStepFollow) -> None: ...
    def EventProcSkillAffectingCancel(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def UpdateData(self) -> None: ...





#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////
# 일반적인 공격.

class CNtlBehaviorCharPushFollow(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # protected:  (we are all consenting adults here)

    self.m_fPushSpeed: "RwReal" = None
    self.m_fCurrDist: "RwReal" = None
    self.m_vPushDir: "RwV3d" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    # public:  (we are all consenting adults here)

    def SetPushSpeed(self, fPushSpeed) -> None: ...
    def SetPushDir(self, pPushDir) -> None: ...

#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////
#

class CNtlBehaviorCharPush(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def Exit(self) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def UpdateData(self) -> None: ...

    # private:  (we are all consenting adults here)
    def CreateTimeSequence(self) -> None: ...  #/< push sequence node 생성 함수.
    def DeleteTimeSequence(self) -> None: ...  #/< push sequence node 삭제 함수.
    def GetMaxTime(self) -> "RwReal": ...  #/< 객체의 life time.
    def GetMaxDist(self) -> "RwReal": ...  #/< 움직임의 최대 거리.
    def UpdatePosition(self, fElapsed) -> None: ...  #/< 위치를 업데이트한다.

    # private:  (we are all consenting adults here)
    self.m_vPushDir: "RwV3d" = None
    /** push 방향 */
    self.m_fPrevDist: "RwReal" = None
    /** 시간에 따른 distance를 사용하므로, 이전의 dist를 보관한다. */
    self.m_fTime: "RwReal" = None
    /** push 누적 time */
    self.m_fDistScale: "RwReal" = None
    /** time sequence는 시간과 거리가 고정, push 거리가 고정이 아니므로 */
    self.m_vDestPos: "RwV3d" = None
    /** push로 인하여 움직일 최종 위치 */

    self.m_pSeq: "CNtlDistTimeSequence" = None
    /** push sequence node */


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////
#

class CNtlBehaviorCharSliding(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    class AnonymousEnum5091(IntEnum):
        SS_SLIDING_LADING = auto()
        SS_SLIDING_STOP = auto()

    self.m_uiSlidingState: "RwUInt32" = None
    /** sliding state */
    self.m_vPushDir: "RwV3d" = None
    /** sliding 방향 */
    self.m_fPrevDist: "RwReal" = None
    /** 시간에 따른 distance를 사용하므로, 이전의 dist를 보관한다. */
    self.m_fTime: "RwReal" = None
    /** sliding 누적 time */
    self.m_fDistScale: "RwReal" = None
    /** time sequence는 시간과 거리가 고정, sliding 거리가 고정이 아니므로 */
    self.m_vDestPos: "RwV3d" = None
    /** sliding로 인하여 움직일 최종 위치 */

    self.m_pSeq: "CNtlDistTimeSequence" = None
    /** sliding sequence node */

    # private:  (we are all consenting adults here)

    #
    # sliding sequence node 생성 함수.
    def CreateTimeSequence(self) -> None: ...

    #
    # sliding sequence node 삭제 함수.
    def DeleteTimeSequence(self) -> None: ...

    #
    # 객체의 life time.
    def GetMaxTime(self) -> "RwReal": ...

    #
    # 움직임의 최대 거리.
    def GetMaxDist(self) -> "RwReal": ...

    #
    # update sliding landing.
    def UpdateSlidingLanding(self, fElapsed) -> None: ...

    #
    # update sliding stop.
    def UpdateSlidingStop(self, fElapsed) -> None: ...

    #
    # sliding 좌표 계산.
    def UpdatePosition(self, fTime) -> None: ...

    #
    # sliding 상태 바꾸는 함수.
    def ChangeSlidingState(self, uiState) -> None: ...

    # public:  (we are all consenting adults here)

    #
    # 생성자
    def __init__(self): ...

    #
    # 소멸자
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def Exit(self) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    #
    # 객체는 CNtlBeCharData 객체 정보를 참조하여 사용하기 때문에, sliding 객체 update시 사용.
    # 현재 sliding behavior가 동작중인 상태에서, 다른 sliding 명령을 받았을 때. 정보 update.
    def UpdateData(self) -> None: ...

    # public:  (we are all consenting adults here)

    def SetSlidingDir(self, pSlidingDir) -> None: ...

#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////
#

class CNtlBehaviorCharShock(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    self.m_vPushDir: "RwV3d" = None
    /** shock 방향 */
    self.m_vDestPos: "RwV3d" = None
    /** shock로 인하여 움직일 최종 위치 */
    self.m_fTime: "RwReal" = None
    /** shock 누적 time */
    self.m_fDistScale: "RwReal" = None
    /** time sequence는 시간과 거리가 고정, shock 거리가 고정이 아니므로 */

    self.m_pSeq: "CNtlDistTimeSequence" = None

    # private:  (we are all consenting adults here)

    #
    # hit shock sequence node 생성 함수.
    def CreateTimeSequence(self) -> None: ...

    #
    # hit shock sequence node 삭제 함수.
    def DeleteTimeSequence(self) -> None: ...

    #
    # hit shock 객체 data reset 함수.
    def ResetTimeSequence(self) -> None: ...

    #
    # time sequence node update 함수.
    # param1 : 바로 이전의 누적 시간.
    # param2 : 현재의 누적 시간.
    def UpdateTimeSequence(self, fOldTime, fCurrTime) -> None: ...

    #
    # 객체의 life time.
    def GetMaxTime(self) -> "RwReal": ...

    #
    # 움직임의 최대 거리.
    def GetMaxDist(self) -> "RwReal": ...

    # public:  (we are all consenting adults here)

    #
    # 생성자.
    def __init__(self): ...

    #
    # 소멸자.
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def Exit(self) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    #
    # 객체는 CNtlBeCharData 객체 정보를 참조하여 사용하기 때문에, shock 객체 update시 사용.
    # 현재 shock behavior가 동작중인 상태에서, 다른 shock 명령을 받았을 때. 정보 update.
    def UpdateData(self) -> None: ...

#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////
#
class CNtlBehaviorCharKnockDown(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)
    class AnonymousEnum3276(IntEnum):
        KD_FALLUP = auto()
        KD_LANDING = auto()
        KD_FALLDOWN = auto()
        KD_KNOCK = auto()
        KD_KNOCK_EXIT = auto()

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def Exit(self) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    #
    # 객체는 CNtlBeCharData 객체 정보를 참조하여 사용하기 때문에, knock down 객체 update시 사용.
    # 현재 knock down behavior가 동작중인 상태에서, 다른 knock down 명령을 받았을 때. 정보 update.
    def UpdateData(self) -> None: ...
    def ChangeKnockDownState(self, uiState) -> None: ...  #/< knockdown bahavior 의 state를 전이시키는 함수.
    def SetKnockDownDir(self, pKnockDownDir) -> None: ...  #/< knock down direction.

    # private:  (we are all consenting adults here)
    def CreateFallupTimeSequence(self) -> None: ...  #/< knockdown fall up sequence node 생성 함수.
    def CreateLandingTimeSequence(self) -> None: ...  #/< knockdown landing sequence node 생성 함수.
    def DeleteTimeSequence(self) -> None: ...  #/< knockdown sequence node 삭제 함수.
    def UpdateFallUp(self, fElapsed) -> None: ...  #/< knockdown fall up update 함수.
    def UpdateLanding(self, fElapsed) -> None: ...  #/< knockdown landing update 함수.
    def UpdateFallDown(self, fElapsed) -> None: ...  #/< knockdown fall down update 함수.
    def UpdateKnock(self, fElapsed) -> None: ...  #/< knockdown의 쓰러져 있을 때 update 함수.
    def CalcLanding(self, fElapsed) -> None: ...  #/< landing 상태 계산.
    def UpdatePosition(self, fElapsed, vPos, fSpeed) -> "RwV3d": ...  #/< y값을 제외한 위치 계산 (충돌 처리)

    # protected:  (we are all consenting adults here)
    self.m_uiKnockDownState: "RwUInt32" = None
    /** knock down state */
    self.m_bStanding: "RwBool" = None
    /** knock down standing */
    self.m_bFainting: "RwBool" = None
    /** knock down fainting */

    self.m_fTime: "RwReal" = None
    /** known down 누적 time */
    self.m_vKnockDownDir: "RwV3d" = None
    /** knock down 방향 */
    self.m_vPrevDist: "RwV2d" = None
    /** 시간에 따른 distance를 사용하므로, 이전의 dist를 보관한다. */
    self.m_vFallDelta: "RwV2d" = None
    /** 떨어지는 delta dist */
    self.m_fDistScale: "RwReal" = None
    /** time sequence는 시간과 거리가 고정, push 거리가 고정이 아니므로 */

    self.m_pSeq: "CNtl2DTimeSequence" = None
    /** knock down fall up sequence node */
    self.m_pLandingSeq: "CNtlDistTimeSequence" = None
    /** knock donw landing sequence node */


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlBehaviorCharHurt(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    def SetAnim(self, pHitStuff) -> None: ...
    def SetTrans(self, pHitStuff) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def UpdateData(self) -> None: ...


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlBehaviorCharHurtTossUp(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # protected:  (we are all consenting adults here)

    class AnonymousEnum8499(IntEnum):
        TOSS_UP_UP = auto()
        TOSS_UP_IDLE = auto()
        TOSS_UP_DOWN = auto()

    self.m_byTossUpState: "RwUInt8" = None
    self.m_pSeq: "CNtlDistTimeSequence" = None  # time sequence
    self.m_fTime: "RwReal" = None
    self.m_fPrevDist: "RwReal" = None

    # private:  (we are all consenting adults here)

    #
    # animation setting
    def SetAnim(self) -> None: ...

    #
    # push sequence node 생성 함수.
    def CreateTimeSequence(self) -> None: ...

    #
    # push sequence node 삭제 함수.
    def DeleteTimeSequence(self) -> None: ...

    #
    # toss update up
    def UpdateUp(self, fElapsed) -> None: ...

    #
    # toss update idle
    def UpdateIdle(self, fElapsed) -> None: ...

    #
    # toss update down
    def UpdateDown(self, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def UpdateData(self) -> None: ...

#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlBehaviorCharHurtTossDown(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # protected:  (we are all consenting adults here)

    class AnonymousEnum5388(IntEnum):
        TOSS_DOWN_DOWN = auto()
        TOSS_DOWN_IDLE = auto()

    self.m_byTossDownState: "RwUInt8" = None

    # private:  (we are all consenting adults here)

    #
    # animation setting
    def SetAnim(self) -> None: ...

    #
    # toss update up
    def UpdateDown(self, fElapsed) -> None: ...

    #
    # toss update idle
    def UpdateIdle(self, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def UpdateData(self) -> None: ...

#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////
# 수직 상승.(target을 따라간다)

class CNtlBehaviorCharHomingUp(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    self.m_bySpeedSearch: "RwUInt8" = None
    self.m_vOldTargetPos: "RwV3d" = None

    # private:  (we are all consenting adults here)

    #
    # animation setting
    def SetAnim(self) -> None: ...


    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def UpdateData(self) -> None: ...

#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////
# 수직 하강.

class CNtlBehaviorCharHomingDown(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    self.m_pSeq: "CNtlDistTimeSequence" = None  # time sequence
    self.m_fTime: "RwReal" = None
    self.m_fPrevDist: "RwReal" = None

    self.m_bLandingEnd: "RwBool" = None
    self.m_bLandingAnimPlay: "RwBool" = None

    self.m_bHomingDown: "RwBool" = None

    # private:  (we are all consenting adults here)

    #
    # animation setting
    def SetAnim(self) -> None: ...


    #
    # push sequence node 생성 함수.
    def CreateTimeSequence(self) -> None: ...

    #
    # push sequence node 삭제 함수.
    def DeleteTimeSequence(self) -> None: ...

    def UpdateHomingDown(self, fElapsed) -> None: ...

    def UpdateIdleDown(self, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def UpdateData(self) -> None: ...

#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////
# 수직 상승(target을 따라가지 않고) 일정한 높이를 jumping 한다.

class CNtlBehaviorCharJumpingUp(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    self.m_pSeq: "CNtlDistTimeSequence" = None  # time sequence
    self.m_fTime: "RwReal" = None
    self.m_fPrevDist: "RwReal" = None

    # private:  (we are all consenting adults here)

    #
    # animation setting
    def SetAnim(self) -> None: ...

    #
    # push sequence node 생성 함수.
    def CreateTimeSequence(self) -> None: ...

    #
    # push sequence node 삭제 함수.
    def DeleteTimeSequence(self) -> None: ...


    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def UpdateData(self) -> None: ...
#////////////////////////////////////////////////////////////////////////

#
# \ingroup NtlSimulation
# \brief 나메크의 마신완 스킬. 타겟을 끌어당긴다.
#
# \date 2008-10-17
# \author agebreak
class CNtlBehaviorCharStretchAttack(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def UpdateData(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def GetTargetDistance(self, pTargetActor) -> "RwReal": ...  #/< 당겨오는 타겟과의 거리를 계산한다 (Radius로 비교)
    def PlaceTarget(self, pTargetActor) -> None: ...  #/< tw: put a pulled target where the server placed it

    # protected:  (we are all consenting adults here)
    self.m_pCharacter: "CNtlPLCharacter" = None  #/< 사용자의 엔티티 객체
    self.m_uiTargetId: "RwUInt32" = None  #/< 타겟 시리얼 ID
    self.m_vTargetPos: "RwV3d" = None  #/< 처음 이벤트가 발생했을때의 타겟 위치
    self.m_bPulling: "RwBool" = None  #/< 당기는 상태인지 뻗는상태인지 플래그 (FALSE 뻗는상태, TRUE 당겨오는 상태)
    self.m_pStretchEvent: "SEventStretch" = None  #/< 이벤트 구조체
    self.m_fStretchPullingSpeed: "RwReal" = None  #/< 현재 풀링 스피드
    self.m_matDir: "RwMatrix" = None  #/< 어깨 방향 매트릭스

    self.m_bOrgBoneScale: "RwBool" = None  #/< 원래의 본 스케일 플래그
    self.m_fOrgBoneLength = [None] * 3  # was RwReal[3]  #/< 원래의 본 길이
    self.m_fOrgBoneWidth = [None] * 3  # was RwReal[3]  #/< 원래의 본 두께

    self.m_bMoveTarget: "RwBool" = None  #/< tw: FALSE when the pull was dodged, resisted or immune
    self.m_bPullPos: "RwBool" = None  #/< the skill result gave the pull position
    self.m_vPullPos: "RwV3d" = None  #/< tw: where the server put the pulled target
    self.m_bOrgAnimLOD: "RwBool" = None  #/< anim lod of the caster before the stretch
#////////////////////////////////////////////////////////////////////////
#
# \ingroup NtlSimulation
# \brief 상대의 등뒤로 워프해서 공격하는 스킬 (섬광참)
#
# \date 2008-11-20
# \author agebreak
class CNtlBehaviorCharActiveWarpBackAttack(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    def SetFinalLoc(self, loc) -> None: ...

    # protected:  (we are all consenting adults here)

    def OnWarpBack(self) -> None: ...  #/< 상대방의 뒤로 워프한다.

    # protected:  (we are all consenting adults here)

    self.m_vFinalLoc: "RwV3d" = None

#////////////////////////////////////////////////////////////////////////

#
# \ingroup NtlSimulation
# \brief 마인의 근거리 공간 도약 스킬 (타겟의 근처로 이동)
#
# \date 2008-11-21
# \author agebreak
class CNtlBehaviorCharActiveWarp(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    def SetFinalLoc(self, loc) -> None: ...

    # protected:  (we are all consenting adults here)

    def OnWarpTarget(self) -> None: ...  #/< 타겟의 주위로 워프한다.

    # protected:  (we are all consenting adults here)

    self.m_vFinalLoc: "RwV3d" = None

#////////////////////////////////////////////////////////////////////////

SKILL_THROUGH_SPEED = 15.0;
SKILL_THROUGH_PAST_POS = 10.0;

#
# \ingroup NtlSimulation
# \brief 스루 어택(일섬 스타일) 스킬
#
# \date 2008-11-21
# \author agebreak
class CNtlBehaviorCharActiveThroughAttack(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    def SetFinalLoc(self, loc) -> None: ...

    # protected:  (we are all consenting adults here)

    def OnThroughAttack(self) -> None: ...  #/<
    def CalcHitDamage(self) -> None: ...  #/< Show damage to the right target

    # protected:  (we are all consenting adults here)

    self.m_vFinalLoc: "RwV3d" = None

class CNtlBehaviorCharActivePull(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    def SetFinalLoc(self, loc) -> None: ...

    # protected:  (we are all consenting adults here)

    def OnPull(self) -> None: ...  #/<

    # protected:  (we are all consenting adults here)

    self.m_vFinalLoc: "RwV3d" = None

#
# \ingroup NtlSimulation
# \brief 몹이 변신 스킬을 사용할때 사용되는 클래스 (몹 한정)
#
# \date 2009-01-16
# \author agebreak
class CNtlBehaviorCharTransform(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    def SetAnimation(self, uiAction, uiActionLoop) -> None: ...  #/< 애니메이션을 세팅한다.
    # protected:  (we are all consenting adults here)

    # protected:  (we are all consenting adults here)
    self.m_uiAnimAction: "RwUInt32" = None
    self.m_uiAnimLoop: "RwUInt32" = None


# #endif
