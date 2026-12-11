# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/CPlayer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/CPlayer.h` (1163 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __CPLAYER__  (preprocessor? i barely know her)
__CPLAYER__ = True

from Quest import *  # noqa: F403 (it is fine)
from NtlAdmin import *  # noqa: F403 (it is fine)
from Party import *  # noqa: F403 (it is fine)
from char import *  # noqa: F403 (it is fine)
from NtlMail import *  # noqa: F403 (it is fine)
from SkillManagerPc import *  # noqa: F403 (it is fine)
from BuffManagerPc import *  # noqa: F403 (it is fine)
from CharacterAttPC import *  # noqa: F403 (it is fine)
from HtbSkillManager import *  # noqa: F403 (it is fine)
from PlayerItemContainer import *  # noqa: F403 (it is fine)
from NtlEventDef import *  # noqa: F403 (it is fine)
from NtlDWC import *  # noqa: F403 (it is fine)



CPrivateShop = object  # forward declaration (python: "what is a forward declaration")
CTrade = object  # forward declaration (python: "what is a forward declaration")
CClientSession = object  # forward declaration (python: "what is a forward declaration")
CItem = object  # forward declaration (python: "what is a forward declaration")
CTimeLeapDungeon = object  # forward declaration (python: "what is a forward declaration")
CUltimateDungeon = object  # forward declaration (python: "what is a forward declaration")
CTimeQuest = object  # forward declaration (python: "what is a forward declaration")
CDwcDungeon = object  # forward declaration (python: "what is a forward declaration")
sDWC_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
QueryBuffer = object  # forward declaration (python: "what is a forward declaration")
CItemPet = object  # forward declaration (python: "what is a forward declaration")
sSTATUS_TRANSFORM_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sSERVER_INFO = object  # forward declaration (python: "what is a forward declaration")
sDBO_SERVER_INFO = object  # forward declaration (python: "what is a forward declaration")


@dataclass  # was a struct
class sRANK_BATTLE_DATA:
    self.eTeamType: "eRANKBATTLE_TEAM_TYPE" = None
    self.eState: "eRANKBATTLE_MEMBER_STATE" = None
    self.vResetLoc: "CNtlVector" = None

    def Init(self) -> None:
        eState = RANKBATTLE_MEMBER_STATE_NONE
        eTeamType = RANKBATTLE_TEAM_NONE
        vResetLoc.Reset()


