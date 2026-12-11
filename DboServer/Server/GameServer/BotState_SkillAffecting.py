# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_SkillAffecting.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotState_SkillAffecting.cpp` (239 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotState_SkillAffecting import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)
from char import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlMovement import *  # noqa: F403 (it is fine)
from StateManager import *  # noqa: F403 (it is fine)


def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CCharState(CHARSTATE_SKILL_AFFECTING, pParent)
    m_hTarget = INVALID_HOBJECT
    m_skillId = INVALID_TBLIDX
    m_dwTime = 0
    m_dwAffectingTimeRemaining = INVALID_DWORD

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    CCharState.OnEnter()

def OnExit(self) -> None:
    m_pParent.GetSkillManager().CancelCasting()  #do this or monster keep freezing forever

    if m_pSkill:
        #printf("m_dwTime: %u, m_pSkill->GetAffectingTimeRemaining(); %u \n", m_dwTime, m_pSkill->GetAffectingTimeRemaining());

        if m_pSkill.GetAffectingTimeRemaining() > 0:
            m_pSkill.OnAffectedCanceled()

    #NTL_PRINT(PRINT_APP, "LEAVE SKILL AFFECTING STATE");

    m_hTarget = INVALID_HOBJECT
    m_skillId = INVALID_TBLIDX
    m_dwTime = INVALID_DWORD
    m_pSkill = None

    CCharState.OnExit()

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    CCharState.OnUpdate(dwTickDiff, fMultiple)

    if m_pParent.GetMoveFlag() == NTL_MOVE_FLAG_DASH:
        pTarget = g_pObjectManager.GetChar(m_hTarget)
        if not pTarget or pTarget.IsInitialized() == False or pTarget.GetCurWorld() == None or pTarget.GetWorldID() != m_pParent.GetWorldID():
            #	printf("cancel 1\n");
            # cancel skill
            m_pParent.SendCharStateStanding()

            return 0

        fRange = m_pSkill.GetOriginalTableData().fUse_Range_Max

        vDestLoc = pTarget.GetCurLoc()
        vDestLoc.x -= m_pParent.GetCurDir().x * fRange
        # keep y (height)same
        vDestLoc.z -= m_pParent.GetCurDir().z * fRange

        # set dest location
        m_pParent.SetDestLoc(vDestLoc)

        #	printf("we in dash !\n");
        m_pParent.UpdateMove(dwTickDiff, fMultiple)  # update movement


        fDestRange = NtlGetDistance(m_pParent.GetCurLoc(), vDestLoc)
        if fDestRange >= fRange + NTL_MAX_DASH_DISTANCE_FOR_SKILL + DBO_DISTANCE_CHECK_TOLERANCE + DBO_DISTANCE_CHECK_TOLERANCE:  # check if we are TOO far away from target range.. then cancel
            #		printf("cancel 2. fDestRange: %f \n", fDestRange);
            # cancel skill
            m_pParent.SendCharStateStanding()

            return 0
        elif fDestRange <= fRange:  # check if reached
            #		printf("at destination\n");
            m_pSkill.SetAffectingTimeRemaining(0)  # set to 0 to avoid OnAffectedCanceled

            m_pParent.SetMoveFlag(NTL_MOVE_FLAG_INVALID)
            m_pParent.SetDestLoc(CNtlVector.ZERO)
            m_pParent.SetMoveDirection(NTL_MOVE_NONE)

            m_pSkill.OnAffected()  # here we might go faint

            # continue the m_dwTime decrease here
        else:
            return 0

    m_dwTime = UnsignedSafeDecrease<DWORD>(m_dwTime, dwTickDiff)

    if m_dwTime == 0:  #in OnAffected player could go another state
        if m_pSkill:
            m_pSkill.OnAffectingEnd()

        if m_pParent.GetCharStateID() == CHARSTATE_SKILL_AFFECTING:
            m_pParent.SendCharStateStanding()

    return 0

def OnObjectMsg(self, pObjectMsg) -> "int":
    return 0

def CanTransition(self, stateID) -> "bool":
    if m_pParent.IsPC():
        if stateID == CHARSTATE_SITTING or stateID == CHARSTATE_CAMPING or stateID == CHARSTATE_MOVING or stateID == CHARSTATE_DESTMOVE or stateID == CHARSTATE_FOLLOWING or stateID == CHARSTATE_DASH_PASSIVE or stateID == CHARSTATE_FOCUSING or stateID == CHARSTATE_CASTING or stateID == CHARSTATE_CASTING_ITEM or stateID == CHARSTATE_PRIVATESHOP or stateID == CHARSTATE_RIDEON or stateID == CHARSTATE_AIR_JUMP or stateID == CHARSTATE_AIR_DASH_ACCEL:
            return False

    return True

def CopyTo(self, pStateDetail) -> "int":
    pStateDetail.sCharStateSkillAffecting.hTarget = m_hTarget
    pStateDetail.sCharStateSkillAffecting.skillId = m_skillId

    return len(sCHARSTATE_SKILL_AFFECTING)

