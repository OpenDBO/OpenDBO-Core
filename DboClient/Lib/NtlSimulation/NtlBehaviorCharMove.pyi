# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorCharMove.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorCharMove.h` (276 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlBehaviorCharMove.h
# Author		: HyungSuk, Jang
# Copyright	: (占쏙옙)NTL
# Date			: 2006. 2. 9
# Abstract		: character move behavior class
#
# Desc         :
#

# #ifndef __NTL_BEHAVIOR_CHAR_MOVEH__  (preprocessor? i barely know her)
__NTL_BEHAVIOR_CHAR_MOVEH__ = True


from NtlBehaviorBase import *  # noqa: F403 (it is fine)
from NtlBehaviorData import *  # noqa: F403 (it is fine)
from NtlSLLogicDef import *  # noqa: F403 (it is fine)

CNtlDTNodeBase = object  # forward declaration (python: "what is a forward declaration")
CNtlDTProp = object  # forward declaration (python: "what is a forward declaration")
CNtlInstanceEffect = object  # forward declaration (python: "what is a forward declaration")
SNtlEventSobMoveSync = object  # forward declaration (python: "what is a forward declaration")

# move
SLOW_MOVE_RANGE = 1.0
SLOW_MOVE_SPEED = 2.0
SLOW_MOVE_TIME = 0.5
FOLLOW_ERROR_RANGE = 0.90
MOVE_POSITION_CHANGE_CHECK_TIME = 0.5
MOVE_POSITION_CHANGE_LIMIT_RANGE = 0.2
COLLISION_MOVE_IMPOSSIBLE_COUNT = 3

# dash
DASH_LANDING_TIME = 0.166 // 0.8占십울옙 DASH_LANDING_DIST 占쏙옙큼 占쏙옙占쏙옙.

# jump
JUMP_GRAVITY_SPEED = 11.0
JUMP_UP_VELOCITY = 6.0

# falling
FALLING_CHECK_LEN = 1.0
FALLING_WALK_LEN = 1.0

