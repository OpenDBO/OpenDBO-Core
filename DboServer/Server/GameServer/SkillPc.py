# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SkillPc.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SkillPc.cpp` (585 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SkillPc import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from Npc import *  # noqa: F403 (it is fine)
from SpellAreaChecker import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlPacketGQ import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from NtlNavi import *  # noqa: F403 (it is fine)



def __init__(self):
    Init()

def __del__(self):
    Destroy()


def Create(self, pSkillDataRef, pOwnerRef, skillIndex, dwTimeRemaining, nExp, byRpBonusType, bIsRpBonusAuto) -> "bool":
    if CSkill.Create(pSkillDataRef, pOwnerRef, skillIndex):
        SetCoolTimeRemaining(dwTimeRemaining)
        m_nExp = nExp
        m_byRpBonusType = byRpBonusType
        m_bIsRpBonusAuto = bIsRpBonusAuto
        m_pPlayerRef = pOwnerRef

        return True

    Destroy()
    return False


def Destroy(self) -> None:
    m_pPlayerRef = None


def Init(self) -> None:
    m_nExp = 0
    m_byRpBonusType = DBO_RP_BONUS_TYPE_INVALID
    m_bIsRpBonusAuto = False
    m_pPlayerRef = None


def TickProcess(self, dwTickDiff) -> None:
    CSkill.TickProcess(dwTickDiff)


def UseSkill(self, byRpBonusType, hAppointTargetHandle, rvFinalSubjectLoc, rvFinalLoc, byApplyTargetCount, ahApplyTarget, rwResultCode) -> "bool":
    if CSkill.UseSkill(byRpBonusType, hAppointTargetHandle, rvFinalSubjectLoc, rvFinalLoc, byApplyTargetCount, ahApplyTarget, rwResultCode):
        if BIT_FLAG_TEST(GetOriginalTableData().dwFunction_Bit_Flag, SKILL_FUNCTION_FLAG_STOP_AUTO_ATTACK):
            m_pPlayerRef.ChangeAttackProgress(False)
            m_pPlayerRef.SetFightMode(False)
            m_pPlayerRef.SetAttackTarget(INVALID_HOBJECT)

        if byRpBonusType != DBO_RP_BONUS_TYPE_INVALID:
            return m_pOwnerRef.SendCharStateFocusing()
        else:
            return CheckCasting()

    return False



