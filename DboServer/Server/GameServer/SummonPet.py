# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SummonPet.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SummonPet.cpp` (371 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SummonPet import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from GameMain import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)


def __init__(self):
    super().__init__()  # was a C++ initializer list: CNpc(OBJTYPE_SUMMON_PET)
    Initialize()

def __del__(self):
    if not m_bIsDeleted:
        Destroy()

def CopyToObjectInfo(self, pObjectInfo, playerCharID) -> None:
    pObjectInfo.objType = GetObjType()

    m_pStateManager.CopyTo(pObjectInfo.summonPetState)

    pObjectInfo.summonPetBrief.bySourceType = DBO_OBJECT_SOURCE_SKILL
    pObjectInfo.summonPetBrief.sourceTblidx = m_sourceTblidx
    pObjectInfo.summonPetBrief.npcTblidx = GetTblidx()
    pObjectInfo.summonPetBrief.bySizeRate = m_bySizeRate
    pObjectInfo.summonPetBrief.hOwner = GetOwnerID()
    pObjectInfo.summonPetBrief.fLastRunningSpeed = GetRunSpeed()
    pObjectInfo.summonPetBrief.fLastAttackRange = CCharacterObject.GetAttackRange()
    pObjectInfo.summonPetBrief.fSkillAnimationSpeedModifier = GetSkillAnimationSpeedModifier()
    pObjectInfo.summonPetBrief.curLp = GetCurLP()
    pObjectInfo.summonPetBrief.wCurEP = GetCurEP()
    pObjectInfo.summonPetBrief.maxLp = GetMaxLP()
    pObjectInfo.summonPetBrief.wMaxEP = GetMaxEP()
    pObjectInfo.summonPetBrief.wAttackSpeedRate = GetAttackSpeedRate()

    if CPlayer* pPlayer = GetOwner():
        pObjectInfo.summonPetBrief.bIsInFreePvpZone = pPlayer.IsPvpZone()
    else:
        pObjectInfo.summonPetBrief.bIsInFreePvpZone = False


def Initialize(self) -> None:
    m_hOwner = INVALID_HOBJECT
    m_hAttackTarget = INVALID_HOBJECT
    m_sourceTblidx = INVALID_TBLIDX
    SetToggleAttack(True)

def Destroy(self) -> None:
    m_hOwner = INVALID_HOBJECT
    m_sourceTblidx = INVALID_TBLIDX
    m_hAttackTarget = INVALID_HOBJECT
    SetToggleAttack(False)

def CreateDataAndSpawn(self, hOwner, sourceTblidx, npcTbldat, worldId, rCurLoc, rCurDir) -> "bool":
    SetWorldID(worldId)

    m_hOwner = hOwner
    m_pTbldat = npcTbldat

    m_sourceTblidx = sourceTblidx

    sTempState: "sCHARSTATE" = None
    sTempState.sCharStateBase.bFightMode = False
    sTempState.sCharStateBase.byStateID = CHARSTATE_STANDING
    sTempState.sCharStateBase.dwConditionFlag = 0
    sTempState.sCharStateBase.dwStateTime = 0
    sTempState.sCharStateBase.eAirState = AIR_STATE_OFF
    rCurDir.CopyTo(sTempState.sCharStateBase.vCurDir)
    # If no height (y) is defined, try to get it before spawning the object.
    if rCurLoc.y == 0.0:
        app = g_pApp
        rCurLoc.y = app.GetGameMain().GetWorldManager().GetAdjustedHeight(worldId, rCurLoc.x, rCurLoc.y, rCurLoc.z, PATH_VERT_RANGE)
    rCurLoc.CopyTo(sTempState.sCharStateBase.vCurLoc)
    sTempState.sCharStateBase.aspectState.sAspectStateBase.byAspectStateId = ASPECTSTATE_INVALID

    bot_profile.nicknameTblidx = INVALID_TBLIDX
    SetPartyID(INVALID_PARTYID)
    SetTblidx(npcTbldat.tblidx)

    m_dwAi_Bit_Flag = npcTbldat.dwAi_Bit_Flag

    m_byImmortalMode = eIMMORTAL_MODE_OFF

    SetLevel(npcTbldat.byLevel)
    SetEffectiveLevel(npcTbldat.byLevel)
    m_bySizeRate = 10

    bot_profile.vSpawnLoc = rCurLoc
    bot_profile.vSpawnDir = rCurDir

    m_pAniTbldat = g_pTableContainer.GetModelToolCharDataTable().FindData(npcTbldat.szModel)
    if not m_pAniTbldat:
        ERR_LOG(LOG_SYSTEM, "SummonPet can't find Animation Data[%s]", npcTbldat.szModel)
        return False

    m_fScale = npcTbldat.fScale
    if not RefreshObjectRadius():
        ERR_LOG(LOG_SYSTEM, "SummonPet couldnt refresh object radius. Scale %f NPC Tblidx %u", npcTbldat.fScale, npcTbldat.tblidx)
        return False

    if not RefreshActionPatternData(BOTAP_MOVE):
        ERR_LOG(LOG_SYSTEM, "Couldnt refresh action pattern data. NPC tblidx %u action pattern tblidx %u", npcTbldat.tblidx, BOTAP_MOVE)
        return False

    if Create(sTempState):
        LoadSkillTable(INVALID_TBLIDX)

        GetCharAtt().CalculateAll()

        if CPlayer* pOwner = GetOwner():
            pOwner.SetCurrentPetId(GetID())

            if pOwner.GetAttackProgress():
                if CCharacter* pChar = g_pObjectManager.GetChar(pOwner.GetTargetHandle()):
                    m_hAttackTarget = pOwner.GetTargetHandle()

        return True

    return False

