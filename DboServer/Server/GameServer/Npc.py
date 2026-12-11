# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/Npc.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/Npc.cpp` (2498 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlRandom import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)
from ActionPatternSystem import *  # noqa: F403 (it is fine)
from RangeCheck import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from GameMain import *  # noqa: F403 (it is fine)
from NtlNavi import *  # noqa: F403 (it is fine)

from BusSystem.h_.._HERE___include_Npc.h__include_NtlPacketGU import *  # noqa: F403 (it is fine)


def __init__(self, eObjType=OBJTYPE_NPC*/):
    super().__init__()  # was a C++ initializer list: CCharacter(eObjType)
    self.Initialize()

def __del__(self):
    if not m_bIsDeleted:
        self.Destroy()



def CopyToObjectInfo(self, pObjectInfo, playerCharID) -> None:
    pObjectInfo.objType = GetObjType()
    match GetObjType():
        case OBJTYPE_NPC:
            m_pStateManager.CopyTo(pObjectInfo.npcState)

            pObjectInfo.npcBrief.actionpatternTblIdx = GetActionPattern().GetTableIdx()
            pObjectInfo.npcBrief.bIsEnemyPc = m_eRelationPc == RELATION_TYPE_ENEMY
            pObjectInfo.npcBrief.bySizeRate = m_bySizeRate
            pObjectInfo.npcBrief.curLp = GetCurLP()
            pObjectInfo.npcBrief.fLastFlyingAccelSpeed = GetFlyAccelSpeed()
            pObjectInfo.npcBrief.fLastFlyingDashSpeed = GetFlyDashSpeed()
            pObjectInfo.npcBrief.fLastFlyingSpeed = GetFlySpeed()
            pObjectInfo.npcBrief.fLastRunningSpeed = GetRunSpeed()
            pObjectInfo.npcBrief.fLastWalkingSpeed = GetWalkingSpeed()
            pObjectInfo.npcBrief.fSkillAnimationSpeedModifier = GetSkillAnimationSpeedModifier()
            pObjectInfo.npcBrief.maxLp = GetMaxLP()
            pObjectInfo.npcBrief.nicknameTblidx = bot_profile.nicknameTblidx
            pObjectInfo.npcBrief.tblidx = GetTblidx()
            pObjectInfo.npcBrief.wAttackSpeedRate = GetAttackSpeedRate()
            pObjectInfo.npcBrief.wCurEP = GetCurEP()
            pObjectInfo.npcBrief.wMaxEP = GetMaxEP()
        break

        case OBJTYPE_ITEM_PET:
            pass  # TODO(snake): port the rest of this

        break

        case OBJTYPE_DYNAMIC:
            pass  # TODO(snake): port the rest of this

        break

        case _:
            ERR_LOG(LOG_USER, "Spawn Obj type %d not added ! TO-DO !!!", GetObjType())
            break


def Initialize(self) -> None:
    m_bStandAlone = True
    m_bIsInRespawn = False

    SetLinkPc(INVALID_CHARACTERID, INVALID_HOBJECT)

    m_eRelationPc = INVALID_RELATION_TYPE
    m_pPathFinder = None
    m_bPlayScriptEnd = False
    m_dwAi_Bit_Flag = 0

    bot_profile.bPartyLeader = False
    bot_profile.sScriptData.Init()
    bot_profile.sBotSubData.Init()

    m_dwElapsedTimeSinceCheatingTargetSet = 0
    m_bIsChasingCheatingTarget = False
    m_bIsRetreat = False
    SetTimid(TIMID_NORMAL, 0.0)
    m_nActionStatusFlag = 0

    m_dwChangeAttackTargetDelayTime = 5000
    m_bIsChangeTargetWait = False

    m_pEscortManager = None
    m_pSpeechGroup = None

    m_partyPtr = INVALID_NPCPARTY_PTR
    m_dwLastHasNearbyPlayerQuadTime = 0
    m_bCacheHasNearbyPlayerQuad = False


def Destroy(self) -> None:
    SAFE_DELETE(m_pPathFinder)
    SAFE_DELETE(m_pEscortManager)

    m_cControlStateManager.Destroy()


def Create(self, sCharState) -> "bool":
    if CCharacter.Create(sCharState):
        m_pPathFinder = CreatePathFinder()
        if not m_pPathFinder:
            return False

        m_pEscortManager = CreateEscortManager()
        if not m_pEscortManager:
            return False

        if not PrepareControlStateManager():
            return False

        if not PrepareHelpMeListManager():
            return False

        return True

    return False



def CreateDataAndSpawn(self, worldId, npcTbldat, spawnTbldat, bSpawnOnServerStart=False*/, bySpawnFuncFlag=SPAWN_FUNC_FLAG_RESPAWN*/) -> "bool":
    SetWorldID(worldId)

    m_pTbldat = npcTbldat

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
    SetTblidx(npcTbldat.tblidx)

    m_dwAi_Bit_Flag = npcTbldat.dwAi_Bit_Flag

    SetLevel(npcTbldat.byLevel)
    SetEffectiveLevel(npcTbldat.byLevel)
    m_bySizeRate = 10

    bot_profile.sBotSubData.Init()
    bot_profile.bPartyLeader = spawnTbldat.bParty_Leader
    bot_profile.byMoveRange = spawnTbldat.byMove_Range
    bot_profile.byMoveType = spawnTbldat.bySpawn_Move_Type
    bot_profile.bySpawnFuncFlag = bySpawnFuncFlag  #eSPAWN_FUNC_FLAG
    bot_profile.bySpawnRange = spawnTbldat.bySpawn_Loc_Range
    bot_profile.byWanderRange = spawnTbldat.byWander_Range
    bot_profile.pathTblidx = spawnTbldat.path_Table_Index
    bot_profile.sScriptData.byActualLevel = npcTbldat.byLevel
    bot_profile.sScriptData.byCreatorType = INVALID_BYTE
    bot_profile.sScriptData.byEffectiveLevel = 0
    bot_profile.sScriptData.byMobGrade = npcTbldat.byGrade
    bot_profile.sScriptData.dwBattleScriptScene = INVALID_DWORD
    bot_profile.sScriptData.playScript = spawnTbldat.playScript
    bot_profile.sScriptData.playScriptScene = spawnTbldat.playScriptScene
    bot_profile.sScriptData.sBotAiIndex.tblidx = INVALID_TBLIDX
    bot_profile.sScriptData.sBotAiIndex.bySubIndex = INVALID_BYTE
    bot_profile.sScriptData.tblidxAiScript = spawnTbldat.aiScript
    bot_profile.sScriptData.tblidxAiScriptScene = spawnTbldat.aiScriptScene
    bot_profile.sScriptData.tblidxBattleScript = INVALID_TBLIDX
    #bot_profile.sScriptData.wMobClass

    spawnTbldat.vFollowDistance.CopyTo(bot_profile.vPartyLeaderDistance)


    bot_profile.vSpawnDir.operator=(spawnTbldat.vSpawn_Dir)
    bot_profile.vSpawnLoc.operator=(spawnTbldat.vSpawn_Loc)

    bot_profile.wSpawnTime = spawnTbldat.wSpawn_Cool_Time

    m_pAniTbldat = g_pTableContainer.GetModelToolCharDataTable().FindData(npcTbldat.szModel)
    if not m_pAniTbldat:
        ERR_LOG(LOG_SYSTEM, "Mob can't find Animation Data[%s]", npcTbldat.szModel)
        return False

    m_fScale = npcTbldat.fScale
    if not RefreshObjectRadius():
        ERR_LOG(LOG_SYSTEM, "couldnt refresh object radius. Scale %f NPC Tblidx %u", npcTbldat.fScale, npcTbldat.tblidx)
        return False

    if not RefreshActionPatternData(spawnTbldat.actionPatternTblidx):
        ERR_LOG(LOG_SYSTEM, "Couldnt refresh action pattern data. NPC tblidx %u action pattern tblidx %u", npcTbldat.tblidx, spawnTbldat.actionPatternTblidx)
        return False

    m_pSpeechGroup = g_pTableContainer.GetNpcSpeechTable().FindSpeechGroup(npcTbldat.dwDialogGroup)

    if Create(sTempState):
        LoadSkillTable(bot_profile.sBotSubData.tblidxOnlyOneSkillUse)

        GetCharAtt().CalculateAll()
        Spawn(bSpawnOnServerStart)
        return True

    return False


