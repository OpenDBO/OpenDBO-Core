# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorVehicleMove.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorVehicleMove.h` (331 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlBehaviorVehicleMove.h
# Author		: JeongHo, Rho
# Copyright	: (주)NTL
# Date			: 2008. 11. 14
# Abstract		: vehicle move behavior class
#
# Desc         :
#

# #ifndef __NTL_BEHAVIOR_VEHICLE_MOVEH__  (preprocessor? i barely know her)
__NTL_BEHAVIOR_VEHICLE_MOVEH__ = True


from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlBehaviorBase import *  # noqa: F403 (it is fine)
from NtlBehaviorData import *  # noqa: F403 (it is fine)
from NtlVehicleHelper import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlBehaviorVehicleMoveBase(CNtlBehaviorBase, CNtlVehicleHelper):
    # public:  (we are all consenting adults here)
    class eVEHICLE_MOVE_TYPE(IntEnum):
        eVEHICLE_MOVE_TYPE_SPEED_UP = auto()
        eVEHICLE_MOVE_TYPE_UNIFORM_VELOCITY = auto()
        eVEHICLE_MOVE_TYPE_SPEED_DOWN = auto()
        eVEHICLE_MOVE_TYPE_INVALID = auto()

    class eVEHICLE_TRUN_TYPE(IntEnum):
        eVEHICLE_TRUN_TYPE_LEFT = auto()
        eVEHICLE_TRUN_TYPE_RIGHT = auto()
        eVEHICLE_TRUN_TYPE_INVALID = auto()

    class eVEHICLE_GROUND_TYPE(IntEnum):
        eVEHICLE_GROUND_TYPE_GROUND = auto()
        eVEHICLE_GROUND_TYPE_WATER = auto()
        eVEHICLE_GROUND_TYPE_INVALID = auto()

    STOP_DISTANCE = (0.5)

    # protected:  (we are all consenting adults here)
    # Stuff
    self.m_MoveStuff: "SMoveStuff" = None

    # Time
    self.m_fVelSumTime: "RwReal" = None

    # Accelerator
    self.m_fInitAccelerator: "RwReal" = None
    self.m_fDefAccelerator: "RwReal" = None

    # Velocity
    self.m_fDefVelocity: "RwReal" = None
    self.m_fPreVelocity: "RwReal" = None
    self.m_fCurVelocity: "RwReal" = None

    # Rot, Height
    self.m_fRotVelocity: "RwReal" = None
    self.m_fYDirInterpRatio: "RwReal" = None

    # Move type
    self.m_eMoveType: "eVEHICLE_MOVE_TYPE" = None
    self.m_eTurnType: "eVEHICLE_TRUN_TYPE" = None

    # Move stop
    self.m_bStop: "RwBool" = None

    # possible 변화 check
    self.m_fPosChangeTime: "RwReal" = None
    self.m_byPosChangeCnt: "RwUInt8" = None
    self.m_vChangeOldPos: "RwV3d" = None

    # collision
    self.m_byCollMoveImpossCnt: "RwUInt8" = None
    self.m_sHStuff: "SWorldHeightStuff" = None

    # server 동기 위치 보정.
    self.m_bServerSyncPos: "RwBool" = None
    self.m_vServerSyncDir: "RwV3d" = None
    self.m_fServerSyncDist: "RwReal" = None
    self.m_fCurrServerSyncDist: "RwReal" = None
    self.m_fDeltaServerSyncDist: "RwReal" = None

    # move sync
    self.m_bSyncSendCheck: "RwBool" = None
    self.m_fSyncSendTime: "RwReal" = None

    # moving effect
    self.m_byGroundType: "RwUInt8" = None
    self.m_pPLRunSmoke: "CNtlPLEntity" = None
    self.m_pPLRunSpray: "CNtlPLEntity" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def UpdateData(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def SetStop(self) -> None: ...

    def UpdateVelocity(self, fElapsed) -> None: ...
    def UpdateActorDir(self, fElapsed, vCurDir, vNextDir, vResultDir) -> None: ...
    def UpdateActorSlop(self, fElapsed, vNextDir, vNextPos, fDirY, vResultDir, vResultPos) -> None: ...
    def UpdatePosition(self, vCurPos, vDestPos, vResultPos) -> None: ...
    def UpdateAnim(self) -> None: ...

    def CheckSwimming(self) -> None: ...
    def UpdateSwimEffect(self) -> None: ...

    def SetServerSyncPosition(self, vSyncPos) -> None: ...
    def UpdateServerSyncPosition(self, fElapsed) -> None: ...
    def SetSyncSendCheck(self, bSyncSendCheck) -> None: ...
    def UpdateSendSyncCheck(self, fElapsed) -> None: ...
    def LimitPositionChangeCheck(self, fElapsed, vDestPos) -> "RwBool": ...

    def CreateRunSmokeEffect(self) -> None: ...
    def DestroyRunSmokeEffect(self) -> None: ...
    def CreateRunSprayEffect(self) -> None: ...
    def DestroyRunSprayEffect(self) -> None: ...


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


CDboHermiteMoveSpline = object  # forward declaration (python: "what is a forward declaration")


class CNtlBehaviorVehicleMouseMove(CNtlBehaviorVehicleMoveBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # protected:  (we are all consenting adults here)
    self.m_fMoveDist: "RwReal" = None
    self.m_pHermiteMoveSpline: "CDboHermiteMoveSpline" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def UpdateData(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def InitTraceOfMoving(self) -> None: ...
    def UpdateAnimFlag(self, vCurDir, vNextDir) -> None: ...


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlBehaviorVehicleKeyboardMove(CNtlBehaviorVehicleMoveBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def UpdateData(self) -> None: ...

#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlBehaviorVehicleFollowMove(CNtlBehaviorVehicleMouseMove):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)
    class eTARGET_UPDATE_TYPE(IntEnum):
        eTARGET_UPDATE_TYPE_STOP = auto()
        eTARGET_UPDATE_TYPE_MOVE = auto()

    SLOW_DOWN_DIST = (10.)

    # protected:  (we are all consenting adults here)
    self.m_vTargetPos: "RwV3d" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def UpdateData(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def UpdateTargetPos(self, bSlowDown) -> "eTARGET_UPDATE_TYPE": ...
    def InitTraceOfMoving(self) -> None: ...

#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlBehaviorVehicleAdjustMove(CNtlBehaviorVehicleMoveBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this


            # protected:  (we are all consenting adults here)
    self.m_MoveStuff: "SMoveStuff" = None

    self.m_vSourcePos: "RwV3d" = None
    self.m_vMoveDir: "RwV3d" = None
    self.m_fMoveSpeed: "RwReal" = None
    self.m_fMoveFinishTime: "RwReal" = None
    self.m_fMoveCurTime: "RwReal" = None

    self.m_bStop: "RwBool" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def UpdateData(self) -> None: ...


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlBehaviorVehicleFalling(CNtlBehaviorBase, CNtlVehicleHelper):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    class EFallingState(IntEnum):
        FALIINGSTATE_WALK = auto()
        FALIINGSTATE_FALLING = auto()
        FALIINGSTATE_MOVE_LADNDING = auto()
        FALIINGSTATE_WATER_LADNDING = auto()
        FALIINGSTATE_END = auto()

    self.m_byFallingState: "RwUInt8" = None
    self.m_vFallingPos: "RwV3d" = None
    self.m_vFallingDir: "RwV3d" = None
    self.m_fFallingWalkSpeed: "RwReal" = None
    self.m_fFallingSpeed: "RwReal" = None
    self.m_fFallingHeight: "RwReal" = None
    self.m_sHStuff: "SWorldHeightStuff" = None

    # private:  (we are all consenting adults here)

    def SetAnimFalling(self) -> None: ...
    def SetAnimMoveLanding(self) -> None: ...
    def SetAnimWaterLanding(self) -> None: ...

    def LandingCheck(self, vPos) -> "RwBool": ...

    def UpdatePositionMove(self, vPos, fElapsed) -> None: ...

    def UpdateWalking(self, vPos, fElapsed) -> None: ...
    def UpdateFalling(self, vPos, fElapsed) -> None: ...
    def UpdateMoveLanding(self, vPos, fElapsed) -> None: ...
    def UPdateWaterLanding(self, vPos, fElapsed) -> None: ...

    def ChangeFallingState(self, byFallingState) -> None: ...

    def GetHeightOffset(self) -> "RwReal": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def UpdateData(self) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


# #endif
