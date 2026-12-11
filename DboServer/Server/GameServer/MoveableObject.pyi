# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/MoveableObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/MoveableObject.h` (103 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_MOVEABLE_OBJECT_H__  (preprocessor? i barely know her)
__INC_DBOG_MOVEABLE_OBJECT_H__ = True

from SpawnObject import *  # noqa: F403 (it is fine)
from NtlMovement import *  # noqa: F403 (it is fine)

#====================================================================
#  CMovableObject
#  class for every object which can move
#====================================================================
class CMoveableObject(CSpawnObject):

    # public:  (we are all consenting adults here)
    def __init__(self, eObjType): ...
    def __del__(self): ...


    def Create(self) -> "bool": ...
    def Destroy(self) -> None: ...

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def UpdateMove(self, dwTickDiff, fMultiple) -> None: ...
    def UpdateFollow(self, dwTickDiff, fMultiple) -> "bool": ...

    def GetCurSpeed(self) -> "float":
        return NTL_DEFAULT_MOVEMENT_SPEED
    def GetWalkingSpeed(self) -> "float":
        return NTL_DEFAULT_MOVEMENT_SPEED
    def GetRunSpeed(self) -> "float":
        return NTL_DEFAULT_MOVEMENT_SPEED

    def TickProcess(self, dwTickDiff, fMultiple) -> None: ...

    def GetDestLoc(self) -> "CNtlVector":
        return m_vDestLoc
    def SetDestLoc(self, rLoc) -> None:
        m_vDestLoc.operator=(rLoc)
    def SetDestLoc(self, rLoc) -> None:
        m_vDestLoc.CopyFrom(rLoc)

    def SetMoveDirection(self, byMoveDirection) -> "bool": ...
    def GetMoveDirection(self) -> "BYTE":
        return self.m_byMoveDirection
    def SetMoveFlag(self, byFlag) -> None:
        self.m_byMoveFlag = byFlag
    def GetMoveFlag(self) -> "BYTE":
        return self.m_byMoveFlag

    def SetCollision(self, bFlag) -> None:
        m_bIsCollision = bFlag
    def GetCollision(self) -> "bool":
        return m_bIsCollision

    def SetHaveSecondDestLoc(self, bHave) -> None:
        m_bHaveSecondDestLoc = bHave
    def GetHaveSecondDestLoc(self) -> "bool":
        return m_bHaveSecondDestLoc

    def GetDestLocCount(self) -> "BYTE": ...

    def GetSecondDestLoc(self) -> "CNtlVector":
        return m_vSecondDestLoc
    def SetSecondDestLoc(self, rLoc) -> None:
        m_vSecondDestLoc.CopyFrom(rLoc)

    def SetMultipleDestLoc(self, byDestLocCount, pavDestLoc) -> "bool": ...

    def IsMoveComplete(self) -> "bool": ...

    def GetFollowTarget(self) -> "HOBJECT":
        return m_hFollowTarget
    def SetFollowTarget(self, hTarget) -> None: ...

    def GetFollowDistance(self) -> "float":
        return m_fFollowDistance
    def SetFollowDistance(self, fFollowDistance) -> None: ...

    def GetFollowMoveReason(self) -> "BYTE":
        return m_byFollowMoveReason
    def SetFollowMoveReason(self, byReason) -> None:
        m_byFollowMoveReason = byReason

    def IsPassiveDashComplete(self) -> "bool": ...

    def JumpStart(self, rvCurDir) -> "bool": ...
    def JumpEnd(self) -> "bool": ...
    def SetJumpHeading(self, rDir) -> None:
        m_vJumpHeading.operator=(rDir)
    def GetJumpHeading(self) -> "CNtlVector":
        return m_vJumpHeading

    def PredictMovement(self, dwTickDiff, rvNewDir, rvNewLoc, rvNewDestLoc, rlistConsumedDestLoc, rfActualSpeed) -> "bool": ...

    def CalculateJumpDir(self, pvNewCurDir, pvJumpHeading) -> "bool": ...  # to do

    def ConsumeDestLoc(self, rlistConsumedDestLoc) -> "bool": ...

    def AdjustCurSpeed(self, fActualSpeed, fTurningSpeedRatio) -> None: ...


    # private:  (we are all consenting adults here)

    self.m_vDestLoc: "CNtlVector" = None
    self.m_vSecondDestLoc: "CNtlVector" = None
    self.m_bHaveSecondDestLoc: "bool" = None
    self.m_listRemainingDestLoc: "list" = None
    self.m_vDestTurningDir: "CNtlVector" = None
    self.m_vJumpHeading: "CNtlVector" = None
    self.m_byMoveDirection: "BYTE" = None
    self.m_byMoveFlag: "BYTE" = None
    self.m_hFollowTarget: "HOBJECT" = None
    self.m_fFollowDistance: "float" = None
    self.m_byFollowMoveReason: "BYTE" = None

    self.m_bIsCollision: "bool" = None


# #endif
