# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiState_Fight.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiState_Fight.cpp` (409 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiState_Fight import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)
from char import *  # noqa: F403 (it is fine)

from BotAiCondition_Timid import *  # noqa: F403 (it is fine)
from BotAiCondition_OutOfNest import *  # noqa: F403 (it is fine)
from BotAiCondition_PetFollow_Teleport import *  # noqa: F403 (it is fine)
from BotAiCondition_Follow_Teleport import *  # noqa: F403 (it is fine)
from ApplyAiFunc import *  # noqa: F403 (it is fine)
from BotAiCondition_Speech import *  # noqa: F403 (it is fine)
from BotAiAction_Look import *  # noqa: F403 (it is fine)
from BotAiCondition_SkillUse import *  # noqa: F403 (it is fine)
from BotAiCondition_RangedAttack import *  # noqa: F403 (it is fine)
from BotAiCondition_Terror import *  # noqa: F403 (it is fine)
from PlayScriptManager import *  # noqa: F403 (it is fine)
from BotAiCondition_BSCondition import *  # noqa: F403 (it is fine)
from SPSNodeCondition_RegisterBattleScene import *  # noqa: F403 (it is fine)
from BotAiAction_Attack import *  # noqa: F403 (it is fine)
from BotAiAction_Chase import *  # noqa: F403 (it is fine)
from BotAiCondition_Confusion import *  # noqa: F403 (it is fine)


