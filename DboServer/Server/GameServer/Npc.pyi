# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/Npc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/Npc.h` (402 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __CNPC__  (preprocessor? i barely know her)
__CNPC__ = True

from char import *  # noqa: F403 (it is fine)
from ControlStateManager import *  # noqa: F403 (it is fine)
from BotAiController import *  # noqa: F403 (it is fine)
from BotPathFinder import *  # noqa: F403 (it is fine)
from NpcParty import *  # noqa: F403 (it is fine)
from ActionPattern import *  # noqa: F403 (it is fine)
from HelpMeListManager import *  # noqa: F403 (it is fine)
from EscortManager import *  # noqa: F403 (it is fine)
from ControlScriptEventMap import *  # noqa: F403 (it is fine)
from NpcSpeechTable import *  # noqa: F403 (it is fine)
from HitBySkillContainer import *  # noqa: F403 (it is fine)
from SkillManagerBot import *  # noqa: F403 (it is fine)
from BuffManagerBot import *  # noqa: F403 (it is fine)
from CharacterAttBot import *  # noqa: F403 (it is fine)
from CombatTargetFallbackPolicy import *  # noqa: F403 (it is fine)


class CNpc(CCharacter):

    # public:  (we are all consenting adults here)

    self.CONSIDERING_NEXT_MOVEMENT_INTERVAL_IN_MILLISECS = 100

    def __init__(self, eObjType=OBJTYPE_NPC): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)

    def CopyToObjectInfo(self, pObjectInfo, playerCharID) -> None: ...

    def Initialize(self) -> None: ...
    def Destroy(self) -> None: ...

    def Create(self, sCharState) -> "bool": ...

    # public:  (we are all consenting adults here)

    def CreateDataAndSpawn(self, worldId, npcTbldat, spawnTbldat, bSpawnOnServerStart=False, bySpawnFuncFlag=SPAWN_FUNC_FLAG_RESPAWN) -> "bool": ...

    def CreateDataAndSpawn(self, sData, npcTbldat) -> "bool": ...

    def DoTransformation(self, tblidx, actionPatternTblidx, tblidxOnlyOneSkillUse) -> "bool": ...

    def Spawn(self, bSpawnOnServerStart) -> None: ...

    def OnEnterWorld(self, pWorld) -> None: ...
    def OnLeaveWorld(self, pWorld) -> None: ...

    def LeaveGame(self) -> None: ...

    def TickProcess(self, dwTickDiff, fMultiple) -> None: ...

    def OnObjectMsg(self, pObjectMsg) -> "int": ...

    def CreateShenron(self, pNpcTbldat, rLoc, rDir) -> "bool": ...

    def GetCharAtt(self) -> "CCharacterAttBot":
        return m_pCharacterAtt

    def ConsiderRespawn(self) -> None: ...

    #recover LP/EP
    def Recover(self, dwTickDiff) -> "bool": ...

    def CreateSkillManager(self) -> "CSkillManager": ...
    def CreateBuffManager(self) -> "CBuffManager": ...
    def CreateCharAttManager(self) -> "CCharacterAtt": ...
    def CreateStateManager(self, eAirState) -> "CStateManager": ...

    # public:  (we are all consenting adults here)

    def GetMerchant(self, byMerchantTab) -> "TBLIDX": ...

    def GetTbldat(self) -> "sNPC_TBLDAT":
        return sNPC_TBLDAT(m_pTbldat)

    def GetNpcFuncBitflag(self) -> "DWORD":
        return GetTbldat().dwFunc_Bit_Flag

    def GetAttackType(self) -> "BYTE":
        return GetTbldat().byAttack_Type


    # protected:  (we are all consenting adults here)

    self.m_bIsInRespawn: "bool" = None  #is bot in respawn progress?

    self.bot_profile: "sBOT_PROFILE" = None

    self.m_eRelationPc: "eRELATION_TYPE" = None

    # public:  (we are all consenting adults here)

    def IsInRespawn(self) -> "bool":
        return m_bIsInRespawn

    def GetBotProfile(self) -> "sBOT_PROFILE":
        return &bot_profile

    def GetSpawnRange(self) -> "BYTE":
        return bot_profile.bySpawnRange
    def SetSpawnFuncFlag(self, byFlag) -> None:
        bot_profile.bySpawnFuncFlag = byFlag
    def GetSpawnFuncFlag(self) -> "BYTE":
        return bot_profile.bySpawnFuncFlag
    def GetSpawnTime(self) -> "WORD":
        return bot_profile.wSpawnTime
    def GetMoveType(self) -> "BYTE":
        return bot_profile.byMoveType
    def GetWanderRange(self) -> "BYTE":
        return bot_profile.byWanderRange
    def GetMoveRange(self) -> "BYTE":
        return bot_profile.byMoveRange
    def GetPathTblidx(self) -> "TBLIDX":
        return bot_profile.pathTblidx

    def GetNestType(self) -> "BYTE":
        return bot_profile.sBotSubData.byNestType
    def GetNestRange(self) -> "BYTE":
        return bot_profile.sBotSubData.byNestRange
    def GetOnlyOneSkillUse(self) -> "TBLIDX":
        return bot_profile.sBotSubData.tblidxOnlyOneSkillUse

    def SetPcRelation(self, eRelation) -> None:
        m_eRelationPc = eRelation
    def GetPcRelation(self) -> "eRELATION_TYPE":
        return m_eRelationPc

    def LoadSkillTable(self, tblidxOnlyOneSkillUse) -> None: ...

    def RemoveTargetAndPartyHelpList(self, hTarget) -> "HOBJECT": ...

    def IsAttacked(self, dwAttackTime) -> "bool": ...
    def SetAttacked(self, bAttacked, dwLastAttackedTime) -> None: ...
    def Faint(self, pkKiller, byReason=FAINT_REASON_HIT) -> "bool": ...

    def GetTargetAndMeBodySizeRange(self, pTarget) -> "float": ...

    def HasFunction(self, dwFuncFlag) -> "bool": ...
    def HasAttribute(self, dwFuncFlag) -> "bool": ...

    def HasNearbyPlayer(self, bQuadPageCheck) -> "bool": ...
    def HasNearbyPlayerInQuadArea(self) -> "bool": ...
    def HasNearbyPlayerInArea(self) -> "bool": ...

    def IsTargetAttackState(self, pTarget) -> "bool": ...
    def CanSeeOnLineOfSight(self, pTarget) -> "bool": ...

    def SetActionStatusFlag(self, eActionStatus, bSet) -> None: ...
    def IsActionStatusFlag(self, eActionStatus) -> "bool": ...

    def GetBattleNestLoc(self) -> "CNtlVector": ...

    def SetTargetHandle(self, hHandle) -> "bool": ...

    def UpdateNickName(self, nickNameIdx) -> None: ...

    def IsPerceiveEnergy(self, pTarget) -> "bool": ...

    # private:  (we are all consenting adults here)

    self.m_bIsAttacked: "bool" = None
    self.m_dwLastAttackedTime: "DWORD" = None


    # public:  (we are all consenting adults here)

    def SetLinkPc(self, charId, hPc) -> None:
        m_linkCharId = charId
        m_hLinkPc = hPc
    def GetLinkPcId(self) -> "CHARACTERID":
        return m_linkCharId
    def GetLinkPc(self) -> "HOBJECT":
        return m_hLinkPc

    # private:  (we are all consenting adults here)

    self.m_linkCharId: "CHARACTERID" = None
    self.m_hLinkPc: "HOBJECT" = None

    # private:  (we are all consenting adults here)

    self.m_nActionStatusFlag: "int" = None
    self.m_cActionPattern: "CActionPattern" = None
    self.m_cHitBySkillContainer: "CHitBySkillContainer" = None

    # protected:  (we are all consenting adults here)

    def RefreshActionPatternData(self, actionPatternTblidx) -> "bool": ...

    # public:  (we are all consenting adults here)

    def GetActionPattern(self) -> "CActionPattern":
        return &m_cActionPattern
    def GetHitBySkillContainer(self) -> "CHitBySkillContainer":
        return &m_cHitBySkillContainer

    def GetSkillManager(self) -> "CSkillManagerBot":
        return m_pSkillManager
    def GetBuffManager(self) -> "CBuffManagerBot":
        return m_pBuffManager

    #BOT PATH
    # private:  (we are all consenting adults here)
    self.m_pPathFinder: "CBotPathFinder" = None
    def CreatePathFinder(self) -> "CBotPathFinder": ...

    # public:  (we are all consenting adults here)
    def GetPathFinder(self) -> "CBotPathFinder":
        return m_pPathFinder

    # private:  (we are all consenting adults here)
    self.m_partyPtr: "NPC_PARTYPTR" = None

    # public:  (we are all consenting adults here)

    def GetNpcParty(self) -> "CNpcParty": ...
    def GetPartyLeaderDistance(self) -> "sVECTOR3":
        return bot_profile.vPartyLeaderDistance

    def SetPartyPtr(self, partyPtr) -> None:
        m_partyPtr = partyPtr
    def GetPartyPtr(self) -> "NPC_PARTYPTR":
        return m_partyPtr

    def HelpParty(self, hProvoker) -> None: ...
    def HelpAlliance(self) -> None: ...
    def HelpDefend(self) -> None: ...

    # private:  (we are all consenting adults here)

    def AllianceBroadcast(self, pObjectMsg, bPost, pExcept, dwDelayTime) -> None: ...
    def AllianceHelp(self, pObjectMsg, byHelpMaxCnt, pExcept) -> None: ...

    # public:  (we are all consenting adults here)

    def IsPartyLeader(self) -> "bool":
        return bot_profile.bPartyLeader

    def GetPartyLeader(self, hLeader, bIsMePartyLeader) -> "CNpc": ...
    def IsSummonablePartyMember(self) -> "bool": ...



    #AI
    # private:  (we are all consenting adults here)

    self.m_cHelpMeListManager: "CHelpMeListManager" = None
    self.m_cControlStateManager: "CControlStateManager" = None

    self.m_pEscortManager: "CEscortManager" = None

    self.m_bPlayScriptEnd: "bool" = None

    # protected:  (we are all consenting adults here)

    self.m_dwAi_Bit_Flag: "DWORD" = None

    # public:  (we are all consenting adults here)

    def GetAiBitFlag(self) -> "DWORD":
        return &m_dwAi_Bit_Flag
    def HasAIFunction(self, dwAIBitFlag) -> "bool": ...
    def IsChaseAble(self) -> "bool": ...
    def IsMoveAble(self) -> "bool": ...
    def IsFleeAble(self) -> "bool": ...
    def IsInSightRange(self, pChar) -> "bool": ...

    def OnMsg_YouKeepAggro(self, pObjectMsg) -> "int": ...
    def OnMsg_YouHit(self, pObjectMsg) -> "int": ...
    def OnMsg_YouHitBySkill(self, pObjectMsg) -> "int": ...
    def OnMsg_YouHitHTB(self, pObjectMsg) -> "int": ...
    def OnMsg_YouHelpMe(self, pObjectMsg) -> "int": ...
    def OnMsg_AllianceYouHelpMe(self, pObjectMsg) -> "int": ...

    def GetControlStateManager(self) -> "CControlStateManager":
        return &m_cControlStateManager
    def PrepareControlStateManager(self) -> "bool": ...
    def PrepareHelpMeListManager(self) -> "bool": ...

    def GetEscortManager(self) -> "CEscortManager":
        return m_pEscortManager
    def CreateEscortManager(self) -> "CEscortManager": ...


    def CreateObjectController(self) -> "CObjectController": ...


    def IsPlayScriptEnd(self) -> "bool":
        return m_bPlayScriptEnd
    def SetPlayScriptEnd(self, bEnd) -> None:
        m_bPlayScriptEnd = bEnd
    def SetPlayScript(self, playScript, playScriptScene) -> None: ...
    def GetPlayScript(self) -> "TBLIDX":
        return bot_profile.sScriptData.playScript
    def GetPlayScriptScene(self) -> "TBLIDX":
        return bot_profile.sScriptData.playScriptScene

    def GetAiScript(self) -> "TBLIDX":
        return bot_profile.sScriptData.tblidxAiScript
    def GetAiScriptScene(self) -> "TBLIDX":
        return bot_profile.sScriptData.tblidxAiScriptScene

    def GetBattleScript(self) -> "TBLIDX":
        return bot_profile.sScriptData.tblidxBattleScript
    def GetBattleScriptScene(self) -> "DWORD":
        return bot_profile.sScriptData.dwBattleScriptScene

    def ConsiderNavLoc(self, rDestLoc) -> "bool": ...
    def ConsiderWanderLoc(self, rDestLoc) -> "bool": ...
    def ConsiderPatrolLoc(self, rDestLoc) -> "bool": ...
    def ConsiderFlee(self, rDestLoc) -> "bool": ...
    def ConsiderTurnDir(self, rDestDir) -> "bool": ...

    def ConsiderAttackTarget(self, dwTickTime) -> "HOBJECT": ...

    def SelectTarget_AI_Type(self) -> "HOBJECT": ...

    # Switch to the next living target instead of leaving combat when the current one is gone.
    def UsesCombatTargetFallback(self) -> "bool": ...
    def GetCombatKeepRange(self, wSightRange) -> "WORD": ...
    def IsWithinCombatKeepRange(self, pTarget) -> "bool": ...
    def DescribeCombatCandidate(self, hTarget, wSightRange, bEvaluateAttack, rCandidate) -> None: ...
    def IsCombatTargetTemporarilyBlocked(self, hTarget, wSightRange) -> "bool": ...
    def ConsiderNextLivingCombatTarget(self, wSightRange) -> "HOBJECT": ...
    def RetainCombatDuringTargetGap(self, dwTickDiff) -> "bool": ...
    def ResetCombatTargetGap(self) -> None:
        m_combatTargetGap.Reset()

    def ConsiderScanTarget(self, wRange) -> "HOBJECT": ...

    def ConsiderScanObject(self, tblidx, wRange) -> "HOBJECT": ...
    def ConsiderScanTargetFixedPc(self, wRange) -> "HOBJECT": ...
    def ConsiderScanTargetRingRange(self, wRingRange) -> "HOBJECT": ...

    def ConsiderAttackRange(self, fBreakupPos) -> "bool": ...
    def GetAttackRange(self, pTarget) -> "float": ...

    #virtual bool		ConsiderRespawn();
    def ConsiderTargetSightRange(self) -> "bool": ...
    def ConsiderSpawnRange(self) -> "bool": ...

    def ConsiderRangedAttack(self) -> "bool": ...
    def ConsiderRange(self, fSkillAttackRange, fBreakupPos) -> "bool": ...
    def ConsiderRetreatLoc(self, rDestLoc, fOffsetMin, fOffsetMax) -> "bool": ...
    def ConsiderRetreatFleeLoc(self, rDestLoc, fOffsetMin, fOffsetMax) -> "bool": ...

    def GetRangedAttackLoc(self, rDestLoc) -> "bool": ...

    def ConsiderPathMovement(self, pTarget, pnPathFindingResult) -> "BYTE": ...

    def IsChasingCheatingTarget(self) -> "bool":
        return m_bIsChasingCheatingTarget
    def GetCheatingTargetCollisionLoc(self) -> "CNtlVector":
        return m_vCheatingTargetCollisionLoc


    def SetFirstBattleLoc(self, vLoc) -> None:
        m_vecFirstBattleLoc = vLoc
    def GetFirstBattleLoc(self) -> "CNtlVector":
        return m_vecFirstBattleLoc

    def SetFirstBattleDir(self, vDir) -> None:
        m_vecFirstBattleDir.operator=(vDir)
    def GetFirstBattleDir(self) -> "CNtlVector":
        return m_vecFirstBattleDir

    def IsRetreat(self) -> "bool":
        return m_bIsRetreat
    def SetRetreat(self, bIsRetreat) -> None:
        m_bIsRetreat = bIsRetreat

    def SetTimid(self, eTimidType, fTimidRange) -> None: ...
    def GetTimidType(self) -> "eTIMID_TYPE":
        return m_eTimidType
    def GetTimidRange(self) -> "float":
        return m_fTimidRange

    def GetSpsEventMap(self) -> "CControlScriptEventMap":
        return &m_cSpsEventMap

    def GetSpeechGroup(self) -> "sNPC_SPEECH_GROUP":
        return m_pSpeechGroup

    def GetStartChainIndex(self) -> "BYTE":
        return NTL_BATTLE_CHAIN_ATTACK_START_NPC
    def GetMaxChainAttack(self) -> "BYTE":
        return NTL_BATTLE_MAX_CHAIN_ATTACK_COUNT_NPC

    def AttackProgress(self, dwTickDiff, fMultiple) -> "bool": ...
    def OnAttackAction(self, pAttacker, nDmg, byAttackResult, eReason=FAINT_REASON_HIT) -> "bool": ...
    def OnSkillAction(self, pAttacker, nDmg, dwAggroPoint, byAttackResult, bWakeUpTarget) -> "bool": ...

    def ChangeAggro(self, hProvoker, byAggroChangeType, dwValue) -> None: ...

    def SetStandAlone(self, bFlag) -> None:
        m_bStandAlone = bFlag
    def GetStandAlone(self) -> "bool":
        return m_bStandAlone

    def SetEffectiveLevel(self, byLv) -> None:
        m_byEffectiveLevel = byLv
    def GetEffectiveLevel(self) -> "BYTE":
        return m_byEffectiveLevel

    # private:  (we are all consenting adults here)

    def ConsiderWanderLoc(self, rStandardLoc, rDestLoc) -> "bool": ...

    self.m_dwElapsedTimeSinceCheatingTargetSet: "DWORD" = None
    self.m_bIsChasingCheatingTarget: "bool" = None
    self.m_vCheatingTargetCollisionLoc: "CNtlVector" = None

    self.m_dwChangeAttackTargetDelayTime: "DWORD" = None
    self.m_bIsChangeTargetWait: "bool" = None
    self.m_combatTargetGap: "combat_target_fallback.GapTimer" = None

    self.m_bIsRetreat: "bool" = None

    self.m_eTimidType: "eTIMID_TYPE" = None
    self.m_fTimidRange: "float" = None

    self.m_cSpsEventMap: "CControlScriptEventMap" = None

    self.m_bStandAlone: "bool" = None  #true = is not spawned by script

    self.m_byEffectiveLevel: "BYTE" = None


    # protected:  (we are all consenting adults here)

    self.m_pSpeechGroup: "sNPC_SPEECH_GROUP" = None


    # protected:  (we are all consenting adults here)

    def ResetCheatingTargetInfo(self) -> None: ...
    def IncreaseChasingCheatingTargetInfo(self, dwTickDiff, rlistCollisionPos) -> None: ...

    self.m_vecFirstBattleLoc: "CNtlVector" = None
    self.m_vecFirstBattleDir: "CNtlVector" = None


    # public:  (we are all consenting adults here)

    def GetEnterLoc(self) -> "CNtlVector":
        return bot_profile.vSpawnLoc
    def GetEnterDir(self) -> "CNtlVector":
        return bot_profile.vSpawnDir



    # private:  (we are all consenting adults here)

    self.m_dwLastHasNearbyPlayerQuadTime: "DWORD" = None
    self.m_bCacheHasNearbyPlayerQuad: "bool" = None




# #endif
