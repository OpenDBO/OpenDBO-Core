# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/char.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/char.h` (399 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_CHAR___  (preprocessor? i barely know her)
__SERVER_CHAR___ = True

from NtlBattle import *  # noqa: F403 (it is fine)
from NtlTeleport import *  # noqa: F403 (it is fine)
from NtlHlsItem import *  # noqa: F403 (it is fine)
from SpawnTable import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)

from TargetListManager import *  # noqa: F403 (it is fine)

from BotAiController import *  # noqa: F403 (it is fine)
from MeHaterManager.h_..__include_CharacterObject import *  # noqa: F403 (it is fine)
from BotBreakUp import *  # noqa: F403 (it is fine)


CPcTrigger = object  # forward declaration (python: "what is a forward declaration")
CTriggerObject = object  # forward declaration (python: "what is a forward declaration")

CNtlPacket = object  # forward declaration (python: "what is a forward declaration")
CGameServer = object  # forward declaration (python: "what is a forward declaration")

CPlayer = object  # forward declaration (python: "what is a forward declaration")
CNpcParty = object  # forward declaration (python: "what is a forward declaration")

CScriptAlgoObject = object  # forward declaration (python: "what is a forward declaration")
CTimeQuest = object  # forward declaration (python: "what is a forward declaration")