def __init__(self, pBot, hTarget):
    super().__init__()  # was a C++ initializer list: CBotAiState(pBot, BOTCONTROL_FIGHT, "BOTCONTROL_FIGHT"),
    m_cFirstProcList(pBot)
    m_hTarget = hTarget
    m_hCompulsionTarget = INVALID_HOBJECT
    m_dwTime = 0
    m_dwDelayTime = 0
    m_bIsOnlySkill = False

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    #	printf("CBotAiState_Fight::OnEnter() \n");

    if m_hTarget != INVALID_HOBJECT:
        pTarget = g_pObjectManager.GetChar(m_hTarget)
        if pTarget and pTarget.IsInitialized():
            if GetBot().HasAIFunction(AI_FUNC_FLAG_TIMID):
                pCondTimid = CBotAiCondition_Timid(GetBot())
                if not AddSubControlList(pCondTimid, False):
                    m_status = FAILED
                    return

            if GetBot().GetOnlyOneSkillUse() != INVALID_TBLIDX or GetBot().HasAIFunction(AI_FUNC_FLAG_ONLYSKILL):
                m_bIsOnlySkill = True

            if GetBot().IsNPC() or GetBot().IsMonster():
                pCondOutOfNest = CBotAiCondition_OutOfNest(GetBot())
                if not AddSubControlList(pCondOutOfNest, False):
                    m_status = FAILED
                    return

            if not GetBot().IsNPC() and not GetBot().IsMonster():
                if GetBot().IsSummonPet():
                    pCondPetFollowTeleport = CBotAiCondition_PetFollow_Teleport(GetBot())
                    if not AddSubControlList(pCondPetFollowTeleport, False):
                        m_status = FAILED
                        return
            else:
                pParty = GetBot().GetNpcParty()
                if pParty:
                    pCondFollowTeleport = CBotAiCondition_Follow_Teleport(GetBot(), pParty)
                    if not AddSubControlList(pCondFollowTeleport, False):
                        m_status = FAILED
                        return

            if ApplyAiFunc_FleeType(GetBot(), self):
                sSpeechGroup = GetBot().GetSpeechGroup()
                if not sSpeechGroup or sSpeechGroup.HasSpeechData(NPC_SPEECH_TYPE_FIGHTING) == False or AddSubControlList(CBotAiCondition_Speech(GetBot(), NPC_SPEECH_TYPE_FIGHTING, 10000, False, True), False):
                    if not GetBot().IsNPC() and not GetBot().IsMonster() or GetBot().HasAIFunction(AI_FUNC_FLAG_OFFENSIVE) != True and GetBot().HasAIFunction(AI_FUNC_FLAG_SMART_OFFENSIVE) != True or AddSubControlQueue(CBotAiAction_Look(GetBot(), m_hTarget, 1000), True):
                        pSkillManager = GetBot().GetSkillManager()
                        if pSkillManager.IsSkill() == False or AddSubControlList(CBotAiCondition_SkillUse(GetBot()), False):
                            if ApplyAiFunc_HelpType(GetBot(), self):
                                if not GetBot().IsNPC() and not GetBot().IsMonster() or GetBot().GetTbldat() == None or GetBot().CCharacterObject.GetAttackRange() <= 2.0 or AddSubControlList(CBotAiCondition_RangedAttack(GetBot()), False):
                                    pTerror = CBotAiCondition_Terror(GetBot())
                                    if AddSubControlList(pTerror, False):
                                        pConfusion = CBotAiCondition_Confusion(GetBot())
                                        if AddSubControlList(pConfusion, False):
                                            GetBot().ChangeTarget(m_hTarget)

                                            if not m_bIsOnlySkill:
                                                CNtlVector vDestDir(pTarget.GetCurLoc().operator-(GetBot().GetCurLoc()))
                                                vDestDir.y = 0.0
                                                if vDestDir.SafeNormalize():
                                                    GetBot().SetCurDir(vDestDir)

                                                GetBot().SendCharStateStanding()

                                                if not GetBot().HasAIFunction(AI_FUNC_FLAG_TIMID):
                                                    GetBot().ChangeFightMode(True)

                                            if GetBot().GetBattleScript() != INVALID_TBLIDX and GetBot().GetBattleScriptScene() != INVALID_DWORD:
                                                while True:  # was: for(CSPSNodeCondition_RegisterBattleScene* j = g_pPlayScriptManager->GetFirstRegBattleScene(GetBot()->GetBattleScript(), GetBot()->GetBattleScriptScene()); j; j = g_pPlayScriptManager->GetNextRegBattleScene(j))  TODO(snake): figure out what this loop does
                                                    pCondBS = CBotAiCondition_BSCondition(GetBot())
                                                    pCondBS.SetScript(GetBot().GetBattleScript(), j.GetNodeIndex(), j.GetLoopCount())  #not sure about loopcount

                                                    if not AddSubControlList(pCondBS, False):
                                                        SAFE_DELETE(pCondBS)
                                                        m_status = FAILED
                                                        return

                                            if AttachAIS_State(GetBot(), self, AIS_NODE_STATE_FIGHT):
                                                GetBot().SetActionStatusFlag(BOT_ACTIONSTATUS_DOING_BATTLE, True)
                                            else:
                                                m_status = FAILED
                                        else:
                                            m_status = FAILED
                                    else:
                                        m_status = FAILED
                                else:
                                    m_status = FAILED
                            else:
                                m_status = FAILED
                        else:
                            m_status = FAILED
                    else:
                        m_status = FAILED
                else:
                    m_status = FAILED
            else:
                m_status = FAILED

def OnContinue(self) -> None:
    GetBot().ChangeTarget(m_hTarget)

    if not m_bIsOnlySkill:
        pTarget = g_pObjectManager.GetChar(m_hTarget)
        if pTarget and pTarget.IsInitialized():
            CNtlVector vDestDir(pTarget.GetCurLoc().operator-(GetBot().GetCurLoc()))
            vDestDir.y = 0.0
            if vDestDir.SafeNormalize():
                GetBot().SetCurDir(vDestDir)

        GetBot().SendCharStateStanding()

        if not GetBot().HasAIFunction(AI_FUNC_FLAG_TIMID):
            GetBot().ChangeFightMode(True)

def OnPause(self) -> None:
    if not m_bIsOnlySkill:
        if not GetBot().HasAIFunction(AI_FUNC_FLAG_TIMID):
            GetBot().ChangeFightMode(False)

