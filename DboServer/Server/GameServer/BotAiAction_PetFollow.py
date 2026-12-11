# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_PetFollow.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_PetFollow.cpp` (138 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_PetFollow import *  # noqa: F403 (it is fine)
from SummonPet import *  # noqa: F403 (it is fine)


def __init__(self, pBot, hTarget, vDestLoc):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_PET_FOLLOW, "BOTCONTROL_ACTION_PET_FOLLOW")
    m_hTarget = hTarget
    m_vDestLoc.operator=(vDestLoc)
    m_dwElapsedTimeSincedNextMovementApplied = 0
    m_bIsPathFindingUsed = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def OnEnter(self) -> None:
    if CCharacter* pChar = g_pObjectManager.GetChar(m_hTarget):
        pass  # TODO(snake): port the rest of this
        # GetBot()->SendRunFlagIfNeeded(false);

def OnExit(self) -> None:
    GetBot().SendCharStateStanding()

    if m_bIsPathFindingUsed:
        GetBot().GetPathFinder().Reset()

    GetBot().SetActionStatusFlag(BOT_ACTIONSTATUS_PET_FOLLOW, False)

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    m_dwElapsedTimeSincedNextMovementApplied = UnsignedSafeIncrease<DWORD>(m_dwElapsedTimeSincedNextMovementApplied, dwTickDiff)

    if UpdateSubControlList(dwTickDiff, fMultiple) == CHANGED:
        m_status = INACTIVATED
        return m_status

    pTarget = g_pObjectManager.GetChar(m_hTarget)
    if pTarget == None or pTarget.IsInitialized() == False:
        m_status = COMPLETED
        return m_status

    if CNpc.CONSIDERING_NEXT_MOVEMENT_INTERVAL_IN_MILLISECS > m_dwElapsedTimeSincedNextMovementApplied or pTarget.GetCurWorld() == None:
        return m_status

    if GetBot().IsInRange(pTarget, CSummonPet.FOLLOW_END_DISTANCE_IN_METERS):
        m_status = COMPLETED
        return m_status

    nPathFindingResult = 0
    nextStateId = GetBot().ConsiderPathMovement(pTarget, nPathFindingResult)

    if nextStateId == CHARSTATE_STANDING:
        if nPathFindingResult:
            GetBot().SendCharStateStanding()
        else:
            rvNewDir: "CNtlVector" = None
            rvNewLoc: "CNtlVector" = None
            rvNewDestLoc: "CNtlVector" = None
            rfActualSpeed = 0.0
            rlistConsumedDestLoc: "list" = None

            pTarget.PredictMovement(CNpc.CONSIDERING_NEXT_MOVEMENT_INTERVAL_IN_MILLISECS, rvNewDir, rvNewLoc, rvNewDestLoc, rlistConsumedDestLoc, rfActualSpeed)

            destLoc: "sVECTOR3" = None
            rvNewLoc.CopyTo(destLoc)
            GetBot().SendCharStateDestMove(False, CNtlVector.INVALID_XZ, -1, 1, destLoc, True)

        m_bIsPathFindingUsed = False
        m_dwElapsedTimeSincedNextMovementApplied = 0
        return m_status
    elif nextStateId == CHARSTATE_DESTMOVE:
        if nPathFindingResult == 1:
            pass  # TODO(snake): port the rest of this
            #CBotNpc::SendRunFlagIfNeeded(v14, 1);
        else:
            if nPathFindingResult != 2:
                m_status = FAILED
                return m_status

            avDestLoc = [None] * DBO_MAX_NEXT_DEST_LOC_COUNT  # was sVECTOR3[DBO_MAX_NEXT_DEST_LOC_COUNT]
            byNextLocCount = GetBot().GetPathFinder().GetAllNextNavLoc(avDestLoc)

            GetBot().SendCharStateDestMove(False, CNtlVector.INVALID_XZ, -1, byNextLocCount, avDestLoc, True)

        m_bIsPathFindingUsed = True

        m_dwElapsedTimeSincedNextMovementApplied = 0
        return m_status
    elif nextStateId == CHARSTATE_FOLLOWING:
        if GetBot().GetCharStateID() != CHARSTATE_FOLLOWING:
            destLoc: "sVECTOR3" = None
            pTarget.GetCurLoc().CopyTo(destLoc)
            GetBot().SendCharStateFollowing(pTarget.GetID(), CSummonPet.FOLLOW_END_DISTANCE_IN_METERS, DBO_MOVE_FOLLOW_FRIENDLY, destLoc, True)

        m_bIsPathFindingUsed = False
        m_dwElapsedTimeSincedNextMovementApplied = 0
        return m_status


    return m_status
