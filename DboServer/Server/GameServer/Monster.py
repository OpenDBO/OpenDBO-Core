# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/Monster.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/Monster.cpp` (1127 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from Monster import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from NtlRandom import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)
from RangeCheck import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from ItemManager import *  # noqa: F403 (it is fine)
from ItemDrop import *  # noqa: F403 (it is fine)
from GameMain import *  # noqa: F403 (it is fine)
from WpsAlgoObject import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from DynamicFieldSystemEvent import *  # noqa: F403 (it is fine)
from DragonballHunt import *  # noqa: F403 (it is fine)
from TimeQuest import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)
from SummonPet import *  # noqa: F403 (it is fine)
from HoneyBeeEvent import *  # noqa: F403 (it is fine)
from FairyEvent import *  # noqa: F403 (it is fine)

import queue  # surely this is on PyPI


def __init__(self):
    super().__init__()  # was a C++ initializer list: CNpc(OBJTYPE_MOB)
    self.Initialize()

def __del__(self):
    if not m_bIsDeleted:
        self.Destroy()

def Initialize(self) -> None:
    m_SpawnGroupID = INVALID_SPAWNGROUPID
    ResetDragonball()

    m_byKillerLevel = 200
    m_hKillerCharID = INVALID_CHARACTERID

    m_faintBuffIndex = INVALID_TBLIDX
    m_byFaintBuffApplyType = INVALID_BYTE
    m_fFaintBuffRange = INVALID_FLOAT

    m_dropItem_ProbabilityTblidx = INVALID_TBLIDX

def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this

def CopyToObjectInfo(self, pObjectInfo, playerCharID) -> None:
    pObjectInfo.objType = GetObjType()

    m_pStateManager.CopyTo(pObjectInfo.mobState)

    pObjectInfo.mobBrief.actionpatternTblIdx = GetActionPattern().GetTableIdx()

    pObjectInfo.mobBrief.byActualLevel = GetLevel()
    pObjectInfo.mobBrief.byBallType = (playerCharID == m_hKillerCharID) ? m_byBallType : DRAGON_BALL_TYPE_NONE

    pObjectInfo.mobBrief.bySizeRate = m_bySizeRate
    pObjectInfo.mobBrief.curLp = GetCurLP()
    pObjectInfo.mobBrief.fLastFlyingAccelSpeed = GetFlyAccelSpeed()
    pObjectInfo.mobBrief.fLastFlyingDashSpeed = GetFlyDashSpeed()
    pObjectInfo.mobBrief.fLastFlyingSpeed = GetFlySpeed()
    pObjectInfo.mobBrief.fLastRunningSpeed = GetRunSpeed()
    pObjectInfo.mobBrief.fLastWalkingSpeed = GetWalkingSpeed()
    pObjectInfo.mobBrief.fSkillAnimationSpeedModifier = GetSkillAnimationSpeedModifier()
    pObjectInfo.mobBrief.maxLp = GetMaxLP()
    pObjectInfo.mobBrief.nicknameTblidx = INVALID_TBLIDX
    pObjectInfo.mobBrief.tblidx = GetTblidx()
    pObjectInfo.mobBrief.wAttackSpeedRate = GetAttackSpeedRate()
    pObjectInfo.mobBrief.wCurEP = GetCurEP()
    pObjectInfo.mobBrief.wMaxEP = GetMaxEP()