# move sync send
MOVE_SYNC_SEND_TIME = 0.2
MOVE_SYNC_SPEED = 1.0
MOVE_SYNC_GAP = 0.3


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlBehaviorCharMove(CNtlBehaviorBase):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def IsEmptyPathNode(self) -> "RwBool": ...
    def AddPathNode(self, vPos) -> None: ...
    def PopPathNode(self, vPos) -> "RwBool": ...
    def ClearPathNode(self) -> None: ...
    def IsMoveSyncState(self) -> "RwBool": ...  #/< MoveSync을 맞춰야하는 상태인지를 반환한다 (다른 캐릭터용)
    def IsMoveSyncSend(self) -> "RwBool": ...  #/< MoveSync 占쏙옙킷占쏙옙 占쏙옙占쏙옙占쏙옙占싹댐옙 占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙환占싼댐옙 (占싣뱄옙타占쏙옙)

    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    # protected:  (we are all consenting adults here)
    def UpdateAnimSpeed(self) -> None: ...
    def GetMoveSpeed(self, byMoveFlag) -> "RwReal": ...  #/< Move Flag占쏙옙 占승댐옙 占쌈듸옙占쏙옙 占쏙옙환占싼댐옙.
    def IsMoveSyncEmpty(self) -> "RwBool": ...  #/< 占쏙옙占쏙옙 MoveSyncQ占쏙옙 Sync占쏙옙 占쏙옙占쏙옙占싶곤옙 占쌍댐옙占쏙옙占쏙옙 占쏙옙환占싼댐옙.

    # protected:  (we are all consenting adults here)

    ListPathNode = list
    self.m_listPathNode: "ListPathNode" = None
    self.m_fAnimSpeed: "RwReal" = None
    self.m_byPrevMoveFlag: "RwUInt8" = None


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlBehaviorCharSplineMove(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    self.m_pDTNode: "CNtlDTNodeBase" = None
    self.m_pDTProp: "CNtlDTProp" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...

#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlBehaviorCharFalling(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    class EFallingState(IntEnum):
        FALLINGSTATE_WALK = auto()
        FALLINGSTATE_FALLING = auto()
        FALLINGSTATE_MOVE_LANDING = auto()
        FALLINGSTATE_WATER_LANDING = auto()
        FALLINGSTATE_END = auto()

    self.m_byFallingState: "RwUInt8" = None
    self.m_byMoveDirection: "BYTE" = None
    self.m_vFallingPos: "RwV3d" = None
    self.m_vFallingDir: "RwV3d" = None
    self.m_fFallingWalkSpeed: "RwReal" = None
    self.m_fFallingSpeed: "RwReal" = None
    self.m_fFallingHeight: "RwReal" = None
    self.m_sHStuff: "SWorldHeightStuff" = None
    /** world height stuff */

    # private:  (we are all consenting adults here)

    def SetAnimFalling(self) -> None: ...
    def SetAnimMoveLanding(self) -> None: ...
    def SetAnimWaterLanding(self) -> None: ...

    def LandingCheck(self, vPos) -> "RwBool": ...

    def UpdatePositionMove(self, vPos, fElapsed) -> None: ...

    def UpdateWalking(self, vPos, fElapsed) -> None: ...
    def UpdateFalling(self, vPos, fElapsed) -> None: ...
    def UpdateMoveLanding(self, vPos, fElapsed) -> None: ...
    def UpdateWaterLanding(self, vPos, fElapsed) -> None: ...

    def ChangeFallingState(self, byFallingState) -> None: ...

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


class CNtlBehaviorBusMove(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # Declarations
            # protected:  (we are all consenting adults here)
    @dataclass  # was a struct
    class SInputData:
        self.byFormFlag: "RwUInt8" = None
        self.vCurPos: "D3DXVECTOR3" = None
        self.vDestPos: "D3DXVECTOR3" = None
        self.vSecondPos: "D3DXVECTOR3" = None

    class RNS:
        # public:  (we are all consenting adults here)
        BUILD_MIN_NODE_SIZE = (3)

        class ERNS_MOVE_TYPE(IntEnum):
            ERNS_MOVE_TYPE_PRE_DEST = auto()
            ERNS_MOVE_TYPE_DEST = auto()
            ERNS_MOVE_TYPE_SECOND_DEST = auto()

            ERNS_MOVE_TYPE_INVALID = auto()

        @dataclass  # was a struct
        class SSplineData:
            self.vPos: "D3DXVECTOR3" = None
            self.vVel: "D3DXVECTOR3" = None
            self.fDist: "RwReal" = None
        vecdef_SplineData_List = list

        # protected:  (we are all consenting adults here)
        self.m_matHermite: "D3DXMATRIX" = None
        self.m_defNodeList: "vecdef_SplineData_List" = None
        self.m_fMaxDist: "RwReal" = None
        self.m_bLastNodeInfoSetting: "RwBool" = None

        # public:  (we are all consenting adults here)
        def Init(self) -> None: ...

        def IsLastNodeInfoSetting(self) -> "RwBool": ...
        def SetLastNodeInfoSetting(self, bLastNodeInfoSetting) -> None: ...

        def GetNodeSize(self) -> "int": ...

        def GetMaxDistance(self) -> "RwReal": ...

        def GetMoveDistRatio(self, fTime, eMoveType, fMoveDistRatio) -> None: ...
        def GetPosition(self, fTime) -> "D3DXVECTOR3": ...
        def GetSegmentDir(self, fTime) -> "D3DXVECTOR3": ...
        def AddNodePos(self, vPos) -> None: ...

        def BuildSpline(self) -> None: ...

        # protected:  (we are all consenting adults here)
        def GetPositionOnCubic(self, vStartPos, vStartVel, vEndPos, vEndVel, fTime) -> "D3DXVECTOR3": ...
        def GetStartVelocity(self, nIndex) -> "D3DXVECTOR3": ...
        def GetEndVelocity(self, nIndex) -> "D3DXVECTOR3": ...

    ROT_PER_SEC_MIN = (3.)
    ROT_PER_SEC_MAX = (12.)

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_bWalkMode: "RwBool" = None
    self.m_fDefMoveSpeed: "RwReal" = None

    self.m_sInputData: "SInputData" = None
    self.m_RNSData: "RNS" = None
    self.m_fRNSMovingTime: "RwReal" = None
    self.m_vRNSCurPos: "D3DXVECTOR3" = None

    self.m_bRot: "RwBool" = None
    self.m_fRotSpeed: "RwReal" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def BuildData(self) -> None: ...
    def UpdateActorDirPos(self, fElapsed, vResultDir, vResultPos) -> None: ...
    def GetRotSpeed(self, fElapsed) -> "RwReal": ...

    def SetAnim(self) -> None: ...


# #endif
