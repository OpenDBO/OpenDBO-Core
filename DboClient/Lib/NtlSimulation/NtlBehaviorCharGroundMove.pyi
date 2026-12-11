# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorCharGroundMove.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorCharGroundMove.h` (170 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlBehaviorCharMove import *  # noqa: F403 (it is fine)

SNtlEventSobMoveCollision = object  # forward declaration (python: "what is a forward declaration")
SNtlEventSobMoveCollisionEnd = object  # forward declaration (python: "what is a forward declaration")

#
# \ingroup NtlSimulation
# \brief 일반적인 지형 이동을 처리하는 행동 클래스
#
# \date 2009-04-15
# \author agebreak
class CNtlBehaviorCharGroundMove(CNtlBehaviorCharMove):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):

            class AnonymousEnum2481(IntEnum):
                DASH_STATE_NONE = auto()
                DASH_STATE_MOVE = auto()
                DASH_STATE_LANDING = auto()
                DASH_STATE_END = auto()

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def UpdateData(self) -> None: ...

    def GetDashState(self) -> "RwUInt32":
        return m_byDashState


    # protected:  (we are all consenting adults here)
    def IsInDestMoveRound(self) -> "RwBool": ...
    def IsInFollowMoveRound(self) -> "RwBool": ...
    def IsInMoveRound(self) -> "RwBool": ...

    def SetPathNode(self) -> None: ...
    def SetTransform(self) -> None: ...
    def SetAnim(self, byMoveFlags) -> None: ...
    def SetDashAnimEnd(self) -> None: ...
    def SetIdle2RunAnim(self) -> None: ...  #/< Idle -> Run 보간 애니메이션을 설정한다.
    def IsIdleAnimationPlaying(self) -> "RwBool": ...  #/< Idle 애니메이션 플레이중인지 확인한다.

    # tw: characters moved by other clients are dead reckoned from the server position
    def IsDeadReckoning(self) -> "RwBool": ...
    def ResetDeadReckoning(self, bSnapDir=False) -> None: ...
    def BeginDeadReckoning(self, vPos, vDir) -> "RwBool": ...
    def MoveGhost(self, vDir, fSpeed, fElapsed) -> None: ...
    def EndDeadReckoning(self, vOldPos, vNewPos, vNewDir, fSpeed, fElapsed, bBlocked, bMoveGhost) -> None: ...
    def OnMoveCollision(self, pCollision) -> None: ...
    def OnMoveCollisionEnd(self, pCollisionEnd) -> None: ...
    def OnChangeHeading(self, vDir) -> None: ...
    def OnMoveSync(self, vLoc, vDir) -> None: ...

    # a character of another client turned with the mouse: its heading reaches this client in steps,
    # the turn is measured and continued between them, the shown facing eases after it
    def OnHeadingSample(self, vDir) -> None: ...
    def ExtrapolateHeading(self, vDir, fElapsed) -> None: ...
    def SetShownDirection(self, vDir, fElapsed) -> None: ...

    # the moving avatar sends its position now and then, the others correct their prediction with it
    def UpdateLocationSync(self, fElapsed) -> None: ...

    # tw: the avatar tells the server when an object blocks its move
    def UpdateCollisionReport(self, vOldPos, vMovePos, vFinalPos, vDir, fElapsed) -> None: ...
    def EndCollisionReport(self) -> None: ...


    def UpdateDirectionMove(self, fElapsed) -> "RwBool": ...
    def UpdateLocationMove(self, fElapsed) -> "RwBool": ...

    def ObjectCollision(self, vPos, fOldActorHeight, fSpeed, fElapsed, pColliResult) -> "RwBool": ...
    def UpdateTargetMove(self, fElapsed) -> "RwBool": ...
    def UpdateDashMove(self, fElapsed) -> "RwBool": ...
    def UpdateDashTargetMove(self, fElapsed) -> "RwBool": ...

    def CreateStartDashCamera(self) -> None: ...
    def DestroyEndDashCamera(self) -> None: ...

    def CreateDashEffect(self, uiMoveDirFlags, pKey1, pKey2) -> None: ...
    def DestroyDashEffect(self) -> None: ...
    def DestroyDashEffectSmoke(self) -> None: ...
    def UpdateDashEffect(self, uiMoveDirFlags, vDir) -> None: ...
    def UpdateDashLineEffect(self, vPos, vDir) -> None: ...

    def FootStepMaterialProc(self, pMsg) -> None: ...

    # position 변화 check
    def LimitPositionChangeCheck(self, fElapsed) -> None: ...
    def CheckFalling(self, fOldActorHeight, fFinalHeight, fSpeed, byMoveFlag, pNewPos=None) -> "RwBool": ...  #/< 폴링 상태 체크

    # protected:  (we are all consenting adults here)

    # move stuff
    self.m_MoveStuff: "SMoveStuff" = None
    self.m_sHStuff: "SWorldHeightStuff" = None
    /** world height stuff */
    self.m_bSlowMove: "RwBool" = None
    /** If the target is near to the target when the movement is first started ... */
    self.m_fSlowMoveTime: "RwReal" = None
    /** slow move일 경우 누적 시간을 위해 사용 */

    # speed
    self.m_fDefaultWalkSpeed: "RwReal" = None
    self.m_fDefaultRunSpeed: "RwReal" = None
    self.m_fDefaultBackSpeed: "RwReal" = None


    # dash
    self.m_byDashState: "RwUInt8" = None
    self.m_fDashDestPosY: "RwReal" = None
    self.m_fDashLadingDist: "RwReal" = None

    # dash effect
    self.m_pDashEffect: "CNtlPLEntity" = None
    self.m_pDashLine: "CNtlPLEntity" = None
    self.m_pDashEffectSmoke: "CNtlPLEntity" = None
    self.m_fEffectSmokeTime: "RwReal" = None
    self.m_vDashEffOffset: "RwV3d" = None

    # camera
    self.m_bDashCameraEnable: "RwBool" = None

    # possible 변화 check
    self.m_fPosChangeTime: "RwReal" = None
    self.m_byPosChangeCnt: "RwUInt8" = None
    self.m_vChangeOldPos: "RwV3d" = None

    # collision
    self.m_byCollMoveImpossCnt: "RwUInt8" = None  # collision move impossible count

    # tw dead reckoning of a character moved by another client. The prediction runs from the
    # position the server gave, the actor is only shown sliding towards it.
    self.m_vPredictPos: "RwV3d" = None
    self.m_vPredictDir: "RwV3d" = None
    self.m_vGhostPos: "RwV3d" = None  #/< the same move without object collision
    self.m_fGhostTime: "RwReal" = None  #/< time the prediction is held back by object collision
    self.m_bMoveCollision: "RwBool" = None  #/< its client reported an object blocking the move
    self.m_fForcedSpeed: "RwReal" = None  #/< rate of the move speed while blocked
    self.m_vForcedDir: "RwV3d" = None

    # tw collision report of the avatar
    self.m_bCollisionSent: "RwBool" = None
    self.m_fLastCollisionRate: "RwReal" = None
    self.m_fCollisionCheckTime: "RwReal" = None

    self.m_fLocationSyncTime: "RwReal" = None
    self.m_vLocationSyncDir: "RwV3d" = None  #/< heading sent with the last position
    self.m_vLastFrameDir: "RwV3d" = None  #/< heading of the avatar the frame before
    self.m_fNoTurnTime: "RwReal" = None  #/< time the avatar has not turned
    self.m_bTurnSyncPending: "RwBool" = None  #/< a position was sent during a turn, send where it ends

    # turn of another client's character
    self.m_fYawRate: "RwReal" = None  #/< measured turn speed (radians per second)
    self.m_fYawBudget: "RwReal" = None  #/< how much more it may turn without a new heading
    self.m_fYawExtrapolateTime: "RwReal" = None  #/< time turned since the last heading
    self.m_vYawSampleDir: "RwV3d" = None  #/< heading the turn speed is measured from
    self.m_fYawSampleTime: "RwReal" = None

    # 보간 애니메이션을 위한 변수들
    self.m_bInterAnimEnd: "RwBool" = None
    self.m_fInterAnimTime: "RwReal" = None