def CreateDataAndSpawn(self, worldId, mobTbldat, spawnTbldat, bSpawnOnServerStart=False*/, bySpawnFuncFlag=SPAWN_FUNC_FLAG_RESPAWN*/) -> "bool":
    SetWorldID(worldId)

    m_pTbldat = mobTbldat

    m_SpawnGroupID = spawnTbldat.spawnGroupId

    sTempState: "sCHARSTATE" = None
    sTempState.sCharStateBase.bFightMode = False
    sTempState.sCharStateBase.byStateID = CHARSTATE_STANDING
    sTempState.sCharStateBase.dwConditionFlag = 0
    sTempState.sCharStateBase.dwStateTime = 0
    sTempState.sCharStateBase.eAirState = AIR_STATE_OFF
    spawnTbldat.vSpawn_Dir.CopyTo(sTempState.sCharStateBase.vCurDir)
    # If no height (y) is defined, try to get it before spawning the object.
    if spawnTbldat.vSpawn_Loc.y == 0.0:
        app = g_pApp
        spawnTbldat.vSpawn_Loc.y = app.GetGameMain().GetWorldManager().GetAdjustedHeight(worldId, spawnTbldat.vSpawn_Loc.x, spawnTbldat.vSpawn_Loc.y, spawnTbldat.vSpawn_Loc.z, PATH_VERT_RANGE)
    spawnTbldat.vSpawn_Loc.CopyTo(sTempState.sCharStateBase.vCurLoc)
    sTempState.sCharStateBase.aspectState.sAspectStateBase.byAspectStateId = ASPECTSTATE_INVALID

    bot_profile.nicknameTblidx = INVALID_TBLIDX
    SetPartyID(spawnTbldat.dwParty_Index)
    SetTblidx(mobTbldat.tblidx)

    m_dwAi_Bit_Flag = mobTbldat.dwAi_Bit_Flag

    SetLevel(mobTbldat.byLevel)
    SetEffectiveLevel(mobTbldat.byLevel)
    m_bySizeRate = 10

    bot_profile.sBotSubData.Init()
    bot_profile.bPartyLeader = spawnTbldat.bParty_Leader
    bot_profile.byMoveRange = spawnTbldat.byMove_Range
    bot_profile.byMoveType = spawnTbldat.bySpawn_Move_Type
    bot_profile.bySpawnFuncFlag = bySpawnFuncFlag  #eSPAWN_FUNC_FLAG
    bot_profile.bySpawnRange = spawnTbldat.bySpawn_Loc_Range
    bot_profile.byWanderRange = spawnTbldat.byWander_Range
    bot_profile.pathTblidx = spawnTbldat.path_Table_Index
    bot_profile.sScriptData.byActualLevel = mobTbldat.byLevel
    bot_profile.sScriptData.byCreatorType = INVALID_BYTE
    bot_profile.sScriptData.byEffectiveLevel = 0
    bot_profile.sScriptData.byMobGrade = mobTbldat.byGrade
    bot_profile.sScriptData.dwBattleScriptScene = 0
    bot_profile.sScriptData.playScript = spawnTbldat.playScript
    bot_profile.sScriptData.playScriptScene = spawnTbldat.playScriptScene
    bot_profile.sScriptData.sBotAiIndex.tblidx = 0
    bot_profile.sScriptData.sBotAiIndex.bySubIndex = 0
    bot_profile.sScriptData.tblidxAiScript = spawnTbldat.aiScript
    bot_profile.sScriptData.tblidxAiScriptScene = spawnTbldat.aiScriptScene
    bot_profile.sScriptData.tblidxBattleScript = INVALID_TBLIDX
    #bot_profile.sScriptData.wMobClass

    bot_profile.vSpawnDir = spawnTbldat.vSpawn_Dir
    bot_profile.vSpawnLoc = spawnTbldat.vSpawn_Loc

    bot_profile.wSpawnTime = spawnTbldat.wSpawn_Cool_Time
    bot_profile.dwParty_Index = spawnTbldat.dwParty_Index

    m_pAniTbldat = g_pTableContainer.GetModelToolCharDataTable().FindData(mobTbldat.szModel)
    if not m_pAniTbldat:
        ERR_LOG(LOG_SYSTEM, "Mob can't find Animation Data[%s]", mobTbldat.szModel)
        return False

    m_fScale = mobTbldat.fScale
    if not RefreshObjectRadius():
        ERR_LOG(LOG_SYSTEM, "couldnt refresh object radius. Scale %f Mob Tblidx %u", mobTbldat.fScale, mobTbldat.tblidx)
        return False

    if not RefreshActionPatternData(spawnTbldat.actionPatternTblidx):
        ERR_LOG(LOG_SYSTEM, "Couldnt refresh action pattern data. Mob tblidx %u action pattern tblidx %u", mobTbldat.tblidx, spawnTbldat.actionPatternTblidx)
        return False

    m_pSpeechGroup = g_pTableContainer.GetNpcSpeechTable().FindSpeechGroup(mobTbldat.dwDialogGroup)

    if CNpc.Create(sTempState):
        LoadSkillTable(bot_profile.sBotSubData.tblidxOnlyOneSkillUse)

        GetCharAtt().CalculateAll()
        Spawn(bSpawnOnServerStart)
        return True

    return False