def CopyFrom(self, pStateDetail) -> None:
    m_hTarget = pStateDetail.sCharStateSkillAffecting.hTarget
    m_skillId = pStateDetail.sCharStateSkillAffecting.skillId

    m_pSkill = m_pParent.GetSkillManager().FindSkill(m_skillId)
    if m_pSkill:
        pCharInfo = m_pParent.GetAniTbldat().GetAnim(0, m_pSkill.GetOriginalTableData().wAction_Animation_Index)
        if pCharInfo == None:
            ERR_LOG(LOG_SYSTEM, "Animation: %u could not be found", m_pSkill.GetOriginalTableData().wAction_Animation_Index)
            m_dwAffectingTimeRemaining = 1000
            m_dwTime = 1000
            m_pSkill.SetAffectingTimeRemaining(m_dwAffectingTimeRemaining)
            return

        fAniSpeedModifier = m_pParent.GetCharAtt().GetSkillAnimationSpeedModifier() / 100.
        fAniSpeed = fAniSpeedModifier / (m_pSkill.GetOriginalTableData().dwAnimation_Time / 1000.)
        fAnimationDuration = m_pParent.GetAniTbldat().GetSkillAnimationLength(m_pSkill.GetOriginalTableData().wAction_Animation_Index)

        fFirstHitTick = pCharInfo.aHitTime[0] * 1000.
        #DWORD dwLastHitTick = (pCharInfo->byHitCount > 1) ? DWORD(pCharInfo->aHitTime[pCharInfo->byHitCount - 1] * 1000.f) : fFirstHitTick;

        dwSkillCancelTime = m_pParent.GetAniTbldat().GetSkillAnimationSkillCancelTime(m_pSkill.GetOriginalTableData().wAction_Animation_Index)

        m_dwAffectingTimeRemaining = 0

        #	if (dwSkillCancelTime > 0)
        if True:  # scoped block (python does not have those, so here is an if)
            #	m_dwTime = DWORD((float)dwSkillCancelTime * (100.f / m_pParent->GetCharAtt()->GetSkillAnimationSpeedModifier()));
            m_dwAffectingTimeRemaining = DWORD(fFirstHitTick / fAniSpeed)
        #else
        #	m_dwTime = DWORD((float)dwLastHitTick * (100.f / m_pParent->GetCharAtt()->GetSkillAnimationSpeedModifier()));

        m_dwTime = DWORD(fAnimationDuration / fAniSpeed)

        #printf("m_dwTime %u, m_dwAffectingTimeRemaining %u, fFirstHitTick %f, dwSkillCancelTime %u, fAnimationDuration %f, fAniSpeedModifier %f, fAniSpeed %f \n",
        #	m_dwTime, m_dwAffectingTimeRemaining, fFirstHitTick, dwSkillCancelTime, fAnimationDuration, fAniSpeedModifier, fAniSpeed);

        if BIT_FLAG_TEST(m_pSkill.GetOriginalTableData().dwFunction_Bit_Flag, SKILL_FUNCTION_FLAG_IGNORE_AFFECT_TIME):
            m_dwAffectingTimeRemaining = 0
        #else if (m_pSkill->GetEffectCode(0) == ACTIVE_WARP_STUN || m_pSkill->GetEffectCode(1) == ACTIVE_WARP_STUN)
        #{
        #	m_dwAffectingTimeRemaining = DWORD((float)dwLastHitTick * (100.f / m_pParent->GetCharAtt()->GetSkillAnimationSpeedModifier()));
        #}
        #else if (Dbo_IsSystemEffectForBodyCurse(m_pSkill->GetEffectCode(0)) || Dbo_IsSystemEffectForBodyCurse(m_pSkill->GetEffectCode(1))) //if it is a skill like kidney shot which stun target, then it is applied right after usage.
        #{
        #	m_dwAffectingTimeRemaining = 0;
        #}

        if m_dwAffectingTimeRemaining > m_dwTime:
            m_dwTime = m_dwAffectingTimeRemaining

        #NTL_PRINT(PRINT_APP,"m_dwTime %u, m_dwAffectingTimeRemaining %u byHitCount %u, aHitTime %f, dwSkillCancelTime %u, dwFirstHitTick %u, dwLastHitTick %u, byKnockDownCount %u, fDurationTime %f",
        #m_dwTime, m_dwAffectingTimeRemaining, pCharInfo->byHitCount, pCharInfo->aHitTime[pCharInfo->byHitCount - 1], dwSkillCancelTime, dwFirstHitTick, dwLastHitTick, pCharInfo->byKnockDownCount, pCharInfo->fDurationTime);

        if m_pSkill.GetOriginalTableData().bDash_Able:  # if dash skill, we apply effect when hit target
            m_dwAffectingTimeRemaining = INVALID_DWORD

        m_pSkill.SetAffectingTimeRemaining(m_dwAffectingTimeRemaining)

        if m_dwAffectingTimeRemaining == 0:
            m_pSkill.OnAffected()