def CreateDataAndSpawn(self, sData, npcTbldat) -> "bool":
    SetWorldID(sData.worldID)

    m_pTbldat = npcTbldat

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
    SetTblidx(npcTbldat.tblidx)

    m_dwAi_Bit_Flag = npcTbldat.dwAi_Bit_Flag

    m_byImmortalMode = sData.byImmortalMode

    SetEffectiveLevel(npcTbldat.byLevel)
    SetLevel(npcTbldat.byLevel)
    m_bySizeRate = 10

    bot_profile.bPartyLeader = sData.bPartyLeader
    bot_profile.byMoveRange = sData.byMoveRange
    bot_profile.byMoveType = sData.byMoveType
    bot_profile.bySpawnFuncFlag = sData.bySpawnFuncFlag
    bot_profile.bySpawnRange = sData.bySpawnRange
    bot_profile.byWanderRange = sData.byWanderRange
    bot_profile.pathTblidx = sData.pathTblidx

    bot_profile.sScriptData = sData.sScriptData

    bot_profile.sBotSubData = sData.sBotSubData

    bot_profile.vSpawnDir.operator=(sData.vSpawnDir)
    bot_profile.vSpawnLoc.operator=(sData.vSpawnLoc)

    bot_profile.wSpawnTime = sData.wSpawnTime

    bot_profile.vPartyLeaderDistance = sData.vPartyLeaderDistance

    m_pAniTbldat = g_pTableContainer.GetModelToolCharDataTable().FindData(npcTbldat.szModel)
    if not m_pAniTbldat:
        ERR_LOG(LOG_SYSTEM, "Mob can't find Animation Data[%s]", npcTbldat.szModel)
        return False

    m_fScale = npcTbldat.fScale
    if not RefreshObjectRadius():
        ERR_LOG(LOG_SYSTEM, "couldnt refresh object radius. Scale %f NPC Tblidx %u", npcTbldat.fScale, npcTbldat.tblidx)
        return False

    if not RefreshActionPatternData(sData.actionpatternTblIdx):
        ERR_LOG(LOG_SYSTEM, "Couldnt refresh action pattern data. NPC tblidx %u action pattern tblidx %u", npcTbldat.tblidx, sData.actionpatternTblIdx)
        return False

    m_pSpeechGroup = g_pTableContainer.GetNpcSpeechTable().FindSpeechGroup(npcTbldat.dwDialogGroup)

    if Create(sTempState):
        LoadSkillTable(bot_profile.sBotSubData.tblidxOnlyOneSkillUse)

        GetCharAtt().CalculateAll()
        Spawn(False)
        return True

    return False

