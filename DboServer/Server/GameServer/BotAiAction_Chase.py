# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_Chase.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_Chase.cpp` (462 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_Chase import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)


def __init__(self, pBot, AttackType, fSkillAttackRange):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_CHASE, "BOTCONTROL_ACTION_CHASE")
    m_dwElapsedTimeSincedNextMovementApplied = 0
    m_AttackType = AttackType
    m_fSkillAttackRange = fSkillAttackRange
    m_bIsPathFindingUsed = False
    m_fBreakupStartPos = 0.0
    m_bIsBreakup = False


def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    m_fBreakupStartPos = GetBot().GetTbldat().fRun_Speed

def OnContinue(self) -> None:
    m_status = COMPLETED

def OnPause(self) -> None:
    m_status = COMPLETED

def OnExit(self) -> None:
    if not m_bIsBreakup:
        GetBot().SendCharStateStanding()

    if m_bIsPathFindingUsed:
        GetBot().GetPathFinder().Reset()

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    m_dwElapsedTimeSincedNextMovementApplied = UnsignedSafeIncrease<DWORD>(m_dwElapsedTimeSincedNextMovementApplied, dwTickDiff)

    if not GetBot().IsMoveAble():  #not sure
        m_status = COMPLETED
        return m_status

    if not GetBot().IsChaseAble():  #not sure
        m_status = COMPLETED
        return m_status

    pTarget = g_pObjectManager.GetChar(GetBot().GetTargetHandle())
    if not pTarget:
        m_status = COMPLETED
        return m_status

    bIsChasingCheatingTarget = GetBot().IsChasingCheatingTarget()

    if m_AttackType == CBotAiAction_Chase.ATTACKTYPE_SKILL:
        if bIsChasingCheatingTarget:
            if GetBot().IsInRange(GetBot().GetCheatingTargetCollisionLoc(), m_fSkillAttackRange * 70.0 / 100.0):
                m_status = COMPLETED
                return m_status
        else:
            bCanSeeOnLineOfSight = False
            bKnowCanSeeOnLineOfSight = False

            if GetBot().ConsiderRange(m_fSkillAttackRange, 30.0 / 100.0):
                if not bKnowCanSeeOnLineOfSight:
                    bCanSeeOnLineOfSight = GetBot().CanSeeOnLineOfSight(pTarget)
                    bKnowCanSeeOnLineOfSight = True

                if bCanSeeOnLineOfSight:
                    m_status = COMPLETED
                    return m_status

            if GetBot().ConsiderRange(m_fSkillAttackRange, m_fBreakupStartPos):
                if not bKnowCanSeeOnLineOfSight:
                    bCanSeeOnLineOfSight = GetBot().CanSeeOnLineOfSight(pTarget)
                    bKnowCanSeeOnLineOfSight = True

                if bCanSeeOnLineOfSight:
                    pass  # TODO(snake): port the rest of this
                    #	BreakupSkill(pTarget);		//disable because this dont work correctly
                    #	if (m_bIsBreakup == true)
                    #		return m_status;

        if not Following(pTarget):
            return m_status
    else:
        if bIsChasingCheatingTarget:
            if GetBot().IsInRange(GetBot().GetCheatingTargetCollisionLoc(), GetBot().GetAttackRange(pTarget) * 70.0 / 100.0):
                m_status = COMPLETED
                return m_status
        else:
            bCanSeeOnLineOfSight = False
            bKnowCanSeeOnLineOfSight = False

            if GetBot().ConsiderAttackRange(0.0):
                if not bKnowCanSeeOnLineOfSight:
                    bCanSeeOnLineOfSight = GetBot().CanSeeOnLineOfSight(pTarget)
                    bKnowCanSeeOnLineOfSight = True

                if bCanSeeOnLineOfSight:
                    GetBot().SendCharStateStanding()
                    m_status = COMPLETED
                    return m_status

            if GetBot().ConsiderAttackRange(m_fBreakupStartPos):
                if not bKnowCanSeeOnLineOfSight:
                    bCanSeeOnLineOfSight = GetBot().CanSeeOnLineOfSight(pTarget)
                    bKnowCanSeeOnLineOfSight = True

                if bCanSeeOnLineOfSight:
                    pass  # TODO(snake): port the rest of this
                    #	BreakupAttack(pTarget);		//disable because this dont work correctly
                    #	if (m_bIsBreakup)
                    #		return m_status;

        if not Following(pTarget):
            return m_status

    return m_status