#====================================================================
#  CCharacter
#  for characters
#====================================================================
class CCharacter(CCharacterObject):

    #////////////////////////////////////////////////////////////////////////////////

    # public:  (we are all consenting adults here)

    def SendCharStateCasting(self, castingtime, timeremaining, skillid, target) -> "bool": ...
    def SendCharStateStanding(self, bCheckState=True) -> None: ...
    def SendCharStateSkillAffecting(self, skillid, hTarget) -> "bool": ...
    def SendCharStateItemCasting(self, castingtime, timeremaining, itemid, target) -> None: ...
    def SendCharStateIdle(self) -> None: ...
    def SendCharStateKeepingEffect(self, skillTblidx) -> "bool": ...
    def SendCharStateSpawning(self, byType, bSpawnDirection=True, bIsFaint=False) -> None: ...
    def SendCharStateFalling(self, byMoveDirection) -> None: ...
    def SendCharStateDespawning(self, byTeleportType) -> None: ...
    def SendCharStateOperating(self, directTblidx, dwOperateTime, hTarget) -> None: ...
    def SendCharStateFollowing(self, hTarget, fDistance, byMoveReason, vDestLoc, bRunMode, bBroadCast=True) -> "bool": ...
    def SendCharStateTeleporting(self) -> None: ...
    def SendCharStateFocusing(self) -> "bool": ...
    def SendCharStateLeaving(self, eCharLeaveType, bSendPacket) -> None: ...
    def SendCharStateDash(self, destLoc) -> None: ...

    def SendCharStateRiding(self, hBusId) -> None: ...  #USED FOR BUS SYSTEM
    def SendCharStateFaint(self, byReason) -> None: ...
    def SendCharStatePrivateShop(self, bIsOwnerEmpty, byShopState, wcPrivateShopName) -> None: ...

    def SendCharStateSleeping(self) -> None: ...
    def SendCharStateParalyzed(self) -> None: ...
    def SendCharStateStunned(self, eStunType=DBO_STUN_TYPE_GENERAL, hCaster=INVALID_HOBJECT, bCheckCaster=False) -> None: ...
    def SendCharStateSandbag(self) -> None: ...

    def SendCharStateKnockdown(self, rShift) -> None: ...
    def SendCharStateSliding(self, rShift) -> None: ...

    def SendCharStateAirDashAccel(self, byMoveDir, byMoveFlag) -> None: ...
    def SendCharStateMoving(self, byMoveDir, byFlag, bBroadCast) -> "bool": ...

    def SendCharStateDestMove(self, bHaveSecondDestLoc, rSecondDestLoc, actionPatternIndex, byDestLocCount, pavDestLoc, bRunMode) -> None: ...

    def StandUpIfPossible(self, byEndState, wEffectCodeEnd=INVALID_WORD) -> None: ...

    def StartCandy(self) -> None: ...
    def EndCandy(self) -> None: ...


    #aspect state
    def SendAspectStateSpinningAttack(self) -> None: ...
    def SendAspectStateInvalid(self) -> None: ...
    def SendAspectStateRollingAttack(self) -> None: ...


    def Send_BotNonBattleActionPatternSet_UnitIdx(self, actionpatternIdx) -> None: ...  #should not be used for players


    # public:  (we are all consenting adults here)
    def __init__(self, eObjType): ...
    def __del__(self): ...


    def Create(self, sCharState) -> "bool": ...
    def Destroy(self) -> None: ...

    def TickProcess(self, dwTickDiff, fMultiple) -> None: ...

    def LeaveGame(self) -> None: ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    # protected:  (we are all consenting adults here)

    self.m_bySizeRate: "BYTE" = None

    self.m_setMarkedByEnemyParty: "set" = None  #party id from enemy which marked me as target.

    # private:  (we are all consenting adults here)

    self.m_dwRecoverTick: "DWORD" = None

    #///////////////////////////////////////////////////////////////
    #	BASIC THINGS
    # public:  (we are all consenting adults here)

    def SetMarkedByParty(self, partyId) -> None:
        m_setMarkedByEnemyParty.insert(partyId)
    def RemoveMarkedByParty(self, partyId) -> None:
        m_setMarkedByEnemyParty.erase(partyId)

    def GetAttackRange(self, pTarget) -> "float": ...

    def GetCurSpeed(self) -> "float": ...

    def IsChaseAble(self) -> "bool":
        return True
    def IsMoveAble(self) -> "bool":
        return True
    def IsFleeAble(self) -> "bool":
        return True

    def ConsiderScanTarget(self, wRange) -> "HOBJECT":
        return INVALID_HOBJECT

    def GetAllianceID(self) -> "ALLIANCEID":
        return INVALID_ALLIANCEID

    def SetFixedTarget(self, hTarget) -> None:
        GetTargetListManager().SetFixedTarget(hTarget)
    def GetFixedTarget(self) -> "HOBJECT":
        return GetTargetListManager().GetFixedTarget()

    def IsBotStateMovingMode(self) -> "bool": ...

    def UpdateFollow(self, dwTickDiff, fMultiple) -> "bool": ...

    def UpdateCurLP(self, lpDiff, bIncrease, bAutoRecover, rLpTraceData) -> "bool": ...
    def UpdateCurEP(self, wEpDiff, bIncrease, bAutoRecover) -> "bool": ...
    def UpdateCurLpEp(self, nLpDiff, wEpDiff, bIncrease, bAutoRecover) -> "bool": ...

    def IsInSightRange(self, pChar) -> "bool":
        return False
    def ConsiderAttackRange(self) -> "bool":
        return False

    def ChangeModelData(self, pszModelDataResourceName) -> "bool": ...

    def StartDirectPlay(self, byDirectionType, directTblidx, bSynchronize, bCanSkip, byPlayMode, bSendDirectPlay=True) -> None: ...
    def EndDirectPlay(self) -> None: ...

    def UpdateSizeRate(self, bySizeRate) -> None: ...

    def Revival(self, rVecLoc, worldID, eRevivalType, eTeleportType=TELEPORT_TYPE_DEFAULT) -> None:
        pass

    #recover LP/EP/AP
    def Recover(self, dwTickDiff) -> "bool": ...

    def StartInvincibleEvent(self) -> None: ...
    def OnInvincibleEvent(self) -> None: ...

    # public:  (we are all consenting adults here)


    #///////////////////////////////////////////////////////////////
    #	BATTLE
    # public:  (we are all consenting adults here)

    def ResetMeAttackBot(self) -> None:
        m_hMeAttackBot = INVALID_HOBJECT
    def SetMeAttackBot(self, hMeAttackBot) -> None:
        m_hMeAttackBot = hMeAttackBot
    def GetMeAttackBot(self) -> "HOBJECT":
        return m_hMeAttackBot

    def InitKnockDown(self) -> None:
        m_dwKnockdownTime = 0
    def IncKnockDownTime(self, dwTime) -> None:
        m_dwKnockdownTime += dwTime
    def GetKnockDownTime(self) -> "DWORD":
        return m_dwKnockdownTime

    def InitSliding(self) -> None:
        m_dwSlidingTime = 0
    def IncSlidingTime(self, dwTime) -> None:
        m_dwSlidingTime += dwTime
    def GetSlidingTime(self) -> "DWORD":
        return m_dwSlidingTime

    def EnterConfusedState(self, hCaster) -> None: ...
    def EnterTerrorState(self, hCaster) -> None: ...

    def SetTargetInConfusion(self, hTarget) -> None:
        m_hTargetInConfusion = hTarget
    def GetTargetInConfusion(self) -> "HOBJECT":
        return m_hTargetInConfusion

    def SetCheckTargetInConfusion(self, bFlag) -> None:
        m_bCheckTargetInConfusion = bFlag
    def GetCheckTargetInConfusion(self) -> "bool":
        return m_bCheckTargetInConfusion

    def InsertKeepEffectTarget(self, hObj, byBuffIndex) -> None: ...
    def EraseKeepEffectTarget(self, hObj) -> None: ...
    def ClearKeepEffectMap(self) -> None: ...
    def RemoveKeepEffectTargets(self) -> None: ...

    def GetCrowdControlReduction(self, hTarget, skillIdx) -> "float": ...
    def ClearCrowdControlReduction(self) -> None: ...

    def SetSpecialSkillTblidx(self, idx) -> None:
        m_specialSkillTblidx = idx
    def GetSpecialSkillTblidx(self) -> "TBLIDX":
        return m_specialSkillTblidx

    def SetHtbSkillCaster(self, handle) -> None:
        m_hHtbSkillCaster = handle
    def GetHtbSkillCaster(self) -> "HOBJECT":
        return m_hHtbSkillCaster


    # private:  (we are all consenting adults here)

    self.m_hMeAttackBot: "HOBJECT" = None

    self.m_dwKnockdownTime: "DWORD" = None
    self.m_dwSlidingTime: "DWORD" = None

    self.m_hTargetInConfusion: "HOBJECT" = None
    self.m_bCheckTargetInConfusion: "bool" = None

    self.m_specialSkillTblidx: "TBLIDX" = None

    std.multimap<HOBJECT, BYTE> m_mapKeepEffectTargets  #<OBJ-Handle, Skill-ID>

    dict m_mapCrowdcontrolReduction  #<BASIC-SKILLID, reduction in %>

    self.m_hHtbSkillCaster: "HOBJECT" = None  #Handle of object which uses htb on me

    # public:  (we are all consenting adults here)

    TDamageMap = dict

    @dataclass  # was a struct
    class SAttackLog:
        self.hHandle: "HOBJECT" = None
        self.dwTime: "DWORD" = None


    # public:  (we are all consenting adults here)

    def AttackAction(self, pVictim) -> None: ...
    def SpecialAttackAction(self, pVictim, byAttackType, bySourceType, sourceTblidx, pSkill) -> None: ...
    def OnAttackAction(self, pAttacker, nDmg, byAttackResult, eReason=FAINT_REASON_HIT) -> "bool": ...
    def OnSkillAction(self, pAttacker, nDmg, dwAggroPoint, byAttackResult, bWakeUpTarget) -> "bool": ...  # returns true if target dies on this action, false otherwise


    def ChangeFightMode(self, bFightMode) -> "bool": ...
    def ChangeAttackProgress(self, bAttackProgress) -> "bool": ...

    def GetAttackType(self) -> "BYTE": ...
    def Faint(self, pkKiller, byReason=FAINT_REASON_HIT) -> "bool": ...

    def GetAttackFollowRange(self) -> "float": ...


    # public:  (we are all consenting adults here)

    #///////NEW

    def IsTargetAttackble(self, pTarget, wRange) -> "bool": ...
    def IsTargetAttackble(self, hTarget, wRange) -> "bool": ...

    def OnTargetChanged(self, hOldTarget) -> None: ...

    def IsReachable(self, pTarget, rlistCollisionPos) -> "bool": ...
    def IsReachable(self, hTarget, rlistCollisionPos) -> "bool": ...

    def ApplyPush(self, rvShift) -> "bool": ...
    def SetSizeRate(self, bySizeRate) -> None:
        m_bySizeRate = bySizeRate

    #///////////////////////////////////////////////////////////////
    #
    # public:  (we are all consenting adults here)

    def SendEffectAffected(self, EffectTblidx, bySrcType, SrcTblidx, fArgument1, fArgument2, hCaster) -> None: ...
    def SendAutoRecoverNfy(self, Tblidx, buffIndex, bySrcType, commonConfigTblidx, dwRemainTime, dwRemainValue, recoverValue) -> None: ...
    def LpEpRecoverOnHit(self, hCaster, fDmg) -> None: ...

    #//////////////////////////////////////////////////////////////////////////////////////
    # Buffs
    # public:  (we are all consenting adults here)

    def CannotMoveByBuff(self) -> "bool": ...

    def OnBuffDamage(self, hCaster, fValue) -> "bool": ...

    # public:  (we are all consenting adults here)

    def SetTauntTarget(self, hTarget) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_pTargetListManager: "CTargetListManager" = None
    def CreateTargetListManager(self) -> "CTargetListManager": ...

    self.m_cMeHaterManager: "CMeHaterManager" = None
    self.m_cBotBreakUp: "CBotBreakUp" = None


    # public:  (we are all consenting adults here)

    def GetTargetListManager(self) -> "CTargetListManager":
        return m_pTargetListManager

    def GetBotBreakUp(self) -> "CBotBreakUp":
        return &m_cBotBreakUp
    def GetMeHaterManager(self) -> "CMeHaterManager":
        return &m_cMeHaterManager

    def ChangeAggro(self, hProvoker, byAggroChangeType, dwValue) -> None: ...

    # public:  (we are all consenting adults here)

    def GetBotController(self) -> "CBotAiController":
        return m_pObjectController

    #///////////////////////////////////////////////////////////////
    # PARTY
    # public:  (we are all consenting adults here)

    def GetPartyID(self) -> "PARTYID":
        return m_partyId
    def SetPartyID(self, id) -> None:
        m_partyId = id

    def GetNpcParty(self) -> "CNpcParty":
        return None

    # private:  (we are all consenting adults here)
    self.m_partyId: "PARTYID" = None

    #///////////////////////////////////////////////////////////////
    #	ENTITY


    # protected:  (we are all consenting adults here)

    self.m_vTeleportLoc: "CNtlVector" = None
    self.m_vTeleportDir: "CNtlVector" = None
    self.m_uiTeleportWorldID: "WORLDID" = None
    self.m_byTeleportType: "BYTE" = None

    self.m_vBeforeTeleportLoc: "CNtlVector" = None
    self.m_uiBeforeTeleportWorldID: "WORLDID" = None

    # public:  (we are all consenting adults here)

    def SetTeleportLoc(self, loc) -> None:
        m_vTeleportLoc = loc
    def SetTeleportDir(self, dir) -> None:
        m_vTeleportDir = dir
    def GetTeleportLoc(self) -> "CNtlVector":
        return m_vTeleportLoc
    def GetTeleportDir(self) -> "CNtlVector":
        return m_vTeleportDir
    def SetTeleportWorldID(self, world) -> None:
        m_uiTeleportWorldID = world
    def GetTeleportWorldID(self) -> "WORLDID":
        return m_uiTeleportWorldID


    def SetBeforeTeleportLoc(self, loc) -> None:
        m_vBeforeTeleportLoc = loc
    def GetBeforeTeleportLoc(self) -> "CNtlVector":
        return m_vBeforeTeleportLoc
    def SetBeforeTeleportWorldID(self, world) -> None:
        m_uiBeforeTeleportWorldID = world
    def GetBeforeTeleportWorldID(self) -> "WORLDID":
        return m_uiBeforeTeleportWorldID

    def IsTeleporting(self) -> "bool":
        return GetStateManager().IsCharState(CHARSTATE_TELEPORTING)

    def SetTeleportType(self, byType) -> None:
        m_byTeleportType = byType
    def GetTeleportType(self) -> "BYTE":
        return m_byTeleportType

    def ResetTeleportData(self) -> None:
        m_vTeleportLoc.Reset()
        m_vTeleportDir.Reset()
        m_uiTeleportWorldID = INVALID_WORLDID

    def StartTeleport(self, destLoc, destDir, worldid, byTeleType, directPlayIdx=INVALID_TBLIDX, bSyncDirectPlay=False, bTeleportAnotherServer=False) -> None: ...



    #///////////////////////////////////////////////////////////////
    #	Script
    # public:  (we are all consenting adults here)

    def AddScript(self, pScript) -> "bool": ...
    def RemScript(self, dwScriptID) -> None: ...
    def GetScript(self, dwScriptID) -> "CScriptAlgoObject": ...
    def GetScriptCount(self) -> "int": ...

    def RemAllScript(self) -> None: ...
    def ClearScripts(self) -> None: ...

    def GetFirstScript(self, scripType) -> "CScriptAlgoObject": ...

    def GetScriptMap(self) -> "dict":
        return m_ScriptMap


    # private:  (we are all consenting adults here)

    dict m_ScriptMap




    #///////////////////////////////////////////////////////////////
    #	Dungeon
    # public:  (we are all consenting adults here)

    def SetTMQ(self, pDungeon) -> None:
        m_pTimeQuestDungeon = pDungeon
    def GetTMQ(self) -> "CTimeQuest":
        return m_pTimeQuestDungeon

    # private:  (we are all consenting adults here)

    self.m_pTimeQuestDungeon: "CTimeQuest" = None


# #endif