def DoTransformation(self, tblidx, actionPatternTblidx, tblidxOnlyOneSkillUse) -> "bool":
    pNpcTbldat = g_pTableContainer.GetNpcTable().FindData(tblidx)
    if pNpcTbldat == None:
        ERR_LOG(LOG_BOTAI, "Can not find monster table. Tblidx %u", tblidx)
        return False

    pAniTbldat = g_pTableContainer.GetModelToolCharDataTable().FindData(pNpcTbldat.szModel)
    if not m_pAniTbldat:
        ERR_LOG(LOG_SYSTEM, "Mob can't find Animation Data[%s]. Tblidx %u", pNpcTbldat.szModel, pNpcTbldat.tblidx)
        return False

    m_fScale = pNpcTbldat.fScale
    if not RefreshObjectRadius():
        ERR_LOG(LOG_SYSTEM, "couldnt refresh object radius. Scale %f NPC Tblidx %u", pNpcTbldat.fScale, pNpcTbldat.tblidx)
        return False

    m_pAniTbldat = pAniTbldat
    m_pTbldat = pNpcTbldat

    SetTblidx(pNpcTbldat.tblidx)
    m_dwAi_Bit_Flag = pNpcTbldat.dwAi_Bit_Flag
    SetLevel(pNpcTbldat.byLevel)
    SetEffectiveLevel(pNpcTbldat.byLevel)

    m_pSpeechGroup = g_pTableContainer.GetNpcSpeechTable().FindSpeechGroup(pNpcTbldat.dwDialogGroup)

    CNtlPacket packet(len(sGU_MONSTER_TRANSFORMED_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_MONSTER_TRANSFORMED_NFY
    res.hSubject = GetID()
    res.newTblidx = tblidx
    packet.SetPacketLen(len(sGU_MONSTER_TRANSFORMED_NFY))
    Broadcast(packet)

    return True


#--------------------------------------------------------------------------------------//
#		SPAWN NPC
#--------------------------------------------------------------------------------------//
def Spawn(self, bSpawnOnServerStart) -> None:
    app = g_pApp

    tbldat = GetTbldat()

    SetCurLP(GetCharAtt().GetMaxLP())
    SetExp(0)
    SetZeni(0)
    SetCurEP(GetCharAtt().GetMaxEP())

    m_vecFirstBattleLoc.operator=(GetEnterLoc())
    m_vecFirstBattleDir.operator=(GetEnterDir())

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

    SetInitialized(True)
    m_bIsInRespawn = False

    GetBotController().ChangeControlState_Enter()
    app.GetGameMain().GetWorldManager().EnterObject(self, m_worldID, bSpawnOnServerStart)


    if HasFunction(NPC_FUNC_FLAG_BUS):
        g_pBusSystem.AddBus(self)
        g_pBusSystem.BroadcastBusPosition(self)


def OnEnterWorld(self, pWorld) -> None:
    GetBotController().ChangeControlState_Spawn()
    CSpawnObject.OnEnterWorld(pWorld)
    if GetPartyID() != INVALID_PARTYID:
        if GetCurWorld():
            if not GetCurWorld().GetNpcPartyManager().JoinParty(self, GetPartyID(), IsPartyLeader()):
                ERR_LOG(LOG_SYSTEM, "false == g_pNpcPartyManager->JoinParty(this, m_partyID, m_bPartyLeader). Bot tblidx[%u], partyid[%u] bPartyLeader[%u]", GetTblidx(), GetPartyID(), IsPartyLeader())
        else:
            ERR_LOG(LOG_SYSTEM, "NULL == GetSectree(). Bot tblidx[%u], partyid[%u] bPartyLeader[%u]", GetTblidx(), GetPartyID(), IsPartyLeader())

def OnLeaveWorld(self, pWorld) -> None:
    if GetPartyPtr() != INVALID_NPCPARTY_PTR:
        GetCurWorld().GetNpcPartyManager().LeaveParty(self)

    CSpawnObject.OnLeaveWorld(pWorld)


def LeaveGame(self) -> None:
    app = g_pApp

    if HasFunction(NPC_FUNC_FLAG_BUS):
        g_pBusSystem.RemoveBus(self)

    SetInitialized(False)
    SetPlayScriptEnd(True)

    if GetBotController():
        GetBotController().DestroyAllControlState()

    if GetCurWorld():  #leave world if inside
        app.GetGameMain().GetWorldManager().LeaveObject(self)

    if IsNPC():  #if npc we ALWAYS remove script when NPC leaves the game. It is very important. Otherwise the server might crash when class "BotAiAction_Leave" is used.
        RemAllScript()  #remove all scripts
        SetTMQ(None)


    ConsiderRespawn()


def TickProcess(self, dwTickDiff, fMultiple) -> None:
    if not IsInitialized():
        return

    CCharacter.TickProcess(dwTickDiff, fMultiple)


def OnObjectMsg(self, pObjectMsg) -> "int":
    rc = CGameObject.OnObjectMsg(pObjectMsg)
    if rc == 0:
        rc = m_pStateManager.OnObjectMsg(pObjectMsg)
        if rc == 0:
            match pObjectMsg.GetID():
                case OBJMSG_YOU_HIT:
                    rc = OnMsg_YouHit(pObjectMsg)
                break
                case OBJMSG_YOU_HIT_BY_SKILL:
                    rc = OnMsg_YouHitBySkill(pObjectMsg)
                break
                case OBJMSG_YOU_HIT_HTB:
                    rc = OnMsg_YouHitHTB(pObjectMsg)
                break
                case OBJMSG_YOU_HELP_ME:
                    rc = OnMsg_YouHelpMe(pObjectMsg)
                break
                case OBJMSG_YOU_KEEP_AGGRO:
                    rc = OnMsg_YouKeepAggro(pObjectMsg)
                break
                case OBJMSG_YOU_ALLIANCE_HELP_ME:
                    rc = OnMsg_AllianceYouHelpMe(pObjectMsg)
                break

                case _:
                    break

    return rc


def CreateShenron(self, pNpcTbldat, rLoc, rDir) -> "bool":
    m_pTbldat = pNpcTbldat
    SetTblidx(pNpcTbldat.tblidx)

    sTempState: "sCHARSTATE" = None
    sTempState.sCharStateBase.bFightMode = False
    sTempState.sCharStateBase.byStateID = CHARSTATE_SPAWNING
    sTempState.sCharStateBase.dwConditionFlag = 0
    sTempState.sCharStateBase.dwStateTime = 0
    sTempState.sCharStateBase.eAirState = AIR_STATE_OFF
    rLoc.CopyTo(sTempState.sCharStateBase.vCurLoc)
    sTempState.sCharStateBase.vCurDir.x = rDir.x
    sTempState.sCharStateBase.vCurDir.y = 0.0
    sTempState.sCharStateBase.vCurDir.z = rDir.z
    sTempState.sCharStateBase.aspectState.sAspectStateBase.byAspectStateId = ASPECTSTATE_INVALID
    sTempState.sCharStateDetail.sCharStateSpawning.byTeleportType = TELEPORT_TYPE_DEFAULT
    sTempState.sCharStateDetail.sCharStateSpawning.bSpawnDirection = True
    sTempState.sCharStateDetail.sCharStateSpawning.bIsFaint = False

    m_bySizeRate = 10
    m_fScale = pNpcTbldat.fScale

    bot_profile.bySpawnFuncFlag = 0

    if Create(sTempState):
        SetInitialized(True)
        GetBotController().ChangeControlState_Enter()

        return True

    return False


def ConsiderRespawn(self) -> None:
    if BIT_FLAG_TEST(GetSpawnFuncFlag(), SPAWN_FUNC_FLAG_RESPAWN):  #Check if can spawn
        m_bIsInRespawn = True
        g_pObjectManager.AddRespawn(self)
    else:  #remove from game
        CCharacter.LeaveGame()

        RemAllScript()  #remove all scripts

        g_pEventMgr.RemoveEvents(self)
        g_pObjectManager.DestroyCharacter(self)


#--------------------------------------------------------------------------------------//
#		RECOVER EP AND LP
#--------------------------------------------------------------------------------------//
def Recover(self, dwTickDiff) -> "bool":
    app = g_pApp

    if CCharacter.Recover(dwTickDiff) == False or GetFightMode():
        return False

    if CannotMoveByBuff():
        return False

    if app.GetCurTickCount() <= m_dwLastAttackedTime + 6000 or app.GetCurTickCount() <= m_dwNextAttackTime:
        return False

    AcquireLpEpEventID()
    UpdateCurLpEp(GetCharAtt().GetLPSitdownRegen(), GetCharAtt().GetEPSitdownRegen(), True, True)

    return True


#--------------------------------------------------------------------------------------//
#		CREATE SKILL MANAGER
#--------------------------------------------------------------------------------------//
def CreateSkillManager(self) -> "CSkillManager":
    pManager = CSkillManagerBot

    if not pManager.Create(self, NTL_MAX_NPC_HAVE_SKILL):
        ERR_LOG(LOG_SYSTEM, "StateManager Create Fail")
        SAFE_DELETE(pManager)
        return None

    return pManager

#--------------------------------------------------------------------------------------//
#		CREATE BUFF MANAGER
#--------------------------------------------------------------------------------------//
def CreateBuffManager(self) -> "CBuffManager":
    pManager = CBuffManagerBot

    if not pManager.Create(self):
        ERR_LOG(LOG_SYSTEM, "BuffManager Create Fail")
        return None

    return pManager

#--------------------------------------------------------------------------------------//
#		CREATE CHAR ATTRIBUTE MANAGER
#--------------------------------------------------------------------------------------//
def CreateCharAttManager(self) -> "CCharacterAtt":
    pManager = CCharacterAttBot

    if not pManager.Create(self):
        ERR_LOG(LOG_SYSTEM, "CCharacterAtt Create Fail")
        return None

    return pManager

def CreateStateManager(self, eAirState) -> "CStateManager":
    pManager = CBotStateManager

    if not pManager.Create(self, eAirState):
        ERR_LOG(LOG_SYSTEM, "StateManager Create Fail")
        return None

    return pManager


#--------------------------------------------------------------------------------------//
#		GET MERCHANT TBLIDX
#--------------------------------------------------------------------------------------//
def GetMerchant(self, byMerchantTab) -> "TBLIDX":
    if byMerchantTab >= NTL_MAX_MERCHANT_TAB_COUNT:
        return INVALID_TBLIDX

    return GetTbldat().amerchant_Tblidx[byMerchantTab]

def CreatePathFinder(self) -> "CBotPathFinder":
    app = g_pApp

    pPath = CBotPathFinder
    if not pPath.Create(self, app.m_config.m_bEnableNavigator):
        del pPath
        return None

    return pPath



#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def GetNpcParty(self) -> "CNpcParty":
    if GetPartyID() == INVALID_PARTYID:
        return None

    if GetCurWorld():
        return GetCurWorld().GetNpcPartyManager().FindParty(GetPartyID(), GetPartyPtr())

    return None

def HelpParty(self, hProvoker) -> None:
    if GetPartyID() != INVALID_PARTYID:
        pParty = GetNpcParty()
        if pParty:
            pMsg: "CObjMsg_YouHelpMe" = None
            pMsg.hSource = GetID()
            pMsg.hTarget = hProvoker
            pMsg.dwAggroPoint = GetTbldat().wBasic_Aggro_Point
            pMsg.partyID = GetPartyID()

            for P in :iterator it = pParty.Begin(); it != pParty.End(); it += 1:
                if it.second.handle != GetID():
                    pMember = g_pObjectManager.GetNpc(it.second.handle)
                    if pMember.GetTargetListManager().GetAggroCount() == 0:
                        pMember.SendObjectMsg(pMsg)

            pParty.AddHelpList(GetID(), pMsg.hTarget, pMsg.dwAggroPoint)
            m_cHelpMeListManager.AddHelpMeObj(pMsg.hTarget, GetID())
            m_cHelpMeListManager.SendBotCautionHelpMe(pMsg.hTarget, True)
        else:
            ERR_LOG(LOG_BOTAI, "fail : Party is Null")

def HelpAlliance(self) -> None:
    if GetAllianceID() == INVALID_ALLIANCEID:
        ERR_LOG(LOG_SYSTEM, "Tblidx %u ObjType %u has invalid alliance id", GetTblidx(), GetObjType())
        #TODO: Find out why alliance id invalid. tblidx 6415128 objtype 2
    elif GetTargetHandle() != INVALID_HOBJECT:
        pTarget = g_pObjectManager.GetChar(GetTargetHandle())
        if pTarget and pTarget.IsInitialized():
            if pTarget.GetMeHaterManager().GetContainerMeHater().GetMeHaterCount() < 2:
                pMsg: "CObjMsg_AllianceYouHelpMe" = None
                pMsg.hRequester = GetID()
                AllianceHelp(pMsg, 1, self)

                m_cHelpMeListManager.AddHelpMeObj(GetTargetHandle(), GetID())
                m_cHelpMeListManager.SendBotCautionHelpMe(GetTargetHandle(), True)

def HelpDefend(self) -> None:
    if GetAllianceID() == INVALID_ALLIANCEID:
        ERR_LOG(LOG_SYSTEM, "Tblidx %u ObjType %u has invalid alliance id", GetTblidx(), GetObjType())
    else:
        pMsg: "CObjMsg_AllianceYouHelpMe" = None
        pMsg.hRequester = GetID()
        AllianceBroadcast(pMsg, False, self, 0)

        m_cHelpMeListManager.SendBotCautionHelpMe(GetTargetHandle(), True)


def AllianceBroadcast(self, pObjectMsg, bPost, pExcept, dwDelayTime) -> None:
    pWorldCell = GetCurWorldCell()
    if pWorldCell:
        page = pWorldCell.GetCellQuadPage(GetCurLoc())

        nInfiniteLoop = 0

        for dir in range(CWorldCell.QUADDIR_SELF, CWorldCell.QUADDIR_COUNT):
            pCellSibling = pWorldCell.GetQuadSibling(page, (CWorldCell.QUADDIR)dir)
            if pCellSibling:
                while True:  # was: for(CCharacter* pChar = (CCharacter*)pCellSibling->GetObjectList()->GetFirst(GetObjType()); pChar; pChar = (CCharacter*)pCellSibling->GetObjectList()->GetNext(pChar->GetWorldObjectLinker()))  TODO(snake): figure out what this loop does
                    nInfiniteLoop += 1
                    if nInfiniteLoop > 1000:
                        ERR_LOG(LOG_SYSTEM, "INFINITE LOOP DETECTED")

                    if pExcept != pChar and pChar.GetTargetListManager().GetAggroCount() == 0 and GetAllianceID() == pChar.GetAllianceID() and IsInRange(pChar, GetTbldat().wSight_Range):
                        if pChar.IsFainting() or pChar.GetCharStateID() == CHARSTATE_SPAWNING:  #check state
                            continue

                        if bPost:
                            pChar.PostObjectMsg(pObjectMsg, dwDelayTime)
                        else:
                            pChar.SendObjectMsg(pObjectMsg)
    else:
        ERR_LOG(LOG_BOTAI, "pWorldCell == NULL")


def AllianceHelp(self, pObjectMsg, byHelpMaxCnt, pExcept) -> None:
    pWorldCell = GetCurWorldCell()
    if pWorldCell:
        CRangeCheck rangeCheck(self, CRangeCheck.eSEVERAL)
        page = pWorldCell.GetCellQuadPage(GetCurLoc())

        nInfiniteLoop = 0


        for dir in range(CWorldCell.QUADDIR_SELF, CWorldCell.QUADDIR_COUNT):
            pCellSibling = pWorldCell.GetQuadSibling(page, (CWorldCell.QUADDIR)dir)
            if pCellSibling:
                while True:  # was: for(CCharacter* pChar = (CCharacter*)pCellSibling->GetObjectList()->GetFirst(GetObjType()); pChar; pChar = (CCharacter*)pCellSibling->GetObjectList()->GetNext(pChar->GetWorldObjectLinker()))  TODO(snake): figure out what this loop does
                    nInfiniteLoop += 1
                    if nInfiniteLoop > 1000:
                        ERR_LOG(LOG_SYSTEM, "INFINITE LOOP DETECTED")

                    if pExcept != pChar and pChar.GetTargetListManager().GetAggroCount() == 0 and GetAllianceID() == pChar.GetAllianceID() and IsInRange(pChar, GetTbldat().wSight_Range + 15.0):
                        if pChar.IsFainting() or pChar.IsSpawning():  #check state
                            continue

                        rangeCheck.AddBot(pChar)

        if not rangeCheck.IsEmptySeveral():
            list rBotList
            rBotList.reserve(byHelpMaxCnt)

            rangeCheck.ResultSeveralBot(rBotList, byHelpMaxCnt)
            for i in range(0, rBotList.size()):
                rBotList[i].SendObjectMsg(pObjectMsg)

            print("CNpc::AllianceHelp Result Count %zu\n", rBotList.size())
    else:
        ERR_LOG(LOG_BOTAI, "pWorldCell == NULL")



def GetPartyLeader(self, hLeader, bIsMePartyLeader) -> "CNpc":
    *bIsMePartyLeader = False
    handle = hLeader

    if handle == INVALID_HOBJECT:
        pParty = GetNpcParty()
        if not pParty:
            return None

        handle = pParty.GetLeaderHandle()

    if handle == INVALID_HOBJECT:
        return None
    elif handle == GetID():
        *bIsMePartyLeader = True
        return None
    else:
        pTarget = g_pObjectManager.GetNpc(handle)
        if pTarget:
            if pTarget.IsSummonablePartyMember():
                return pTarget

    return None

def IsSummonablePartyMember(self) -> "bool":
    byState = GetStateManager().GetCharStateID()

    return byState > CHARSTATE_DESPAWNING and byState != CHARSTATE_FAINTING and byState != CHARSTATE_LEAVING and byState != CHARSTATE_TELEPORTING


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def IsTargetAttackState(self, pTarget) -> "bool":
    if pTarget:
        byStateID = pTarget.GetStateManager().GetCharStateID()
        return byStateID != CHARSTATE_DIRECT_PLAY and byStateID != CHARSTATE_RIDEON

    return False

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def CanSeeOnLineOfSight(self, pTarget) -> "bool":
    app = g_pApp

    if GetCurWorld():
        if app.m_config.m_bEnableNavigator == False:
            return True

        if GetNaviEngine().IsPathDataLoaded(GetCurWorld().GetTbldat().dwWorldResourceID):
            fAgentRadius = Dbo_ConvertToAgentRadius(GetObjectRadius())

            sNAVI_POS src(GetCurLoc().x, GetCurLoc().y, GetCurLoc().z)
            sNAVI_POS dest(pTarget.GetCurLoc().x, pTarget.GetCurLoc().y, pTarget.GetCurLoc().z)

            eResult = GetNaviEngine().CollisionTest(GetCurWorld().GetNaviInstanceHandle(), fAgentRadius, src, dest, PATH_HORIZ_RANGE)

            match eResult:
                case eCOL_TEST_RESULT_NO_COL:
                    return True
                    break

                case _:
                    return False
                    break

        return True

    return False

#--------------------------------------------------------------------------------------//
#	UN/SET ACTION STATUS FLAG
#--------------------------------------------------------------------------------------//
def SetActionStatusFlag(self, eActionStatus, bSet) -> None:
    if bSet:
        BIT_FLAG_SET(m_nActionStatusFlag, MAKE_BIT_FLAG(eActionStatus))
    else:
        BIT_FLAG_UNSET(m_nActionStatusFlag, MAKE_BIT_FLAG(eActionStatus))
#--------------------------------------------------------------------------------------//
#	CHECK ACTION STATUS FLAG
#--------------------------------------------------------------------------------------//
def IsActionStatusFlag(self, eActionStatus) -> "bool":
    return BIT_FLAG_TEST(m_nActionStatusFlag, MAKE_BIT_FLAG(eActionStatus))

#--------------------------------------------------------------------------------------//
#	CHECK ACTION STATUS FLAG
#--------------------------------------------------------------------------------------//
def GetBattleNestLoc(self) -> "CNtlVector":
    if IsActionStatusFlag(BOT_ACTIONSTATUS_PLAYSCENE):
        return GetFirstBattleLoc()
    else:
        if GetMoveType() <= SPAWN_MOVE_WANDER:
            return GetEnterLoc()
        elif GetMoveType() > SPAWN_MOVE_WANDER and GetMoveType() <= SPAWN_MOVE_PATH_ONCE:
            return GetFirstBattleLoc()

    return GetCurLoc()

def GetAttackRange(self, pTarget) -> "float":
    fAttackRange = CCharacterObject.GetAttackRange()

    fAttackRange += CCharacter.GetAttackRange(pTarget)

    return fAttackRange


#--------------------------------------------------------------------------------------//
#	SET TARGET ID
#--------------------------------------------------------------------------------------//
def SetTargetHandle(self, hHandle) -> "bool":
    hOldTarget = GetTargetHandle()
    if CCharacterObject.SetTargetHandle(hHandle):
        pTarget = g_pObjectManager.GetChar(hOldTarget)
        if pTarget:
            pTarget.GetBotBreakUp().UnsetBreakUp(GetID())

        return True

    return False

def UpdateNickName(self, nickNameIdx) -> None:
    bot_profile.nicknameTblidx = nickNameIdx

    CNtlPacket packet(len(sGU_CHANGED_CHAR_NICKNAME_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHANGED_CHAR_NICKNAME_NFY
    res.hSubject = GetID()
    res.nicknameTblidx = nickNameIdx
    packet.SetPacketLen(len(sGU_CHANGED_CHAR_NICKNAME_NFY))
    Broadcast(packet)

def IsPerceiveEnergy(self, pTarget) -> "bool":
    if pTarget:
        match pTarget.GetCharStateID():
            case CHARSTATE_DASH_PASSIVE:
                case CHARSTATE_FOCUSING:
                    case CHARSTATE_CASTING:
                        case CHARSTATE_SKILL_AFFECTING:
                            case CHARSTATE_KEEPING_EFFECT:
                                case CHARSTATE_CASTING_ITEM:
                                    case CHARSTATE_HTB:
                                        case CHARSTATE_CHARGING:
                                            case CHARSTATE_GUARD:
                                                return True
            break

            case _:
                return False
                break

    return False


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RefreshActionPatternData(self, actionPatternTblidx) -> "bool":
    m_cActionPattern.Destroy()

    if g_pActionPatternSystem.GetContainerActionPatternSet().Add(self, actionPatternTblidx):
        return m_cActionPattern.Create(self, g_pActionPatternSystem.GetContainerActionPatternSet().Find(GetTblidx(), actionPatternTblidx))

    ERR_LOG(LOG_BOTAI, "action pattern add fail. npc/mob tblidx[%u] pattern tblidx[%u]", GetTblidx(), actionPatternTblidx)
    return False


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def LoadSkillTable(self, tblidxOnlyOneSkillUse) -> None:
    pSkillManager = GetSkillManager()
    pSkillManager.RemoveSkillAll()

    pTbldat = CCharacter.GetTbldat()

    for i in range(0, NTL_MAX_NPC_HAVE_SKILL):
        if pTbldat.use_Skill_Tblidx[i] != INVALID_TBLIDX and (tblidxOnlyOneSkillUse == INVALID_TBLIDX or tblidxOnlyOneSkillUse == pTbldat.use_Skill_Tblidx[i]):
            pSkill = CSkillBot

            pSkillTbldat = g_pTableContainer.GetSkillTable().FindData(pTbldat.use_Skill_Tblidx[i])
            if pSkillTbldat:
                if pSkill.Create(pSkillTbldat, self, INVALID_BYTE):
                    if tblidxOnlyOneSkillUse == INVALID_TBLIDX:
                        pSkillManager.AddSkill(i, self, pSkill, pTbldat.use_Skill_Tblidx[i], pTbldat.byUse_Skill_Basis[i], pTbldat.wUse_Skill_LP[i], pTbldat.wUse_Skill_Time[i])
                    else:
                        pSkillManager.AddSkill(i, self, pSkill, pTbldat.use_Skill_Tblidx[i], 5, pTbldat.wUse_Skill_LP[i], 5)
                else:
                    ERR_LOG(LOG_GENERAL, "fail : skill create fail. skill tblidx[%u]", pTbldat.use_Skill_Tblidx[i])
            else:
                ERR_LOG(LOG_GENERAL, "fail : Can not find Skill tbldat. index[%u] skill tblidx[%u]", i, pTbldat.use_Skill_Tblidx[i])


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RemoveTargetAndPartyHelpList(self, hTarget) -> "HOBJECT":
    pParty = GetNpcParty()
    if pParty:
        pParty.DeleteHelpList(hTarget, GetID())

        if pParty.IsHelpTarget(hTarget):
            m_cHelpMeListManager.SendBotCautionHelpMe(hTarget, False)
            return hTarget

    GetTargetListManager().RemoveAggro(hTarget)
    m_cHelpMeListManager.DeleteHelpMeObj(hTarget)
    if hTarget == GetTargetHandle():
        ChangeTarget(INVALID_HOBJECT)

    return INVALID_HOBJECT

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def IsAttacked(self, dwAttackTime) -> "bool":
    app = g_pApp

    if GetTickCount() <= dwAttackTime + self.m_dwLastAttackedTime:
        return m_bIsAttacked

    return True

def SetAttacked(self, bAttacked, dwLastAttackedTime) -> None:
    m_bIsAttacked = bAttacked
    m_dwLastAttackedTime = dwLastAttackedTime


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def Faint(self, pkKiller, byReason) -> "bool":
    if CCharacterObject.Faint(pkKiller, byReason):
        CCharacter.Faint(pkKiller, byReason)

        return True

    return False


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def GetTargetAndMeBodySizeRange(self, pTarget) -> "float":
    if pTarget:
        return GetObjectRadius() + pTarget.GetObjectRadius()

    return INVALID_FLOAT

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def HasFunction(self, dwFuncFlag) -> "bool":
    return BIT_FLAG_TEST(dwFuncFlag, GetTbldat().dwFunc_Bit_Flag)

def HasAttribute(self, dwFuncFlag) -> "bool":
    return BIT_FLAG_TEST(dwFuncFlag, GetTbldat().dwNpcAttributeFlag)


def HasNearbyPlayer(self, bQuadPageCheck) -> "bool":
    if bQuadPageCheck:
        return HasNearbyPlayerInQuadArea()

    return HasNearbyPlayerInArea()

def HasNearbyPlayerInQuadArea(self) -> "bool":
    app = g_pApp

    if app.GetCurTickCount() - m_dwLastHasNearbyPlayerQuadTime >= 1000:
        m_bCacheHasNearbyPlayerQuad = False
        m_dwLastHasNearbyPlayerQuadTime = app.GetCurTickCount()

        pWorldCell = GetCurWorldCell()

        if not pWorldCell:
            return m_bCacheHasNearbyPlayerQuad

        page = pWorldCell.GetCellQuadPage(GetCurLoc())
        for dir in range(CWorldCell.QUADDIR_SELF, CWorldCell.QUADDIR_COUNT):
            pSibling = pWorldCell.GetQuadSibling(page, (CWorldCell.QUADDIR)dir)
            if pSibling:
                if pSibling.GetObjectList().GetObjCount(OBJTYPE_PC):
                    m_bCacheHasNearbyPlayerQuad = True
                    break

    return m_bCacheHasNearbyPlayerQuad

def HasNearbyPlayerInArea(self) -> "bool":
    bRet = False

    if GetCurWorldCell():
        bRet = GetCurWorldCell().GetNearbyPlayerCount() != 0

    return bRet




#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def HasAIFunction(self, dwAIBitFlag) -> "bool":
    return BIT_FLAG_TEST(dwAIBitFlag, m_dwAi_Bit_Flag)

def IsChaseAble(self) -> "bool":
    if HasAIFunction(AI_FUNC_FLAG_NOT_CHASE):
        return False

    return CCharacter.IsChaseAble()
def IsMoveAble(self) -> "bool":
    if HasAIFunction(AI_FUNC_FLAG_NOT_MOVE):
        return False

    return CCharacter.IsMoveAble()
def IsFleeAble(self) -> "bool":
    if HasAIFunction(AI_FUNC_FLAG_FLEE):
        if HasAIFunction(AI_FUNC_FLAG_NOT_MOVE):
            return False

        return CCharacter.IsFleeAble()

    return False


def IsInSightRange(self, pChar) -> "bool":
    if pChar.GetAirState() == AIR_STATE_ON:
        if IsInRange3(pChar, GetTbldat().wSight_Range):
            return True
    else:
        if IsInRange(pChar, GetTbldat().wSight_Range):
            return True

    return False


def OnMsg_YouKeepAggro(self, pObjectMsg) -> "int":
    pMsg = CObjMsg_YouKeepAggro(pObjectMsg)
    if pMsg:
        print("OnMsg_YouKeepAggro \n")
        GetTargetListManager().AddAggro(pMsg.hProvoker, pMsg.dwAggroPoint, False)

    return NTL_SUCCESS

def OnMsg_YouHit(self, pObjectMsg) -> "int":
    return NTL_SUCCESS  #TODO

def OnMsg_YouHitBySkill(self, pObjectMsg) -> "int":


    return NTL_SUCCESS

def OnMsg_YouHitHTB(self, pObjectMsg) -> "int":
    return NTL_SUCCESS

def OnMsg_YouHelpMe(self, pObjectMsg) -> "int":
    pMsg = CObjMsg_YouHelpMe(pObjectMsg)
    if pMsg:
        GetTargetListManager().AddAggro(pMsg.hTarget, pMsg.dwAggroPoint, True)

        pParty = GetNpcParty()
        if pParty:
            pParty.AddHelpList(GetID(), pMsg.hTarget, pMsg.dwAggroPoint)

        m_cHelpMeListManager.AddHelpMeObj(pMsg.hTarget, pMsg.hSource)

    return NTL_SUCCESS

def OnMsg_AllianceYouHelpMe(self, pObjectMsg) -> "int":
    pMsg = CObjMsg_AllianceYouHelpMe(pObjectMsg)
    if pMsg:
        pRequester = g_pObjectManager.GetChar(pMsg.hRequester)
        if pRequester:
            if pRequester.GetTargetListManager():
                dwAggroPoint = GetTbldat().wBasic_Aggro_Point + 1

                GetTargetListManager().AddAggro(pRequester.GetTargetHandle(), dwAggroPoint, True)
                m_cHelpMeListManager.AddHelpMeObj(pRequester.GetTargetHandle(), pRequester.GetID())
            else:
                ERR_LOG(LOG_BOTAI, "fail : NULL == pRequester->GetTargetListManager()")

    return NTL_SUCCESS



def CreateObjectController(self) -> "CObjectController":
    pAiController = CBotAiController
    if pAiController:
        if pAiController.Create(self):
            return pAiController
        else:
            ERR_LOG(LOG_BOTAI, "BotAiController Create fail. ObjType(%d) Handle(%d) Tblidx(%u) WorldID(%d) CurLoc(%f,%f,%f)", GetObjType(), GetID(), GetTblidx(), GetWorldTblidx(), GetCurLoc().x, GetCurLoc().y, GetCurLoc().z)
    else:
        ERR_LOG(LOG_BOTAI, "new CBotAiController failed")

    return None


def PrepareControlStateManager(self) -> "bool":
    return m_cControlStateManager.Create(self)

def PrepareHelpMeListManager(self) -> "bool":
    return m_cHelpMeListManager.Create(self)

def CreateEscortManager(self) -> "CEscortManager":
    pEscortManager = CEscortManager
    if pEscortManager.Create(self):
        return pEscortManager

    ERR_LOG(LOG_BOTAI, "pEscortManager == NULL")
    return None


def SetPlayScript(self, playScript, playScriptScene) -> None:
    bot_profile.sScriptData.playScript = playScript
    bot_profile.sScriptData.playScriptScene = playScriptScene


def ConsiderNavLoc(self, rDestLoc) -> "bool":
    if m_pPathFinder.GetCurNavLoc(rDestLoc):
        if not m_pPathFinder.IsArrived():
            return m_pPathFinder.GetNextNavLoc(rDestLoc)

    return False

def ConsiderWanderLoc(self, rDestLoc) -> "bool":
    if GetWanderRange():
        IsMePartyLeader = False

        pParty = GetNpcParty()
        if not pParty or GetPartyLeader(INVALID_HOBJECT, IsMePartyLeader) != None or IsMePartyLeader:
            return ConsiderWanderLoc(bot_profile.vSpawnLoc, rDestLoc)
        else:
            return ConsiderWanderLoc(m_vecFirstBattleLoc, rDestLoc)
    else:
        return True

    return False


def AttackProgress(self, dwTickDiff, fMultiple) -> "bool":
    if CCharacterObject.AttackProgress(dwTickDiff, fMultiple):
        app = g_pApp

        pVictim = g_pObjectManager.GetChar(GetTargetHandle())
        if not IsAttackable(pVictim):
            return False
        elif not ConsiderAttackRange(0.0):
            return False

        AttackAction(pVictim)

        fAnimationTime = GetAniTbldat().GetNpcAttackDurationTime(GetAttackType())
        fAttackAnimationSpeed = (GetAttackSpeedRate() == 0) ? 1.0 : 1000.0 / GetAttackSpeedRate()
        fRequiredAttackAnimationTime = NTL_BATTLE_ATTACK_DELAY_TIME + (fAnimationTime / fAttackAnimationSpeed)

        m_dwNextAttackTime = app.GetCurTickCount() + fRequiredAttackAnimationTime

        #	printf("fAnimationTime %f, fAttackAnimationSpeed %f, fRequiredAttackAnimationTime %f, GetAttackSpeedRate() %u\n", fAnimationTime, fAttackAnimationSpeed, fRequiredAttackAnimationTime, GetAttackSpeedRate());
        return True

    return False


def OnAttackAction(self, pAttacker, nDmg, byAttackResult, eReason=FAINT_REASON_HIT*/) -> "bool":
    if pAttacker:
        app = g_pApp

        GetTargetListManager().SetAggroLastUpdateTime()
        SetAttacked(True, app.GetCurTickCount())

        return CCharacter.OnAttackAction(pAttacker, nDmg, byAttackResult, eReason)

    return True


def OnSkillAction(self, pAttacker, nDmg, dwAggroPoint, byAttackResult, bWakeUpTarget) -> "bool":
    if pAttacker:
        app = g_pApp

        GetTargetListManager().SetAggroLastUpdateTime()
        SetAttacked(True, GetTickCount())

        return CCharacter.OnSkillAction(pAttacker, nDmg, dwAggroPoint, byAttackResult, bWakeUpTarget)

    return True


#--------------------------------------------------------------------------------------//
#	CHANGE AGGRO
#--------------------------------------------------------------------------------------//
def ChangeAggro(self, hProvoker, byAggroChangeType, dwValue) -> None:
    if IsActionStatusFlag(BOT_ACTIONSTATUS_DOING_RETURN):
        return

    CCharacter.ChangeAggro(hProvoker, byAggroChangeType, dwValue)


def ConsiderWanderLoc(self, rStandardLoc, rDestLoc) -> "bool":
    vMove: "CNtlVector" = None

    rDestLoc.x = RandomRangeF(rStandardLoc.x - GetWanderRange(), rStandardLoc.x + GetWanderRange())
    rDestLoc.y = rStandardLoc.y
    rDestLoc.z = RandomRangeF(rStandardLoc.z - GetWanderRange(), rStandardLoc.z + GetWanderRange())


    vMove = rDestLoc - GetCurLoc()

    if vMove.Length() >= GetMoveRange():
        vMove.y = 0

        if not vMove.SafeNormalize():
            return False

        vMove *= GetMoveRange()
        vMove += GetCurLoc()

        rDestLoc = vMove

    #printf("ConsiderWanderLoc cur loc(%f %f %f) : result %f %f %f \n", GetCurLoc()->x, GetCurLoc()->y, GetCurLoc()->z, rDestLoc->x, rDestLoc->y, rDestLoc->z);

    return True

def ConsiderPatrolLoc(self, rDestLoc) -> "bool":
    if GetMoveType() != 2:
        return False

    if m_pPathFinder.IsArrived():
        if not m_pPathFinder.GetNextWayPoint(rDestLoc):
            return False
    elif not m_pPathFinder.GetCurWayPoint(rDestLoc):
        return False

    m_pPathFinder.SetDestLoc(rDestLoc)

    if m_pPathFinder.PathFind():
        return m_pPathFinder.GetCurNavLoc(rDestLoc)
    else:
        ERR_LOG(LOG_BOTAI, "PathFind() failed., GetWorldID() = %u, GetCurLoc() = (%f, %f, %f), rDestLoc = (%f, %f, %f)", GetWorldID(), GetCurLoc().x, GetCurLoc().y, GetCurLoc().z, rDestLoc.x, rDestLoc.y, rDestLoc.z)

    return False

def ConsiderFlee(self, rDestLoc) -> "bool":
    pTarget = g_pObjectManager.GetChar(GetMeAttackBot())
    if pTarget:
        ResetMeAttackBot()
        if Dbo_CheckProbability(60):
            CNtlVector vFleeDir(GetCurLoc().operator-(pTarget.GetCurLoc()))
            vFleeDir.y = 0.0
            if vFleeDir.SafeNormalize():
                vFleeDir.operator*=(5.0)
                rDestLoc.operator=(GetCurLoc().operator+(vFleeDir))
                return True

    return False

def ConsiderTurnDir(self, rDestDir) -> "bool":
    if GetMoveType():
        return False
    else:
        if GetEnterDir().operator!=(GetCurDir()):
            rDestDir.operator=(GetEnterDir())
            return True

    return False


def ConsiderAttackTarget(self, dwTickTime) -> "HOBJECT":
    if m_pStateManager.IsCharCondition(CHARCOND_TAUNT) and GetTargetListManager().GetTauntTarget() != INVALID_HOBJECT:
        if IsTargetAttackble(GetTargetListManager().GetTauntTarget(), GetTbldat().wSight_Range):
            rlistCollisionPos: "list" = None
            if IsReachable(GetTargetListManager().GetTauntTarget(), rlistCollisionPos):
                ResetCheatingTargetInfo()
                return GetTargetListManager().GetTauntTarget()

            if rlistCollisionPos.size() > 0:
                IncreaseChasingCheatingTargetInfo(dwTickTime, rlistCollisionPos)

                if m_dwElapsedTimeSinceCheatingTargetSet < 10000:
                    return GetTargetListManager().GetTauntTarget()

        RemoveTargetAndPartyHelpList(GetTargetListManager().GetTauntTarget())
        ResetCheatingTargetInfo()
        GetTargetListManager().SetTauntTarget(INVALID_HOBJECT)

    if m_pStateManager.IsCharCondition(CHARCOND_CONFUSED):
        return GetTargetInConfusion()

    if GetTargetListManager().GetFixedTarget() != INVALID_HOBJECT:
        if IsTargetAttackble(GetTargetListManager().GetFixedTarget(), GetTbldat().wSight_Range):
            rlistCollisionPos: "list" = None
            if IsReachable(GetTargetListManager().GetFixedTarget(), rlistCollisionPos):
                ResetCheatingTargetInfo()
                return GetTargetListManager().GetFixedTarget()

            if rlistCollisionPos.size() > 0:
                IncreaseChasingCheatingTargetInfo(dwTickTime, rlistCollisionPos)

                if m_dwElapsedTimeSinceCheatingTargetSet < 10000:
                    return GetTargetListManager().GetFixedTarget()

    m_dwChangeAttackTargetDelayTime = UnsignedSafeIncrease<DWORD>(m_dwChangeAttackTargetDelayTime, dwTickTime)

    hTarget = INVALID_HOBJECT
    wSight_Range = GetTbldat().wSight_Range

    # With MonsterTargetFallback, monsters keep ranged attackers and healers up to max(sight, scan, 40 m).
    wSight_Range = GetCombatKeepRange(wSight_Range)

    if m_bIsChangeTargetWait and GetTargetHandle() != INVALID_HOBJECT:
        if m_dwChangeAttackTargetDelayTime < 5000:
            if IsTargetAttackble(GetTargetHandle(), wSight_Range):
                rlistCollisionPos: "list" = None
                if IsReachable(GetTargetHandle(), rlistCollisionPos):
                    ResetCheatingTargetInfo()
                    return GetTargetHandle()

                if rlistCollisionPos.size() > 0:
                    IncreaseChasingCheatingTargetInfo(dwTickTime, rlistCollisionPos)

                    if m_dwElapsedTimeSinceCheatingTargetSet < 10000:
                        return GetTargetHandle()

            # HTB, sandbag and direct play keep their aggro.
            if not IsCombatTargetTemporarilyBlocked(GetTargetHandle(), wSight_Range):
                RemoveTargetAndPartyHelpList(GetTargetHandle())
            ResetCheatingTargetInfo()
        else:
            m_bIsChangeTargetWait = False


    # Every "no target" exit below first tries the next living hate-list entry (then a living
    # fight participant) before the fight state completes and Return clears the whole hate list.
    if GetTargetListManager().GetAggroCount() == 0:
        return ConsiderNextLivingCombatTarget(wSight_Range)

    hTarget = SelectTarget_AI_Type()
    if hTarget == INVALID_HOBJECT:
        ResetCheatingTargetInfo()
        return ConsiderNextLivingCombatTarget(wSight_Range)

    if not IsTargetAttackble(hTarget, wSight_Range):
        if not IsCombatTargetTemporarilyBlocked(hTarget, wSight_Range):
            hRemoveTarget = RemoveTargetAndPartyHelpList(hTarget)
            if hRemoveTarget != INVALID_HOBJECT:
                return hRemoveTarget

        ResetCheatingTargetInfo()
        return ConsiderNextLivingCombatTarget(wSight_Range)

    rlistCollisionPos: "list" = None
    if not IsReachable(hTarget, rlistCollisionPos):
        if rlistCollisionPos.size() > 0:
            IncreaseChasingCheatingTargetInfo(dwTickTime, rlistCollisionPos)

            if m_dwElapsedTimeSinceCheatingTargetSet < 10000:
                return hTarget

        hRemoveTarget = RemoveTargetAndPartyHelpList(hTarget)
        if hRemoveTarget != INVALID_HOBJECT:
            return hRemoveTarget

        ResetCheatingTargetInfo()
        return ConsiderNextLivingCombatTarget(wSight_Range)

    ResetCheatingTargetInfo()

    if GetTargetHandle() != hTarget:
        m_dwChangeAttackTargetDelayTime = 0
        m_bIsChangeTargetWait = True

    m_cHelpMeListManager.SendBotCautionHelpMe(hTarget, False)
    return hTarget


#--------------------------------------------------------------------------------------//
#	When the current target dies or becomes invalid, a monster attacks the next living
#	fighter (2nd, 3rd... highest aggro). Only with nobody left does the fight state
#	complete and the normal Return run. Summon pets override ConsiderAttackTarget.
#--------------------------------------------------------------------------------------//
def UsesCombatTargetFallback(self) -> "bool":
    return GetObjType() == OBJTYPE_MOB and CGameServer(g_pApp).IsMonsterTargetFallbackEnabled()

def GetCombatKeepRange(self, wSightRange) -> "WORD":
    return combat_target_fallback.CombatKeepRange(wSightRange, GetTbldat().wScan_Range, UsesCombatTargetFallback())

def IsWithinCombatKeepRange(self, pTarget) -> "bool":
    if not pTarget or not UsesCombatTargetFallback():
        return False

    sCandidate: "combat_target_fallback.Candidate" = None
    DescribeCombatCandidate(pTarget.GetID(), GetCombatKeepRange(GetTbldat().wSight_Range), False, sCandidate)
    return combat_target_fallback.KeepsFightAlive(sCandidate)

def DescribeCombatCandidate(self, hTarget, wSightRange, bEvaluateAttack, rCandidate) -> None:
    rCandidate = combat_target_fallback.Candidate()
    rCandidate.handle = hTarget

    pTarget = g_pObjectManager.GetChar(hTarget)
    if not pTarget or not pTarget.IsInitialized() or pTarget.GetID() == GetID():
        return

    byState = pTarget.GetCharStateID()
    rCandidate.alive = pTarget.GetCurLP() > 0 and byState != CHARSTATE_FAINTING and byState != CHARSTATE_DESPAWNING
    and byState != CHARSTATE_LEAVING and byState != CHARSTATE_TELEPORTING
    rCandidate.sameWorld = GetCurWorld() != None and pTarget.GetCurWorld() == GetCurWorld()
    if not rCandidate.alive or not rCandidate.sameWorld:
        return

    rCandidate.inSight = pTarget.GetAirState() == AIR_STATE_ON ? IsInRange3(pTarget, wSightRange) : IsInRange(pTarget, wSightRange)
    rCandidate.transient = byState == CHARSTATE_HTB or byState == CHARSTATE_SANDBAG or byState == CHARSTATE_DIRECT_PLAY or byState == CHARSTATE_TURNING
    rCandidate.hidden = pTarget.GetStateManager().IsCharCondition(CHARCOND_FAKE_DEATH)
    or pTarget.GetStateManager().IsCharCondition(CHARCOND_INVISIBLE)
    or pTarget.GetStateManager().IsCharCondition(CHARCOND_TRANSPARENT)

    if not bEvaluateAttack:
        return

    rCandidate.attackable = IsTargetAttackble(pTarget, wSightRange)
    if rCandidate.attackable:
        rlistCollisionPos: "list" = None
        rCandidate.reachable = IsReachable(pTarget, rlistCollisionPos) or rlistCollisionPos.size() > 0

def IsCombatTargetTemporarilyBlocked(self, hTarget, wSightRange) -> "bool":
    if not UsesCombatTargetFallback():
        return False

    sCandidate: "combat_target_fallback.Candidate" = None
    DescribeCombatCandidate(hTarget, wSightRange, True, sCandidate)
    return combat_target_fallback.IsTemporarilyBlocked(sCandidate)

def ConsiderNextLivingCombatTarget(self, wSightRange) -> "HOBJECT":
    if not UsesCombatTargetFallback():
        return INVALID_HOBJECT

    pList = GetTargetListManager()
    vecCandidates: "list" = None

    for P in :iterator it = pList.AggroBegin(); it != pList.AggroEnd(); it += 1:
        sCandidate: "combat_target_fallback.Candidate" = None
        DescribeCombatCandidate(it.first, wSightRange, True, sCandidate)
        sCandidate.aggro = it.second.dwAggroPoint
        sCandidate.fromAggroList = True
        vecCandidates.push_back(sCandidate)

    setParticipants = pList.GetFightParticipants()
    for d in :set<HOBJECT>.const_iterator it = setParticipants.begin(); it != setParticipants.end(); it += 1:
        if pList.GetAggroPoint(*it):
            continue

        sCandidate: "combat_target_fallback.Candidate" = None
        DescribeCombatCandidate(*it, wSightRange, True, sCandidate)
        vecCandidates.push_back(sCandidate)

    nPick = combat_target_fallback.SelectNext(vecCandidates.empty() ? None : vecCandidates[0], vecCandidates.size())
    if nPick < 0:
        return INVALID_HOBJECT

    hTarget = vecCandidates[nPick].handle
    if not vecCandidates[nPick].fromAggroList:
        # Re-seed the participant without calling the party for help and without moving the
        # leash/return anchor that AddAggro would otherwise reset when the hate list is empty.
        CNtlVector vFirstBattleLoc(GetFirstBattleLoc())
        CNtlVector vFirstBattleDir(GetFirstBattleDir())
        pList.AddAggro(hTarget, 1, False, False)
        SetFirstBattleLoc(vFirstBattleLoc)
        SetFirstBattleDir(vFirstBattleDir)

    ResetCheatingTargetInfo()

    if GetTargetHandle() != hTarget:
        m_dwChangeAttackTargetDelayTime = 0
        m_bIsChangeTargetWait = True

    m_cHelpMeListManager.SendBotCautionHelpMe(hTarget, False)
    return hTarget

def RetainCombatDuringTargetGap(self, dwTickDiff) -> "bool":
    if not UsesCombatTargetFallback():
        return False

    wSightRange = GetTbldat().wSight_Range
    if GetTbldat().wScan_Range > wSightRange:
        wSightRange = GetTbldat().wScan_Range
    wSightRange = GetCombatKeepRange(wSightRange)

    pList = GetTargetListManager()
    bAnyFighter = False

    for P in :iterator it = pList.AggroBegin(); it != pList.AggroEnd() and not bAnyFighter; it += 1:
        sCandidate: "combat_target_fallback.Candidate" = None
        DescribeCombatCandidate(it.first, wSightRange, False, sCandidate)
        bAnyFighter = combat_target_fallback.KeepsFightAlive(sCandidate)

    setParticipants = pList.GetFightParticipants()
    for d in :set<HOBJECT>.const_iterator it = setParticipants.begin(); it != setParticipants.end() and not bAnyFighter; it += 1:
        sCandidate: "combat_target_fallback.Candidate" = None
        DescribeCombatCandidate(*it, wSightRange, False, sCandidate)
        bAnyFighter = combat_target_fallback.KeepsFightAlive(sCandidate)

    return m_combatTargetGap.Observe(bAnyFighter, dwTickDiff)



#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def SelectTarget_AI_Type(self) -> "HOBJECT":
    if HasAIFunction(AI_FUNC_FLAG_FOCUS):
        if GetTargetHandle() == INVALID_HOBJECT:
            return GetTargetListManager().GetHighestAggroTarget()
        else:
            return GetTargetHandle()
    elif HasAIFunction(AI_FUNC_FLAG_MEAN):
        return GetTargetListManager().GetMeanTarget()
    elif HasAIFunction(AI_FUNC_FLAG_BRAVE):
        return GetTargetListManager().GetBraveTarget()

    return GetTargetListManager().GetHighestAggroTarget()


def ConsiderScanTarget(self, wRange) -> "HOBJECT":
    pWorldCell = GetCurWorldCell()
    if not pWorldCell:
        return INVALID_HOBJECT

    wScanRange = wRange
    if wScanRange == INVALID_WORD:
        wScanRange = GetTbldat().wScan_Range

    CRangeCheck pRangeCheck(self, CRangeCheck.eSINGLENESS)

    nLoopCount = 0

    page = pWorldCell.GetCellQuadPage(GetCurLoc())
    for dir in range(CWorldCell.QUADDIR_SELF, CWorldCell.QUADDIR_VERTICAL + 1):
        pWorldCellSibling = pWorldCell.GetQuadSibling(page, (CWorldCell.QUADDIR)dir)
        if pWorldCellSibling:
            pTarget = pWorldCellSibling.GetObjectList().GetFirst(OBJTYPE_MOB)
            while pTarget and pTarget.IsInitialized():
                nLoopCount += 1
                if nLoopCount > 5000:
                    ERR_LOG(LOG_GENERAL, "INFINITE LOOP FOUND")

                    if pTarget:
                        ERR_LOG(LOG_GENERAL, "Target init? %i, pTarget->GetID(): %u, wScanRange: %u", pTarget.IsInitialized(), pTarget.GetID(), wScanRange)

                    break

                if IsTargetAttackble(pTarget, wScanRange):
                    if IsTargetAttackState(pTarget):
                        if CanSeeOnLineOfSight(pTarget):
                            pRangeCheck.AddBot(pTarget)
                break  # TEMP !! FIND OUT WHY INFINITE LOOP
                pTarget = pWorldCellSibling.GetObjectList().GetNext(pTarget.GetWorldCellObjectLinker())

    pResult = pRangeCheck.ResultSinglenessBot()
    if pResult:
        return pResult.GetID()

    return INVALID_HOBJECT


def ConsiderScanObject(self, tblidx, wRange) -> "HOBJECT":
    pWorldCell = GetCurWorldCell()
    if not pWorldCell:
        return INVALID_HOBJECT

    CRangeCheck pRangeCheck(self, CRangeCheck.eSINGLENESS)

    wScanRange = wRange
    if wScanRange == INVALID_WORD:
        wScanRange = GetTbldat().wScan_Range

    nLoopCount = 0
    nLoopCount2 = 0

    page = pWorldCell.GetCellQuadPage(GetCurLoc())
    for dir in range(CWorldCell.QUADDIR_SELF, CWorldCell.QUADDIR_VERTICAL + 1):
        pWorldCellSibling = pWorldCell.GetQuadSibling(page, (CWorldCell.QUADDIR)dir)
        if pWorldCellSibling:
            pTarget = pWorldCellSibling.GetObjectList().GetFirst(OBJTYPE_MOB)
            while pTarget and pTarget.IsInitialized():
                nLoopCount += 1
                if nLoopCount > 5000:
                    ERR_LOG(LOG_GENERAL, "INFINITE LOOP FOUND")

                if pTarget.GetTblidx() == tblidx:
                    if IsTargetAttackble(pTarget, wScanRange):
                        if CanSeeOnLineOfSight(pTarget):
                            pRangeCheck.AddBot(pTarget)
                pTarget = pWorldCellSibling.GetObjectList().GetNext(pTarget.GetWorldCellObjectLinker())

            pTarget = pWorldCellSibling.GetObjectList().GetFirst(OBJTYPE_NPC)
            while pTarget and pTarget.IsInitialized():
                nLoopCount2 += 1
                if nLoopCount2 > 5000:
                    ERR_LOG(LOG_GENERAL, "INFINITE LOOP FOUND")

                if pTarget.GetTblidx() == tblidx:
                    if IsTargetAttackble(pTarget, wScanRange):
                        if CanSeeOnLineOfSight(pTarget):
                            pRangeCheck.AddBot(pTarget)
                pTarget = pWorldCellSibling.GetObjectList().GetNext(pTarget.GetWorldCellObjectLinker())

    pResult = pRangeCheck.ResultSinglenessBot()
    if pResult:
        return pResult.GetID()

    return INVALID_HOBJECT


def ConsiderScanTargetFixedPc(self, wRange) -> "HOBJECT":
    pWorldCell = GetCurWorldCell()
    if not pWorldCell:
        return INVALID_HOBJECT

    CRangeCheck pRangeCheck(self, CRangeCheck.eSINGLENESS)

    wScanRange = wRange
    if wScanRange == INVALID_WORD:
        wScanRange = GetTbldat().wScan_Range

    nLoopCount = 0

    page = pWorldCell.GetCellQuadPage(GetCurLoc())
    for dir in range(CWorldCell.QUADDIR_SELF, CWorldCell.QUADDIR_VERTICAL + 1):
        pWorldCellSibling = pWorldCell.GetQuadSibling(page, (CWorldCell.QUADDIR)dir)
        if pWorldCellSibling:
            pTarget = pWorldCellSibling.GetObjectList().GetFirst(OBJTYPE_PC)
            while pTarget and pTarget.IsInitialized():
                nLoopCount += 1
                if nLoopCount > 5000:
                    ERR_LOG(LOG_GENERAL, "INFINITE LOOP FOUND")

                if GetTargetListManager().GetFixedTarget() == INVALID_HOBJECT:
                    return INVALID_HOBJECT

                if GetTargetListManager().GetFixedTarget() == pTarget.GetID():
                    if IsTargetAttackble(pTarget, wScanRange):
                        if CanSeeOnLineOfSight(pTarget):
                            pRangeCheck.AddBot(pTarget)
                pTarget = pWorldCellSibling.GetObjectList().GetNext(pTarget.GetWorldCellObjectLinker())

    pResult = pRangeCheck.ResultSinglenessBot()
    if pResult:
        return pResult.GetID()

    return INVALID_HOBJECT


def ConsiderScanTargetRingRange(self, wRingRange) -> "HOBJECT":
    pWorldCell = GetCurWorldCell()
    if not pWorldCell:
        return INVALID_HOBJECT

    CRangeCheck pRangeCheck(self, CRangeCheck.eSINGLENESS)

    nLoopCount = 0

    page = pWorldCell.GetCellQuadPage(GetCurLoc())
    for dir in range(CWorldCell.QUADDIR_SELF, CWorldCell.QUADDIR_VERTICAL + 1):
        pWorldCellSibling = pWorldCell.GetQuadSibling(page, (CWorldCell.QUADDIR)dir)
        if pWorldCellSibling:
            pTarget = pWorldCellSibling.GetObjectList().GetFirst(OBJTYPE_MOB)
            while pTarget and pTarget.IsInitialized():
                nLoopCount += 1
                if nLoopCount > 5000:
                    ERR_LOG(LOG_GENERAL, "INFINITE LOOP FOUND")

                if IsTargetAttackble(pTarget, GetTbldat().wSight_Range):
                    if not IsTargetAttackble(pTarget, wRingRange):
                        if CanSeeOnLineOfSight(pTarget):
                            pRangeCheck.AddBot(pTarget)
                pTarget = pWorldCellSibling.GetObjectList().GetNext(pTarget.GetWorldCellObjectLinker())

    pResult = pRangeCheck.ResultSinglenessBot()
    if pResult:
        return pResult.GetID()

    return INVALID_HOBJECT


def ConsiderAttackRange(self, fBreakupPos) -> "bool":
    pTarget = g_pObjectManager.GetChar(GetTargetHandle())
    if pTarget:
        if pTarget.GetAirState() == AIR_STATE_ON:
            if IsInRange3(pTarget, GetAttackRange(pTarget) * (fBreakupPos + 1.0) ):
                return True
        else:
            if IsInRange(pTarget, GetAttackRange(pTarget) * (fBreakupPos + 1.0)):
                return True

    return False


def ConsiderTargetSightRange(self) -> "bool":
    pTarget = g_pObjectManager.GetChar(GetTargetHandle())
    if pTarget:
        return IsInSightRange(pTarget)

    return False

def ConsiderSpawnRange(self) -> "bool":
    return IsInRange(GetEnterLoc(), GetSpawnRange())


def ConsiderRangedAttack(self) -> "bool":
    pTarget = g_pObjectManager.GetChar(GetTargetHandle())
    if pTarget:
        if IsInRange(pTarget, 2.0):
            return Dbo_CheckProbability(5) != False

    return False

def ConsiderRange(self, fSkillAttackRange, fBreakupPos) -> "bool":
    pTarget = g_pObjectManager.GetChar(GetTargetHandle())
    if pTarget:
        return IsInRange(pTarget, fSkillAttackRange* (fBreakupPos + 1.0))

    return False


def ConsiderRetreatLoc(self, rDestLoc, fOffsetMin, fOffsetMax) -> "bool":
    if g_pObjectManager.GetChar(GetTargetHandle()):
        fOffset = RandomRangeF(fOffsetMin, fOffsetMax)
        CNtlVector vDestDir(GetEnterLoc().operator-(GetCurLoc()))
        vDestDir.y = 0.0

        if vDestDir.SafeNormalize():
            rDestLoc.operator=(GetCurLoc().operator+(vDestDir.operator*(fOffset)))
            return True

    rDestLoc.Reset()
    return False

def ConsiderRetreatFleeLoc(self, rDestLoc, fOffsetMin, fOffsetMax) -> "bool":
    pTarget = g_pObjectManager.GetChar(GetTargetHandle())
    if pTarget and pTarget.IsInitialized():
        fOffset = RandomRangeF(fOffsetMin, fOffsetMax)
        CNtlVector vDestDir(GetCurLoc() - pTarget.GetCurLoc())
        vDestDir.y = 0.0

        if vDestDir.SafeNormalize():
            rDestLoc.operator=(GetCurLoc() + (vDestDir * fOffset))
            return True

    rDestLoc.Reset()
    return False


def GetRangedAttackLoc(self, rDestLoc) -> "bool":
    pTarget = g_pObjectManager.GetChar(GetTargetHandle())
    if pTarget and pTarget.IsInitialized():
        CNtlVector rhs(GetCurLoc().operator-(pTarget.GetCurLoc()))
        rhs.y = 0.0
        if rhs.SafeNormalize():
            rhs.operator*=(GetTbldat().fAttack_Range / 2.0)

            rDestLoc.operator=(GetCurLoc().operator+(rhs))
            return True

    rDestLoc.Reset()
    return False


def ConsiderPathMovement(self, pTarget, pnPathFindingResult) -> "BYTE":
    if pTarget:
        if pTarget.GetCurWorld():
            app = g_pApp

            if app.m_config.m_bEnableNavigator:
                vNewDir: "CNtlVector" = None
                vNewLoc: "CNtlVector" = None
                vNewDestLoc: "CNtlVector" = None
                fActualSpeed = 0.0
                listConsumedDestLoc: "list" = None

                PredictMovement(CONSIDERING_NEXT_MOVEMENT_INTERVAL_IN_MILLISECS, vNewDir, vNewLoc, vNewDestLoc, listConsumedDestLoc, fActualSpeed)

                if GetPathFinder().IsValidPos(vNewLoc):
                    GetPathFinder().SetDestLoc(vNewLoc)
                    if pnPathFindingResult:
                        *pnPathFindingResult = GetPathFinder().PathFind()
                elif pnPathFindingResult:
                    *pnPathFindingResult = 0

                if *pnPathFindingResult > 0:
                    if GetPathFinder().GetNaviPositionCount() > 2:
                        return CHARSTATE_DESTMOVE
                    else:
                        return CHARSTATE_FOLLOWING

                GetPathFinder().Reset()
                GetPathFinder().SetDestLoc(GetCurLoc())
                if pnPathFindingResult:
                    *pnPathFindingResult = GetPathFinder().PathFind()

                if *pnPathFindingResult > 0:
                    if GetPathFinder().GetNaviPositionCount() > 2:
                        return CHARSTATE_DESTMOVE
                    else:
                        return CHARSTATE_FOLLOWING
                else:
                    GetPathFinder().Reset()
            else:
                return CHARSTATE_FOLLOWING

    return CHARSTATE_STANDING


def SetTimid(self, eTimidType, fTimidRange) -> None:
    self.m_eTimidType = eTimidType
    self.m_fTimidRange = fTimidRange




def ResetCheatingTargetInfo(self) -> None:
    m_bIsChasingCheatingTarget = False
    m_dwElapsedTimeSinceCheatingTargetSet = 0

def IncreaseChasingCheatingTargetInfo(self, dwTickDiff, rlistCollisionPos) -> None:
    m_bIsChasingCheatingTarget = True
    m_dwElapsedTimeSinceCheatingTargetSet = UnsignedSafeIncrease<DWORD>(m_dwElapsedTimeSinceCheatingTargetSet, dwTickDiff)

    if rlistCollisionPos.size() > 0:
        m_vCheatingTargetCollisionLoc.operator=(*rlistCollisionPos.begin())
    else:
        if GetCurWorld():
            ERR_LOG(LOG_SYSTEM, "No collision location has been specified., GetID() = %u, GetTbldat()->tblidx = %u, GetCurWorld()->GetID() = %u, GetCurLoc() = (%f, %f, %f)", GetID(), GetTbldat().tblidx, GetCurWorld().GetID(), GetCurLoc().x, GetCurLoc().y, GetCurLoc().z)
        else:
            ERR_LOG(LOG_SYSTEM, "No collision location has been specified., GetID() = %u, GetTbldat()->tblidx = %u, GetCurLoc() = (%f, %f, %f)", GetID(), GetTbldat().tblidx, GetCurLoc().x, GetCurLoc().y, GetCurLoc().z)
        m_vCheatingTargetCollisionLoc.operator=(GetCurLoc())