def BreakupAttack(self, pTarget) -> "bool":
    nHaterCount = pTarget.GetMeHaterManager().GetContainerMeHater().GetMeHaterCount()
    #printf("BreakupAttack \n");
    if GetBot().CCharacterObject.GetAttackRange() > 2.0:
        if IsBreakupAIRun_GreatDistance():
            m_bIsBreakup = BreakupAttack_GreatDistance(nHaterCount)
            return m_bIsBreakup
        else:
            m_bIsBreakup = False
            return True
    elif IsBreakupAIRun_ShortDistance():
        m_bIsBreakup = BreakupAttack_ShortDistance(nHaterCount)
        return m_bIsBreakup
    else:
        m_bIsBreakup = False
        return True

    return False

def BreakupAttack_ShortDistance(self, byBotCount) -> "bool":
    pTarget = g_pObjectManager.GetChar(GetBot().GetTargetHandle())
    if pTarget:
        pTarget.GetBotBreakUp().AddNavMove(GetBot(), GetBot().GetAttackRange(pTarget), byBotCount, CBotBreakUp.BREAKUP_MOVETYPE_CHASE)

    return False

def BreakupAttack_GreatDistance(self, byBotCount) -> "bool":
    pTarget = g_pObjectManager.GetChar(GetBot().GetTargetHandle())
    if pTarget:
        pTarget.GetBotBreakUp().AddNavMove(GetBot(), GetBot().GetAttackRange(pTarget), byBotCount, CBotBreakUp.BREAKUP_MOVETYPE_CHASE)

    return False


def BreakupSkill(self, pTarget) -> "bool":
    nHaterCount = pTarget.GetMeHaterManager().GetContainerMeHater().GetMeHaterCount()

    if m_fSkillAttackRange > 2.0:
        if IsBreakupAIRun_GreatDistance():
            m_bIsBreakup = BreakupSkill_GreatDistance(nHaterCount)
            return m_bIsBreakup
        else:
            m_bIsBreakup = 0
            return True
    elif IsBreakupAIRun_ShortDistance():
        m_bIsBreakup = BreakupSkill_ShortDistance(nHaterCount)
        return m_bIsBreakup
    else:
        m_bIsBreakup = 0
        return True

    return False

def BreakupSkill_ShortDistance(self, byBotCount) -> "bool":
    pTarget = g_pObjectManager.GetChar(GetBot().GetTargetHandle())
    if pTarget:
        pTarget.GetBotBreakUp().AddNavMove(GetBot(), GetBot().GetTargetAndMeBodySizeRange(pTarget) + m_fSkillAttackRange, byBotCount, CBotBreakUp.BREAKUP_MOVETYPE_CHASE)

    return False

def BreakupSkill_GreatDistance(self, byBotCount) -> "bool":
    pTarget = g_pObjectManager.GetChar(GetBot().GetTargetHandle())
    if pTarget:
        pTarget.GetBotBreakUp().AddNavMove(GetBot(), m_fSkillAttackRange, byBotCount, CBotBreakUp.BREAKUP_MOVETYPE_CHASE)

    return False


def IsBreakupAIRun_ShortDistance(self) -> "bool":
    pTarget = g_pObjectManager.GetChar(GetBot().GetTargetHandle())
    if pTarget:
        @dataclass  # was a struct
        class sFOREACH:
            self.pMe: "CNpc" = None
            self.pTarget: "CCharacter" = None
            self.byCount: "BYTE" = None

            def __operator___(self, value) -> None:
                pAssociate = g_pObjectManager.GetChar(value.first)
                if pAssociate:
                    if pAssociate.GetID() != pMe.GetID():
                        if pAssociate.CCharacterObject.GetAttackRange() > 2.0:
                            if pTarget.IsInRange(pAssociate, pAssociate.GetAttackRange(pTarget)):
                                byCount += 1
                        else:
                            byCount += 1

        sForEach: "sFOREACH" = None
        sForEach.pMe = GetBot()
        sForEach.pTarget = pTarget
        sForEach.byCount = 0

        pTarget.GetMeHaterManager().GetContainerMeHater().ForEachCondition(sForEach)
        #printf("sForEach.byCount %u \n", sForEach.byCount);
        return sForEach.byCount > 0

    return False