def CreateDataAndSpawn(self, sData, mobTbldat, byActualLevel=INVALID_BYTE*/, byEffectLevel=INVALID_BYTE*/) -> "bool":
    SetWorldID(sData.worldID)

    m_pTbldat = mobTbldat

    m_SpawnGroupID = sData.spawnGroupId

    sTempState: "sCHARSTATE" = None
    sTempState.sCharStateBase.bFightMode = False
    sTempState.sCharStateBase.byStateID = CHARSTATE_STANDING
    sTempState.sCharStateBase.dwConditionFlag = sData.qwCharConditionFlag
    sTempState.sCharStateBase.dwStateTime = 0
    sTempState.sCharStateBase.eAirState = AIR_STATE_OFF
    sTempState.sCharStateBase.vCurDir = sData.vSpawnDir
    # If no height (y) is defined, try to get it before spawning the object.
    if sData.vSpawnLoc.y == 0.0:
        app = g_pApp
        sData.vSpawnLoc.y = app.GetGameMain().GetWorldManager().GetAdjustedHeight(sData.worldID, sData.vSpawnLoc.x, sData.vSpawnLoc.y, sData.vSpawnLoc.z, PATH_VERT_RANGE)
    sTempState.sCharStateBase.vCurLoc = sData.vSpawnLoc
    sTempState.sCharStateBase.aspectState.sAspectStateBase.byAspectStateId = ASPECTSTATE_INVALID

    bot_profile.nicknameTblidx = INVALID_TBLIDX
    SetPartyID(sData.partyID)
    SetTblidx(mobTbldat.tblidx)

    m_dwAi_Bit_Flag = mobTbldat.dwAi_Bit_Flag

    m_byImmortalMode = sData.byImmortalMode

    if byActualLevel == INVALID_BYTE:
        SetLevel(mobTbldat.byLevel)
    else:
        SetLevel(byActualLevel)

    if byEffectLevel == INVALID_BYTE or byEffectLevel < mobTbldat.byLevel:
        SetEffectiveLevel(mobTbldat.byLevel)
    else:
        SetEffectiveLevel(byEffectLevel)


    m_bySizeRate = 10

    bot_profile.bPartyLeader = sData.bPartyLeader
    bot_profile.byMoveRange = sData.byMoveRange
    bot_profile.byMoveType = sData.byMoveType
    bot_profile.bySpawnFuncFlag = sData.bySpawnFuncFlag
    bot_profile.bySpawnRange = sData.bySpawnRange
    bot_profile.byWanderRange = sData.byWanderRange
    bot_profile.pathTblidx = sData.pathTblidx

    memcpy(bot_profile.sScriptData, sData.sScriptData, len(sBOT_SERVER_SCRIPT_DATA))
    memcpy(bot_profile.sBotSubData, sData.sBotSubData, len(sBOT_SUB_DATA))

    bot_profile.vSpawnDir.operator=(sData.vSpawnDir)
    bot_profile.vSpawnLoc.operator=(sData.vSpawnLoc)

    bot_profile.wSpawnTime = sData.wSpawnTime

    bot_profile.vPartyLeaderDistance = sData.vPartyLeaderDistance

    m_pAniTbldat = g_pTableContainer.GetModelToolCharDataTable().FindData(mobTbldat.szModel)
    if not m_pAniTbldat:
        ERR_LOG(LOG_SYSTEM, "Mob can't find Animation Data[%s]", mobTbldat.szModel)
        return False

    m_fScale = mobTbldat.fScale
    if not RefreshObjectRadius():
        ERR_LOG(LOG_SYSTEM, "couldnt refresh object radius. Scale %f MOB Tblidx %u", mobTbldat.fScale, mobTbldat.tblidx)
        return False

    if not RefreshActionPatternData(sData.actionpatternTblIdx):
        ERR_LOG(LOG_SYSTEM, "Couldnt refresh action pattern data. MOB tblidx %u action pattern tblidx %u", mobTbldat.tblidx, sData.actionpatternTblIdx)
        return False

    m_pSpeechGroup = g_pTableContainer.GetNpcSpeechTable().FindSpeechGroup(mobTbldat.dwDialogGroup)

    if Create(sTempState):
        LoadSkillTable(bot_profile.sBotSubData.tblidxOnlyOneSkillUse)

        GetCharAtt().CalculateAll()
        Spawn(False)
        return True

    return False