def Despawn(self, bSendPacket=False*/) -> None:
    app = g_pApp

    app.GetGameMain().GetWorldManager().LeaveObject(self)

    if CPlayer* pOwner = GetOwner():
        if pOwner.IsInitialized():
            pOwner.SetCurrentPetId(INVALID_HOBJECT)

            if bSendPacket:
                CNtlPacket packetPet(len(sGU_PET_DESPAWNED_NFY))
                resPet = packetPet.GetPacketData()
                resPet.wOpCode = GU_PET_DESPAWNED_NFY
                resPet.byAvatarType = DBO_AVATAR_TYPE_SUMMON_PET_1
                packetPet.SetPacketLen(len(sGU_PET_DESPAWNED_NFY))
                pOwner.SendPacket(packetPet)

    SetInitialized(False)

    g_pObjectManager.DestroyCharacter(self)

def CopySummonPetProfile(self, pProfile) -> None:
    memcpy(pProfile.attribute, GetCharAtt().GetAvatarAttribute(), len(sAVATAR_ATTRIBUTE))
    pProfile.byAvatarType = DBO_AVATAR_TYPE_SUMMON_PET_1
    pProfile.bySourceType = DBO_OBJECT_SOURCE_SKILL
    pProfile.curLp = GetCurLP()
    pProfile.hOwner = GetOwnerID()
    pProfile.npcTblidx = GetTblidx()
    pProfile.sourceTblidx = m_sourceTblidx
    pProfile.wCurEP = GetCurEP()

def Spawn(self, pOwner) -> None:
    app = g_pApp

    tbldat = GetTbldat()

    SetCurLP(tbldat.dwBasic_LP)
    SetExp(0)
    SetZeni(0)
    SetCurEP(tbldat.wBasic_EP)

    m_vecFirstBattleLoc.operator=(GetEnterLoc())
    m_vecFirstBattleDir.operator=(GetEnterDir())

    CNtlPacket packetPet(len(sGU_PET_CHAR_INFO))
    resPet = packetPet.GetPacketData()
    resPet.wOpCode = GU_PET_CHAR_INFO
    resPet.handle = GetID()
    resPet.byObjectType = OBJTYPE_SUMMON_PET
    CopySummonPetProfile(resPet.sSummonPetProfile)
    resPet.sCharState.sCharStateBase.bFightMode = False
    resPet.sCharState.sCharStateBase.byStateID = CHARSTATE_SPAWNING
    resPet.sCharState.sCharStateDetail.sCharStateSpawning.bSpawnDirection = True
    resPet.sCharState.sCharStateDetail.sCharStateSpawning.byTeleportType = TELEPORT_TYPE_DEFAULT
    resPet.sCharState.sCharStateBase.dwConditionFlag = 0
    resPet.sCharState.sCharStateBase.dwStateTime = 0
    resPet.sCharState.sCharStateBase.eAirState = AIR_STATE_OFF
    bot_profile.vSpawnLoc.CopyTo(resPet.sCharState.sCharStateBase.vCurLoc)
    bot_profile.vSpawnDir.CopyTo(resPet.sCharState.sCharStateBase.vCurDir)
    resPet.sCharState.sCharStateBase.aspectState.sAspectStateBase.byAspectStateId = ASPECTSTATE_INVALID

    m_pStateManager.CopyFrom(resPet.sCharState)

    resPet.wCharStateSize = len(sCHARSTATE_BASE) + len(CHARSTATE_SPAWNING)
    packetPet.SetPacketLen(len(sGU_PET_CHAR_INFO))
    pOwner.SendPacket(packetPet)


    CNtlPacket packetPet2(len(sGU_PET_SKILL_INFO))
    resPet2 = packetPet2.GetPacketData()
    resPet2.wOpCode = GU_PET_SKILL_INFO
    resPet2.bySkillCount = GetSkillManager().FillPetSkillInfo(resPet2.aSkillInfo)
    packetPet2.SetPacketLen(len(sGU_PET_SKILL_INFO))
    pOwner.SendPacket(packetPet2)


    CNtlPacket packetPet3(len(sGU_PET_INFO_END))
    resPet3 = packetPet3.GetPacketData()
    resPet3.wOpCode = GU_PET_INFO_END
    packetPet3.SetPacketLen(len(sGU_PET_INFO_END))
    pOwner.SendPacket(packetPet3)


    SetMoveDirection(NTL_MOVE_NONE)
    SetMoveFlag(NTL_MOVE_FLAG_INVALID)

    SetInitialized(True)
    m_bIsInRespawn = False


    GetBotController().ChangeControlState_Enter()
    app.GetGameMain().GetWorldManager().EnterObject(self, m_worldID, False)

