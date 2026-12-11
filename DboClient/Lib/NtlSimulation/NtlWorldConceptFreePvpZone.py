# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptFreePvpZone.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptFreePvpZone.cpp` (173 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlWorldConceptFreePvpZone import *  # noqa: F403 (it is fine)

# simulation
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobGroup import *  # noqa: F403 (it is fine)
from NtlSobPet import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsedTime) -> None:
    match m_iWorldState:
        case WORLD_STATE_ENTER:
            m_fStateTime += fElapsedTime

            if m_fStateTime >= 2.0:
                ChangeState(WORLD_STATE_IDLE)
        break
        case WORLD_STATE_IDLE:
            break
        case WORLD_STATE_EXIT:
            m_fStateTime += fElapsedTime
            if m_fStateTime >= 2.0:
                ChangeState(WORLD_STATE_NONE)
        break

        case _:
            break

def ChangeState(self, iState) -> None:
    CNtlWorldConceptController.ChangeState(iState)

def GetNearAttackableEnemy(self, pActor) -> "CNtlSobActor":
    if not pActor:
        return None

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        DBO_FAIL("Not exist avatar instance")
        return None

    pNearestTarget = None
    v3AvatarPos = pAvatar.GetPosition()
    fMinLength = 100.
    RwV3d v3ActorPos, v3Sub

    class eSEARCH_TYPE(IntEnum):
        SEARCH_TYPE_PLAYER = auto()
        SEARCH_TYPE_PET = auto()

        NUM_SEARCH_TYPE = auto()

    pSobGroup = None
    it: "CNtlSobGroup.MapObject.iterator" = None
    for i in range(0, NUM_SEARCH_TYPE):
        if NUM_SEARCH_TYPE <= i:
            DBO_FAIL("Invalid index : " << i)
            continue

        match i:
            case SEARCH_TYPE_PLAYER:
                pSobGroup = GetNtlSobManager().GetSobGroup(SLCLASS_PLAYER)
                break
            case SEARCH_TYPE_PET:
                pSobGroup = GetNtlSobManager().GetSobGroup(SLCLASS_PET)
                break
            case _:
                DBO_FAIL("Invalid index : " << i)
                break

        if not pSobGroup:
            continue

        for it in range(pSobGroup.GetObjects().begin(), pSobGroup.GetObjects().end()):
            pSobPlayer = None

            match i:
                case SEARCH_TYPE_PLAYER:
                    pSobPlayer = CNtlSobPlayer(it.second)
                    break
                case SEARCH_TYPE_PET:
                    pSobPet = CNtlSobPet(it.second)
                    pSobPlayer = CNtlSobPlayer(GetNtlSobManager().GetSobObject(pSobPet.GetOwnerID()))
                    if not pSobPlayer:
                        DBO_FAIL("Not exist owner player of pet of handle : " << pSobPet.GetOwnerID())

                    break
                case _:
                    DBO_FAIL("Invalid index : " << i)
                    break

            if not pSobPlayer or pSobPlayer.IsDie():
                continue

            v3ActorPos = pSobPlayer.GetPosition()
            RwV3dSubMacro(v3Sub, v3ActorPos, v3AvatarPos)
            fLength = RwV3dLength(v3Sub)

            if fLength > 50.0:
                continue

            if fLength < fMinLength:
                pTargetActor = CNtlSobActor(pSobPlayer)
                if not Logic_CanTargetted(pTargetActor) or not Logic_CanAttacked(pTargetActor):
                    continue

                if GetNtlWorldConcept().IsEnemyTargetFromAvatarActor(pAvatar, pTargetActor) == False:
                    continue


                fMinLength = fLength
                pNearestTarget = pTargetActor

    return pNearestTarget

def UpdateNames(self) -> None:
    pass  # TODO(snake): port the rest of this