def OnExit(self) -> None:
    if not m_bIsOnlySkill:
        if not GetBot().HasAIFunction(AI_FUNC_FLAG_TIMID):
            GetBot().ChangeFightMode(False)

    GetBot().SetActionStatusFlag(BOT_ACTIONSTATUS_DOING_BATTLE, False)

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    if GetBot().GetSkillManager().IsSkillUseLock():
        m_dwDelayTime += dwTickDiff
        return m_status

    nRes = m_cFirstProcList.OnUpdate(dwTickDiff + m_dwDelayTime, fMultiple)

    m_dwDelayTime = 0

    if nRes == COMPLETED:
        handle = INVALID_HOBJECT

        if m_hCompulsionTarget == INVALID_HOBJECT:
            handle = GetBot().ConsiderAttackTarget(dwTickDiff)

            if handle == INVALID_HOBJECT:
                # A living fighter that is only momentarily untargetable (HTB, direct play...) keeps the
                # monster in battle for up to 10 s, so scripts that check "battle false" do not see a false end.
                if GetBot().RetainCombatDuringTargetGap(dwTickDiff):
                    # release the dead or untargetable player while the gap runs
                    if GetBot().GetTargetHandle() != INVALID_HOBJECT:
                        GetBot().ChangeTarget(INVALID_HOBJECT)
                    m_hTarget = INVALID_HOBJECT
                    return m_status
                GetBot().ChangeTarget(INVALID_HOBJECT)
                m_status = COMPLETED
                return m_status

            GetBot().ResetCombatTargetGap()
            if m_hTarget != handle or GetBot().GetTargetHandle() == INVALID_HOBJECT:
                GetBot().ChangeTarget(handle)
                m_hTarget = handle
        else:
            handle = m_hCompulsionTarget

        nSubState = UpdateSubControlList(dwTickDiff, fMultiple)
        if nSubState == CHANGED or nSubState == CLEARED:
            return nSubState

        nSubState = UpdateSubControlQueue(dwTickDiff, fMultiple)
        if nSubState == CHANGED or nSubState == CLEARED:
            return nSubState

        if nSubState != COMPLETED and nSubState != FAILED:
            return nSubState

        if handle == INVALID_HOBJECT:
            if not GetBot().GetStateManager().IsCharCondition(CHARSTATE_TELEPORTING):
                m_status = COMPLETED
                return m_status
        elif nSubState == COMPLETED:
            if GetBot().HasAIFunction(AI_FUNC_FLAG_TIMID):
                return m_status

            pTarget = g_pObjectManager.GetChar(handle)
            if pTarget and pTarget.IsInitialized():
                nBotControll = INVALID_BOTCONTROLID

                if GetBot().IsChasingCheatingTarget():
                    if GetBot().IsInRange(GetBot().GetCheatingTargetCollisionLoc(), GetBot().GetAttackRange(pTarget) * 130.0 / 100.0):
                        nBotControll = BOTCONTROL_ACTION_ATTACK
                    else:
                        nBotControll = BOTCONTROL_ACTION_CHASE
                else:
                    if GetBot().ConsiderAttackRange(0.0):
                        if GetBot().CanSeeOnLineOfSight(pTarget):
                            nBotControll = BOTCONTROL_ACTION_ATTACK
                        else:
                            rlistCollisionPos: "list" = None
                            if GetBot().IsReachable(pTarget, rlistCollisionPos):
                                nBotControll = BOTCONTROL_ACTION_CHASE
                            else:
                                nBotControll = BOTCONTROL_ACTION_ATTACK
                    else:
                        nBotControll = BOTCONTROL_ACTION_CHASE

                if nBotControll == BOTCONTROL_ACTION_ATTACK:
                    if not m_bIsOnlySkill:
                        pAttack = CBotAiAction_Attack(GetBot(), handle)
                        if not AddSubControlQueue(pAttack, True):
                            m_status = FAILED
                            return m_status
                elif nBotControll == BOTCONTROL_ACTION_CHASE:
                    if GetBot().IsMoveAble():  # NOT SURE vfptr[7].GetName
                        pChase = CBotAiAction_Chase(GetBot(), CBotAiAction_Chase.ATTACKTYPE_ATTACK, 0.0)
                        if not AddSubControlQueue(pChase, True):
                            m_status = FAILED
                            return m_status
    elif nRes == CHANGED or nRes > SYSTEMERROR and nRes <= CLEARED:
        return nRes

    return m_status