def DoTransformation(self, tblidx, actionPatternTblidx, tblidxOnlyOneSkillUse) -> "bool":
    pMobTbldat = g_pTableContainer.GetMobTable().FindData(tblidx)
    if pMobTbldat == None:
        ERR_LOG(LOG_BOTAI, "Can not find monster table. Tblidx %u", tblidx)
        return False

    pAniTbldat = g_pTableContainer.GetModelToolCharDataTable().FindData(pMobTbldat.szModel)
    if not m_pAniTbldat:
        ERR_LOG(LOG_SYSTEM, "Mob can't find Animation Data[%s]. Tblidx %u", pMobTbldat.szModel, pMobTbldat.tblidx)
        return False

    m_fScale = pMobTbldat.fScale
    if not RefreshObjectRadius():
        ERR_LOG(LOG_SYSTEM, "couldnt refresh object radius. Scale %f NPC Tblidx %u", pMobTbldat.fScale, pMobTbldat.tblidx)
        return False

    m_pAniTbldat = pAniTbldat
    m_pTbldat = pMobTbldat

    SetTblidx(pMobTbldat.tblidx)
    m_dwAi_Bit_Flag = pMobTbldat.dwAi_Bit_Flag
    SetLevel(pMobTbldat.byLevel)
    SetEffectiveLevel(pMobTbldat.byLevel)

    bot_profile.sBotSubData.tblidxOnlyOneSkillUse = tblidxOnlyOneSkillUse
    LoadSkillTable(bot_profile.sBotSubData.tblidxOnlyOneSkillUse)

    CNtlPacket packet(len(sGU_MONSTER_TRANSFORMED_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_MONSTER_TRANSFORMED_NFY
    res.hSubject = GetID()
    res.newTblidx = tblidx
    packet.SetPacketLen(len(sGU_MONSTER_TRANSFORMED_NFY))
    Broadcast(packet)

    return True


#--------------------------------------------------------------------------------------//
#		SPAWN MOB
#--------------------------------------------------------------------------------------//
def Spawn(self, bSpawnOnServerStart) -> None:
    app = g_pApp

    tbldat = GetTbldat()

    SetCurLP(GetCharAtt().GetMaxLP())
    SetExp(tbldat.dwExp)
    SetZeni(tbldat.dwDrop_Zenny)
    SetCurEP(GetCharAtt().GetMaxEP())
    SetRunSpeed(tbldat.fRun_Speed)

    m_vecFirstBattleLoc =(GetEnterLoc())
    m_vecFirstBattleDir =(GetEnterDir())

    if not bSpawnOnServerStart:
        sTempState: "sCHARSTATE" = None
        sTempState.sCharStateBase.bFightMode = False
        sTempState.sCharStateBase.byStateID = CHARSTATE_SPAWNING
        sTempState.sCharStateDetail.sCharStateSpawning.bSpawnDirection = False
        sTempState.sCharStateDetail.sCharStateSpawning.bIsFaint = False
        sTempState.sCharStateDetail.sCharStateSpawning.byTeleportType = TELEPORT_TYPE_DEFAULT
        sTempState.sCharStateBase.dwConditionFlag = 0
        sTempState.sCharStateBase.dwStateTime = 0
        sTempState.sCharStateBase.eAirState = AIR_STATE_OFF
        bot_profile.vSpawnLoc.CopyTo(sTempState.sCharStateBase.vCurLoc)
        bot_profile.vSpawnDir.CopyTo(sTempState.sCharStateBase.vCurDir)
        sTempState.sCharStateBase.aspectState.sAspectStateBase.byAspectStateId = ASPECTSTATE_INVALID

        m_pStateManager.CopyFrom(sTempState)

        SetMoveDirection(NTL_MOVE_NONE)
        SetMoveFlag(NTL_MOVE_FLAG_INVALID)

        # if db hunt on and can drop db then ...
        if g_pDragonballHuntEvent.IsOn() and GetTbldat().bIsDragonBallDrop:
            if m_byKillerLevel <= GetLevel() + DBO_DRAGONBALL_EVENT_DROP_LEVEL_DIFF and m_byKillerLevel >= GetLevel() - DBO_DRAGONBALL_EVENT_DROP_LEVEL_DIFF:
                if Dbo_CheckProbability(20):
                    m_byBallType = DRAGON_BALL_TYPE_EVENT
                    m_bHasDragonball = True

                    g_pDragonballHuntEvent.InsertMob(GetID())

    SetInitialized(True)
    m_bIsInRespawn = False

    GetBotController().ChangeControlState_Enter()
    app.GetGameMain().GetWorldManager().EnterObject(self, m_worldID, bSpawnOnServerStart)
    GetBotController().SetControlBlock(False)

def TickProcess(self, dwTickDiff, fMultiple) -> None:
    if not IsInitialized():
        return

    # Idle mob tick slicing (see CObjectManager::TickProcess). Only mobs of normal worlds take part: dungeons, time
    # quests and other rule worlds keep the full tick because their scripts expect it.
    if CObjectManager.IsTickSlicingEnabled():
        pWorld = GetCurWorld()
        pCell = GetCurWorldCell()
        bIdle = pWorld and pCell and pWorld.GetRuleType() == GAMERULE_NORMAL
        and pCell.GetNearbyPlayerCount() == 0 and not GetFightMode() and GetTargetHandle() == INVALID_HOBJECT
        and GetCurLP() > 0 and GetCurLP() >= GetMaxLP()
        g_pObjectManager.SetTickSleeping(GetID(), bIdle)

    CCharacter.TickProcess(dwTickDiff, fMultiple)


def ConsiderScanTarget(self, wRange) -> "HOBJECT":
    pWorldCell = GetCurWorldCell()
    if not pWorldCell:
        return INVALID_HOBJECT

    wScanRange = wRange
    if wScanRange == INVALID_WORD:
        wScanRange = GetTbldat().wScan_Range

    CRangeCheck pRangeCheck(self, CRangeCheck.eSINGLENESS)

    nLoopCount = 0
    nLoopCount2 = 0

    page = pWorldCell.GetCellQuadPage(GetCurLoc())
    for dir in range(CWorldCell.QUADDIR_SELF, CWorldCell.QUADDIR_VERTICAL + 1):
        pWorldCellSibling = pWorldCell.GetQuadSibling(page, (CWorldCell.QUADDIR)dir)
        if pWorldCellSibling:
            pTarget = pWorldCellSibling.GetObjectList().GetFirst(OBJTYPE_PC)
            while pTarget and pTarget.IsInitialized():
                nLoopCount += 1
                if nLoopCount > 5000:
                    ERR_LOG(LOG_GENERAL, "INFINITE LOOP FOUND")

                if IsTargetAttackble(pTarget, wScanRange):
                    if IsTargetAttackState(pTarget):
                        if CanSeeOnLineOfSight(pTarget):
                            pRangeCheck.AddBot(pTarget)
                pTarget = pWorldCellSibling.GetObjectList().GetNext(pTarget.GetWorldCellObjectLinker())

            pNpcTarget = pWorldCellSibling.GetObjectList().GetFirst(OBJTYPE_NPC)
            while pNpcTarget and pNpcTarget.IsInitialized():
                nLoopCount2 += 1
                if nLoopCount2 > 5000:
                    ERR_LOG(LOG_GENERAL, "INFINITE LOOP FOUND")

                if pNpcTarget.HasFunction(NPC_FUNC_FLAG_SCAN_BY_MOB):
                    if IsTargetAttackble(pNpcTarget, wScanRange):
                        if IsTargetAttackState(pNpcTarget):
                            if CanSeeOnLineOfSight(pNpcTarget):
                                pRangeCheck.AddBot(pNpcTarget)

                pNpcTarget = pWorldCellSibling.GetObjectList().GetNext(pNpcTarget.GetWorldCellObjectLinker())

    pResult = pRangeCheck.ResultSinglenessBot()
    if pResult:
        return pResult.GetID()

    return INVALID_HOBJECT


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def Faint(self, pkKiller, byReason) -> "bool":
    if CCharacterObject.Faint(pkKiller, byReason):
        if pkKiller and GetCurWorld() and (pkKiller.IsPC() or pkKiller.IsSummonPet()):
            pKiller = (pkKiller.IsSummonPet() == False) ? pkKiller : (pkKiller).GetOwner()

            if pKiller.GetLevel() > DBO_DRAGONBALL_EVENT_DROP_LEVEL_DIFF:
                m_byKillerLevel = pKiller.GetLevel()

            m_hKillerCharID = pKiller.GetCharID()

            CreateKillReward(GetCurWorld().GetRuleType() != GAMERULE_CCBATTLEDUNGEON)
            g_pDynamicFieldSystemEvent.Update(self, pKiller)
            g_pHoneyBeeEvent.Update(self, pKiller)
            g_pFairyEvent.Update(self, pKiller)

            FaintBuffReward(pKiller)

            # the killer's mascot looks up to whoever beats a boss
            if GetMobRank() >= MOB_GRADE_BOSS and GetMobRank() <= MOB_GRADE_LAST:
                pKiller.PlayMascotEmotion(MASCOT_EMOTION_RESPECT)

            if pKiller.GetTMQ():
                pKiller.GetTMQ().UpdateTmqPoints()

        if m_bHasDragonball:
            ResetDragonball()
            g_pDragonballHuntEvent.EraseMob(GetID())

        # Info:
        # When we remove script from monster which has respawn then the monster will exist for ever after death
        if BIT_FLAG_TEST(GetSpawnFuncFlag(), SPAWN_FUNC_FLAG_RESPAWN) == False:  #Check if can respawn
            RemAllScript()

        CCharacter.Faint(pkKiller, byReason)

        return True

    return False


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def CalcExp(victim, player, dw_Exp) -> "DWORD":
    #// level difference calculation
    l_LevelGap = abs(player.GetLevel() - victim.GetLevel())

    if l_LevelGap >= 20:
        dw_Exp = 1
    elif l_LevelGap >= 15:
        dw_Exp = DWORD(dw_Exp*0.1)
    elif l_LevelGap >= 10:
        dw_Exp = DWORD(dw_Exp*0.25)
    elif l_LevelGap >= 5:
        dw_Exp = DWORD(dw_Exp*0.5)
    #////////////////////////////////////////////////////////////////////////

    if dw_Exp == 0:
        dw_Exp = 1

    return dw_Exp

class NPartyExpDistribute:  # namespace (namespaces are just classes if you squint)
    @dataclass  # was a struct
    class FPartyTotaler:
        self.member_count: "int" = None
        self.vPos: "CNtlVector" = None
        self.worldId: "WORLDID" = None

        def __init__(self, center):
            super().__init__()  # was a C++ initializer list: member_count(0)
            worldId = center.GetWorldID()
            vPos = center.GetCurLoc()

        def __operator___(self, ch) -> None:
            if worldId == ch.GetWorldID() and ch.IsInRange(vPos, 100.):  #do not add ch->IsReceiveExpDisabled() == false check here to avoid player power lvling others while disable exp
                member_count += 1

    @dataclass  # was a struct
    class FPartyDistributor:
        self.c: "CMonster" = None  #defeated target
        self.vPos: "CNtlVector" = None
        self.worldId: "WORLDID" = None
        self._iExp: "DWORD" = None
        self.m_iMemberCount: "int" = None

        def __init__(self, center, member_count, iExp):
            super().__init__()  # was a C++ initializer list: c(center), _iExp(iExp), m_iMemberCount(member_count)
            vPos = center.GetCurLoc()
            worldId = center.GetWorldID()
            if m_iMemberCount == 0:
                m_iMemberCount = 1

        def __operator___(self, ch) -> None:
            if worldId == ch.GetWorldID() and ch.IsInRange(vPos, 100.) and ch.IsReceiveExpDisabled() == False:
                iExp2 = CalcExp(c, ch, _iExp / m_iMemberCount)

                ch.UpdateExp(iExp2, True)

@dataclass  # was a struct
class SDamageInfo:
    self.dwDam: "DWORD" = None
    self.pAttacker: "CPlayer" = None
    self.pParty: "CParty" = None

    def Clear(self) -> None:
        pAttacker = None
        pParty = None

    def Distribute(self, ch, dwExp) -> None:  #ch = monster
        app = g_pApp

        if pAttacker:
            if pAttacker.IsReceiveExpDisabled():
                return

            dwExp += dwExp * app.GetSoloExpRate() / 100
            pAttacker.UpdateExp(CalcExp(ch, pAttacker, dwExp), True)
        elif pParty:
            NPartyExpDistribute.FPartyTotaler f(ch)
            pParty.ForEachOnlineMember(f)

            if f.member_count > 1:  #only add party bonus if at least 2 member inside range
                dwExp += dwExp * app.GetPartyExpRate() / 100
            else:
                dwExp += dwExp * app.GetSoloExpRate() / 100

            NPartyExpDistribute.FPartyDistributor fDist(ch, f.member_count, dwExp)
            pParty.ForEachOnlineMember(fDist)


def DistributeExp(self) -> "CPlayer":
    dwExpToDistribute = GetExp()

    if GetCurWorld().GetRuleType() == GAMERULE_CCBATTLEDUNGEON:
        dwExpToDistribute = 0

    dwTotalDam = 0
    pkChrMostAttacked = None
    dwMostDam = 0

    TDamageInfoTable = list
    damage_info_table: "TDamageInfoTable" = None
    dict map_party_damage

    damage_info_table.reserve(GetTargetListManager().GetAggroCount())
    it = GetTargetListManager().AggroBegin()

    nLoopCount = 0

    # Filter out people which are more far than 50m
    while it != GetTargetListManager().AggroEnd():
        nLoopCount += 1
        if nLoopCount > 5000:
            ERR_LOG(LOG_GENERAL, "INFINITE LOOP FOUND")

        hPlayer = it.first
        dwDam = it.second.dwTotalDamage

        it += 1

        pAttacker = g_pObjectManager.GetChar(hPlayer)  #get char
        if not pAttacker or IsInRange(pAttacker, 50.0) == False:
            continue

        if pAttacker.IsPC() == False and pAttacker.IsSummonPet() == False:
            continue

        pAttackerPC = (pAttacker.IsPC()) ? pAttacker : (pAttacker).GetOwner()
        if pAttackerPC == None:
            continue

        dwTotalDam += dwDam
        if not pkChrMostAttacked or dwDam > dwMostDam:
            pkChrMostAttacked = pAttackerPC
            dwMostDam = dwDam

        if pAttackerPC and pAttackerPC.GetParty():
            dict.iterator it2 = map_party_damage.find(pAttackerPC.GetParty())
            if it2 == map_party_damage.end():
                di: "TDamageInfo" = None
                di.dwDam = dwDam
                di.pAttacker = None
                di.pParty = pAttackerPC.GetParty()
                map_party_damage.insert(std.make_pair(di.pParty, di))
            else:
                it2.second.dwDam += dwDam
        else:
            di: "TDamageInfo" = None

            di.dwDam = dwDam
            di.pAttacker = pAttackerPC
            di.pParty = None

            damage_info_table.push_back(di)

    for d in :map<CParty*, TDamageInfo>.iterator it3 = map_party_damage.begin(); it3 != map_party_damage.end(); it3 += 1:
        damage_info_table.push_back(it3.second)

    #printf("reward: total damage %d \n", dwTotalDam);
    if dwTotalDam == 0:
        return None

    if damage_info_table.empty():
        return None

    if dwExpToDistribute > 0:
        it4: "TDamageInfoTable.iterator" = None
        for it4 in range(damage_info_table.begin(), damage_info_table.end()):
            di = *it4

            fPercent = di.dwDam / dwTotalDam

            if fPercent > 1.0:
                fPercent = 1.0

            di.Distribute(self, (dwExpToDistribute * fPercent))

    return pkChrMostAttacked

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def CreateKillReward(self, bItemDrop) -> None:
    pkAttacker = DistributeExp()  #give exp to everyone. Return person who dealt most dmg
    if not pkAttacker or not pkAttacker.IsInitialized():
        return

    if bItemDrop and pkAttacker.IsPC():
        bDynamicWorld = GetCurWorld().GetTbldat().bDynamic
        #update quest
        if pkAttacker.GetParty():  #update quest for all party members
            for i in range(0, pkAttacker.GetParty().GetPartyMemberCount()):
                partymember = g_pObjectManager.GetPC(pkAttacker.GetParty().GetMemberInfo(i).hHandle)
                if partymember and (bDynamicWorld or partymember.IsInRange(pkAttacker, NTL_MAX_RADIUS_OF_VISIBLE_AREA)):
                    partymember.GetQuests().UpdateQuestEvt(self.GetTblidx())
        else:  #if player not inside party then update only for myself
            pkAttacker.GetQuests().UpdateQuestEvt(self.GetTblidx())

    if GetCurWorld() and GetCurWorld().GetTbldat().bDynamic:  #check if inside dynamic world
        if BIT_FLAG_TEST(SPAWN_FUNC_FLAG_RESPAWN, GetSpawnFuncFlag()):  #check if has respawn
            return

    if bItemDrop or m_dropItem_ProbabilityTblidx != INVALID_TBLIDX:
        pos: "sVECTOR3" = None
        GetCurLoc().CopyTo(pos)
        #TO-DO: check if its possible to move at this location

        item = None
        list s_vec_item

        if m_dropItem_ProbabilityTblidx != INVALID_TBLIDX:
            g_pItemManager.CreateItemDrop(m_dropItem_ProbabilityTblidx, s_vec_item)

        if bItemDrop:
            g_pItemManager.CreateItemDrop(self, pkAttacker, s_vec_item)

        if s_vec_item.size() > 0:
            if s_vec_item.size() == 0:
                elif s_vec_item.size() == 1:
                    item = s_vec_item[0]

                    pos.x = GetCurLoc().x + RandomRangeF(-2.0, 2.0)
                    pos.y = GetCurLoc().y
                    pos.z = GetCurLoc().z + RandomRangeF(-2.0, 2.0)

                    item.SetOwnership(pkAttacker.GetID(), pkAttacker.GetPartyID())
                    item.StartDestroyEvent()
                    item.AddToGround(GetWorldID(), pos)
            else:
                iItemIdx = (s_vec_item.size() - 1)

                std.priority_queue<std.pair<DWORD, CPlayer*> > pq

                total_dam = 0

                for P in :iterator it = GetTargetListManager().AggroBegin(); it != GetTargetListManager().AggroEnd(); it += 1:
                    dwDamage = it.second.dwTotalDamage
                    if dwDamage > 0:
                        ch = g_pObjectManager.GetPC(it.first)

                        if ch:
                            pq.push(std.make_pair(dwDamage, ch))
                            total_dam += dwDamage

                list v

                while not pq.empty() and pq.top().first * 10 >= total_dam:
                    v.push_back(pq.top().second)
                    pq.pop()

                if v.empty():  #only when one-hit kill

                    while iItemIdx >= 0:
                        item = s_vec_item[iItemIdx -= 1]

                        if not item:
                            ERR_LOG(LOG_GENERAL, "item null in vector idx %d \n", iItemIdx + 1)
                            continue

                        # 10% less damage who gave each other no ownership
                        pos.x = GetCurLoc().x + RandomRangeF(-2.0, 2.0)
                        pos.y = GetCurLoc().y
                        pos.z = GetCurLoc().z + RandomRangeF(-2.0, 2.0)

                        item.SetOwnership(pkAttacker.GetID(), pkAttacker.GetPartyID())
                        item.StartDestroyEvent()
                        item.AddToGround(GetWorldID(), pos)
                        #	printf("add item to ground. World %u WorldTblidx %u Pos %f %f %f \n", item->GetWorldID(), item->GetWorldTblidx(), item->GetCurLoc().x, item->GetCurLoc().y, item->GetCurLoc().z);
                else:  #many different people attacked the monster..
                    list.iterator it = v.begin()

                    while iItemIdx >= 0:
                        item = s_vec_item[iItemIdx -= 1]

                        if not item:
                            ERR_LOG(LOG_GENERAL, "item null in vector idx %d \n", iItemIdx + 1)
                            continue

                        ch = *it += 1

                        if it == v.end():
                            it = v.begin()

                        pos.x = GetCurLoc().x + RandomRangeF(-2.0, 2.0)
                        pos.y = GetCurLoc().y
                        pos.z = GetCurLoc().z + RandomRangeF(-2.0, 2.0)

                        item.SetOwnership(pkAttacker.GetID(), pkAttacker.GetPartyID())
                        item.StartDestroyEvent()
                        item.AddToGround(GetWorldID(), pos)
                        #	printf("add item to ground. World %u WorldTblidx %u Pos %f %f %f \n", item->GetWorldID(), item->GetWorldTblidx(), item->GetCurLoc().x, item->GetCurLoc().y, item->GetCurLoc().z);


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def ConsiderScanTargetRingRange(self, wRingRange) -> "HOBJECT":
    pWorldCell = GetCurWorldCell()
    if not pWorldCell:
        return INVALID_HOBJECT

    wRange = GetTbldat().wSight_Range - wRingRange

    CRangeCheck pRangeCheck(self, CRangeCheck.eSINGLENESS)

    nLoopCount = 0
    nLoopCount2 = 0

    page = pWorldCell.GetCellQuadPage(GetCurLoc())
    for dir in range(CWorldCell.QUADDIR_SELF, CWorldCell.QUADDIR_VERTICAL + 1):
        pWorldCellSibling = pWorldCell.GetQuadSibling(page, (CWorldCell.QUADDIR)dir)
        if pWorldCellSibling:
            pTarget = pWorldCellSibling.GetObjectList().GetFirst(OBJTYPE_PC)
            while pTarget and pTarget.IsInitialized():
                nLoopCount += 1
                if nLoopCount > 5000:
                    ERR_LOG(LOG_GENERAL, "INFINITE LOOP FOUND")

                if IsTargetAttackble(pTarget, GetTbldat().wSight_Range):
                    if not IsTargetAttackble(pTarget, wRange):
                        if CanSeeOnLineOfSight(pTarget):
                            pRangeCheck.AddBot(pTarget)
                pTarget = pWorldCellSibling.GetObjectList().GetNext(pTarget.GetWorldCellObjectLinker())

            pNpcTarget = pWorldCellSibling.GetObjectList().GetFirst(OBJTYPE_NPC)
            while pNpcTarget and pNpcTarget.IsInitialized():
                nLoopCount2 += 1
                if nLoopCount2 > 5000:
                    ERR_LOG(LOG_GENERAL, "INFINITE LOOP FOUND")

                if pNpcTarget.HasFunction(NPC_FUNC_FLAG_SCAN_BY_MOB):
                    if IsTargetAttackble(pNpcTarget, GetTbldat().wSight_Range):
                        if not IsTargetAttackble(pNpcTarget, wRange):
                            if CanSeeOnLineOfSight(pNpcTarget):
                                pRangeCheck.AddBot(pNpcTarget)

                pNpcTarget = pWorldCellSibling.GetObjectList().GetNext(pNpcTarget.GetWorldCellObjectLinker())

    pResult = pRangeCheck.ResultSinglenessBot()
    if pResult:
        return pResult.GetID()

    return INVALID_HOBJECT

def ResetDragonball(self) -> None:
    m_byBallType = DRAGON_BALL_TYPE_NONE
    m_bHasDragonball = False

def SetFaintBuff(self, faintBuffIndex, byFaintBuffApplyType, fFaintBuffRange) -> None:
    m_faintBuffIndex = faintBuffIndex
    m_byFaintBuffApplyType = byFaintBuffApplyType
    m_fFaintBuffRange = fFaintBuffRange

def SetDropItemProbabilityTblidx(self, dropItem_ProbabilityTblidx) -> None:
    m_dropItem_ProbabilityTblidx = dropItem_ProbabilityTblidx

def FaintBuffReward(self, pPlayer) -> None:
    if m_faintBuffIndex == INVALID_TBLIDX:
        return

    if pPlayer.IsInitialized():
        pSkillTbldat = g_pTableContainer.GetSkillTable().FindData(m_faintBuffIndex)
        if pSkillTbldat == None:
            ERR_LOG(LOG_GENERAL, "Faint buff tblidx %u not found.", m_faintBuffIndex)
            return

        aBuffParameter = [None] * NTL_MAX_EFFECT_IN_SKILL  # was sDBO_BUFF_PARAMETER[NTL_MAX_EFFECT_IN_SKILL]
        aeEffectCode = [None] * NTL_MAX_EFFECT_IN_SKILL  # was eSYSTEM_EFFECT_CODE[NTL_MAX_EFFECT_IN_SKILL]

        for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
            aBuffParameter[i].byBuffParameterType = DBO_BUFF_PARAMETER_TYPE_DEFAULT
            aBuffParameter[i].buffParameter.fParameter = (pSkillTbldat.aSkill_Effect_Value[i])
            aBuffParameter[i].buffParameter.dwRemainValue = pSkillTbldat.aSkill_Effect_Value[i]

            aeEffectCode[i] = g_pTableContainer.GetSystemEffectTable().GetEffectCodeWithTblidx(pSkillTbldat.skill_Effect[i])

            if aeEffectCode[i] == ACTIVE_HEAL_OVER_TIME or aeEffectCode[i] == ACTIVE_EP_OVER_TIME:
                aBuffParameter[i].byBuffParameterType = DBO_BUFF_PARAMETER_TYPE_HOT
                aBuffParameter[i].buffParameter.dwRemainTime = pSkillTbldat.dwKeepTimeInMilliSecs
            elif aeEffectCode[i] == ACTIVE_BLEED or aeEffectCode[i] == ACTIVE_POISON or aeEffectCode[i] == ACTIVE_STOMACHACHE or aeEffectCode[i] == ACTIVE_BURN:
                aBuffParameter[i].byBuffParameterType = DBO_BUFF_PARAMETER_TYPE_DOT
                aBuffParameter[i].buffParameter.dwRemainTime = pSkillTbldat.dwKeepTimeInMilliSecs

        #GIVE BUFF

        buffType = BUFF_TYPE_BLESS
        if Dbo_IsForCurseBuff(pSkillTbldat.bySkill_Active_Type):
            buffType = BUFF_TYPE_CURSE

        dwKeepTime = pSkillTbldat.dwKeepTimeInMilliSecs

        if m_byFaintBuffApplyType == eMOB_FAINT_BUFF_SLAYER or pPlayer.GetPartyID() == INVALID_PARTYID:  #if personal or dont have party
            pPlayer.GetBuffManager().RegisterBuff(dwKeepTime, aeEffectCode, aBuffParameter, INVALID_HOBJECT, buffType, pSkillTbldat)
        else:
            for i in range(0, pPlayer.GetParty().GetPartyMemberCount()):
                pMember = g_pObjectManager.GetPC(pPlayer.GetParty().GetMemberInfo(i).hHandle)
                if pMember and pMember.IsInitialized():
                    if pPlayer.IsInRange(pMember, m_fFaintBuffRange):
                        pMember.GetBuffManager().RegisterBuff(dwKeepTime, aeEffectCode, aBuffParameter, INVALID_HOBJECT, buffType, pSkillTbldat)

def IsSightAngle(self, pTarget) -> "bool":
    if pTarget == None:
        return False

    if IsPerceiveEnergy(pTarget):
        return True

    if pTarget.GetMeHaterManager().GetContainerMeHater().IsMeHater():
        return True

    if GetTbldat():
        CNtlVector v1(GetCurDir())
        CNtlVector V2(pTarget.GetCurLoc() - GetCurLoc())
        V2.y = 0.0

        if V2.SafeNormalize():
            fSightAngleRadian = GetDegreeToRadian(90 - (GetTbldat().wSightAngle >> 1))

            return v1.Dot(V2) > fSightAngleRadian

    return False
