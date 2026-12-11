# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMUtil.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMUtil.cpp` (179 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlFSMUtil import *  # noqa: F403 (it is fine)

# shared
from NtlMovement import *  # noqa: F403 (it is fine)

#
from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlFSMStateBase import *  # noqa: F403 (it is fine)
from NtlFSMCharActAgent import *  # noqa: F403 (it is fine)
from NtlFSMLayer import *  # noqa: F403 (it is fine)
from NtlBehaviorBase import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)

# 이동이 가능한 상태인가?
def FSMUtil_CanMoveState(pStateBase) -> "RwBool":
    if pStateBase.GetFlags() & NTL_FSMSF_NOT_MOVE:
        return False

    return True

# 공격이 가능한 상태인가?
def FSMUtil_CanAttackState(pStateBase) -> "RwBool":
    if pStateBase.GetFlags() & NTL_FSMSF_NOT_ATTACK_CAN:
        return False

    return True

# 공격을 받을 수 있는 상태인가?
def FSMUtil_CanHurtState(pStateBase) -> "RwBool":
    if pStateBase.GetFlags() & NTL_FSMSF_NOT_HURT_CAN:
        return False

    return True

def FSMUtil_CanSkillUse(pStateBase) -> "RwBool":
    if pStateBase.GetFlags() & NTL_FSMSF_NOT_SKILLUSE:
        return False

    return True

def FSMUtil_IsIdle(pStateBase) -> "RwBool":
    if pStateBase == None:
        return True

    if pStateBase.GetStateId() == NTL_FSMSID_IDLE:
        return True

    return False

def FSMUtil_IsMove(pStateBase) -> "RwBool":
    if pStateBase == None:
        return True

    uiStateId = pStateBase.GetStateId()

    if uiStateId == NTL_FSMSID_MOVE or uiStateId == NTL_FSMSID_SWIMMING or uiStateId == NTL_FSMSID_JUMP or uiStateId == NTL_FSMSID_AIR_JUMP or uiStateId == NTL_FSMSID_DASH:
        return True

    return False

def FSMUtil_IsPrivateShopping(pStateBase) -> "RwBool":
    if pStateBase == None:
        return False

    if pStateBase.GetStateId() == NTL_FSMSID_PRIVATESHOP:
        return True

    return False

def FSMUtil_IsCharging(pStateBase) -> "RwBool":
    if pStateBase == None:
        return False

    if pStateBase.GetStateId() == NTL_FSMSID_CHARGING:
        return True

    return False

def FSMUtil_IsTeleporting(pStateBase) -> "RwBool":
    if pStateBase == None:
        return False

    if pStateBase.GetStateId() == NTL_FSMSID_TELEPORT:
        return True

    return False

def FSMUtil_IsOnBus(pStateBase) -> "RwBool":
    if pStateBase == None:
        return False

    return pStateBase.GetStateId() == NTL_FSMSID_ONBUS

def FSMUtil_IsOnVehicle(pStateBase) -> "RwBool":
    if pStateBase == None:
        return False

    return pStateBase.GetStateId() == NTL_FSMSID_ONVEHICLE

def FSMUtil_IsStandingAdjustMoveClass(pActor) -> "RwBool":
    uiClassID = pActor.GetClassID()
    if uiClassID == SLCLASS_MONSTER or uiClassID == SLCLASS_PLAYER:
        return True

    return False

def FSMUtil_BattleAdjustMove(pActor, bAvatar) -> None:
    # most states only adjust the characters moved by other clients
    if not pActor or (not bAvatar and pActor.GetClassID() == SLCLASS_AVATAR):
        return

    pFSMLayer = pActor.GetFSMLayer()
    pBattleAdjustMove = pFSMLayer ? pFSMLayer.GetBattleAdjustMove() : None
    if pBattleAdjustMove:
        pBattleAdjustMove.Enter()

def FSMUtil_StandingAdjustMove(pStateBase, pActor) -> "RwBool":
    pCharActAgent = CNtlFSMCharActAgent(pStateBase.GetFSMAgent())
    vServerPos = pCharActAgent.GetServerPosition()
    vServerDir = pCharActAgent.GetServerDirection()
    vPos = pActor.GetPosition()

    vSub: "RwV3d" = None
    RwV3dSubMacro(vSub, vPos, vServerPos)
    vSub.y = 0.0

    fLen = RwV3dLength(vSub)

    if fLen > 0.6:
        pBeData = CNtlBeCharData(pActor.GetBehaviorData())
        pMoveStuff = pBeData.GetMoveStuff()
        pMoveStuff.Reset()

        pMoveStuff.byForm = NTL_MOVEFORM_GROUND
        pMoveStuff.byFormFlag = NTL_MOVE_FLAG_RUN
        pMoveStuff.byType = NTL_MOVETARGET_LOC

        RwV3dAssignMacro(pMoveStuff.vCurrLoc, vPos)
        RwV3dAssignMacro(pMoveStuff.vDest, vServerPos)

        pCtrlStuff = pBeData.GetCtrlStuff()
        pCtrlStuff.hTargetSerialId = INVALID_SERIAL_ID

        return True

    return False