def CastSkill(self, hAppointTargetHandle, byApplyTargetCount, ahApplyTarget, bSetData=True*/) -> None:
    rSpellAreaChecker: "CSpellAreaChecker" = None
    rSpellAreaChecker.Create()

    pAppointTarget = (hAppointTargetHandle == INVALID_HOBJECT) ? m_pPlayerRef : g_pObjectManager.GetChar(hAppointTargetHandle)
    if GetOriginalTableData().byAppoint_Target == DBO_SKILL_APPOINT_TARGET_SELF:
        pAppointTarget = m_pPlayerRef

    if pAppointTarget == None:
        return

    rSpellAreaChecker.PrepareForSelection(m_pOwnerRef, pAppointTarget, GetOriginalTableData().byApply_Range, GetOriginalTableData().byApply_Area_Size_1, GetOriginalTableData().byApply_Area_Size_2)

    app = g_pApp

    targetList: "sSKILL_TARGET_LIST" = None

    for i in range(0, byApplyTargetCount):
        pTarget = g_pObjectManager.GetChar(ahApplyTarget[i])
        if not pTarget or not pTarget.IsInitialized() or pTarget.GetCurWorld() == None:
            continue
        #printf("GetOriginalTableData()->byApply_Target %u \n", GetOriginalTableData()->byApply_Target);
        match GetOriginalTableData().byApply_Target:
            case DBO_SKILL_APPLY_TARGET_SELF:
                if rSpellAreaChecker.IsObjectInApplyRange(pTarget, None):
                    targetList.AddTarget(ahApplyTarget[i])
            break
            case DBO_SKILL_APPLY_TARGET_ENEMY:
                if rSpellAreaChecker.IsObjectInApplyRange(pTarget, None):
                    if pTarget.IsMonster():
                        targetList.AddTarget(ahApplyTarget[i])
                    elif pTarget.IsPC():
                        byWorldRuleType = m_pPlayerRef.GetCurWorld().GetTbldat().byWorldRuleType
                        pTargetPc = pTarget

                        if byWorldRuleType == GAMERULE_NORMAL:
                            #check if both players are in platform
                            if m_pPlayerRef.IsPvpZone() and pTargetPc.IsPvpZone():
                                targetList.AddTarget(ahApplyTarget[i])
                                continue
                            #check if both players are in freebattle
                            if m_pPlayerRef.GetFreeBattleID() != INVALID_DWORD and m_pPlayerRef.GetFreeBattleID() == pTargetPc.GetFreeBattleID():
                                targetList.AddTarget(ahApplyTarget[i])
                                continue

                            if app.GetGsChannel() == 0:  # only in scramble channel
                                if m_pPlayerRef.GetDragonballScramble() and pTargetPc.GetDragonballScramble() and (m_pPlayerRef.GetPartyID() == INVALID_PARTYID or m_pPlayerRef.GetPartyID() != pTargetPc.GetPartyID()):
                                    if GetNaviEngine().IsBasicAttributeSet(m_pPlayerRef.GetCurWorld().GetNaviInstanceHandle(), m_pPlayerRef.GetCurLoc().x, m_pPlayerRef.GetCurLoc().z, DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE) == False and GetNaviEngine().IsBasicAttributeSet(pTargetPc.GetCurWorld().GetNaviInstanceHandle(), pTargetPc.GetCurLoc().x, pTargetPc.GetCurLoc().z, DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE) == False:
                                        targetList.AddTarget(ahApplyTarget[i])
                                        continue
                        elif byWorldRuleType == GAMERULE_RANKBATTLE:
                            if m_pPlayerRef.GetRankBattleData().eTeamType == pTargetPc.GetRankBattleData().eTeamType:
                                continue
                        elif byWorldRuleType == GAMERULE_DOJO:
                            if m_pPlayerRef.GetGuildID() == pTargetPc.GetGuildID():  #if in same guild, then add to targets
                                continue
                        elif byWorldRuleType == GAMERULE_MINORMATCH or byWorldRuleType == GAMERULE_MAJORMATCH or byWorldRuleType == GAMERULE_FINALMATCH:
                            if m_pPlayerRef.GetBudokaiTeamType() == pTargetPc.GetBudokaiTeamType():
                                continue

                        targetList.AddTarget(ahApplyTarget[i])
                    elif pTarget.IsNPC():
                        if (pTarget).GetPcRelation() == RELATION_TYPE_ENEMY:
                            targetList.AddTarget(ahApplyTarget[i])
                    elif pTarget.IsSummonPet() and pTarget.GetID() != m_pPlayerRef.GetCurrentPetId():
                        targetList.AddTarget(ahApplyTarget[i])
            break

            case DBO_SKILL_APPLY_TARGET_ALLIANCE:  #skills like direct heal, revive, aoe buff "all allies within X meter"
                if rSpellAreaChecker.IsObjectInApplyRange(pTarget, None):
                    if pTarget.IsPC() or pTarget.IsSummonPet() or (pTarget.IsNPC() and (pTarget).GetPcRelation() != RELATION_TYPE_ENEMY):
                        if pTarget.IsPC() == False:
                            targetList.AddTarget(ahApplyTarget[i])
                        elif pTarget.IsPC():
                            if m_pPlayerRef.GetID() == ahApplyTarget[i]:
                                targetList.AddTarget(ahApplyTarget[i])
                                continue

                            byWorldRuleType = m_pPlayerRef.GetCurWorld().GetTbldat().byWorldRuleType
                            pTargetPc = pTarget

                            if byWorldRuleType == GAMERULE_NORMAL:
                                #dont allow to buff each others when they are not both inside/outside platform
                                if m_pPlayerRef.IsPvpZone() != pTargetPc.IsPvpZone():
                                    continue

                                #check if bot inside platform
                                if m_pPlayerRef.IsPvpZone() == True and pTargetPc.IsPvpZone() == True:
                                    #only allow to use skill if both are in the same party
                                    if m_pPlayerRef.GetPartyID() != INVALID_PARTYID and m_pPlayerRef.GetPartyID() != pTargetPc.GetPartyID():
                                        continue

                                #do not allow to buff when target is in free battle
                                if pTargetPc.GetFreeBattleID() != INVALID_DWORD:
                                    continue

                                if app.GetGsChannel() == 0:  # only in scramble channel
                                    #dont allow to use skill on when both are not inside/outside db-scramble
                                    if m_pPlayerRef.GetDragonballScramble() != pTargetPc.GetDragonballScramble():
                                        continue

                                    if m_pPlayerRef.GetDragonballScramble() == True and pTargetPc.GetDragonballScramble() == True:
                                        if m_pPlayerRef.GetPartyID() != pTargetPc.GetPartyID() and m_pPlayerRef.GetGuildID() != pTargetPc.GetGuildID():  #if in same guild, then add to targets
                                            continue
                            elif byWorldRuleType == GAMERULE_RANKBATTLE:
                                if m_pPlayerRef.GetRankBattleData().eTeamType != pTargetPc.GetRankBattleData().eTeamType:
                                    continue
                            elif byWorldRuleType == GAMERULE_DOJO:
                                if m_pPlayerRef.GetGuildID() != pTargetPc.GetGuildID():  #if in same guild, then add to targets
                                    continue
                            elif byWorldRuleType == GAMERULE_MINORMATCH or byWorldRuleType == GAMERULE_MAJORMATCH or byWorldRuleType == GAMERULE_FINALMATCH:
                                if m_pPlayerRef.GetBudokaiTeamType() != pTargetPc.GetBudokaiTeamType():
                                    continue

                            targetList.AddTarget(ahApplyTarget[i])
            break

            case DBO_SKILL_APPLY_TARGET_PARTY:
                if rSpellAreaChecker.IsObjectInApplyRange(pTarget, None):
                    if m_pPlayerRef.GetID() == pTarget.GetID() or (m_pPlayerRef.GetPartyID() != INVALID_PARTYID and m_pPlayerRef.GetPartyID() == pTarget.GetPartyID()) or (pTarget.IsSummonPet() and pTarget.GetID() == m_pPlayerRef.GetCurrentPetId()):
                        if pTarget.IsPC() == False:
                            targetList.AddTarget(ahApplyTarget[i])
                        elif pTarget.IsPC():
                            if m_pPlayerRef.GetID() == ahApplyTarget[i]:
                                targetList.AddTarget(ahApplyTarget[i])
                                continue

                            byWorldRuleType = m_pPlayerRef.GetCurWorld().GetTbldat().byWorldRuleType
                            pTargetPc = pTarget

                            if byWorldRuleType == GAMERULE_NORMAL:
                                #dont allow to buff each others when they are not both inside/outside platform
                                if m_pPlayerRef.IsPvpZone() != pTargetPc.IsPvpZone():
                                    continue

                                #do not allow to buff when target is in free battle
                                if pTargetPc.GetFreeBattleID() != INVALID_DWORD:
                                    continue

                                if app.GetGsChannel() == 0:  # only in scramble channel
                                    #dont allow to use skill on when both are not inside/outside db-scramble
                                    if m_pPlayerRef.GetDragonballScramble() != pTargetPc.GetDragonballScramble():
                                        continue
                            elif byWorldRuleType == GAMERULE_RANKBATTLE:
                                if m_pPlayerRef.GetRankBattleData().eTeamType != pTargetPc.GetRankBattleData().eTeamType:
                                    continue
                            elif byWorldRuleType == GAMERULE_DOJO:
                                if m_pPlayerRef.GetGuildID() != pTargetPc.GetGuildID():  #if in same guild, then add to targets
                                    continue
                            elif byWorldRuleType == GAMERULE_MINORMATCH or byWorldRuleType == GAMERULE_MAJORMATCH or byWorldRuleType == GAMERULE_FINALMATCH:
                                if m_pPlayerRef.GetBudokaiTeamType() != pTargetPc.GetBudokaiTeamType():
                                    continue

                            targetList.AddTarget(ahApplyTarget[i])
            break

            case DBO_SKILL_APPLY_TARGET_MOB_PARTY:
                ERR_LOG(LOG_SYSTEM, "DBO_SKILL_APPLY_TARGET_MOB_PARTY dont know. Skill id %u", GetSkillId())
            break

            case DBO_SKILL_APPLY_TARGET_ANY:
                if rSpellAreaChecker.IsObjectInApplyRange(pTarget, None):
                    if pTarget.IsPC() == False:
                        targetList.AddTarget(ahApplyTarget[i])
                    elif pTarget.IsPC():
                        if m_pPlayerRef.GetID() == ahApplyTarget[i]:
                            targetList.AddTarget(ahApplyTarget[i])
                            continue

                        byWorldRuleType = m_pPlayerRef.GetCurWorld().GetTbldat().byWorldRuleType
                        pTargetPc = pTarget

                        if byWorldRuleType == GAMERULE_NORMAL:
                            #dont allow to buff each others when they are not both inside/outside platform
                            if m_pPlayerRef.IsPvpZone() != pTargetPc.IsPvpZone():
                                continue

                            #do not allow to buff when target is in free battle
                            if pTargetPc.GetFreeBattleID() != m_pPlayerRef.GetFreeBattleID():
                                continue

                            if app.GetGsChannel() == 0:  # only in scramble channel
                                #dont allow to use skill on when both are not inside/outside db-scramble
                                if m_pPlayerRef.GetDragonballScramble() != pTargetPc.GetDragonballScramble():
                                    continue

                        targetList.AddTarget(ahApplyTarget[i])
            break

            case DBO_SKILL_APPLY_TARGET_SUMMON:
                if pTarget.IsSummonPet():
                    targetList.AddTarget(ahApplyTarget[i])
            break

            case DBO_SKILL_APPLY_TARGET_ANY_NPC:
                if rSpellAreaChecker.IsObjectInApplyRange(pTarget, None):
                    if pTarget.IsNPC():
                        targetList.AddTarget(ahApplyTarget[i])
            break

            case DBO_SKILL_APPLY_TARGET_ANY_MOB:
                if rSpellAreaChecker.IsObjectInApplyRange(pTarget, None):
                    if pTarget.IsMonster():
                        targetList.AddTarget(ahApplyTarget[i])
            break

            case DBO_SKILL_APPLY_TARGET_ANY_ALLIANCE:
                ERR_LOG(LOG_SYSTEM, "DBO_SKILL_APPLY_TARGET_ANY_ALLIANCE dont know. Skill id %u", GetSkillId())
            break

            case _:
                ERR_LOG(LOG_SYSTEM, "fail : switch( m_pSkill->GetOriginalTableData()->byApply_Target(%u) )", GetOriginalTableData().byApply_Target)
            break

    if Dbo_IsHarmfulEffectType(m_pSkillDataRef.bySkill_Active_Type):
        m_pPlayerRef.UpdateBattleCombatMode(True)  #Start/Reset combat event

    CSkill.CastSkill(hAppointTargetHandle, targetList.byTargetCount, targetList.ahTarget)