class CPlayer(CCharacter):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pTbldat, pProfile, pCharState) -> "bool": ...

    def SetLoggedOut(self) -> None:
        m_bIsLoggedOut = True
    def IsLoggedOut(self) -> "bool":
        return m_bIsLoggedOut


    def Send_GtUserEnterGame(self, bForSyncCommunity) -> None: ...
    def Send_GtUserLeaveGame(self, eCharLeavingType, bIsKickOut, destGameServerChannelID, destGameServerIndex) -> None: ...

    def Bann(self, strReason, byDuration, gmAccountID) -> None: ...

    # private:  (we are all consenting adults here)

    self.dwNextSaveTime: "DWORD" = None
    self.m_bSkipSave: "bool" = None

    self.dwLoggedTime: "DWORD" = None  #tickcount when logged in

    self.m_bIsLoggedOut: "bool" = None

    self.m_bGtUserLeaveGameSent: "bool" = None

    self.m_bCanUnstack: "bool" = None

    self.m_pDestServerInfo: "sSERVER_INFO" = None  #when switch channel
    self.m_achAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was char[NTL_MAX_SIZE_AUTH_KEY]

    # private:  (we are all consenting adults here)

    self.pQuest: "CQuest" = None

    self.m_pHtbSkillManager: "CHtbSkillManager" = None

    # private:  (we are all consenting adults here)

    self.player_data: "sPLAYER_DATA" = None

    self.uiAccountID: "ACCOUNTID" = None
    self.m_byPrevChannelID: "SERVERCHANNELID" = None

    self.m_byGameMasterLevel: "BYTE" = None  # eADMIN_LEVEL
    self.m_bIsGameMaster: "bool" = None
    self.m_bIsTutorial: "bool" = None
    self.m_bHasTutorialFlag: "bool" = None

    self.m_dwLastCashShopRefresh: "DWORD" = None
    self.m_dwItemShopCash: "DWORD" = None  #coins used to buy hls items
    self.m_dwEventMachineCoin: "DWORD" = None  #coins used for hls event machine
    self.m_dwWaguMachineCoin: "DWORD" = None  #coins used for HLS slot machine

    self.m_hAttackTarget: "HOBJECT" = None

    self.m_dwGuardDuration: "DWORD" = None

    self.m_wDashPassiveRequiredEP: "WORD" = None

    self.m_hTeleportProposalRequestor: "HOBJECT" = None
    self.m_vTeleportProposalLoc: "CNtlVector" = None
    self.m_vTeleportProposalDir: "CNtlVector" = None
    self.m_teleportProposalWorldID: "WORLDID" = None
    self.m_byTeleportProposalType: "BYTE" = None

    self.m_vEnterTMQLoc: "CNtlVector" = None  #player loc before he entered TMQ

    self.m_dwLpEmergencyTick: "DWORD" = None
    self.m_dwChatServerLocationSyncTick: "DWORD" = None
    self.m_dwFreePvpZoneUpdateTick: "DWORD" = None

    self.m_setPortalPoints: "set" = None

    self.m_currentHtbSkill: "BYTE" = None
    self.m_byHtbUseBalls: "BYTE" = None
    self.m_bHtbAttackSuccess: "bool" = None

    self.m_bHasItemDice: "bool" = None

    self.m_dwScrambleUpdateTickCount: "DWORD" = None

    self.m_bIsReviving: "bool" = None

    self.m_dwCombatModeTickCount: "DWORD" = None

    self.m_bReceiveExpDisabled: "bool" = None

    self.m_dwLastSpeedHackReport: "DWORD" = None

    self.m_bIsAfk: "bool" = None
    self.m_dwAfkTime: "DWORD" = None
    self.m_dwLastCameraMove: "DWORD" = None  # required for anti-bot check

    self.m_dwCameraMoveCount: "DWORD" = None  # how often camera has been moved (received from client because the server cant't track this)
    self.m_dwCameraMoveDifference: "DWORD" = None

    # private:  (we are all consenting adults here)

    def Initialize(self) -> None: ...
    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)

    def GetTbldat(self) -> "sPC_TBLDAT":
        return m_pTbldat

    def LoadData(self, pcdata, pTbldat) -> None: ...

    def LeaveGame(self) -> None: ...

    def TickProcess(self, dwTickDiff, fMultiple) -> None: ...
    def UpdateFreePvpZone(self, dwTickDiff) -> None: ...

    def GetQuests(self) -> "CQuest":
        return pQuest

    def EncodeInsertPacket(self, pPlayer) -> None: ...  #SHOW OBJECT PACKET
    def CopyToObjectInfo(self, pObjectInfo, playerCharID) -> None: ...

    def CreateDestServerInfo(self, pServerInfo, pbyAuthKey) -> None: ...
    def CopyDestServerInfo(self, pServerInfo, pchAuthKey) -> None: ...


    # 
    # Player loading and savings
    #new
    def SendLoadPcDataReq(self) -> None: ...
    def RecvLoadPcDataRes(self, pPcData, pserverChangeInfo, bTutorialFlag, pWarFogInfo, pMailBrief, pRankBattleScore, pbyTitleIndexFlag, wWaguCoin, wEventCoin) -> None: ...

    def RecvPcItemLoadRes(self, pData, byCount, wCurPacketCount) -> None: ...
    def RecvPcSkillLoadRes(self, pData, byCount) -> None: ...
    def RecvPcBuffLoadRes(self, pData, byCount) -> None: ...
    def RecvPcHtbSkillLoadRes(self, pData, byCount) -> None: ...
    def RecvPcQuestItemLoadRes(self, pData, byCount) -> None: ...
    def RecvPcQuestCompleteLoadRes(self, rData) -> None: ...
    def RecvPcQuestProgressLoadRes(self, pData, byCount) -> None: ...
    def RecvPcQuickSlotLoadRes(self, pData, byCount) -> None: ...
    def RecvPcShortcutLoadRes(self, pData, byCount) -> None: ...
    def RecvPcItemRecipeLoadRes(self, pData, wCount) -> None: ...
    def RecvPcMascotLoadRes(self, pData, byCount) -> None: ...
    def RecvPcPortalLoadRes(self, aPortalID, byCount) -> None: ...
    def RecvPcItemCoolTimeLoadRes(self, pData, byCount) -> None: ...  #in this function we send avatar info end packet. Must be last packet!

    def SendWarfogInfo(self, pWarFogInfo) -> None: ...
    def SendTitleInfo(self, pbyTitleIndexFlag) -> None: ...
    def SendRankBattleScoreInfo(self, pRankBattleScore) -> None: ...
    def SendWaguCoinInfo(self, wWaguCoin) -> None: ...
    def SendEventCoinInfo(self, wEventCoin) -> None: ...

    def SendAvatarInfoEnd(self) -> None: ...
    def SendQueryTutorialUpdate(self, bFlag) -> None: ...

    def _SaveItemCooldowns(self) -> None: ...

    def SaveToDB(self, bIsTimer=True) -> None: ...  # Called when logout
    def SetSkipSave(self, b) -> None:
        m_bSkipSave = b

    # 


    def OnEnterWorld(self, pWorld) -> None: ...
    def OnLeaveWorld(self, pWorld) -> None: ...
    def OnEnterWorldComplete(self) -> None: ...

    def LevelUp(self, dwNewExp, byLv=1) -> None: ...

    def CreateSkillManager(self) -> "CSkillManager": ...
    def CreateBuffManager(self) -> "CBuffManager": ...
    def CreateCharAttManager(self) -> "CCharacterAtt": ...

    def UpdateCurLP(self, lpDiff, bIncrease, bAutoRecover, rLpTraceData) -> "bool": ...
    def UpdateCurEP(self, wEpDiff, bIncrease, bAutoRecover) -> "bool": ...
    def UpdateCurLpEp(self, nLpDiff, wEpDiff, bIncrease, bAutoRecover) -> "bool": ...
    def UpdateCurRP(self, wRpDiff, bIncrease, bHitCharge) -> "bool": ...
    def UpdateCurAP(self, apDiff, bIncrease) -> "bool": ...
    def UpdateRpBall(self, byDiff, bIncrease, bDropByTime) -> "bool": ...

    def SetCanUnstack(self, bFlag) -> None:
        m_bCanUnstack = bFlag
    def GetCanUnstack(self) -> "bool":
        return m_bCanUnstack

    def SetIsReviving(self, bFlag) -> None:
        m_bIsReviving = bFlag
    def IsReviving(self) -> "bool":
        return m_bIsReviving

    def IsGameMaster(self) -> "bool":
        return m_bIsGameMaster
    def GetGMLevel(self) -> "BYTE":
        return m_byGameMasterLevel

    def SetCashShopRefresh(self, dwTime) -> None:
        m_dwLastCashShopRefresh = dwTime
    def GetCashShopRefresh(self) -> "DWORD":
        return m_dwLastCashShopRefresh

    def SetItemShopCash(self, cash) -> None:
        m_dwItemShopCash = cash
    def GetItemShopCash(self) -> "DWORD":
        return m_dwItemShopCash

    def SetEventMachineCoin(self, cash) -> None:
        m_dwEventMachineCoin = cash
    def GetEventMachineCoin(self) -> "DWORD":
        return m_dwEventMachineCoin

    def SetWaguMachineCoin(self, cash) -> None:
        m_dwWaguMachineCoin = cash
    def GetWaguMachineCoin(self) -> "DWORD":
        return m_dwWaguMachineCoin

    def SetAccountID(self, id) -> None:
        uiAccountID = id
    def GetAccountID(self) -> "ACCOUNTID":
        return uiAccountID
    def SetPrevChannelID(self, id) -> None:
        m_byPrevChannelID = id
    def GetPrevChannelID(self) -> "SERVERCHANNELID":
        return m_byPrevChannelID
    def SetCharID(self, id) -> None:
        player_data.charId = id
    def GetCharID(self) -> "CHARACTERID":
        return player_data.charId
    def GetCharName(self) -> "WCHAR":
        return player_data.awchName
    def SetCharName(self, wchName) -> None:
        NTL_SAFE_WCSCPY(player_data.awchName, wchName)

    def IsAdult(self) -> "bool":
        return player_data.bIsAdult
    def IsTutorial(self) -> "bool":
        return m_bIsTutorial
    def SetTutorial(self, b) -> "bool":
        return m_bIsTutorial = b
    def IsLpEmergancy(self) -> "bool":
        return player_data.bEmergency

    def SetLpEmergency(self, b) -> None:
        player_data.bEmergency = b

    def GetClass(self) -> "BYTE":
        return GetTbldat().byClass
    def GetRace(self) -> "BYTE":
        return GetTbldat().byRace
    def GetGender(self) -> "BYTE":
        return GetTbldat().byGender

    def SetReputation(self, rep) -> None:
        player_data.dwReputation = rep
    def GetReputation(self) -> "DWORD":
        return player_data.dwReputation

    def SetBindLoc(self, v) -> None:
        player_data.vBindLoc = v
    def GetBindLoc(self) -> "sVECTOR3":
        return player_data.vBindLoc
    def SetBindDir(self, v) -> None:
        player_data.vBindDir = v
    def GetBindDir(self) -> "sVECTOR3":
        return player_data.vBindDir
    def SetBindWorldID(self, w) -> None:
        player_data.bindWorldId = w
    def GetBindWorldID(self) -> "TBLIDX":
        return player_data.bindWorldId
    def SetBindType(self, type) -> None:
        player_data.byBindType = type
    def GetBindType(self) -> "BYTE":
        return player_data.byBindType
    def SetBindObjectTblidx(self, w) -> None:
        player_data.bindObjectTblidx = w
    def GetBindObjectTblidx(self) -> "TBLIDX":
        return player_data.bindObjectTblidx

    def SetCostumeInvisible(self, bFlag) -> None:
        player_data.bInvisibleCostume = bFlag
    def GetCostumeInvisible(self) -> "bool":
        return player_data.bInvisibleCostume

    def SetTutorialHint(self, dwHint) -> None:
        player_data.dwTutorialHint = dwHint

    def GetMudosaPoints(self) -> "DWORD":
        return player_data.dwMudosaPoint
    def SetMudosaPoints(self, dwPoints) -> None:
        player_data.dwMudosaPoint = dwPoints
    def UpdateMudosaPoints(self, dwAmount, bQuery=True) -> None: ...

    def GetNetPy(self) -> "DWORD":
        return player_data.dwNetPy
    def SetNetPy(self, dwNetPy) -> None:
        player_data.dwNetPy = dwNetPy
    def UpdateNetPy(self, dwNetPy, SessionPoint, bQuery=True*/) -> None: ...

    def GetWaguPoints(self) -> "DWORD":
        return player_data.dwWaguWaguPoints
    def SetWaguPoints(self, dwPoints) -> None:
        player_data.dwWaguWaguPoints = dwPoints
    def UpdateWaguPoints(self, dwPoints, bQuery=True) -> None: ...

    def GetSkillPoints(self) -> "DWORD":
        return player_data.dwSpPoint
    def SetSkillPoints(self, sp) -> None:
        player_data.dwSpPoint = sp
    def UpdateCharSP(self, dwSkillPoints) -> None: ...

    def UpdateExp(self, Exp, bIsMonsterKill) -> None: ...
    def GetMaxExp(self) -> "DWORD":
        return player_data.dwMaxExpInThisLevel

    def UpdateAdult(self, bSetAdult) -> None: ...
    def UpdateClass(self, byClass) -> None: ...

    def SetExpReceiveDisabled(self, bFlag) -> None:
        m_bReceiveExpDisabled = bFlag
    def IsReceiveExpDisabled(self) -> "bool":
        return m_bReceiveExpDisabled

    #
    def UpdatePvpZone(self, bStatus) -> None: ...
    def SetPvpZone(self, bStatus) -> None:
        player_data.bIsInFreePvpZone = bStatus
    def IsPvpZone(self) -> "bool":
        return player_data.bIsInFreePvpZone

    def SetCurrentHtbSkill(self, bySlot) -> None:
        m_currentHtbSkill = bySlot
    def GetCurrentHtbSkill(self) -> "BYTE":
        return m_currentHtbSkill
    def SetHtbUseBalls(self, byBalls) -> None:
        m_byHtbUseBalls = byBalls
    def GetHtbUseBalls(self) -> "BYTE":
        return m_byHtbUseBalls

    #combat icon
    def SetCombatMode(self, mode) -> None:
        player_data.bCombatMode = mode
    def GetCombatMode(self) -> "bool":
        return player_data.bCombatMode
    def UpdateBattleCombatMode(self, status) -> None: ...

    def GetTeleportProposalRequestor(self) -> "HOBJECT":
        return m_hTeleportProposalRequestor
    def GetTeleportProposalLoc(self) -> "CNtlVector":
        return m_vTeleportProposalLoc
    def GetTeleportProposalDir(self) -> "CNtlVector":
        return m_vTeleportProposalDir
    def GetTeleportProposalWorldID(self) -> "WORLDID":
        return m_teleportProposalWorldID
    def GetTeleportProposalType(self) -> "BYTE":
        return m_byTeleportProposalType

    def GetEnterTmqLoc(self) -> "CNtlVector":
        return m_vEnterTMQLoc
    def SetEnterTmqLoc(self) -> None:
        m_vEnterTMQLoc = GetCurLoc()

    def CancelOperating(self) -> None: ...


    def HasItemDice(self) -> "bool":
        return m_bHasItemDice
    def SetItemDice(self, bFlag) -> None:
        m_bHasItemDice = bFlag

    def UpdateDbScramble(self, dwTickDiff) -> None: ...

    def GetDragonballScramble(self) -> "bool":
        return player_data.bIsScrambleJoinFlag
    def SetDragonballScramble(self, bFlag) -> None:
        player_data.bIsScrambleJoinFlag = bFlag

    def GetDragonballScrambleBallFlag(self) -> "BYTE":
        return player_data.byHasBattleDragonBallBitFlag
    def SetDragonballScrambleBallFlag(self, bFlag) -> None:
        player_data.byHasBattleDragonBallBitFlag = bFlag

    def CancelDice(self) -> None: ...

    def AfkCheck(self, dwTickDiff) -> None: ...
    def SetLastCameraMoveTick(self) -> None: ...
    void SetCameraMoveCount(DWORD dwCount) { m_dwCameraMoveDifference = dwCount - m_dwCameraMoveCount
    m_dwCameraMoveCount = dwCount
    }

    #lava
    def EnterLava(self) -> None: ...
    def LeaveLava(self) -> None: ...

    def OnTargetChanged(self, hOldTarget) -> None: ...

    def GetMaxChainAttack(self) -> "BYTE":
        return NtlGetBattleChainAttackSequence(GetLevel())
    def GetStartChainIndex(self) -> "BYTE":
        return NTL_BATTLE_CHAIN_ATTACK_START_PLAYER

    def AttackProgress(self, dwTickDiff, fMultiple) -> "bool": ...
    def OnAttackAction(self, pAttacker, nDmg, byAttackResult, eReason=FAINT_REASON_HIT) -> "bool": ...
    def OnSkillAction(self, pAttacker, nDmg, dwAggroPoint, byAttackResult, bWakeUpTarget) -> "bool": ...
    def Faint(self, pkKiller, byReason=FAINT_REASON_HIT) -> "bool": ...

    def OnBuffDamage(self, hCaster, fValue) -> "bool": ...

    def GetAttackTarget(self) -> "HOBJECT":
        return m_hAttackTarget
    def SetAttackTarget(self, hAttackTarget) -> None:
        m_hAttackTarget = hAttackTarget

    def ConsiderAttackRange(self) -> "bool": ...
    def GetAttackRange(self, pTarget) -> "float": ...

    def StartTeleport(self, destLoc, destDir, worldid, byTeleType, directPlayIdx=INVALID_TBLIDX, bSyncDirectPlay=False, bTeleportAnotherServer=False) -> None: ...
    def TeleportAnotherServer(self, destLoc, destDir, worldIdx, worldid, byTeleType, byChannel, wTime, bProposal=True) -> None: ...
    def CancelServerTeleport(self) -> None: ...

    def CancelTeleportProposal(self, byTeleportIndex) -> None: ...

    def IsAttackable(self, pTarget) -> "bool": ...  #check if target is attack able

    def SetNextAttackTime(self) -> None: ...  #Only used for players after using a skill

    def CrashGuard(self) -> None: ...
    def EndGuard(self) -> None: ...
    def StartGuard(self) -> "bool": ...
    def DecreaseGuardTime(self, dwTickDiff) -> None: ...
    def IsGuardSuccess(self, byGuardType, rbCanCounterAttack) -> "bool": ...

    def GetDashPassiveRequiredEP(self, pSkill, dwCoolTimeInMilliSecs, rwRequire_EP) -> None: ...

    def GetMissingDragonball(self) -> "TBLIDX": ...  #Used for dragonball hunt event. Return id of dragonball which dont have

    #recover LP/EP/AP
    def Recover(self, dwTickDiff) -> "bool": ...

    #LP emergancy
    def LpEmergency(self, dwTickDiff) -> None: ...

    #CHAT SERVER LOCATION SYNC
    def ChatServerCoordinateSync(self, dwTickDiff) -> None: ...

    def AddPortalPoint(self, portalId) -> None:
        m_setPortalPoints.insert(portalId)
    def HasPortalPoint(self, portalId) -> "bool":
        return m_setPortalPoints.find(portalId) != m_setPortalPoints.end()

    def Revival(self, rVecLoc, worldID, eRevivalType, eTeleportType=TELEPORT_TYPE_DEFAULT) -> None: ...

    def DisconnectForSpeedHack(self, dwTickCount) -> "bool": ...


    def CreateStateManager(self, eAirState) -> "CStateManager": ...

    def GetSkillManager(self) -> "CSkillManagerPc":
        return m_pSkillManager
    def GetBuffManager(self) -> "CBuffManagerPc":
        return m_pBuffManager
    def GetCharAtt(self) -> "CCharacterAttPC":
        return m_pCharacterAtt
    def GetHtbSkillManager(self) -> "CHtbSkillManager":
        return m_pHtbSkillManager

    #///////////////////////////////////////////////////////////////
    # TIMED EVENT
    # public:  (we are all consenting adults here)

    def HasEventType(self, eventType) -> "bool": ...

    #free battle
    def StartFreeBattleEvent(self) -> None: ...
    def EndFreeBattleEvent(self) -> None: ...
    def event_FreeBattleEvent(self) -> None: ...

    #combat event
    def TickProcessCombatMode(self, dwTickDiff) -> None: ...


    #disable trigger system event
    def DisableTriggerSystem(self, dwTime) -> None: ...
    def EnableTriggerSystem(self) -> None: ...

    #lava damage
    def event_LavaDamage(self) -> None: ...

    #proposal teleport
    def StartTeleportProposal(self, pSummoner, wTime, byTeleportType, byTeleportIndex, worldTblidx, worldId, destLoc, destDir) -> "bool": ...
    def event_TeleportProposal(self) -> None: ...


    #///////////////////////////////////////////////////////////////
    # MONEY
    # public:  (we are all consenting adults here)
    def UpdateZeni(self, ChangeType, dwAmount, bIsNew, bDoQuery=True, bSendPacket=True) -> None: ...
    def CanReceiveZeni(self, dwZeni) -> "bool": ...



    #///////////////////////////////////////////////////////////////
    # FREE BATTLE
    # private:  (we are all consenting adults here)
    self.m_uiFreeBattleTarget: "CHARACTERID" = None
    self.m_bIsFreeBattle: "bool" = None
    self.m_dwFreeBattleID: "DWORD" = None
    self.m_bIsOutsideBattle: "bool" = None

    # public:  (we are all consenting adults here)

    def SetFreeBattleTarget(self, ID) -> None:
        m_uiFreeBattleTarget = ID
    def GetFreeBattleTarget(self) -> "CHARACTERID":
        return m_uiFreeBattleTarget
    def SetPcIsFreeBattle(self, status) -> None:
        m_bIsFreeBattle = status
    def GetPcIsFreeBattle(self) -> "bool":
        return m_bIsFreeBattle
    def SetFreeBattleID(self, ID) -> None:
        m_dwFreeBattleID = ID
    def GetFreeBattleID(self) -> "DWORD":
        return m_dwFreeBattleID

    def SetOutsideFreeBattle(self, status) -> None:
        m_bIsOutsideBattle = status
    def IsOutsideFreeBattle(self) -> "bool":
        return m_bIsOutsideBattle

    def InitFreeBattle(self) -> None:
        m_uiFreeBattleTarget = INVALID_CHARACTERID
        m_bIsFreeBattle = False
        m_dwFreeBattleID = INVALID_DWORD
        m_bIsOutsideBattle = False



    #///////////////////////////////////////////////////////////////
    # HOI POIT CRAFTING
    # public:  (we are all consenting adults here)
    def GetHoiPoiMixLv(self) -> "BYTE":
        return player_data.sMixData.byLevel
    def SetHoiPoiMixExp(self, exp) -> None:
        player_data.sMixData.dwExp = exp
    def GetHoiPoiMixExp(self) -> "DWORD":
        return player_data.sMixData.dwExp

    def SetHoiPoiMixExpAndLevel(self, exp) -> None: ...

    #///////////////////////////////////////////////////////////////
    # NPC-SHOP
    # private:  (we are all consenting adults here)

    @dataclass  # was a struct
    class sNPC_SHOP_DATA:
        self.hHandle: "HOBJECT" = None
        self.byType: "BYTE" = None  #eNPC_SHOP_TYPE

        def Init(self) -> None:
            hHandle = INVALID_HOBJECT
            byType = INVALID_BYTE


    # public:  (we are all consenting adults here)

    def GetNpcShopHandle(self) -> "HOBJECT":
        return m_npcShopData.hHandle
    def GetNpcShopType(self) -> "BYTE":
        return m_npcShopData.byType

    def SetNpcShopData(self, hHandle, byType) -> None:
        m_npcShopData.hHandle = hHandle
        m_npcShopData.byType = byType

    def InitNpcShopData(self) -> None:
        m_npcShopData.Init()


    #///////////////////////////////////////////////////////////////
    # TRADE
    # private:  (we are all consenting adults here)
    self.m_pkTrade: "CTrade" = None
    # public:  (we are all consenting adults here)
    def SetTrade(self, trade) -> None:
        m_pkTrade = trade
    def GetTrade(self) -> "CTrade":
        return m_pkTrade

    def IsTrading(self) -> "bool":
        return m_pkTrade ? True : False

    #///////////////////////////////////////////////////////////////
    # PRIVATE SHOP
    # public:  (we are all consenting adults here)
    def CreatePrivateShop(self) -> None: ...
    def ClosePrivateShop(self) -> None: ...

    def SetPrivateShop(self, pkShop) -> None:
        m_pkShop = pkShop
    def GetPrivateShop(self) -> "CPrivateShop":
        return m_pkShop

    def HasPrivateShop(self) -> "bool":
        return m_pkShop ? True : False

    def SetVisitPrivateShop(self, VisitShop) -> None:
        m_pkVisitShop = VisitShop
    def GetVisitPrivateShop(self) -> "CPrivateShop":
        return m_pkVisitShop

    # private:  (we are all consenting adults here)

    self.m_pkShop: "CPrivateShop" = None
    self.m_pkVisitShop: "CPrivateShop" = None

    #///////////////////////////////////////////////////////////////
    # MAIL
    # private:  (we are all consenting adults here)
    dict m_map_MailInfo

    self.m_dwLastMailReloadStatistic: "DWORD" = None  #allow manual reloading once every minute

    self.m_dwLastMailReload: "DWORD" = None  #allow manual reloading once every minute

    self.m_dwLastMailLoad: "DWORD" = None  #only do database query once every 1 minute to avoid lots of queries when player keep opening mail

    def ClearMails(self) -> None: ...

    self.m_dwMailSentTime: "DWORD" = None  #time when it is possible again to send a mail

    # public:  (we are all consenting adults here)

    def AddMail(self, mail) -> "bool": ...
    def GetMail(self, mailId) -> "sMAIL_NEW_PROFILE": ...
    def DeleteMail(self, mailId) -> None: ...
    def CountMails(self) -> "size_t":
        return m_map_MailInfo.size()

    def ReloadMailsStatistic(self, bCheckTime=True) -> None: ...

    def ManualReloadMails(self, hObject) -> None: ...

    def LoadMails(self, hObject) -> None: ...

    # public:  (we are all consenting adults here)

    def IsMailAway(self) -> "bool":
        return player_data.bIsMailAway
    def SetIsMailAway(self, b) -> None:
        player_data.bIsMailAway = b

    def CanSendMail(self, dwTick) -> "bool":
        return dwTick >= m_dwMailSentTime
    def SetMailSentTime(self, dwTick) -> None:
        m_dwMailSentTime = dwTick

    #///////////////////////////////////////////////////////////////
    #CASH SHOP
    # private:  (we are all consenting adults here)

    dict mapCashShopItems

    # public:  (we are all consenting adults here)

    def AddCashShopItem(self, qwProductID, brief) -> None: ...
    def DelCashShopItem(self, qwProductID) -> None: ...
    def GetCashShopItem(self, qwProductID) -> "sCASHITEM_BRIEF": ...

    def GetLastCashItemProductID(self) -> "QWORD":
        return (mapCashShopItems.size() == 0) ? 0 : mapCashShopItems.rbegin().first

    #///////////////////////////////////////////////////////////////
    #HOI POI CRAFTING
    # private:  (we are all consenting adults here)
    dict p_HoiPoiRecipeData
    # protected:  (we are all consenting adults here)

    def ClearRecipes(self) -> None: ...

    # public:  (we are all consenting adults here)

    def AddHoiPoiRecipe(self, recipetblidx, byRecipeType) -> None: ...
    def GetHoiPoiRecipe(self, recipetblidx) -> "sRECIPE_DATA": ...

    #///////////////////////////////////////////////////////////////
    #QUICK TELEPORT SYSTEM
    # private:  (we are all consenting adults here)
    self.m_bIsQuickTeleportLoaded: "bool" = None

    tQuickTeleportMap = dict
    self.m_mapQuickTeleport: "tQuickTeleportMap" = None

    # public:  (we are all consenting adults here)

    def AddQuickTeleport(self, data, bySlot, bQuery=True) -> None: ...
    def GetQuickTeleportData(self, bySlot) -> "sQUICK_TELEPORT_INFO": ...
    def DelQuickTeleportData(self, bySlot) -> "bool": ...
    def LoadAddQuickTeleport(self, rInfo) -> None: ...

    def AddDeathQuickTeleport(self) -> None: ...

    def LoadQuickTeleportFromDB(self) -> None: ...
    def LoadQuickTeleport(self) -> None: ...

    def SetIsQuickTeleportLoaded(self, b) -> None:
        m_bIsQuickTeleportLoaded = b
    def IsQuickTeleportLoaded(self) -> "bool":
        return m_bIsQuickTeleportLoaded

    #///////////////////////////////////////////////////////////////
    #ITEM COOL DOWN
    # private:  (we are all consenting adults here)
    self.m_ItemCooldown: "sDBO_ITEM_COOL_TIME" = None

    # public:  (we are all consenting adults here)
    def SetItemCooldown(self, cooltimedata) -> None: ...
    def IsItemCooldown(self, CoolTimeBitFlag) -> "bool": ...
    def BeginItemCooldown(self, CoolTimeBitFlag, CoolTime, RemainTime) -> None: ...
    def ItemCooltimeProcess(self, dwTime) -> None: ...

    #///////////////////////////////////////////////////////////////
    #VEHICLE SYSTEM
    # private:  (we are all consenting adults here)

    @dataclass  # was a struct
    class sVEHICLE:
        def Init(self) -> None:
            hVehicleFuelId = INVALID_HOBJECT
            vehicleTblidx = INVALID_TBLIDX
            hVehicleId = INVALID_HOBJECT
            bGetOffOnAttack = True
            bAnimationPlay = False
            isOnEngine = True

        self.hVehicleFuelId: "HOBJECT" = None
        self.vehicleTblidx: "TBLIDX" = None
        self.hVehicleId: "HOBJECT" = None
        self.bGetOffOnAttack: "bool" = None
        self.bAnimationPlay: "bool" = None
        self.isOnEngine: "bool" = None


    # public:  (we are all consenting adults here)

    def StartVehicle(self, vehicleIdx, hVehicleId) -> "bool": ...
    def EndVehicle(self, wReasonCode) -> None: ...
    def UpdateVehicleFuel(self, bInsert, byItemPlace=INVALID_BYTE, byItemPos=INVALID_BYTE) -> None: ...

    def SetVehicle(self, vehicleTblidx, hVehicleId, bGetOffOnAttack) -> None: ...

    def GetVehicleItemHandle(self) -> "HOBJECT":
        return m_vehicle.hVehicleId
    def GetVehicleTblidx(self) -> "TBLIDX":
        return m_vehicle.vehicleTblidx

    def SetVehicleFuelId(self, id) -> None:
        m_vehicle.hVehicleFuelId = id
    def GetVehicleFuelId(self) -> "HOBJECT":
        return m_vehicle.hVehicleFuelId

    def SetVehicleAniPlay(self, bFlag) -> None:
        m_vehicle.bAnimationPlay = bFlag
    def IsVehicleAniPlay(self) -> "bool":
        return m_vehicle.bAnimationPlay

    def SetVehicleEngine(self, Engine) -> None:
        m_vehicle.isOnEngine = Engine
    def GetVehicleEngine(self) -> "bool":
        return m_vehicle.isOnEngine


    #///////////////////////////////////////////////////////////////
    # ITEM / INVENTORY
    # private:  (we are all consenting adults here)

    self.m_hCastItem: "HOBJECT" = None

    self.m_playerItemContainer: "CPlayerItemContainer" = None

    # public:  (we are all consenting adults here)

    def GetPlayerItemContainer(self) -> "CPlayerItemContainer":
        return &m_playerItemContainer

    def EquipItem(self, item, byDestpos) -> "bool": ...
    def UnequipItem(self, item) -> "bool": ...

    def DecreaseEquipmentDurability(self) -> None: ...

    def SetItemCast(self, hCastItem) -> None:
        m_hCastItem = hCastItem
    def GetItemCast(self) -> "HOBJECT":
        return m_hCastItem

    #///////////////////////////////////////////////////////////////
    # BANK
    # private:  (we are all consenting adults here)

    self.m_bIsUsingBank: "bool" = None

    self.m_bBankLoaded: "bool" = None

    # public:  (we are all consenting adults here)

    def IsUsingBank(self) -> "bool":
        return m_bIsUsingBank
    def SetUsingBank(self, bFlag) -> None:
        m_bIsUsingBank = bFlag

    def IsBankLoaded(self) -> "bool":
        return m_bBankLoaded
    def SetBankLoaded(self, bFlag) -> None:
        m_bBankLoaded = bFlag

    # public:  (we are all consenting adults here)

    def SetZeniBank(self, zeni) -> None:
        player_data.dwZeniBank = zeni
    def GetZeniBank(self) -> "DWORD":
        return player_data.dwZeniBank

    #///////////////////////////////////////////////////////////////
    #	RAGE POINTS (RP) SYSTEM
    # private:  (we are all consenting adults here)

    self.m_dwStartRpDecreaseTickCount: "DWORD" = None
    self.m_bDecreaseRpFlag: "bool" = None
    self.m_fRpDecreaseTickCount: "float" = None
    self.m_fRPChargingTime: "float" = None
    self.m_fRpCurrentValue: "float" = None

    # public:  (we are all consenting adults here)

    def UpdateMaxRpBalls(self) -> None: ...

    def CancelCharging(self) -> None: ...
    def StartIncreaseRP(self) -> None: ...
    def StopIncreaseRP(self) -> None: ...
    def DecreaseRPTickProcess(self, dwTickCount) -> None: ...


    #///////////////////////////////////////////////////////////////
    #	PARTY
    # private:  (we are all consenting adults here)
    self.m_pParty: "CParty" = None

    self.m_bPartyInvitation: "bool" = None
    self.m_uiInvitedByID: "CHARACTERID" = None
    self.m_uiPartyInviteID: "PARTYID" = None

    # public:  (we are all consenting adults here)

    def SetParty(self, pkParty) -> None: ...
    def GetParty(self) -> "CParty":
        return m_pParty

    def SetIsPartyInvite(self, status) -> None:
        m_bPartyInvitation = status
    def GetIsPartyInvite(self) -> "bool":
        return m_bPartyInvitation
    def SetPartyInvitedByID(self, id) -> None:
        m_uiInvitedByID = id
    def GetPartyInvitedByID(self) -> "CHARACTERID":
        return m_uiInvitedByID

    def SetPartyInviteID(self, id) -> None:
        m_uiPartyInviteID = id
    def GetPartyInviteID(self) -> "PARTYID":
        return m_uiPartyInviteID

    def CanJoinParty(self) -> "WORD": ...  #Return resultcode

    def LeaveParty(self) -> None: ...

    #///////////////////////////////////////////////////////////////
    #	GUILD
    # private:  (we are all consenting adults here)

    self.m_guildId: "GUILDID" = None
    self.m_wszGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]

    # public:  (we are all consenting adults here)

    def SetGuildID(self, id) -> None: ...
    def GetGuildID(self) -> "GUILDID":
        return m_guildId

    def SetGuildName(self, name) -> None:
        wcscpy_s(m_wszGuildName, NTL_MAX_SIZE_GUILD_NAME + 1, name)
    def GetGuildName(self) -> "WCHAR":
        return m_wszGuildName

    def SetGuildDogiMark(self, sMark, sDogi) -> None: ...

    def GetGuildMark(self) -> "sDBO_GUILD_MARK":
        return &player_data.sMark
    def GetGuildDogi(self) -> "sDBO_DOGI_DATA":
        return &player_data.sDogi
    def LeaveGuild(self) -> None: ...

    #///////////////////////////////////////////////////////////////
    #	WARFOG
    # private:  (we are all consenting adults here)
    self.warFogFlag = [None] * NTL_MAX_SIZE_WAR_FOG  # was BYTE[NTL_MAX_SIZE_WAR_FOG]

    # public:  (we are all consenting adults here)
    def SetWarFogFlag(self, abyWarFogInfo) -> None:
        memcpy(warFogFlag, abyWarFogInfo, len(warFogFlag))
    def CheckWarFog(self, ContentTblidx) -> "bool": ...
    def AddWarFogFlag(self, ContentTblidx) -> "bool": ...
    def GetWarFogFlag(self) -> "BYTE":
        return warFogFlag

    #///////////////////////////////////////////////////////////////
    #	WARFOG
    # private:  (we are all consenting adults here)
    self.m_hBusRideOn: "HOBJECT" = None

    # public:  (we are all consenting adults here)
    def SetBusID(self, hBus) -> None:
        m_hBusRideOn = hBus
    def GetBusID(self) -> "HOBJECT":
        return m_hBusRideOn

    #///////////////////////////////////////////////////////////////
    #	CHAR TITLE
    # private:  (we are all consenting adults here)
    self.m_TitleIndexFlag = [None] * NTL_MAX_CHAR_TITLE_COUNT_IN_FLAG  # was BYTE[NTL_MAX_CHAR_TITLE_COUNT_IN_FLAG]

    # public:  (we are all consenting adults here)
    def SetCharTitleID(self, id) -> None:
        player_data.charTitle = id
    def GetCharTitleID(self) -> "TBLIDX":
        return player_data.charTitle

    def CheckCharTitle(self, title) -> "bool": ...
    def AddCharTitle(self, title) -> None: ...
    def DelCharTitle(self, title) -> None: ...

    def SetAllCharTitle(self, flags) -> None:
        memcpy(m_TitleIndexFlag, flags, len(m_TitleIndexFlag))
    def GetAllCharTitle(self) -> "char":
        return m_TitleIndexFlag


    #///////////////////////////////////////////////////////////////
    # PERSONAL MASCOTS
    # private:  (we are all consenting adults here)
    dict m_mapMascotData

    self.m_Mascot: "CItemPet" = None
    self.m_bRemoteBankSkillUsed: "bool" = None

    # public:  (we are all consenting adults here)

    def SetCurrentMascot(self, pet) -> None:
        m_Mascot = pet
    def GetCurrentMascot(self) -> "CItemPet":
        return m_Mascot

    def FindMascot(self, mascotIdx) -> "CItemPet": ...
    def GetMascot(self, byIndex) -> "CItemPet": ...

    def InsertMascot(self, mascot) -> None: ...
    def RegisterMascot(self, mascotTblidx) -> "bool": ...
    def RestoreSealedMascot(self, rData) -> "bool": ...  # unsealed mascot, rData.byIndex gets the new slot
    def DeleteMascot(self, byIndex) -> None: ...
    def OnlyDeleteMascot(self, byIndex) -> "bool": ...

    def FusionMascot(self, byItemPlace, byItemPos, byMascotLevelUpSlot, byMascotOfferingSlot) -> None: ...

    def SetRemoteBankSkillUsed(self, bFlag) -> None:
        m_bRemoteBankSkillUsed = bFlag
    def CanOpenRemoteBank(self) -> "bool": ...

    def PlayMascotEmotion(self, byEmotion) -> None: ...  # eMASCOT_EMOTION, seen by everyone around

    # public:  (we are all consenting adults here)

    def SetMascotTblidx(self, id) -> None:
        player_data.mascotTblidx = id
    def GetMascotTblidx(self) -> "TBLIDX":
        return player_data.mascotTblidx


    #///////////////////////////////////////////////////////////////
    # SKILL PET
    # private:  (we are all consenting adults here)
    self.m_hPet: "HOBJECT" = None

    # public:  (we are all consenting adults here)

    def GetSummonPet(self) -> "CSummonPet": ...

    def SetCurrentPetId(self, hId) -> None:
        m_hPet = hId
    def GetCurrentPetId(self) -> "HOBJECT":
        return m_hPet

    #///////////////////////////////////////////////////////////////
    # SHENRON
    # private:  (we are all consenting adults here)

    self.hShenronID: "HOBJECT" = None

    # public:  (we are all consenting adults here)

    def SetShenronID(self, id) -> None:
        self.hShenronID = id
    def GetShenronID(self) -> "HOBJECT":
        return self.hShenronID


    #///////////////////////////////////////////////////////////////
    # DUNGEON

    # private:  (we are all consenting adults here)

    self.m_pTimeLeapDungeon: "CTimeLeapDungeon" = None
    self.m_pUltimateDungeon: "CUltimateDungeon" = None
    self.m_pBattleDungeon: "CBattleDungeon" = None
    self.m_pDwcDungeon: "CDwcDungeon" = None

    self.m_bySkyDungeonEnterCount: "BYTE" = None
    self.m_dwSkyDungeonEnterDay: "DWORD" = None

    self.m_byDwcEnterCount: "BYTE" = None
    self.m_dwDwcEnterDay: "DWORD" = None
    dict m_mapDwcScenario  #first = dwcTblidx
    self.m_abyDwcConditionFlag = [None] * DWC_ACHIEVEMENT_INFO_BYTE_COUNT  # was BYTE[DWC_ACHIEVEMENT_INFO_BYTE_COUNT]  #met dwc admission conditions, sent to the client as completed achievements

    # public:  (we are all consenting adults here)

    def SetTLQ(self, pDungeon) -> None:
        m_pTimeLeapDungeon = pDungeon
    def GetTLQ(self) -> "CTimeLeapDungeon":
        return m_pTimeLeapDungeon

    def GetSkyDungeonRemainCount(self) -> "BYTE": ...
    def AddSkyDungeonEnterCount(self) -> None: ...
    def SendSkyDungeonLimitCountNfy(self) -> None: ...

    def SetUD(self, pDungeon) -> None:
        m_pUltimateDungeon = pDungeon
    def GetUD(self) -> "CUltimateDungeon":
        return m_pUltimateDungeon

    def SetCCBD(self, pDungeon) -> None:
        m_pBattleDungeon = pDungeon
    def GetCCBD(self) -> "CBattleDungeon":
        return m_pBattleDungeon

    def SetDWC(self, pDungeon) -> None:
        m_pDwcDungeon = pDungeon
    def GetDWC(self) -> "CDwcDungeon":
        return m_pDwcDungeon

    def GetDwcRemainCount(self) -> "BYTE": ...
    def AddDwcEnterCount(self) -> None: ...

    def RecvPcDwcLoadRes(self, pData, byCount) -> None: ...
    def GetDwcScenario(self, dwcTblidx, bCreate=False) -> "sDWC_SCENARIO_DATA": ...
    def SendDwcScenarioInfo(self) -> None: ...
    def RewardDwcMission(self, dwcTblidx, byMissionIndex) -> None: ...

    def IsDwcConditionMet(self, conditionTblidx) -> "bool": ...
    def HasDwcConditions(self, pDwcTbldat) -> "bool": ...
    def RefreshDwcConditions(self, bNotify) -> None: ...

    def SendDirectionFlash(self, directionTblidx) -> None: ...

    # private:  (we are all consenting adults here)

    def GiveDwcReward(self, pRewards) -> None: ...
    def SendDwcRewardMail(self, itemTblidx, byCount) -> None: ...

    # public:  (we are all consenting adults here)


    #///////////////////////////////////////////////////////////////
    # EVENT REWARD

    # private:  (we are all consenting adults here)

    self.m_dwLastEventRewardLoad: "DWORD" = None
    self.m_bEventRewardLoaded: "bool" = None

    dict m_mapEventReward

    # public:  (we are all consenting adults here)

    # the rewards are read from the db again once 10 minutes passed or a gm gave new ones
    def NeedEventRewardLoad(self, dwCurTick) -> "bool":
        return not m_bEventRewardLoaded or m_dwLastEventRewardLoad + 600000 < dwCurTick
    def SetLastEventRewardLoad(self, dwTick) -> None:
        m_dwLastEventRewardLoad = dwTick
        m_bEventRewardLoaded = True
    def InvalidateEventReward(self) -> None:
        m_bEventRewardLoaded = False

    def ClearEventRewardMap(self) -> None:
        m_mapEventReward.clear()
    def InsertEventReward(self, rewardTblidx, info) -> None:
        m_mapEventReward.insert({ rewardTblidx, info })
    def HasEventReward(self, rewardTblidx, charId) -> "bool": ...
    def EraseEventReward(self, rewardTblidx) -> None:
        m_mapEventReward.erase(rewardTblidx)

    def LoadExistingEventReward(self) -> None: ...



    #///////////////////////////////////////////////////////////////
    # TRANSFORMATION (SUPER SAIYAN, KAIOKEN ETC)
    # private:  (we are all consenting adults here)

    self.m_bTransformBySkill: "bool" = None
    self.m_pTransformTbldat: "sSTATUS_TRANSFORM_TBLDAT" = None
    self.m_byTransformGrade: "BYTE" = None
    self.m_byTransformSkillIndex: "BYTE" = None

    # public:  (we are all consenting adults here)

    def CanTransform(self, effectCode, transformTblidx, bTransformBySkill) -> "bool": ...
    def Transform(self, effectCode, transformTblidx, bTransformBySkill, byTransformSkillIndex=INVALID_BYTE) -> "WORD": ...  #effectTblidx = skill or item id
    def CancelTransformation(self) -> None: ...
    def EndTransformation(self, bCalculateAttribute=False) -> None: ...

    def GetTransformGrade(self) -> "BYTE":
        return m_byTransformGrade

    def GetTransformationTbldat(self) -> "sSTATUS_TRANSFORM_TBLDAT":
        return m_pTransformTbldat


    #///////////////////////////////////////////////////////////////
    # Fly system
    # private:  (we are all consenting adults here)

    self.m_dwLastAirAccelStartCheck: "DWORD" = None

    self.m_bCanAccel: "bool" = None

    def CheckAirAccel(self) -> None: ...

    # public:  (we are all consenting adults here)

    def SetAirDashStartTime(self, dwTime) -> None:
        m_dwLastAirAccelStartCheck = dwTime

    def SetCanAirAccel(self, bFlag) -> None:
        m_bCanAccel = bFlag
    def CanAirAccel(self) -> "bool":
        return m_bCanAccel



    #///////////////////////////////////////////////////////////////
    # NetPy
    # private:  (we are all consenting adults here)

    self.m_tmLastNetpyRewardTime: "time_t" = None

    # public:  (we are all consenting adults here)

    def GetLastNetpyRewardTime(self) -> "time_t":
        return m_tmLastNetpyRewardTime
    def SetLastNetpyRewardTime(self, lastNetpyRewardTime) -> None:
        m_tmLastNetpyRewardTime = lastNetpyRewardTime


    #///////////////////////////////////////////////////////////////
    # VISIBLE OBJECTS
    # private:  (we are all consenting adults here)

    self.m_visibleObjects: "set" = None

    # public:  (we are all consenting adults here)

    def IsVisible(self, hObj) -> "bool":
        return not (m_visibleObjects.find(hObj) == m_visibleObjects.end())
    def AddVisibleObject(self, hObj) -> None:
        m_visibleObjects.insert(hObj)
    def RemoveVisibleObject(self, hObj) -> None:
        m_visibleObjects.erase(hObj)
    def GetVisibleCount(self) -> "BYTE":
        return m_visibleObjects.size()


    #///////////////////////////////////////////////////////////////
    # RANK BATTLE
    # private:  (we are all consenting adults here)
    self.m_RankBattleRoomTblidx: "TBLIDX" = None
    self.m_RankBattleRegisterObject: "HOBJECT" = None
    self.m_RankBattleRoomId: "ROOMID" = None

    self.m_sScoreInfo: "sRANKBATTLE_SCORE_INFO" = None

    self.m_sRankBattleData: "sRANK_BATTLE_DATA" = None

    # public:  (we are all consenting adults here)

    def SetRankBattleRoomTblidx(self, tblidx) -> None:
        m_RankBattleRoomTblidx = tblidx
    def GetRankBattleRoomTblidx(self) -> "TBLIDX":
        return m_RankBattleRoomTblidx
    def SetRankBattleRegisterObject(self, hObject) -> None:
        m_RankBattleRegisterObject = hObject
    def GetRankBattleRegisterObject(self) -> "HOBJECT":
        return m_RankBattleRegisterObject
    def SetRankBattleRoomId(self, roomid) -> None:
        m_RankBattleRoomId = roomid
    def GetRankBattleRoomId(self) -> "ROOMID":
        return m_RankBattleRoomId
    def LeaveRankBattleQueue(self) -> None: ...

    def GetRankBattleScoreInfo(self) -> "sRANKBATTLE_SCORE_INFO":
        return &m_sScoreInfo

    def GetRankBattleData(self) -> "sRANK_BATTLE_DATA":
        return &m_sRankBattleData

    def UpdateRankBattleScore(self, dwWin, dwDraw, dwLose, dwMileage, fPoint, bKoWin, byBattlemode) -> None: ...


    #///////////////////////////////////////////////////////////////
    # BUDOKAI
    # private:  (we are all consenting adults here)

    self.m_joinId: "JOINID" = None
    self.m_byMatchIndex: "BYTE" = None
    self.m_byBudokaiPcState: "BYTE" = None  # eMATCH_MEMBER_STATE
    self.m_wBudokaiTeamType: "TEAMTYPE" = None

    # public:  (we are all consenting adults here)

    def InitBudokai(self) -> None: ...

    def SetJoinID(self, joinid) -> None:
        m_joinId = joinid
    def GetJoinID(self) -> "JOINID":
        return m_joinId

    def SetMatchIndex(self, byIndex) -> None:
        m_byMatchIndex = byIndex
    def GetMatchIndex(self) -> "BYTE":
        return m_byMatchIndex

    def SetBudokaiPcState(self, byState) -> None:
        m_byBudokaiPcState = byState
    def GetBudokaiPcState(self) -> "BYTE":
        return m_byBudokaiPcState

    def SetBudokaiTeamType(self, type) -> None:
        m_wBudokaiTeamType = type
    def GetBudokaiTeamType(self) -> "TEAMTYPE":
        return m_wBudokaiTeamType


    #///////////////////////////////////////////////////////////////
    # TELEPORT
    # private:  (we are all consenting adults here)

    self.m_uiTeleportDirectPlay: "TBLIDX" = None
    self.m_bTeleportSyncDirectPlay: "bool" = None
    self.m_bTeleportAnotherServer: "bool" = None
    self.m_sServerTeleportInfo: "sSERVERTELEPORT_INFO" = None

    # public:  (we are all consenting adults here)

    def GetTeleportDirectPlay(self) -> "TBLIDX":
        return m_uiTeleportDirectPlay
    def GetTeleportSyncDirectPlay(self) -> "bool":
        return m_bTeleportSyncDirectPlay
    def GetTeleportAnotherServer(self) -> "bool":
        return m_bTeleportAnotherServer

    def GetServerTeleportInfo(self) -> "sSERVERTELEPORT_INFO":
        return m_sServerTeleportInfo
    def SetServerTeleportWorld(self, worldId, WorldTblidx) -> None: ...

    def ResetDirectPlay(self) -> None:
        m_uiTeleportDirectPlay = INVALID_TBLIDX
        m_bTeleportSyncDirectPlay = False


    #///////////////////////////////////////////////////////////////
    # TRIGGER-OBJECT
    # private:  (we are all consenting adults here)

    self.m_bUseItemToExcuteTriggerObject: "bool" = None

    # public:  (we are all consenting adults here)

    def IsExecutingTriggerObjectWithItem(self) -> "bool":
        return m_bUseItemToExcuteTriggerObject
    def SetUseItemToExcuteTriggerObject(self, bFlag) -> None:
        m_bUseItemToExcuteTriggerObject = bFlag



    #///////////////////////////////////////////////////////////////
    # FACING NPC
    # private:  (we are all consenting adults here)

    self.m_hFacingHandle: "HOBJECT" = None

    # public:  (we are all consenting adults here)

    def GetFacingHandle(self) -> "HOBJECT":
        return m_hFacingHandle
    def SetFacingHandle(self, hHandle) -> None:
        m_hFacingHandle = hHandle


    #///////////////////////////////////////////////////////////////
    # Hack check
    # private:  (we are all consenting adults here)

    self.m_fLastAppTime: "float" = None
    self.m_dwLastHackCheck: "DWORD" = None

    # public:  (we are all consenting adults here)

    def SpeedHackCheck(self, fClientAppTime, bSpeedHack) -> None: ...


# #endif
