# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMCharActState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMCharActState.h` (1577 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlFSMStateBase.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 2. 13
# Abstract		: Finite state machine character action base class
#
# Desc         :
#


# #ifndef __NTL_FSM_CHARACTSTATE_H__  (preprocessor? i barely know her)
__NTL_FSM_CHARACTSTATE_H__ = True

from NtlFSMCharActStateBase import *  # noqa: F403 (it is fine)
from NtlSoundDefines import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlFrameSkipScheduler import *  # noqa: F403 (it is fine)

SHitStuff = object  # forward declaration (python: "what is a forward declaration")
sSKILL_TBLDAT = object  # forward declaration (python: "what is a forward declaration")

CNtlSobElapsedController = object  # forward declaration (python: "what is a forward declaration")
CNtlSobProxySystemEffect = object  # forward declaration (python: "what is a forward declaration")
CNtlBehaviorCharIdlePattern = object  # forward declaration (python: "what is a forward declaration")

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlFSMCharActCreateState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    self.m_byReadyCnt: "RwUInt8" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...


    def IsActorActiveState(self) -> "RwBool": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlFSMCharActSpawnState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...

    def IsActorActiveState(self) -> "RwBool": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActIdleState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # protected:  (we are all consenting adults here)

    class AnonymousEnum3443(IntEnum):
        STATE_IDLE_TOPDOWN = auto()
        STATE_IDLE_SLIP = auto()
        STATE_IDLE_LOOP = auto()

    self.m_bWaterIn: "RwBool" = None
    self.m_bAdjustMoveCheck: "RwBool" = None
    self.m_byIdleState: "RwUInt8" = None
    self.m_fGravitySpeed: "RwReal" = None
    self.m_fIdleCurrTime: "RwReal" = None
    self.m_fIdleTime: "RwReal" = None
    self.m_fCalcHeightTime: "RwReal" = None

    self.m_pPLSwimIdle: "CNtlPLEntity" = None

    self.m_pIdlePattern: "CNtlBehaviorCharIdlePattern" = None

    # protected:  (we are all consenting adults here)

    def SetAnim(self, byAnimOrder) -> None: ...
    def CheckSwimming(self) -> "RwBool": ...

    def UpdateTopDown(self, fElapsed) -> None: ...
    def UpdateSlipping(self, fElapsed) -> None: ...
    def UpdateLoop(self, fElapsed) -> None: ...
    def UpdateCalcHeight(self, fElapsed) -> None: ...  #/< 높이를 다시 계산한다.
    def UpdateTerror(self, fElapsed) -> None: ...  #/< 공포인 경우 처리한다.

    def ChangeIdleState(self, byState) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActMoveState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # protected:  (we are all consenting adults here)

    self.m_hFrameSkipId: "HFRAMESKIPID" = None
    self.m_fUpdateElapsed: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActMoveSwimming(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActAdjustMoveState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # /* state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

CNtlBehaviorCharGroundMove = object  # forward declaration (python: "what is a forward declaration")

class CNtlFSMCharActDashState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    self.m_pGroundMove: "CNtlBehaviorCharGroundMove" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # /* state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActSitDownState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActSitState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActStandUpState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActSmoothHeadingState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActTriggerOperateState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    self.m_hTargetSerialId: "SERIAL_HANDLE" = None

    def SetAnim(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActJumpState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    self.m_bMoveQueueing: "RwBool" = None

    self.m_hFrameSkipId: "HFRAMESKIPID" = None
    self.m_fUpdateElapsed: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActAirJumpState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    self.m_hFrameSkipId: "HFRAMESKIPID" = None
    self.m_fUpdateElapsed: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActFallingState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActChargingState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    self.m_bCharging: "RwBool" = None
    self.m_fTime: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...



#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActBlockingState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    self.m_bEquipedStuff: "RwBool" = None
    self.m_bGuardCrush: "RwBool" = None
    self.m_fCrushTime: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActFollowState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    # protected:  (we are all consenting adults here)
    self.m_byMoveForm: "RwUInt8" = None  #/< 현재의 이동 객체 종류(지상/수영)

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActFightingFollowState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    # protected:  (we are all consenting adults here)
    self.m_byMoveForm: "RwUInt8" = None  #/< 현재의 이동 객체 종류(지상/수영)


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActFightingPoseState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    self.m_fTime: "RwReal" = None
    self.m_bIsPlayInterAni: "RwBool" = None  #/< 보간 애니메이션 플레이중인지 판단하는 플래그
    self.m_bAdjustMoveCheck: "RwBool" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    def SetPose2IdleAnim(self) -> None: ...  #/< Idle로의 보간 애니메이션을 플레이한다.

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

CNtlSobAttackSyncStatus = object  # forward declaration (python: "what is a forward declaration")

class EAnimHitDelayState(IntEnum):
    EAHD_NONE = auto()
    EAHD_PAUSE = auto()
    EAHD_FAST = auto()
    EAHD_FINISH = auto()

class CAnimHitDelay:
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)


    self.m_eState: "EAnimHitDelayState" = None
    self.m_pActor: "CNtlSobActor" = None
    self.m_fCurrTime: "RwReal" = None
    self.m_fHitDelay: "RwReal" = None

    # private:  (we are all consenting adults here)

    def EnterState(self, eState) -> None: ...
    def ExitState(self, eState) -> None: ...

    def ChangeState(self, eState) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...
    def IsFinish(self) -> "RwBool": ...

    def SetAnimHitDelay(self, pActor, fDelayTime) -> None: ...

class CNtlFSMCharActFightingState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActFightingShrinkState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)
    self.m_fTime: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActHurtState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActKnockDownState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    self.m_bDirectEnd: "RwBool" = None
    /** 서버에서 캐릭터 생성할 때 상태가 knockdown 상태일 경우. */

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActSlidingState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActStunState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    # protected:  (we are all consenting adults here)
    def OnStone(self, bEffect) -> None: ...  #/< 석화 상태 처리
    def OnCandy(self, bEffect) -> None: ...  #/< 캔디 상태 처리

    # protected:  (we are all consenting adults here)
    self.m_byStunType: "BYTE" = None  #/< Stun 타입 eDBO_STUN_TYPE
    self.m_fOrgAnimSpeed: "RwReal" = None  #/< 원래 애니메이션 속도
    self.m_bApplyStun: "RwBool" = None

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActSleepState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActParalyzeState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    # private:  (we are all consenting adults here)

    self.m_fOrigAnimSpeed: "float" = None


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActSkillFollowState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    # protected:  (we are all consenting adults here)
    def CheckInFollowRange(self) -> "RwBool": ...  #/< 스킬 사용거리안에 들어왔는지 체크한다.

    # protected:  (we are all consenting adults here)
    self.m_byMoveForm: "RwUInt8" = None  #/< 현재의 이동 객체 종류(지상/수영)


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActSkillFocusState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActSkillReadyState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    self.m_bSkillReq: "RwBool" = None
    self.m_fTime: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActSkillCastingState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    class AnonymousEnum9747(IntEnum):
        CASTING_STATE_START = auto()
        CASTING_STATE_LOOP = auto()

    self.m_byCastingState: "RwUInt8" = None
    self.m_bSkillSuccess: "RwBool" = None
    self.m_fOcclusionCheckTime: "RwReal" = None  #/< 캐스팅중에 오브젝트 오클류젼을 체크하는 타임

    # private:  (we are all consenting adults here)

    def SetTrans(self) -> None: ...
    def SetAnim(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlFSMCharActSkillActionState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    self.m_hPetSerialId: "SERIAL_HANDLE" = None

    # Skill cancel related
    self.m_bAnimCancelPoint: "RwBool" = None
    self.m_uiSkillTblId: "SERIAL_HANDLE" = None  #/< Table ID of skill
    self.m_bRightFinish: "RwBool" = None  #/< Whether it has been canceled normally without being canceled

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    # protected:  (we are all consenting adults here)

#
# \ingroup NtlSimulation
# \brief 스킬 Action Loop 상태
#
# \date 2008-11-20
# \author agebreak
class CNtlFSMCharKeepingEffect(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)
    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    # protected:  (we are all consenting adults here)

    self.m_uiAnimLoopId: "UINT32" = None
    self.m_uiAnimEndId: "UINT32" = None

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActSocialActionState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActHTBFollowState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActHTBReadyState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActHTBState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    class EHtbState(IntEnum):
        EHTB_PROGRESS = auto()
        EHTB_FINISH = auto()
        EHTB_CANCEL = auto()

    self.m_bSimulationMode: "RwBool" = None
    self.m_byHTPStepState: "RwBool" = None
    self.m_byHTBNextStep: "RwUInt8" = None
    self.m_byFirstActiveStep: "RwUInt8" = None  # 처음으로 skill 이 연출되는 step
    self.m_bHTBSuccess: "RwBool" = None
    self.m_uiSkillTblId: "RwUInt32" = None  # 현재 사용하고 있는 htb set의 skill id
    self.m_byHTBSetType: "RwUInt8" = None
    self.m_pHTBElapController: "CNtlSobElapsedController" = None
    self.m_pSandbagElapController: "CNtlSobElapsedController" = None
    self.m_bOrgAnimLOD: "RwBool" = None  # tw: anim lod of the character before the htb

    # private:  (we are all consenting adults here)

    def EnableSimulation(self, bEnable) -> None: ...

    def GetFirstSkillRange(self) -> "RwReal": ...
    def NextStepProc(self) -> None: ...
    def StepCancelProc(self) -> "RwBool": ...
    def FindFirstActiveStep(self) -> "RwUInt8": ...
    def IsFinishHTBStep(self) -> "RwBool": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActHTBSandbagState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    self.m_bFinishSandbag: "RwBool" = None
    self.m_bySetType: "RwUInt8" = None
    self.m_bSobFaint: "RwBool" = None  #/< 맞는중에 사망했는지 유무

    # private:  (we are all consenting adults here)

    def DetermineBehavior(self, pMsg) -> None: ...

    def BehaviorKnockDownProc(self) -> None: ...
    def BehaviorTossUp(self) -> None: ...
    def BehaviorTossDown(self) -> None: ...
    def BehaviorHomingDown(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlFSMCharActItemReadyState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActItemCastingState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    self.m_pPLEntity: "CNtlPLEntity" = None
    self.m_tblUseItemTableIndex: "RwUInt32" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActFaintingState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActDieState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    class EDieState(IntEnum):
        DIE_FADEOUT = auto()
        DIE_END = auto()

    self.m_bDirectDie: "RwBool" = None
    /** 캐릭터가 처음 생성하자마자 바로 die 상태로 가야할 경우 사용된다 */
    self.m_byDieState: "RwUInt8" = None
    /** die state */

    def UpdateFadeOut(self, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActTeleportState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)
    self.m_pVisualSystemEffect: "CNtlSobProxySystemEffect" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    def IsActorActiveState(self) -> "RwBool": ...

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActPrivateShopState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    self.m_bDirectShop: "RwBool" = None
    self.pSystemEffect: "CNtlSobProxySystemEffect" = None


    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActDirectionState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    class AnonymousEnum963(IntEnum):
        FSMDS_NORMAL_UPDATE = auto()
        FSMDS_NORMAL_TMQENTER_FAIL = auto()

    self.m_bTimeLoop: "RwBool" = None
    self.m_fLoopTime: "RwReal" = None
    self.m_fCurrTime: "RwReal" = None
    self.m_byState: "RwUInt8" = None
    self.m_byFuncFlag: "RwUInt8" = None

    self.m_pSpawnAlpha: "CNtlSobProxySystemEffect" = None

    # private:  (we are all consenting adults here)

    def NormalUpdate(self, fElapsed) -> None: ...
    def TMQEnterFailUpdate(self, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActDespawnState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    class EDespawnType(IntEnum):
        EDESPAWN_NONE = auto()
        EDESPAWN_DESPAWN1 = auto()
        EDESPAWN_DRAGONBALL_NPC = auto()
        EDESPAWN_NPC_PORTAL = auto()

    class EDespawnNoneState(IntEnum):
        DESPAWN_NONE_START = auto()
        DESPAWN_NONE_END = auto()

    class EDespawn1State(IntEnum):
        DESPAWN1_START = auto()
        DESPAWN1_END = auto()

    class EDespawnDragonBallNpcState(IntEnum):
        DESPAWN_DRAGONBALL_FADEOUT = auto()
        DESPAWN_DRAGONBALL_END = auto()

    class EDespawnNpcPortal(IntEnum):
        DESPAWN_NPC_PORTAL_CAMERA_RESET = auto()
        DESPAWN_NPC_PORTAL_START = auto()
        DESPAWN_NPC_PORTAL_END = auto()

    self.m_byType: "RwUInt8" = None
    self.m_byState: "RwUInt8" = None
    /** die state */

    self.m_pDespawn1Alpha: "CNtlSobProxySystemEffect" = None

    # private:  (we are all consenting adults here)

    def UpdateDespawn1(self, fElapsed) -> None: ...
    def UpdateDragonBallNpc(self, fElapsed) -> None: ...
    def UpdateDragonBallNpcFadeOut(self, fElapsed) -> None: ...
    def UpdateNpcPortal(self, fElapsed) -> None: ...

    def ExitDragonBallNpc(self) -> None: ...
    def OnEffectDragonDespawn(self) -> None: ...  #/< 용신일 경우에 사용되는 소멸 이펙트 처리
    def CreateDespawnEffect(self, pActor) -> None: ...  #/< 디스폰 이펙트를 생성한다.

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActLeavingState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)


    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

# 버스에 탄 상태
# 2008.04.07 by agebreak
class CNtlFSMCharActOnBus(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)
    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    def SetRideOn(self, bRideOn, bCreateEffect=True) -> None: ...

    # protected:  (we are all consenting adults here)

    class AnonymousEnum4201(IntEnum):
        BUS_RIDE_ON = auto()
        BUS_RIDE_OFF_FALLING = auto()
        BUS_DIDE_OFF_LANDING = auto()

    self.m_pTargetActor: "CNtlSobActor" = None
    self.m_byRideState: "RwUInt8" = None
    self.m_vRideOffPos: "RwV3d" = None
    self.m_fFallingSpeed: "RwReal" = None
    self.m_pSystemEffect: "CNtlSobProxySystemEffect" = None

# 탈것에 탄 상태
# 2008.11.08 by lleo52
class CNtlFSMCharActOnVehicle(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)
    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    def SetRideOn(self, bRideOn, vPos=ZeroAxis) -> None: ...

    # protected:  (we are all consenting adults here)

    class AnonymousEnum4830(IntEnum):
        VEHICLE_RIDE_ON = auto()
        VEHICLE_RIDE_OFF_FALLING = auto()
        VEHICLE_DIDE_OFF_LANDING = auto()

    self.m_pTargetActor: "CNtlSobActor" = None
    self.m_byRideState: "RwUInt8" = None
    self.m_vRideOffPos: "RwV3d" = None
    self.m_fFallingSpeed: "RwReal" = None

# 버스(NPC)가 회전 하는 상태
# 2008.04.14 by agebreak
class CNtlFSMCharActTurning(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)
    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    # protected:  (we are all consenting adults here)
    def SetNextDirection(self, vDir) -> None: ...

# 초사이어인 변신후 변신 휴유증 상태
# 2008.04.17 by agebreak
class CNtlFSMCharTransformSequela(CNtlFSMCharActIdleState):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)
    def __init__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    # protected:  (we are all consenting adults here)
    def SetAnim(self, byAnimOrder) -> None: ...
    def ChangeIdleState(self, byState) -> None: ...

    # protected:  (we are all consenting adults here)

#
# \ingroup NtlSimulation
# \brief 회전 공격 상태
#
# \date 2008-10-21
# \author agebreak
class CNtlFSMCharSpinAttack(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    # protected:  (we are all consenting adults here)
    def StartLoop(self) -> None: ...  #/< The start animation is over: loop the skill animation and allow moving.
    def GetSkillTblData(self) -> "sSKILL_TBLDAT": ...

    # protected:  (we are all consenting adults here)
    self.m_pMoveBehavior: "CNtlBehaviorCharGroundMove" = None  #/< NULL while the start animation is playing


#
# \ingroup NtlSimulation
# \brief Rolling attack (ball transformation): a spin attack that turns the character into the ball model once the start animation is over
class CNtlFSMCharRollingAttack(CNtlFSMCharSpinAttack):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Exit(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def StartLoop(self) -> None: ...



#
# \ingroup NtlSimulation
# \brief 회전 공격을 당해서 Push 당하는 상태
#
# \date 2008-10-28
# \author agebreak
class CNtlFSMCharPushing(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    # protected:  (we are all consenting adults here)
    # protected:  (we are all consenting adults here)

#
# \ingroup NtlSimulation
# \brief Vehicle에 타거나 내리는 상태
#
# \date 2008-11-06
# \author lleo52
class CNtlFSMCharRideOnOff(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # protected:  (we are all consenting adults here)

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMCharActAirAccelState(CNtlFSMCharActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # protected:  (we are all consenting adults here)

    self.m_hFrameSkipId: "HFRAMESKIPID" = None
    self.m_fUpdateElapsed: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    #
    # state update / event processing function.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...



# #endif