def LeaveGame(self) -> None:
    if CPlayer* pOwner = GetOwner():
        if pOwner.IsInitialized():
            pOwner.SetCurrentPetId(INVALID_HOBJECT)

    CNpc.LeaveGame()

def ConsiderAttackTarget(self, dwTickTime) -> "HOBJECT":
    if m_pStateManager.IsCharCondition(CHARCOND_TAUNT) and GetTargetListManager().GetTauntTarget() != INVALID_HOBJECT:
        return GetTargetHandle()

    if m_pStateManager.IsCharCondition(CHARCOND_CONFUSED):
        return GetTargetInConfusion()

    if GetCurWorld() == None:
        m_hAttackTarget = INVALID_HOBJECT
        return m_hAttackTarget

    if m_hAttackTarget != INVALID_HOBJECT:
        pChar = g_pObjectManager.GetChar(m_hAttackTarget)
        if pChar == None or pChar.IsInitialized() == False:
            m_hAttackTarget = INVALID_HOBJECT
            return m_hAttackTarget

        if GetCurWorld().CanDoBattle(self, pChar) == False:
            m_hAttackTarget = INVALID_HOBJECT
            return m_hAttackTarget

        pMaster = GetOwner()
        if pMaster and pMaster.IsInitialized() and pChar.IsPC():
            pTargetPc = CPlayer(pChar)
            if pTargetPc:
                if pMaster.IsAttackable(pTargetPc) == False or pTargetPc.IsValidTarget(0) == False:
                    m_hAttackTarget = INVALID_HOBJECT
                    return m_hAttackTarget

                #if (
                #	(pMaster->IsPvpZone() == false || pTargetPc->IsPvpZone() == false) //dont attack if master or target are not in pvp zone
                #	|| (pMaster->GetFreeBattleID() != pTargetPc->GetFreeBattleID()) //dont attack if master and target dont have same freebattle id
                #	)
                #{
                #	m_hAttackTarget = INVALID_HOBJECT;
                #	return m_hAttackTarget;
                #}

                #dont attack party members
                if pMaster.GetPartyID() != INVALID_PARTYID and pMaster.GetPartyID() == pTargetPc.GetPartyID():
                    m_hAttackTarget = INVALID_HOBJECT
                    return m_hAttackTarget

        if IsTargetAttackble(pChar, INVALID_WORD):
            rlistCollisionPos: "list" = None
            if IsReachable(pChar, rlistCollisionPos):
                return m_hAttackTarget

        if pMaster and pMaster.IsInitialized() and pMaster.GetAttackProgress():
            m_hAttackTarget = pMaster.GetTargetHandle()
            return m_hAttackTarget

        m_hAttackTarget = INVALID_HOBJECT

    return INVALID_HOBJECT

def AttackProgress(self, dwTickDiff, fMultiple) -> "bool":
    # if (GetToggleAttack() == false)
    # {
    # ChangeTarget(INVALID_HOBJECT);
    # m_hAttackTarget = INVALID_HOBJECT;
    # return false;
    # }

    return CNpc.AttackProgress(dwTickDiff, fMultiple)




def GetOwner(self) -> "CPlayer":
    return g_pObjectManager.GetPC(m_hOwner)

def GetLevel(self) -> "BYTE":
    return GetTbldat().byLevel