def OnLearnSkill(self) -> None:
    CNtlPacket packet(len(sGU_SKILL_LEARNED_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_SKILL_LEARNED_NFY
    res.skillId = GetSkillId()
    res.skillIndex = GetSkillIndex()
    res.bySkillFrom = 0
    packet.SetPacketLen(len(sGU_SKILL_LEARNED_NFY))
    m_pPlayerRef.SendPacket(packet)

    app = g_pApp

    CNtlPacket pQry(len(sGQ_SKILL_ADD_REQ))
    rQry = pQry.GetPacketData()
    rQry.wOpCode = GQ_SKILL_ADD_REQ
    rQry.charId = m_pPlayerRef.GetCharID()
    rQry.bySlot = GetSkillIndex()
    rQry.skillId = GetSkillId()
    rQry.dwSP = m_pPlayerRef.GetSkillPoints()  # required skill points must be deducted before calling this function
    pQry.SetPacketLen(len(sGQ_SKILL_ADD_REQ))
    g_pApp.SendTo(app.GetQueryServerSession(), pQry)

    if GetOriginalTableData().bySkill_Class == NTL_SKILL_CLASS_PASSIVE:
        m_pPlayerRef.GetCharAtt().CalculateAll()


def UpdateRpSetting(self, byRpBonusType, bIsRpBonusAuto, rwResultCode) -> None:
    rwResultCode = GAME_SKILL_CANT_SET_THAT_RP_BONUS_IN_SKILL

    if bIsRpBonusAuto:
        if byRpBonusType == DBO_RP_BONUS_TYPE_INVALID:
            rwResultCode = GAME_SUCCESS
            m_byRpBonusType = byRpBonusType
            m_bIsRpBonusAuto = bIsRpBonusAuto
        else:
            for i in range(0, DBO_MAX_RP_BONUS_COUNT_PER_SKILL):
                if GetOriginalTableData().abyRpEffect[i] == byRpBonusType:
                    rwResultCode = GAME_SUCCESS
                    m_byRpBonusType = byRpBonusType
                    m_bIsRpBonusAuto = bIsRpBonusAuto

                    break
    else:
        rwResultCode = GAME_SUCCESS
        m_byRpBonusType = DBO_RP_BONUS_TYPE_INVALID
        m_bIsRpBonusAuto = bIsRpBonusAuto


def UpgradeSkill(self, rwResultCode, pNewSkillTbldat) -> "bool":
    if pNewSkillTbldat:
        if GetOwner().GetLevel() >= pNewSkillTbldat.byRequire_Train_Level:
            if Dbo_CheckClass(m_pPlayerRef.GetClass(), pNewSkillTbldat.dwPC_Class_Bit_Flag) == True:  #check class
                if m_pPlayerRef.GetSkillPoints() >= pNewSkillTbldat.wRequireSP:
                    rwResultCode = GAME_SUCCESS

                    ChangeOriginalTableData(pNewSkillTbldat)

                    m_pPlayerRef.UpdateCharSP(m_pPlayerRef.GetSkillPoints() - pNewSkillTbldat.wRequireSP)

                    if pNewSkillTbldat.bySkill_Class == NTL_SKILL_CLASS_PASSIVE:  #if passive skill then add new stats - old stats
                        m_pPlayerRef.GetCharAtt().CalculateAll()

                    return True
                else:
                    rwResultCode = GAME_SKILL_NOT_ENOUGH_SP_POINT
            else:
                rwResultCode = GAME_SKILL_TRIED_TO_LEARN_WRONG_CLASS_SKILL
        else:
            rwResultCode = GAME_SKILL_TOO_HIGH_LEVEL_TO_TRAIN
    else:
        rwResultCode = GAME_SKILL_TOO_HIGH_LEVEL_TO_TRAIN

    return False


def CanResetSkill(self) -> "bool":
    pSkillTbldat = GetOriginalTableData()

    if pSkillTbldat.bySkill_Grade == 1:
        if GetSkillIndex() == 0 or GetSkillIndex() == 1 or GetSkillIndex() == 2 or pSkillTbldat.byPC_Class_Change != INVALID_BYTE:  #dont allow to reset first 3 skills and master class passive when at lv 1
            #	printf("GetSkillIndex() %u pSkillTbldat->byPC_Class_Change %i\n", GetSkillIndex(), pSkillTbldat->byPC_Class_Change);
            return False

    return True


def CopyToData(self, pSkillData) -> "int":
    if pSkillData:
        pSkillData.skillIndex = GetSkillIndex()
        pSkillData.skillId = GetSkillId()
        pSkillData.nRemainSec = GetCoolTimeRemaining()
        pSkillData.nExp = m_nExp
        pSkillData.byRpBonusType = m_byRpBonusType
        pSkillData.bIsRpBonusAuto = m_bIsRpBonusAuto

        return len(sSKILL_DATA)

    return 0


def CopyToInfo(self, pSkillInfo) -> "int":
    if pSkillInfo:
        pSkillInfo.tblidx = GetOriginalTableData().tblidx
        pSkillInfo.dwTimeRemaining = GetCoolTimeRemaining()
        pSkillInfo.nExp = m_nExp
        pSkillInfo.skillIndex = GetSkillIndex()
        pSkillInfo.byRpBonusType = m_byRpBonusType
        pSkillInfo.bIsRpBonusAuto = m_bIsRpBonusAuto
        return len(sSKILL_INFO)

    return 0