def IsBreakupAIRun_GreatDistance(self) -> "bool":
    pTarget = g_pObjectManager.GetChar(GetBot().GetTargetHandle())
    if pTarget:
        @dataclass  # was a struct
        class sFOREACH:
            self.pMe: "CNpc" = None
            self.byCount: "BYTE" = None

            def __operator___(self, value) -> None:
                pAssociate = g_pObjectManager.GetChar(value.first)
                if pAssociate:
                    if pAssociate.GetID() != pMe.GetID():
                        if pAssociate.CCharacterObject.GetAttackRange() > 2.0:
                            byCount += 1

        sForEach: "sFOREACH" = None
        sForEach.pMe = GetBot()
        sForEach.byCount = 0

        pTarget.GetMeHaterManager().GetContainerMeHater().ForEachCondition(sForEach)

        #	printf("IsBreakupAIRun_GreatDistance: byCount %u \n", sForEach.byCount);

        return sForEach.byCount > 0

    return False

def Following(self, pTarget) -> "bool":
    bNeedToConsiderNextMovement = False

    if GetBot().IsBotStateMovingMode():
        if m_bIsPathFindingUsed:
            if GetBot().CONSIDERING_NEXT_MOVEMENT_INTERVAL_IN_MILLISECS <= m_dwElapsedTimeSincedNextMovementApplied:
                bNeedToConsiderNextMovement = True
        else:
            bNeedToConsiderNextMovement = True
    else:
        bNeedToConsiderNextMovement = True

    if bNeedToConsiderNextMovement == False:
        return True

    bIsChasingCheatingTarget = GetBot().IsChasingCheatingTarget()

    avDestLoc = [None] * DBO_MAX_NEXT_DEST_LOC_COUNT  # was sVECTOR3[DBO_MAX_NEXT_DEST_LOC_COUNT]

    if bIsChasingCheatingTarget:
        #GetBot()->SendRunFlagIfNeeded(true);
        GetBot().GetCheatingTargetCollisionLoc().CopyTo(avDestLoc[0])
        GetBot().SendCharStateDestMove(False, CNtlVector.INVALID_XZ, -1, 1, avDestLoc, True)
        m_dwElapsedTimeSincedNextMovementApplied = 0
        return True

    nPathFindingResult = 0
    nextStateId = GetBot().ConsiderPathMovement(pTarget, nPathFindingResult)

    if nextStateId == CHARSTATE_STANDING:
        GetBot().SendCharStateStanding()
        m_bIsPathFindingUsed = False
        m_dwElapsedTimeSincedNextMovementApplied = 0
        return True
    elif nextStateId == CHARSTATE_DESTMOVE:
        if nPathFindingResult == 1:
            pass  # TODO(snake): port the rest of this
            #CBotNpc::SendRunFlagIfNeeded(v13, 1);
        else:
            if nPathFindingResult != 2:
                return False

            byNextLocCount = GetBot().GetPathFinder().GetAllNextNavLoc(avDestLoc)
            #CBotNpc::SendRunFlagIfNeeded(v16, 1);
            GetBot().SendCharStateDestMove(False, CNtlVector.INVALID_XZ, -1, byNextLocCount, avDestLoc, True)

        m_bIsPathFindingUsed = True
        m_dwElapsedTimeSincedNextMovementApplied = 0
        return True
    elif nextStateId == CHARSTATE_FOLLOWING:
        if GetBot().GetCharStateID() != CHARSTATE_FOLLOWING:
            fTmpAttackRange = m_fSkillAttackRange
            followtype = DBO_MOVE_FOLLOW_SKILL_ATTACK
            if m_AttackType == ATTACKTYPE_ATTACK:
                fTmpAttackRange = GetBot().GetAttackFollowRange()
                followtype = DBO_MOVE_FOLLOW_AUTO_ATTACK

            pTarget.GetCurLoc().CopyTo(avDestLoc[0])

            GetBot().SendCharStateFollowing(GetBot().GetTargetHandle(), fTmpAttackRange, followtype, avDestLoc[0], True)
            m_bIsBreakup = False

        m_bIsPathFindingUsed = False
        m_dwElapsedTimeSincedNextMovementApplied = 0
        return True

    ERR_LOG(LOG_BOTAI, "fail : nextStateId has an invalid value., nextStateId = %d", nextStateId)

    return False
