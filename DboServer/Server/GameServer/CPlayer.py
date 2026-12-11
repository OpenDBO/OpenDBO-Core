# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/CPlayer.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/CPlayer.cpp` (5252 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from freebattle import *  # noqa: F403 (it is fine)
from privateshop import *  # noqa: F403 (it is fine)
from trade import *  # noqa: F403 (it is fine)
from NtlBitFlagManager import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from StatusTransformTable import *  # noqa: F403 (it is fine)
from ItemMixExpTable import *  # noqa: F403 (it is fine)
from ExpTable import *  # noqa: F403 (it is fine)
from QuestItemTable import *  # noqa: F403 (it is fine)
from FormulaTable import *  # noqa: F403 (it is fine)
from GameMain import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from ItemPet import *  # noqa: F403 (it is fine)
from SummonPet import *  # noqa: F403 (it is fine)
from item import *  # noqa: F403 (it is fine)
from NtlRandom import *  # noqa: F403 (it is fine)
from TimeLeapDungeon import *  # noqa: F403 (it is fine)
from DungeonManager import *  # noqa: F403 (it is fine)
from Guild import *  # noqa: F403 (it is fine)
from NtlPacketGT import *  # noqa: F403 (it is fine)
from NtlPacketGQ import *  # noqa: F403 (it is fine)
from TriggerManager import *  # noqa: F403 (it is fine)
from TriggerObject import *  # noqa: F403 (it is fine)
from RankBattle import *  # noqa: F403 (it is fine)
from NtlNavi import *  # noqa: F403 (it is fine)
from ExpEvent import *  # noqa: F403 (it is fine)
from BudokaiManager import *  # noqa: F403 (it is fine)
from DragonballScramble import *  # noqa: F403 (it is fine)
from BusSystem.h_..__include_NtlPacketGU import *  # noqa: F403 (it is fine)
from DwcMissionTable import *  # noqa: F403 (it is fine)
from ServerConfigTable import *  # noqa: F403 (it is fine)
from NtlDirection import *  # noqa: F403 (it is fine)


def DeleteItemUponLogin(itemIdx) -> "bool":
    if itemIdx >= 200041 and itemIdx <= 200047:
        return True

    return False


TIME_AUTO_STORE_PC_DATA = 5 * 60000


def __init__(self):
    super().__init__()  # was a C++ initializer list: CCharacter(OBJTYPE_PC)
    self.Initialize()

def __del__(self):
    if not m_bIsDeleted:
        self.Destroy()

#--------------------------------------------------------------------------------------//
#		CREATE
#--------------------------------------------------------------------------------------//
def Create(self, pTbldat, pProfile, pCharState) -> "bool":
    if CCharacter.Create(pCharState):
        m_pHtbSkillManager = CHtbSkillManager
        m_pHtbSkillManager.Create(self)

        LoadData(pProfile, pTbldat)
        return True

    return False

def Send_GtUserEnterGame(self, bForSyncCommunity) -> None:
    app = g_pApp

    CNtlPacket packetChat(len(sGT_USER_ENTER_GAME))
    res = packetChat.GetPacketData()
    res.wOpCode = GT_USER_ENTER_GAME
    wcscpy_s(res.awchName, NTL_MAX_SIZE_CHAR_NAME + 1, GetCharName())
    res.byClass = GetClass()
    res.byLevel = GetLevel()
    res.byRace = GetRace()
    res.charId = GetCharID()
    res.dwReputation = GetReputation()
    res.guildId = GetGuildID()
    res.hHandle = GetID()
    GetCurLoc().CopyTo(res.vCurrentPosition)
    res.worldId = GetWorldID()
    res.accountId = GetAccountID()
    res.mapNameTblidx = GetMapNameTblidx()
    res.bForSyncCommunity = bForSyncCommunity
    res.wWaguWaguCoin = GetWaguMachineCoin()
    res.wEventCoin = GetEventMachineCoin()
    res.channelId = app.GetGsChannel()
    res.dwWaguPoints = GetWaguPoints()
    res.gmGroupId = GetGMLevel()
    packetChat.SetPacketLen(len(sGT_USER_ENTER_GAME))
    app.SendTo(app.GetChatServerSession(), packetChat)

def Send_GtUserLeaveGame(self, eCharLeavingType, bIsKickOut, destGameServerChannelID, destGameServerIndex) -> None:
    if m_bGtUserLeaveGameSent == False:
        app = g_pApp
        m_bGtUserLeaveGameSent = True

        CNtlPacket packet(len(sGT_USER_LEAVE_GAME))
        res = packet.GetPacketData()
        res.wOpCode = GT_USER_LEAVE_GAME
        res.accountId = GetAccountID()
        res.bIsKickOut = bIsKickOut
        res.destGameServerChannelID = destGameServerChannelID
        res.destGameServerIndex = destGameServerIndex
        res.eCharLeavingType = eCharLeavingType
        packet.SetPacketLen(len(sGT_USER_LEAVE_GAME))
        app.SendTo(app.GetChatServerSession(), packet)


def Bann(self, strReason, byDuration, gmAccountID) -> None:
    app = g_pApp

    if IsInitialized() and m_bSkipSave == False:
        SetSkipSave(True)

        CNtlPacket pQry(len(sGQ_ACCOUNT_BANN))
        qRes = pQry.GetPacketData()
        qRes.wOpCode = GQ_ACCOUNT_BANN
        qRes.gmAccountID = gmAccountID
        qRes.targetAccountID = GetAccountID()
        strcpy_s(qRes.szReason, NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1, strReason.c_str())
        qRes.byDuration = byDuration
        pQry.SetPacketLen(len(sGQ_ACCOUNT_BANN))
        app.SendTo(app.GetQueryServerSession(), pQry)

        GetClientSession().Disconnect(False)


#--------------------------------------------------------------------------------------//
#		SET PLAYER PROFILE
#--------------------------------------------------------------------------------------//
def LoadData(self, pcdata, pTbldat) -> None:
    SetTblidx(pTbldat.tblidx)

    m_pTbldat = pTbldat

    strModelName: "char" = None

    if pcdata.bIsAdult:
        strModelName = pTbldat.szModel_Adult
    else:
        strModelName = pTbldat.szModel_Child

    m_pAniTbldat = g_pTableContainer.GetModelToolCharDataTable().FindData(strModelName)

    if m_pAniTbldat:

        m_fScale = pTbldat.fScale
        if RefreshObjectRadius():
            wcscpy_s(player_data.awchName, NTL_MAX_SIZE_CHAR_NAME + 1, pcdata.awchName)
            player_data.bChangeClass = pcdata.bChangeClass
            player_data.bindObjectTblidx = pcdata.bindObjectTblidx
            player_data.bindWorldId = pcdata.bindWorldId
            player_data.bIsAdult = pcdata.bIsAdult
            player_data.byBindType = pcdata.byBindType
            SetLevel(pcdata.byLevel)
            SetExp(pcdata.dwCurExp)
            player_data.dwMaxExpInThisLevel = pcdata.dwMaxExpInThisLevel
            player_data.dwMudosaPoint = pcdata.dwMudosaPoint
            player_data.dwNetPy = pcdata.dwNetPy
            player_data.dwReputation = pcdata.dwReputation
            player_data.dwSpPoint = pcdata.dwSpPoint
            player_data.dwTutorialHint = pcdata.dwTutorialHint
            SetZeni(pcdata.dwZenny)
            SetGuildID(pcdata.guildId)
            player_data.sMixData = pcdata.sMixData
            player_data.sPcShape = pcdata.sPcShape
            SetCurEP(pcdata.wCurEP)
            SetCurLP(pcdata.curLp)
            SetCurRP(pcdata.wCurRP)
            SetCurAP(pcdata.curAP)

            m_byCurRPBall = pcdata.byCurRPBall
            player_data.charTitle = pcdata.charTitle
            player_data.dwWaguWaguPoints = pcdata.dwWaguWaguPoints
            player_data.mascotTblidx = pcdata.mascotTblidx
            player_data.bInvisibleCostume = pcdata.bInvisibleCostume  #if true then cant see costume
            player_data.bInvisibleTitle = pcdata.bInvisibleTitle  #if true, then cant see char title
            player_data.bIsInFreePvpZone = pcdata.bIsInFreePvpZone
            player_data.bIsScrambleJoinFlag = pcdata.bIsScrambleJoinFlag
            player_data.bIsScrambleRewardedFlag = pcdata.bIsScrambleRewardedFlag
            player_data.byHasBattleDragonBallBitFlag = 0

            SetInitialized(True)
    else:
        ERR_LOG(LOG_USER, "NULL == pAniTbldat, model name[%s]", strModelName)


#--------------------------------------------------------------------------------------//
#		CALLED WHEN LOGOUT
#--------------------------------------------------------------------------------------//
def LeaveGame(self) -> None:
    app = g_pApp

    #ERR_LOG(LOG_USER, "Player %d disconnected from the Server", GetCharID());

    if not IsInitialized():
        return

    g_pBusSystem.RemovePlayerSync(self)

    if GetBusID() != INVALID_HOBJECT:
        g_pBusSystem.RemovePlayerFromBus(self, GetBusID(), False)
        SetBusID(INVALID_HOBJECT)

    if GetDragonballScramble():
        g_pDragonballScramble.SpawnBall(self, True, True)

    if GetCharStateID() == CHARSTATE_SITTING:  #if we logout while having food activate, remove!
        GetBuffManager().EndSubBuff(ACTIVE_HEAL_OVER_TIME, INVALID_SYSTEM_EFFECT_CODE)
        GetBuffManager().EndSubBuff(ACTIVE_EP_OVER_TIME, INVALID_SYSTEM_EFFECT_CODE)

    g_pEventMgr.RemoveEvents(self)

    if GetPlayerItemContainer().IsUsingGuildBank():
        GetPlayerItemContainer().FreeGuildBank()

    if GetRankBattleRoomTblidx() != INVALID_TBLIDX:
        if GetRankBattleRoomId() != INVALID_ROOMID:
            if GetCurWorld() and GetCurWorld().GetRuleType() != GAMERULE_RANKBATTLE and HasEventType(EVENT_TELEPORT_PROPOSAL):
                g_pRankbattleManager.CancelTeleport(self)
            else:
                g_pRankbattleManager.LeaveBattle(self)

                SetCurLoc(GetBeforeTeleportLoc())
                SetWorldID(GetBeforeTeleportWorldID())
        else:
            g_pRankbattleManager.LeaveRoom(self, GetRankBattleRoomTblidx(), True)


    #!! THIS MUST BE CALLED BEFORE CALLING "LEAVEPARTY" !! remove mark from all partys which marked me. If we dont call this before "LeaveParty" then m_setMarkedByEnemyParty has invalid party inside
    g_pPartyManager.CleanMark(m_setMarkedByEnemyParty, GetID())

    if GetParty():
        GetParty().LeaveParty(self)

    event_TeleportProposal()  #unset all teleport proposal data. Also called when time out.

    GetQuests().LeaveWorld(True)

    if GetPcIsFreeBattle():
        g_pFreeBattleManager.EndFreeBattle(GetFreeBattleID(), GetFreeBattleTarget())
    elif GetFreeBattleID() != INVALID_DWORD:
        g_pFreeBattleManager.DeleteFreeBattle(GetFreeBattleID())

    if GetTLQ():
        pWorld = GetTLQ().GetWorld()
        SetCurLoc(pWorld.GetTbldat().outWorldLoc)
        SetWorldID(pWorld.GetTbldat().outWorldTblidx)
        SetMapNameTblidx(GetNaviEngine().GetTextAllIndex(pWorld.GetNaviInstanceHandle(), GetCurLoc().x, GetCurLoc().z))
        g_pDungeonManager.DestroyTimeLeapDungeon(GetCharID(), GetTLQ())
    elif GetUD():
        pWorld = GetUD().GetWorld()
        SetCurLoc(pWorld.GetTbldat().outWorldLoc)
        SetWorldID(pWorld.GetTbldat().outWorldTblidx)
        SetMapNameTblidx(GetNaviEngine().GetTextAllIndex(pWorld.GetNaviInstanceHandle(), GetCurLoc().x, GetCurLoc().z))
        GetUD().LeaveDungeon(GetID())

        SetUD(None)
    elif GetCCBD():
        pWorld = GetCCBD().GetWorld()
        SetCurLoc(pWorld.GetTbldat().outWorldLoc)
        SetWorldID(pWorld.GetTbldat().outWorldTblidx)
        SetMapNameTblidx(GetNaviEngine().GetTextAllIndex(pWorld.GetNaviInstanceHandle(), GetCurLoc().x, GetCurLoc().z))
        GetCCBD().LeaveDungeon(GetID())

        SetCCBD(None)
    elif GetDWC():
        pDwc = GetDWC()
        if pDwc.GetWorld() and GetWorldID() == pDwc.GetWorld().GetID():  #dwc worlds have no out world, put the player back where the dwc was entered
            returnWorldId = INVALID_WORLDID
            CNtlVector vReturnLoc, vReturnDir
            if pDwc.GetReturnLocation(GetID(), returnWorldId, vReturnLoc, vReturnDir):
                SetCurLoc(vReturnLoc)
                SetWorldID(returnWorldId)

                app = g_pApp
                if CWorld* pReturnWorld = app.GetGameMain().GetWorldManager().FindWorld(returnWorldId):
                    SetMapNameTblidx(GetNaviEngine().GetTextAllIndex(pReturnWorld.GetNaviInstanceHandle(), GetCurLoc().x, GetCurLoc().z))

        pDwc.LeaveDungeon(self)

        SetDWC(None)
    elif GetTMQ():
        pWorld = GetTMQ().GetWorld()
        SetCurLoc(pWorld.GetTbldat().outWorldLoc)
        SetWorldID(pWorld.GetTbldat().outWorldTblidx)
        SetMapNameTblidx(GetNaviEngine().GetTextAllIndex(pWorld.GetNaviInstanceHandle(), GetCurLoc().x, GetCurLoc().z))
        GetTMQ().RemoveMember(GetID())

        SetTMQ(None)
    elif GetCurWorld() and GetCurWorld().GetRuleType() == GAMERULE_DOJO:
        SetCurLoc(GetCurWorld().GetTbldat().outWorldLoc)
        SetWorldID(GetCurWorld().GetTbldat().outWorldTblidx)
        SetMapNameTblidx(GetNaviEngine().GetTextAllIndex(GetCurWorld().GetNaviInstanceHandle(), GetCurLoc().x, GetCurLoc().z))

        if CItem* item = GetPlayerItemContainer().GetItemByIdx(19451):
            item.SetCount(0, False, True)
    else:
        if IsFainting() or IsDespawning():
            SetCurLoc(GetBindLoc())
            SetWorldID(GetBindWorldID())
        elif IsTeleporting():
            SetCurLoc(GetTeleportLoc())
            SetWorldID(GetTeleportWorldID())

        if app.IsDojoChannel() and GetMatchIndex() != INVALID_BYTE:
            SetBudokaiPcState(MATCH_MEMBER_STATE_GIVEUP)
            g_pBudokaiManager.PlayerDisconnect(GetCharID(), GetID(), GetJoinID(), GetMatchIndex(), GetBudokaiTeamType())

    if m_pkShop:
        g_pPShopManager.DestroyPrivateShop(self)
        m_pkShop = None

    if m_pkVisitShop:
        m_pkVisitShop.LeaveShop(self, True)
        m_pkVisitShop = None

    if m_pkTrade:
        if m_pkTrade.GetCompany():
            g_pTradeManager.TradeEnd(m_pkTrade.GetCompany())

        g_pTradeManager.DestroyTrade(m_pkTrade)

    if hShenronID != INVALID_HOBJECT:
        g_pShenronManager.DespawnShenron(self, False)


    #Notify script that player leaves game
    RemAllScript()

    SaveToDB(False)

    GetTargetListManager().ClearAggro()

    if CSummonPet* pPet = GetSummonPet():
        pPet.Despawn()

    app.GetGameMain().GetWorldManager().LeaveObject(self)

    SetClientSessionID(INVALID_HSESSION)

    CCharacter.LeaveGame()


#--------------------------------------------------------------------------------------//
#		DESTROY PLAYER
#--------------------------------------------------------------------------------------//
def Destroy(self) -> None:
    for d in :map<SLOTID, CItemPet*>.iterator it = m_mapMascotData.begin(); it != m_mapMascotData.end(); it += 1:
        pPet = it.second
        SAFE_DELETE(pPet)
    m_mapMascotData.clear()

    SAFE_DELETE(pQuest)

    for p in :iterator it = m_mapQuickTeleport.begin(); it != m_mapQuickTeleport.end(); it += 1:
        pInfo = it.second
        SAFE_DELETE(pInfo)
    m_mapQuickTeleport.clear()

    SAFE_DELETE_ARRAY(m_ItemCooldown)

    ClearRecipes()
    ClearMails()

    SetClientSession(None)
    SetClientSessionID(INVALID_HSESSION)
    SetCharID(INVALID_CHARACTERID)

#--------------------------------------------------------------------------------------//
#		INITIALIZE player
#--------------------------------------------------------------------------------------//
def Initialize(self) -> None:
    app = g_pApp

    m_visibleObjects.clear()

    .ZeroMemory(m_achAuthKey, NTL_MAX_SIZE_AUTH_KEY)
    m_pDestServerInfo = None

    m_dwLastSpeedHackReport = 0

    m_bCanUnstack = True
    m_bGtUserLeaveGameSent = False

    m_bHasTutorialFlag = False

    m_dwScrambleUpdateTickCount = 2000

    m_playerItemContainer.Init(self)

    m_hTeleportProposalRequestor = INVALID_HOBJECT
    m_vTeleportProposalLoc.Reset()
    m_vTeleportProposalDir.Reset()
    m_teleportProposalWorldID = INVALID_WORLDID
    m_byTeleportProposalType = INVALID_BYTE

    m_dwLpEmergencyTick = 3000
    m_dwChatServerLocationSyncTick = 6000
    m_dwFreePvpZoneUpdateTick = 0

    m_setPortalPoints.clear()

    m_RankBattleRoomTblidx = INVALID_TBLIDX
    m_RankBattleRegisterObject = INVALID_HOBJECT
    m_RankBattleRoomId = INVALID_ROOMID
    m_sRankBattleData.Init()

    m_pTimeLeapDungeon = None
    m_pUltimateDungeon = None
    m_pBattleDungeon = None
    m_pDwcDungeon = None

    m_bySkyDungeonEnterCount = 0
    m_dwSkyDungeonEnterDay = 0

    m_byDwcEnterCount = 0
    m_dwDwcEnterDay = 0
    memset(m_abyDwcConditionFlag, 0, len(m_abyDwcConditionFlag))

    m_bIsLoggedOut = False

    self.pQuest = CQuest
    self.pQuest.Create(self)

    m_bIsQuickTeleportLoaded = False
    m_mapQuickTeleport.clear()
    self.m_ItemCooldown = sDBO_ITEM_COOL_TIME[ITEM_COOL_TIME_GROUP_COUNT]
    for i in range(0, ITEM_COOL_TIME_GROUP_COUNT):
        m_ItemCooldown[i].byItemCoolTimeGroupIndex = i
        m_ItemCooldown[i].dwInitialItemCoolTime = 0
        m_ItemCooldown[i].dwItemCoolTimeRemaining = 0

    m_dwLastCashShopRefresh = 0
    m_dwItemShopCash = 0
    m_dwEventMachineCoin = 0

    m_byGameMasterLevel = ADMIN_LEVEL_NONE
    m_bIsGameMaster = False
    dwLoggedTime = app.GetCurTickCount()

    uiAccountID = INVALID_ACCOUNTID
    m_byPrevChannelID = INVALID_SERVERCHANNELID
    m_bIsTutorial = False

    m_currentHtbSkill = INVALID_BYTE
    m_byHtbUseBalls = 0

    ZeroMemory(player_data.awchName, NTL_MAX_SIZE_CHAR_NAME + 1)
    player_data.bEmergency = False
    player_data.bindObjectTblidx = INVALID_TBLIDX
    player_data.bindWorldId = INVALID_WORLDID
    player_data.bInvisibleCostume = False
    player_data.bIsAdult = False
    player_data.bChangeClass = False
    player_data.bIsInFreePvpZone = False
    player_data.bIsMailAway = False
    player_data.bIsScrambleJoinFlag = False
    player_data.bIsScrambleRewardedFlag = False
    player_data.byBindType = DBO_BIND_TYPE_INITIAL_LOCATION
    player_data.byHasBattleDragonBallBitFlag = 0
    player_data.charId = INVALID_CHARACTERID
    player_data.bInvisibleTitle = False
    player_data.charTitle = INVALID_TBLIDX
    player_data.dwMapInfoIndex = INVALID_TBLIDX
    player_data.dwMaxExpInThisLevel = 0
    player_data.dwMudosaPoint = 0
    player_data.dwNetPy = 0
    player_data.dwReputation = 0
    player_data.dwSpPoint = 0
    player_data.dwTutorialHint = INVALID_DWORD
    player_data.dwWaguWaguPoints = 0
    player_data.dwZeniBank = 0
    player_data.mascotTblidx = INVALID_TBLIDX

    memset(player_data.sDogi, 0xffffffff, len(player_data.sDogi))

    memset(player_data.sMark, 0xffffffff, len(player_data.sMark))
    memset(player_data.sMixData, None, len(player_data.sMixData))
    memset(player_data.sPcShape, None, len(player_data.sPcShape))
    memset(player_data.vBindDir, None, len(player_data.vBindDir))
    memset(player_data.vBindLoc, None, len(player_data.vBindLoc))

    player_data.bCombatMode = False

    m_pkShop = None
    m_pkVisitShop = None

    m_dwLastMailReloadStatistic = 0
    m_dwLastMailReload = 0
    m_dwLastMailLoad = 0
    m_dwMailSentTime = 0

    memset(warFogFlag, None, len(warFogFlag))

    ZeroMemory(m_TitleIndexFlag, NTL_MAX_CHAR_TITLE_COUNT_IN_FLAG)

    m_guildId = 0
    ZeroMemory(m_wszGuildName, NTL_MAX_SIZE_GUILD_NAME + 1)

    m_bPartyInvitation = False
    m_uiInvitedByID = INVALID_HOBJECT
    m_uiPartyInviteID = INVALID_PARTYID

    InitFreeBattle()

    m_pkTrade = None

    m_bSkipSave = True

    dwNextSaveTime = app.GetCurTickCount() + TIME_AUTO_STORE_PC_DATA

    m_hPet = INVALID_HOBJECT
    hShenronID = INVALID_HOBJECT

    m_vehicle.Init()

    m_bTransformBySkill = False
    m_pTransformTbldat = None
    m_byTransformGrade = 0
    m_byTransformSkillIndex = INVALID_BYTE

    m_Mascot = None
    m_bRemoteBankSkillUsed = False

    m_pParty = None

    m_hAttackTarget = INVALID_HOBJECT

    m_dwGuardDuration = 0
    m_wDashPassiveRequiredEP = 0

    m_dwLastAirAccelStartCheck = 0
    m_bCanAccel = False
    m_hCastItem = INVALID_HOBJECT

    m_bIsUsingBank = False
    m_bBankLoaded = False

    m_bDecreaseRpFlag = False
    m_fRpDecreaseTickCount = 0.0
    m_dwStartRpDecreaseTickCount = NTL_CHAR_RP_REGEN_WAIT_TIME

    m_joinId = INVALID_JOINID
    m_byMatchIndex = INVALID_BYTE
    m_byBudokaiPcState = MATCH_MEMBER_STATE_NONE
    m_wBudokaiTeamType = INVALID_MATCH_TEAM_TYPE

    ResetDirectPlay()
    m_bTeleportAnotherServer = False
    m_sServerTeleportInfo.Init()

    m_bHasItemDice = False

    m_bUseItemToExcuteTriggerObject = False
    m_hBusRideOn = INVALID_HOBJECT

    m_bIsReviving = False
    m_dwCombatModeTickCount = 0
    m_bReceiveExpDisabled = False

    m_dwLastEventRewardLoad = 0
    m_bEventRewardLoaded = False

    m_hFacingHandle = INVALID_HOBJECT

    m_bIsAfk = False
    m_dwAfkTime = 0
    m_dwLastCameraMove = app.GetCurTickCount()
    m_dwCameraMoveCount = 0
    m_dwCameraMoveDifference = 0

    m_npcShopData.Init()

    m_dwLastHackCheck = 0
    m_fLastAppTime = 0.0

def TickProcess(self, dwTickDiff, fMultiple) -> None:
    if not IsInitialized():
        return

    app = g_pApp

    if m_bIsLoggedOut:  #check if connection to game lost
        if IsSkillAffecting() or IsKeepingEffect():
            SendCharStateStanding()  #this is required to release all targets in keepingeffect map in case player is using skill which keeps effect

        g_pObjectManager.DestroyCharacter(self)
        return

    if GetClientSession() and GetClientSession().GetUserState() != NTL_USER_STATE_IN_GAME:  #check if player is fully connected
        return

    CCharacter.TickProcess(dwTickDiff, fMultiple)

    # AFK CHECK
    AfkCheck(dwTickDiff)

    # LP EMERGENCY
    LpEmergency(dwTickDiff)

    # Battle Combat Mode
    TickProcessCombatMode(dwTickDiff)

    #SYNC LOCATION
    ChatServerCoordinateSync(dwTickDiff)

    #BATTLE TICK PROCESS
    if GetPcIsFreeBattle():
        if g_pFreeBattleManager.IsOutsideFreebattle(self):
            StartFreeBattleEvent()
        else:
            EndFreeBattleEvent()
    else:
        UpdateFreePvpZone(dwTickDiff)

        UpdateDbScramble(dwTickDiff)

    #ITEM COOLDOWN
    ItemCooltimeProcess(dwTickDiff)

    #QUESTS UPDATE
    GetQuests().Update(dwTickDiff)


    if GetAirState() == AIR_STATE_ON:
        CheckAirAccel()

    if GetCurrentMascot():
        GetCurrentMascot().TickProcess(dwTickDiff)

    if GetHtbSkillManager():
        GetHtbSkillManager().TickProcess(dwTickDiff)

    # Decrease RP
    DecreaseRPTickProcess(dwTickDiff)

    if app.GetCurTickCount() > dwNextSaveTime:
        SaveToDB()
        dwNextSaveTime = TIME_AUTO_STORE_PC_DATA + app.GetCurTickCount()

    # last client info
    m_dwLastHackCheck += dwTickDiff
    if m_dwLastHackCheck > (120 * 1000):  # 120 seconds
        m_dwLastHackCheck = 0
        ERR_LOG(LOG_USER, "Player %u kicked due to not sending client info", GetCharID())
        GetClientSession().Disconnect(False)

        return

    # bot check
    if m_bIsAfk == False:  # only check if player is not afk
        if not IsStanding() and not IsPrivateShop() and not IsSitting() and not IsFainting() and not IsFollowing() and not IsDirectPlay():  # don't dc in one of these states
            if app.GetCurTickCount() - m_dwLastCameraMove > (60000 * 15) and (m_dwCameraMoveDifference < 10 or m_dwCameraMoveDifference > 20):  # 15 minutes
                m_bIsAfk = True
                ERR_LOG(LOG_USER, "Player %u kicked due to botting. m_dwCameraMoveCount = %u, m_dwCameraMoveDifference = %u, m_dwLastCameraMove = %u", GetCharID(), m_dwCameraMoveCount, m_dwCameraMoveDifference, m_dwLastCameraMove)
                GetClientSession().Disconnect(False)

                return


def UpdateFreePvpZone(self, dwTickDiff) -> None:
    if GetDragonballScramble():
        return

    m_dwFreePvpZoneUpdateTick += dwTickDiff

    if m_dwFreePvpZoneUpdateTick >= 200:
        m_dwFreePvpZoneUpdateTick = 0
        if GetCurWorld():
            if not IsPvpZone():
                #if (GetNaviEngine()->IsBasicAttributeSet(GetCurWorld()->GetNaviInstanceHandle(), GetCurLoc().x, GetCurLoc().z, DBO_WORLD_ATTR_BASIC_FREE_PVP_ZONE))
                if IsInBattleArena(GetWorldTblidx(), GetCurLoc()):
                    UpdatePvpZone(True)
            elif IsPvpZone():
                #if (GetNaviEngine()->IsBasicAttributeSet(GetCurWorld()->GetNaviInstanceHandle(), GetCurLoc().x, GetCurLoc().z, DBO_WORLD_ATTR_BASIC_FREE_PVP_ZONE) == false)
                if IsInBattleArena(GetWorldTblidx(), GetCurLoc()) == False:
                    UpdatePvpZone(False)


def EncodeInsertPacket(self, pPlayer) -> None:
    if IsGameMaster() and GetStateManager().IsCharCondition(CHARCOND_TRANSPARENT):
        return

    return CSpawnObject.EncodeInsertPacket(pPlayer)

def CopyToObjectInfo(self, pObjectInfo, playerCharID) -> None:
    pObjectInfo.objType = OBJTYPE_PC

    m_pStateManager.CopyTo(pObjectInfo.pcState)

    wcscpy_s(pObjectInfo.pcBrief.awchName, NTL_MAX_SIZE_CHAR_NAME + 1, GetCharName())
    pObjectInfo.pcBrief.bEmergency = player_data.bEmergency
    pObjectInfo.pcBrief.bInvisibleCostume = player_data.bInvisibleCostume
    pObjectInfo.pcBrief.bIsAdult = player_data.bIsAdult
    pObjectInfo.pcBrief.bIsInFreePvpZone = player_data.bIsInFreePvpZone
    pObjectInfo.pcBrief.bIsScrambleJoinFlag = player_data.bIsScrambleJoinFlag

    pObjectInfo.pcBrief.byHasBattleDragonBallBitFlag = player_data.byHasBattleDragonBallBitFlag
    pObjectInfo.pcBrief.byLevel = GetLevel()
    pObjectInfo.pcBrief.bySizeRate = m_bySizeRate
    pObjectInfo.pcBrief.charId = GetCharID()

    pObjectInfo.pcBrief.charTitle = player_data.charTitle
    pObjectInfo.pcBrief.bInvisibleTitle = player_data.bInvisibleTitle

    if pObjectInfo.pcBrief.bInvisibleTitle:
        pObjectInfo.pcBrief.charTitle = INVALID_TBLIDX

    pObjectInfo.pcBrief.curLp = GetCurLP()
    pObjectInfo.pcBrief.fLastFlyAccelSpeed = GetFlyAccelSpeed()
    pObjectInfo.pcBrief.fLastFlyDashSpeed = GetFlyDashSpeed()
    pObjectInfo.pcBrief.fLastFlySpeed = GetFlySpeed()
    pObjectInfo.pcBrief.fLastRunSpeed = GetRunSpeed()
    pObjectInfo.pcBrief.fSkillAnimationSpeedModifier = GetSkillAnimationSpeedModifier()
    pObjectInfo.pcBrief.mascotTblidx = player_data.mascotTblidx
    pObjectInfo.pcBrief.maxLp = GetMaxLP()
    pObjectInfo.pcBrief.partyId = GetPartyID()

    #memcpy(&pObjectInfo->pcBrief.sDogi, &player_data.sDogi, sizeof(sDBO_DOGI_DATA));
    pObjectInfo.pcBrief.sDogi.byDojoColor = INVALID_BYTE
    pObjectInfo.pcBrief.sDogi.byGuildColor = INVALID_BYTE
    pObjectInfo.pcBrief.sDogi.byType = INVALID_BYTE
    pObjectInfo.pcBrief.sDogi.guildId = 0

    GetPlayerItemContainer().CopyItemBrief(pObjectInfo.pcBrief.sItemBrief)

    memcpy(pObjectInfo.pcBrief.sMark, player_data.sMark, len(sDBO_GUILD_MARK))
    memcpy(pObjectInfo.pcBrief.sPcShape, player_data.sPcShape, len(sPC_SHAPE))
    pObjectInfo.pcBrief.tblidx = GetTblidx()
    pObjectInfo.pcBrief.wAttackSpeedRate = GetCharAtt().GetAttackSpeedRate()
    pObjectInfo.pcBrief.wCurEP = GetCurEP()
    pObjectInfo.pcBrief.wMaxEP = GetMaxEP()
    wcscpy_s(pObjectInfo.pcBrief.wszGuildName, NTL_MAX_SIZE_GUILD_NAME + 1, GetGuildName())

def CreateDestServerInfo(self, pServerInfo, pbyAuthKey) -> None:
    if pServerInfo:
        if m_pDestServerInfo == None:
            m_pDestServerInfo = sSERVER_INFO

        strcpy_s(m_pDestServerInfo.szCharacterServerIP, NTL_MAX_LENGTH_OF_IP + 1, pServerInfo.achPublicAddress)
        m_pDestServerInfo.wCharacterServerPortForClient = pServerInfo.wPortForClient
        m_pDestServerInfo.dwLoad = pServerInfo.dwLoad
        m_pDestServerInfo.serverchannelID = pServerInfo.byServerChannelIndex
        m_pDestServerInfo.serverfarmID = pServerInfo.serverFarmId

    memcpy(m_achAuthKey, pbyAuthKey, NTL_MAX_SIZE_AUTH_KEY)

def CopyDestServerInfo(self, pServerInfo, pchAuthKey) -> None:
    if pServerInfo:
        strcpy_s(pServerInfo.szCharacterServerIP, NTL_MAX_LENGTH_OF_IP + 1, m_pDestServerInfo.szCharacterServerIP)
        pServerInfo.wCharacterServerPortForClient = m_pDestServerInfo.wCharacterServerPortForClient
        pServerInfo.dwLoad = m_pDestServerInfo.dwLoad
        pServerInfo.serverchannelID = m_pDestServerInfo.serverchannelID
        pServerInfo.serverfarmID = m_pDestServerInfo.serverfarmID

    memcpy(pchAuthKey, m_achAuthKey, NTL_MAX_SIZE_AUTH_KEY)
    del m_pDestServerInfo
    m_pDestServerInfo = None


#--------------------------------------------------------------------------------------//
#		STORE PLAYER DATA ON LOGOUT
#--------------------------------------------------------------------------------------//
def SaveToDB(self, bIsTimer) -> None:
    if m_bSkipSave:
        return

    if not GetClientSession():
        ERR_LOG(LOG_USER, "Character::Save : no session when saving (char id: %d)", GetCharID())
        return

    app = g_pApp

    dwPlayTimeInSeconds = (app.GetCurTickCount() - dwLoggedTime) / 1000

    if bIsTimer:
        CNtlPacket packet(len(sGQ_RUNTIME_PCDATA_SAVE_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GQ_RUNTIME_PCDATA_SAVE_NFY
        res.charID = GetCharID()
        res.dwExp = GetExp()
        res.worldTblidx = GetWorldTblidx()
        res.worldId = GetWorldID()
        GetCurLoc().CopyTo(res.vLoc)
        GetCurDir().CopyTo(res.vDir)
        res.dwAddPlayTime = dwPlayTimeInSeconds
        packet.SetPacketLen(len(sGQ_RUNTIME_PCDATA_SAVE_NFY))
        app.SendTo(app.GetQueryServerSession(), packet)
    else:
        #if transform by skill
        if m_bTransformBySkill and m_byTransformSkillIndex != INVALID_BYTE:
            GetSkillManager().StartSkillCoolDown(m_byTransformSkillIndex)
            EndTransformation()

        m_bSkipSave = True  #dont need to store in db anymore

        CNtlPacket packet(len(sGQ_SAVE_PC_DATA_REQ))
        res = packet.GetPacketData()
        res.wOpCode = GQ_SAVE_PC_DATA_REQ
        res.sPcData.charId = GetCharID()
        res.sPcData.dwEXP = GetExp()
        res.sPcData.worldTblidx = GetWorldTblidx()
        res.sPcData.worldId = GetWorldID()
        GetCurLoc().CopyTo(res.sPcData.fPositionX, res.sPcData.fPositionY, res.sPcData.fPositionZ)
        GetCurDir().CopyTo(res.sPcData.fDirX, res.sPcData.fDirY, res.sPcData.fDirZ)
        res.sPcData.charLp = GetCurLP()
        res.sPcData.wEP = GetCurEP()
        res.sPcData.wRP = GetCurRP()
        res.sPcData.byCurRPBall = GetCurRPBall()
        res.sPcData.charAP = GetCurAP()
        res.sPcData.dwMapInfoIndex = GetMapNameTblidx()
        res.sPcData.eAirState = GetAirState()
        res.sPcData.mascotTblidx = INVALID_TBLIDX  # GetMascotTblidx();
        res.sPcData.charTitle = GetCharTitleID()
        res.sPcData.dwTutorialHint = player_data.dwTutorialHint
        res.sPcData.bIsScrambleJoinFlag = player_data.bIsScrambleJoinFlag
        res.sPcData.bIsScrambleRewardedFlag = player_data.bIsScrambleRewardedFlag
        res.dwAddPlayTime = dwPlayTimeInSeconds

        if GetClientSession():
            NTL_SAFE_STRCPY(res.IP, GetClientSession().GetRemoteIP())

        if m_sServerTeleportInfo.worldId != INVALID_WORLDID and IsLeaving():
            #	printf("m_sServerTeleportInfo.vLoc.x %f m_sServerTeleportInfo.worldId %u\n", m_sServerTeleportInfo.vLoc.x, m_sServerTeleportInfo.worldId);
            res.serverChangeInfo.destWorldId = m_sServerTeleportInfo.worldId
            res.serverChangeInfo.destWorldTblidx = m_sServerTeleportInfo.worldTblidx
            res.serverChangeInfo.prevServerChannelId = app.GetGsChannel()

            res.sPcData.fPositionX = m_sServerTeleportInfo.vLoc.x
            res.sPcData.fPositionY = m_sServerTeleportInfo.vLoc.y
            res.sPcData.fPositionZ = m_sServerTeleportInfo.vLoc.z
            res.sPcData.fDirX = m_sServerTeleportInfo.vDir.x
            res.sPcData.fDirY = m_sServerTeleportInfo.vDir.y
            res.sPcData.fDirZ = m_sServerTeleportInfo.vDir.z
        else:
            res.serverChangeInfo.Init()

        packet.SetPacketLen(len(sGQ_SAVE_PC_DATA_REQ))
        app.SendTo(app.GetQueryServerSession(), packet)

        _SaveItemCooldowns()
        GetSkillManager()._SaveSkillData()
        GetBuffManager()._SaveBuffCooldowns()
        GetHtbSkillManager()._SaveHtbCooldowns()

        CNtlPacket packet2(len(sGQ_MASCOT_SAVE_DATA_REQ))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GQ_MASCOT_SAVE_DATA_REQ
        res2.byCount = 0
        res2.charId = GetCharID()

        for d in :map<SLOTID, CItemPet*>.iterator it = m_mapMascotData.begin(); it != m_mapMascotData.end(); it += 1:
            pMascot = it.second
            if pMascot:
                res2.dwExp[res2.byCount] = pMascot.GetMascotData().dwCurExp
                res2.dwVp[res2.byCount] = pMascot.GetMascotData().dwCurVP
                res2.slotId[res2.byCount += 1] = it.first

        if res2.byCount > 0:
            packet2.SetPacketLen(len(sGQ_MASCOT_SAVE_DATA_REQ))
            app.SendTo(app.GetQueryServerSession(), packet2)

    #Quests
    GetQuests().SaveQuestProgress()


    dwLoggedTime = app.GetCurTickCount()

    if bIsTimer:
        self.ReloadMailsStatistic()

    #	ERR_LOG(LOG_SYSTEM, "Player store player data in db time %u bIsTimer %i\n", GetTickCount() - dwStartProcess, bIsTimer);


def SendLoadPcDataReq(self) -> None:
    app = g_pApp

    CNtlPacket packet(len(sGQ_PC_DATA_LOAD_REQ))
    res = packet.GetPacketData()
    res.wOpCode = GQ_PC_DATA_LOAD_REQ
    res.accountId = GetAccountID()
    res.charId = GetCharID()
    app.SendTo(app.GetQueryServerSession(), packet)


def RecvLoadPcDataRes(self, pPcData, pserverChangeInfo, bTutorialFlag, pWarFogInfo, pMailBrief, pRankBattleScore, pbyTitleIndexFlag, wWaguCoin, wEventCoin) -> None:
    app = g_pApp

    SetPrevChannelID(pserverChangeInfo.prevServerChannelId)

    # Did we teleport to another channel?
    if pserverChangeInfo.destWorldId != INVALID_WORLDID:
        if app.GetGameMain().GetWorldManager().FindWorld(pserverChangeInfo.destWorldId):
            pPcData.worldId = pserverChangeInfo.destWorldId
            pPcData.worldTblidx = pserverChangeInfo.destWorldTblidx
        else:
            ERR_LOG(LOG_USER, "ERROR: Player %u tryed to teleport from channel %u to channel %u dest world id %u dest world tblidx %u", pPcData.charId, pserverChangeInfo.prevServerChannelId, app.GetGsChannel(), pserverChangeInfo.destWorldId, pserverChangeInfo.destWorldTblidx)


    pPcTbldar = g_pTableContainer.GetPcTable().GetPcTbldat(pPcData.byRace, pPcData.byClass, pPcData.byGender)
    pExpTbldat = g_pTableContainer.GetExpTable().FindData(pPcData.byLevel)

    CNtlPacket packet(len(sGU_AVATAR_CHAR_INFO))
    res = packet.GetPacketData()
    res.wOpCode = GU_AVATAR_CHAR_INFO
    res.byPlayerMaxLevel = 70
    res.handle = GetID()
    res.sPcProfile.tblidx = pPcTbldar.tblidx
    res.sPcProfile.dwMaxExpInThisLevel = pExpTbldat.dwNeed_Exp
    res.sPcProfile.charId = pPcData.charId
    NTL_SAFE_WCSCPY(res.sPcProfile.awchName, pPcData.awchName)
    res.sPcProfile.byLevel = pPcData.byLevel
    res.sPcProfile.dwCurExp = pPcData.dwEXP
    res.sPcProfile.bChangeClass = pPcData.bChangeClass

    res.sPcProfile.curLp = pPcData.charLp
    res.sPcProfile.wCurEP = pPcData.wEP
    res.sPcProfile.wCurRP = pPcData.wRP
    res.sPcProfile.byCurRPBall = pPcData.byCurRPBall
    res.sPcProfile.curAP = pPcData.charAP

    res.sPcProfile.sPcShape.byFace = pPcData.byFace
    res.sPcProfile.bIsAdult = pPcData.bIsAdult
    res.sPcProfile.sPcShape.byHair = pPcData.byHair
    res.sPcProfile.sPcShape.byHairColor = pPcData.byHairColor
    res.sPcProfile.sPcShape.bySkinColor = pPcData.bySkinColor
    res.sCharState.sCharStateBase.vCurLoc.x = pPcData.fPositionX
    res.sCharState.sCharStateBase.vCurLoc.y = pPcData.fPositionY
    res.sCharState.sCharStateBase.vCurLoc.z = pPcData.fPositionZ
    res.sCharState.sCharStateBase.vCurDir.x = pPcData.fDirX
    res.sCharState.sCharStateBase.vCurDir.y = pPcData.fDirY
    res.sCharState.sCharStateBase.vCurDir.z = pPcData.fDirZ
    res.sCharState.sCharStateBase.eAirState = pPcData.eAirState

    SetWorldID(pPcData.worldId)
    SetMapNameTblidx(pPcData.dwMapInfoIndex)

    res.sPcProfile.dwZenny = pPcData.dwMoney
    SetZeniBank(0)

    m_bHasTutorialFlag = bTutorialFlag

    res.sPcProfile.dwTutorialHint = pPcData.dwTutorialHint
    res.sPcProfile.dwReputation = pPcData.dwReputation
    res.sPcProfile.dwMudosaPoint = pPcData.dwMudosaPoint
    res.sPcProfile.dwNetPy = pPcData.dwNetPy
    res.sPcProfile.dwSpPoint = pPcData.dwSpPoint

    res.sPcProfile.charTitle = pPcData.charTitle
    res.sPcProfile.bInvisibleTitle = pPcData.bInvisibleTitle

    memcpy(res.sPcProfile.sMixData, pPcData.sMixData, len(sHOIPOIMIX_DATA))

    res.sPcProfile.bIsGameMaster = m_bIsGameMaster = pPcData.bIsGameMaster
    m_byGameMasterLevel = pPcData.byAdminLevel

    if CGuild* pGuild = g_pGuildManager.GetGuild(pPcData.guildId):
        res.sPcProfile.guildId = pPcData.guildId
        SetGuildName(pGuild.GetGuildName())

        SetGuildDogiMark(*pGuild.GetGuildMark(), *pGuild.GetGuildDogiData())

    SetIsMailAway(pPcData.bIsMailAway)

    m_bySkyDungeonEnterCount = pPcData.bySkyDungeonEnterCount
    m_dwSkyDungeonEnterDay = pPcData.dwSkyDungeonEnterDay

    m_byDwcEnterCount = pPcData.byDWCLimitCount
    m_dwDwcEnterDay = pPcData.dwDWCEnterDay

    res.sPcProfile.bIsInFreePvpZone = False


    res.sPcProfile.bIsScrambleJoinFlag = pPcData.bIsScrambleJoinFlag
    res.sPcProfile.bIsScrambleRewardedFlag = pPcData.bIsScrambleRewardedFlag
    res.sPcProfile.byRankBattleRemainCount = pPcData.byRankBattleRemainCount

    res.sPcProfile.byHasBattleDragonBallBitFlag = 0

    res.sPcProfile.mascotTblidx = pPcData.mascotTblidx

    res.sPcProfile.dwWaguWaguPoints = pPcData.dwWaguWaguPoints
    res.sPcProfile.bInvisibleCostume = pPcData.bInvisibleCostume


    res.sPcProfile.bindObjectTblidx = pPcData.bindObjectTblidx
    res.sPcProfile.bindWorldId = pPcData.bindWorldId
    res.sPcProfile.byBindType = pPcData.byBindType

    player_data.vBindLoc.x = pPcData.vBindLoc.x
    player_data.vBindLoc.y = pPcData.vBindLoc.y
    player_data.vBindLoc.z = pPcData.vBindLoc.z
    player_data.vBindDir.x = pPcData.vBindDir.x
    player_data.vBindDir.y = pPcData.vBindDir.y
    player_data.vBindDir.z = pPcData.vBindDir.z


    res.sCharState.sCharStateBase.aspectState.sAspectStateBase.byAspectStateId = ASPECTSTATE_INVALID
    res.sCharState.sCharStateBase.dwConditionFlag = 0
    res.sCharState.sCharStateBase.dwStateTime = 0
    res.sCharState.sCharStateBase.bFightMode = False
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_SPAWNING
    res.sCharState.sCharStateDetail.sCharStateSpawning.byTeleportType = TELEPORT_TYPE_GAME_IN
    res.sCharState.sCharStateDetail.sCharStateSpawning.bSpawnDirection = True
    res.sCharState.sCharStateDetail.sCharStateSpawning.bIsFaint = False
    res.wCharStateSize = len(sCHARSTATE_BASE) + len(sCHARSTATE_SPAWNING)  #this is correct. Always must include size of charstate base

    packet.SetPacketLen(len(sGU_AVATAR_CHAR_INFO))
    app.Send(GetClientSessionID(), packet)  #Send to player

    SetJoinID(pPcData.wJoinID)

    SendWarfogInfo(pWarFogInfo)
    SendTitleInfo(pbyTitleIndexFlag)
    SendRankBattleScoreInfo(pRankBattleScore)
    SendWaguCoinInfo(wWaguCoin)
    SendEventCoinInfo(wEventCoin)

    CNtlPacket packetMail(len(sGU_CHAR_MAIL_INFO))
    resMail = packetMail.GetPacketData()
    resMail.wOpCode = GU_CHAR_MAIL_INFO
    resMail.byMailCount = pMailBrief.byMailCount
    resMail.byManagerCount = pMailBrief.byUnReadManager
    resMail.byNormalCount = pMailBrief.byUnReadNormal
    packetMail.SetPacketLen(len(sGU_CHAR_MAIL_INFO))
    app.Send(GetClientSessionID(), packetMail)


    if Create(pPcTbldar, res.sPcProfile, res.sCharState):
        #send to chat server that player logged in
        Send_GtUserEnterGame(False)

        if GetPrevChannelID() == INVALID_SERVERCHANNELID:
            pass  # TODO(snake): port the rest of this

    else:
        ERR_LOG(LOG_GENERAL, "Fail. Player Create failed")

def RecvPcItemLoadRes(self, pData, byCount, wCurPacketCount) -> None:
    app = g_pApp

    CNtlPacket packet(len(sGU_AVATAR_ITEM_INFO))
    res = packet.GetPacketData()
    res.wOpCode = GU_AVATAR_ITEM_INFO
    res.byItemCount = 0

    for i in range(0, byCount):
        itemId = pData[i].itemId
        byPlace = pData[i].byPlace
        byPos = pData[i].byPosition

        pItemTbldat = g_pTableContainer.GetItemTable().FindData(pData[i].itemNo)

        if pItemTbldat == None or DeleteItemUponLogin(pData[i].itemNo):
            ERR_LOG(LOG_USER, "ERROR: Player %u cannot load item id %I64u. Item tblidx %u does not exist", GetCharID(), itemId, pData[i].itemNo)

            CNtlPacket packet2(len(sGQ_ITEM_DELETE_REQ))
            res2 = packet2.GetPacketData()
            res2.wOpCode = GQ_ITEM_DELETE_REQ
            res2.charId = GetCharID()
            res2.itemId = itemId
            res2.handle = GetID()
            res2.byPlace = byPlace
            res2.byPos = byPos
            packet2.SetPacketLen(len(sGQ_ITEM_DELETE_REQ))
            app.SendTo(app.GetQueryServerSession(), packet2)

            continue

        if pData[i].byStackcount == 0:
            ERR_LOG(LOG_USER, "ERROR: Player %u cannot load item id %I64u (tblidx:%u). Stack count is 0", GetCharID(), itemId, pData[i].itemNo)

            CNtlPacket packet2(len(sGQ_ITEM_DELETE_REQ))
            res2 = packet2.GetPacketData()
            res2.wOpCode = GQ_ITEM_DELETE_REQ
            res2.charId = GetCharID()
            res2.itemId = itemId
            res2.handle = GetID()
            res2.byPlace = byPlace
            res2.byPos = byPos
            packet2.SetPacketLen(len(sGQ_ITEM_DELETE_REQ))
            app.SendTo(app.GetQueryServerSession(), packet2)

            continue

        #check if non-bag item is at bagslot
        if byPlace == CONTAINER_TYPE_BAGSLOT:
            if pItemTbldat.byItem_Type != ITEM_TYPE_BAG:
                ERR_LOG(LOG_USER, "ERROR: Player %u cannot load item id %I64u. Item is on bagslot but is not a bag", GetCharID(), itemId)

                CNtlPacket packet2(len(sGQ_ITEM_DELETE_REQ))
                res2 = packet2.GetPacketData()
                res2.wOpCode = GQ_ITEM_DELETE_REQ
                res2.charId = GetCharID()
                res2.itemId = itemId
                res2.handle = GetID()
                res2.byPlace = byPlace
                res2.byPos = byPos
                packet2.SetPacketLen(len(sGQ_ITEM_DELETE_REQ))
                app.SendTo(app.GetQueryServerSession(), packet2)

                continue

        #bug fix check. Check if inventory exist in which the item is inside.
        if byPlace >= CONTAINER_TYPE_BAG1 and byPlace <= CONTAINER_TYPE_BAG5:
            pBag = GetPlayerItemContainer().GetActiveBag(byPlace - 1)
            if pBag:
                if pBag.GetPlace() != CONTAINER_TYPE_BAGSLOT or pBag.GetPos() != byPlace - 1:
                    ERR_LOG(LOG_USER, "ERROR: Player %u cannot load item id %I64u. Bag (id %I64u) invalid place %u != %u / pos %u != %u", GetCharID(), itemId, pBag.GetItemID(), pBag.GetPlace(), CONTAINER_TYPE_BAGSLOT, pBag.GetPos(), byPlace - 1)

                    CNtlPacket packet2(len(sGQ_ITEM_DELETE_REQ))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GQ_ITEM_DELETE_REQ
                    res2.charId = GetCharID()
                    res2.itemId = itemId
                    res2.handle = GetID()
                    res2.byPlace = byPlace
                    res2.byPos = byPos
                    packet2.SetPacketLen(len(sGQ_ITEM_DELETE_REQ))
                    app.SendTo(app.GetQueryServerSession(), packet2)

                    continue

                #check if the item position is out of inventory range
                if pBag.GetBagSize() <= byPos:
                    ERR_LOG(LOG_USER, "ERROR: Player %u cannot load item id %I64u. Item is in wrong Position. Bag (id %I64u) max size %u. Item place %u pos %u", GetCharID(), itemId, pBag.GetItemID(), pBag.GetBagSize(), byPlace, byPos)

                    CNtlPacket packet2(len(sGQ_ITEM_DELETE_REQ))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GQ_ITEM_DELETE_REQ
                    res2.charId = GetCharID()
                    res2.itemId = itemId
                    res2.handle = GetID()
                    res2.byPlace = byPlace
                    res2.byPos = byPos
                    packet2.SetPacketLen(len(sGQ_ITEM_DELETE_REQ))
                    app.SendTo(app.GetQueryServerSession(), packet2)

                    continue
            else:
                ERR_LOG(LOG_USER, "ERROR: Player %u cannot load item id %I64u no such bag exist on pos %u. Item place %u, pos %u", GetCharID(), itemId, byPlace - 1, byPlace, byPos)

                CNtlPacket packet2(len(sGQ_ITEM_DELETE_REQ))
                res2 = packet2.GetPacketData()
                res2.wOpCode = GQ_ITEM_DELETE_REQ
                res2.charId = GetCharID()
                res2.itemId = itemId
                res2.handle = GetID()
                res2.byPlace = byPlace
                res2.byPos = byPos
                packet2.SetPacketLen(len(sGQ_ITEM_DELETE_REQ))
                app.SendTo(app.GetQueryServerSession(), packet2)

                continue

        res.aItemProfile[res.byItemCount].handle = g_pObjectManager.CreateUID()
        res.aItemProfile[res.byItemCount].tblidx = pData[i].itemNo
        res.aItemProfile[res.byItemCount].byPlace = byPlace
        res.aItemProfile[res.byItemCount].byPos = byPos
        res.aItemProfile[res.byItemCount].byStackcount = pData[i].byStackcount
        res.aItemProfile[res.byItemCount].byRank = pData[i].byRank
        res.aItemProfile[res.byItemCount].byCurDur = pData[i].byCurrentDurability
        res.aItemProfile[res.byItemCount].byGrade = pData[i].byGrade
        res.aItemProfile[res.byItemCount].bNeedToIdentify = pData[i].bNeedToIdentify
        res.aItemProfile[res.byItemCount].byBattleAttribute = pData[i].byBattleAttribute
        wcscpy_s(res.aItemProfile[res.byItemCount].awchMaker, NTL_MAX_SIZE_CHAR_NAME + 1, pData[i].awchMaker)
        memcpy(res.aItemProfile[res.byItemCount].sOptionSet, pData[i].sOptionSet, len(sITEM_OPTION_SET))
        res.aItemProfile[res.byItemCount].nUseStartTime = pData[i].nUseStartTime
        res.aItemProfile[res.byItemCount].nUseEndTime = pData[i].nUseEndTime
        res.aItemProfile[res.byItemCount].byRestrictState = pData[i].byRestrictState
        res.aItemProfile[res.byItemCount].byDurationType = pData[i].byDurationType


        pItem = g_pItemManager.CreateFromDB(res.aItemProfile[res.byItemCount].handle, pData[i], self)
        if pItem == None:
            ERR_LOG(LOG_USER, "cannot create item by tblidx %u (id %I64u)", res.aItemProfile[res.byItemCount].tblidx, itemId)
            g_pObjectManager.DeleteUID(res.aItemProfile[res.byItemCount].handle)

            continue

        res.byItemCount += 1


    res.byBeginCount = wCurPacketCount - res.byItemCount
    packet.SetPacketLen(len(sGU_AVATAR_ITEM_INFO))
    g_pApp.Send(GetClientSessionID(), packet)

def RecvPcSkillLoadRes(self, pData, byCount) -> None:
    if GetSkillManager() == None:
        ERR_LOG(LOG_GENERAL, "GetSkillManager() == NULL")
        return

    CNtlPacket packet(len(sGU_AVATAR_SKILL_INFO))
    res = packet.GetPacketData()
    res.wOpCode = GU_AVATAR_SKILL_INFO
    res.bySkillCount = byCount

    for i in range(0, byCount):
        pSkill = CSkillPc

        pSkillTbldat = g_pTableContainer.GetSkillTable().FindData(pData[i].skillId)
        if pSkillTbldat:
            if pSkill.Create(pSkillTbldat, self, pData[i].skillIndex, pData[i].nRemainSec, pData[i].nExp, pData[i].byRpBonusType, pData[i].bIsRpBonusAuto):
                GetSkillManager().AddSkill(pSkill)
                pSkill.CopyToInfo(res.aSkillInfo[i])
            else:
                ERR_LOG(LOG_GENERAL, "fail : skill create fail. Player[%u] index[%u] skill tblidx[%u]", GetCharID(), pData[i].skillIndex, pData[i].skillId)
                res.bySkillCount -= 1
        else:
            ERR_LOG(LOG_GENERAL, "fail : Can not find Skill tbldat. Player[%u] index[%u] skill tblidx[%u]", GetCharID(), pData[i].skillIndex, pData[i].skillId)
            res.bySkillCount -= 1

    packet.SetPacketLen(len(sGU_AVATAR_SKILL_INFO))
    g_pApp.Send(GetClientSessionID(), packet)

def RecvPcBuffLoadRes(self, pData, byCount) -> None:
    CNtlPacket packet(len(sGU_AVATAR_BUFF_INFO))
    res = packet.GetPacketData()
    res.wOpCode = GU_AVATAR_BUFF_INFO
    res.byBuffCount = byCount

    ii = 0

    for i in range(0, byCount):
        res.aBuffInfo[ii].sourceTblidx = pData[i].sourceTblidx
        res.aBuffInfo[ii].bySourceType = pData[i].bySourceType
        res.aBuffInfo[ii].dwInitialDuration = pData[i].dwInitialDuration
        res.aBuffInfo[ii].dwTimeRemaining = pData[i].dwTimeRemaining
        res.aBuffInfo[ii].buffIndex = pData[i].buffIndex
        res.aBuffInfo[ii].bActive = True
        res.aBuffInfo[ii].aBuffParameter[0].buffParameter.fParameter = pData[i].effectValue1
        res.aBuffInfo[ii].aBuffParameter[1].buffParameter.fParameter = pData[i].effectValue2
        res.aBuffInfo[ii].aBuffParameter[0].buffParameter.commonConfigTblidx = pData[i].anArgument1[0]
        res.aBuffInfo[ii].aBuffParameter[1].buffParameter.commonConfigTblidx = pData[i].anArgument2[0]
        res.aBuffInfo[ii].aBuffParameter[0].buffParameter.dwRemainTime = pData[i].anArgument1[1]
        res.aBuffInfo[ii].aBuffParameter[1].buffParameter.dwRemainTime = pData[i].anArgument2[1]
        res.aBuffInfo[ii].aBuffParameter[0].buffParameter.dwRemainValue = pData[i].anArgument1[2]
        res.aBuffInfo[ii].aBuffParameter[1].buffParameter.dwRemainValue = pData[i].anArgument2[2]

        if GetBuffManager().RegisterLoadBuff(res.aBuffInfo[i], pData[i].byBuffGroup) == False:
            res.byBuffCount -= 1
        else:
            ii += 1

    #	packet.SetPacketLen(sizeof(WORD) + sizeof(BYTE) + sizeof(sBUFF_INFO) * res->byBuffCount);
    g_pApp.Send(GetClientSessionID(), packet)  #Send to player

def RecvPcHtbSkillLoadRes(self, pData, byCount) -> None:
    CNtlPacket packet(len(sGU_AVATAR_HTB_INFO))
    res = packet.GetPacketData()
    res.wOpCode = GU_AVATAR_HTB_INFO
    res.byHTBSkillCount = byCount

    for i in range(0, byCount):
        pSkill = CHtbSkill

        pSkillTbldat = g_pTableContainer.GetHTBSetTable().FindData(pData[i].skillId)
        if pSkillTbldat:
            if pSkill.Create(pSkillTbldat, self, i, pData[i].dwSkillTime):
                GetHtbSkillManager().AddHtbSkill(pSkill)
                pSkill.CopyToInfo(res.aHTBSkillnfo[i])
            else:
                ERR_LOG(LOG_GENERAL, "fail : skill create fail. Player[%u] skill tblidx[%u]", GetCharID(), pData[i].skillId)
                res.byHTBSkillCount -= 1
        else:
            ERR_LOG(LOG_GENERAL, "fail : Can not find Skill tbldat. Player[%u] skill tblidx[%u]", GetCharID(), pData[i].skillId)
            res.byHTBSkillCount -= 1

    packet.SetPacketLen(len(sGU_AVATAR_HTB_INFO))
    g_pApp.Send(GetClientSessionID(), packet)

def RecvPcQuestItemLoadRes(self, pData, byCount) -> None:
    app = g_pApp

    CNtlPacket packet(len(sGU_AVATAR_QUEST_INVENTORY_INFO))
    res = packet.GetPacketData()
    res.wOpCode = GU_AVATAR_QUEST_INVENTORY_INFO

    for i in range(0, byCount):
        if g_pTableContainer.GetQuestItemTable().FindData(pData[i].tblidx) == None:
            ERR_LOG(LOG_USER, "ERROR: User %u has quest item %u which does not exist.. Delete..", GetCharID(), pData[i].tblidx)

            CNtlPacket pQry(len(sGQ_QUEST_ITEM_DELETE_REQ))
            rQry = pQry.GetPacketData()
            rQry.wOpCode = GQ_QUEST_ITEM_DELETE_REQ
            rQry.charId = GetCharID()
            rQry.handle = GetID()
            rQry.aItems.byUpdateType = eQUEST_ITEM_UPDATE_TYPE_DELETE
            rQry.aItems.byPos = pData[i].byPos
            pQry.SetPacketLen(len(sGQ_QUEST_ITEM_DELETE_REQ))
            app.SendTo(app.GetQueryServerSession(), pQry)

            continue

        res.aInventoryInfo[res.byItemCount].tblidx = pData[i].tblidx
        res.aInventoryInfo[res.byItemCount].byCurStackCount = pData[i].byCurStackCount
        res.aInventoryInfo[res.byItemCount].byPos = pData[i].byPos

        GetQuests().AddQuestItemData(res.aInventoryInfo[res.byItemCount])

        res.byItemCount += 1

    packet.SetPacketLen(len(sGU_AVATAR_QUEST_INVENTORY_INFO))
    g_pApp.Send(GetClientSessionID(), packet)  #Send to player

def RecvPcQuestCompleteLoadRes(self, rData) -> None:
    CNtlPacket packet2(len(sGU_AVATAR_QUEST_COMPLETE_INFO))
    res2 = packet2.GetPacketData()
    res2.wOpCode = GU_AVATAR_QUEST_COMPLETE_INFO
    memcpy(res2.completeInfo, rData, len(rData))
    g_pApp.Send(GetClientSessionID(), packet2)

    GetQuests().SetQuestCompleteInfo(rData)

def RecvPcQuestProgressLoadRes(self, pData, byCount) -> None:
    CNtlPacket packet(len(sGU_AVATAR_QUEST_PROGRESS_INFO))
    res = packet.GetPacketData()
    res.wOpCode = GU_AVATAR_QUEST_PROGRESS_INFO
    res.byProgressCount = byCount

    for i in range(0, byCount):
        memcpy(res.progressInfo[i], pData[i], len(sQUEST_PROGRESS_DATA))

        GetQuests().StartQuest(res.progressInfo[i])

    packet.SetPacketLen(len(sGU_AVATAR_QUEST_PROGRESS_INFO))
    g_pApp.Send(GetClientSessionID(), packet)

def RecvPcQuickSlotLoadRes(self, pData, byCount) -> None:
    CNtlPacket packet(len(sGU_QUICK_SLOT_INFO))
    res = packet.GetPacketData()
    res.wOpCode = GU_QUICK_SLOT_INFO
    res.byQuickSlotCount = byCount

    for i in range(0, byCount):
        item = GetPlayerItemContainer().GetItem(pData[i].itemID)
        if item:
            res.asQuickSlotData[i].hItem = item.GetID()
        else:
            res.asQuickSlotData[i].hItem = INVALID_HOBJECT

        res.asQuickSlotData[i].bySlot = pData[i].bySlot
        res.asQuickSlotData[i].byType = pData[i].byType
        res.asQuickSlotData[i].tblidx = pData[i].tblidx

    packet.SetPacketLen(len(sGU_QUICK_SLOT_INFO))
    g_pApp.Send(GetClientSessionID(), packet)

def RecvPcShortcutLoadRes(self, pData, byCount) -> None:
    CNtlPacket packet(len(sGU_CHAR_KEY_INFO))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHAR_KEY_INFO
    res.byCount = byCount

    for i in range(0, byCount):
        res.asData[i].wActionID = pData[i].wActionID
        res.asData[i].wKey = pData[i].wKey

    packet.SetPacketLen(len(sGU_CHAR_KEY_INFO))
    g_pApp.Send(GetClientSessionID(), packet)  #Send to player

def RecvPcItemRecipeLoadRes(self, pData, wCount) -> None:
    CNtlPacket packet(len(sGU_HOIPOIMIX_ITEM_RECIPE_INFO))
    res = packet.GetPacketData()
    res.wOpCode = GU_HOIPOIMIX_ITEM_RECIPE_INFO
    res.wCount = wCount

    for i in range(0, wCount):
        res.asRecipeData[i].byRecipeType = pData[i].byRecipeType
        res.asRecipeData[i].recipeTblidx = pData[i].recipeTblidx

        AddHoiPoiRecipe(res.asRecipeData[i].recipeTblidx, res.asRecipeData[i].byRecipeType)

    packet.SetPacketLen(len(sGU_HOIPOIMIX_ITEM_RECIPE_INFO))
    g_pApp.Send(GetClientSessionID(), packet)  #Send to player

def RecvPcItemCoolTimeLoadRes(self, pData, byCount) -> None:
    CNtlPacket packet(len(sGU_ITEM_COOL_TIME_INFO))
    res = packet.GetPacketData()
    res.wOpCode = GU_ITEM_COOL_TIME_INFO
    res.byCount = byCount

    for i in range(0, byCount):
        res.aItemCoolTime[i].byItemCoolTimeGroupIndex = pData[i].byItemCoolTimeGroupIndex
        res.aItemCoolTime[i].dwInitialItemCoolTime = pData[i].dwInitialItemCoolTime
        res.aItemCoolTime[i].dwItemCoolTimeRemaining = pData[i].dwItemCoolTimeRemaining

        SetItemCooldown(res.aItemCoolTime[i])

    packet.SetPacketLen(len(sGU_ITEM_COOL_TIME_INFO))
    g_pApp.Send(GetClientSessionID(), packet)


    # -- SEND AVATAR INFO END

    SendAvatarInfoEnd()

def RecvPcMascotLoadRes(self, pData, byCount) -> None:
    CNtlPacket packet(len(sGU_MASCOT_INFO_EX))
    res = packet.GetPacketData()
    res.wOpCode = GU_MASCOT_INFO_EX
    res.byCount = byCount

    for i in range(0, byCount):
        mascotTbldat = g_pTableContainer.GetMascotStatusTable().FindData(pData[i].tblidx)
        if mascotTbldat:
            memcpy(res.asMascotData[i], pData[i], len(sMASCOT_DATA_EX))

            res.asMascotData[i].byItemRank = mascotTbldat.byRank

            mascot = CItemPet
            mascot.SetPetData(mascotTbldat, self, res.asMascotData[i])
            InsertMascot(mascot)
        else:
            ERR_LOG(LOG_SYSTEM, "Could not find mascot tblidx %u", pData[i].tblidx)
            res.byCount -= 1

    packet.SetPacketLen(len(sGU_MASCOT_INFO_EX))
    g_pApp.Send(GetClientSessionID(), packet)

def RecvPcPortalLoadRes(self, aPortalID, byCount) -> None:
    CNtlPacket packet(len(sGU_PORTAL_INFO))
    res = packet.GetPacketData()
    res.wOpCode = GU_PORTAL_INFO
    res.byCount = byCount

    for i in range(0, byCount):
        res.aPortalID[i] = aPortalID[i]

        AddPortalPoint(res.aPortalID[i])

    packet.SetPacketLen(len(sGU_PORTAL_INFO))
    g_pApp.Send(GetClientSessionID(), packet)

def SendWarfogInfo(self, pWarFogInfo) -> None:
    CNtlPacket packet(len(sGU_WAR_FOG_INFO))
    res = packet.GetPacketData()
    res.wOpCode = GU_WAR_FOG_INFO
    memcpy(res.abyWarFogInfo, pWarFogInfo.achWarFogFlag, len(res.abyWarFogInfo))
    packet.SetPacketLen(len(sGU_WAR_FOG_INFO))
    g_pApp.Send(GetClientSessionID(), packet)

    SetWarFogFlag(res.abyWarFogInfo)

def SendTitleInfo(self, pbyTitleIndexFlag) -> None:
    CNtlPacket packet(len(sGU_CHARTITLE_LIST_INFO))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHARTITLE_LIST_INFO
    memcpy(res.TitleIndexFlag, pbyTitleIndexFlag, len(res.TitleIndexFlag))
    packet.SetPacketLen(len(sGU_CHARTITLE_LIST_INFO))
    g_pApp.Send(GetClientSessionID(), packet)

    SetAllCharTitle(res.TitleIndexFlag)

def SendRankBattleScoreInfo(self, pRankBattleScore) -> None:
    CNtlPacket packet(len(sGU_CHAR_RANKBATTLE_SCORE))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHAR_RANKBATTLE_SCORE
    res.sScoreInfo.dwWin = pRankBattleScore.dwWin
    res.sScoreInfo.dwDraw = pRankBattleScore.dwDraw
    res.sScoreInfo.dwLose = pRankBattleScore.dwLose
    res.sScoreInfo.wStraightKOWin = pRankBattleScore.wStraightKOWin
    res.sScoreInfo.wMaxStraightKOWin = pRankBattleScore.wMaxStraightKOWin
    res.sScoreInfo.wMaxStraightWin = pRankBattleScore.wMaxStraightWin
    res.sScoreInfo.wStraightWin = pRankBattleScore.wStraightWin
    res.sScoreInfo.fPoint = pRankBattleScore.fPoint
    packet.SetPacketLen(len(sGU_CHAR_RANKBATTLE_SCORE))
    g_pApp.Send(GetClientSessionID(), packet)  #Send to player

    memcpy(m_sScoreInfo, pRankBattleScore, len(sRANKBATTLE_SCORE_INFO))

def SendWaguCoinInfo(self, wWaguCoin) -> None:
    CNtlPacket packet(len(sGU_WAGUWAGUMACHINE_COIN_INFO))
    res = packet.GetPacketData()
    res.wOpCode = GU_WAGUWAGUMACHINE_COIN_INFO
    res.wWaguWaguCoin = wWaguCoin
    packet.SetPacketLen(len(sGU_WAGUWAGUMACHINE_COIN_INFO))
    g_pApp.Send(GetClientSessionID(), packet)

    SetWaguMachineCoin(wWaguCoin)

def SendEventCoinInfo(self, wEventCoin) -> None:
    CNtlPacket packet(len(sGU_EVENTCOIN_INFO))
    res = packet.GetPacketData()
    res.wOpCode = GU_EVENTCOIN_INFO
    res.wEventCoin = wEventCoin
    packet.SetPacketLen(len(sGU_EVENTCOIN_INFO))
    g_pApp.Send(GetClientSessionID(), packet)

    SetEventMachineCoin(wEventCoin)

def SendAvatarInfoEnd(self) -> None:
    app = g_pApp

    if m_bHasTutorialFlag:  #tutorial has not already been finished yet
        if app.IsDojoChannel() == False:
            if IsTutorial():  #check if client request tutorial
                tmqIdx = 1
                if GetRace() == RACE_NAMEK:
                    tmqIdx = 4
                elif GetRace() == RACE_NAMEK:
                    tmqIdx = 6

                g_pDungeonManager.CreateTimeQuest(self, tmqIdx, TIMEQUEST_DIFFICULTY_EASY, TIMEQUEST_MODE_INDIVIDUAL)
            else:
                SendQueryTutorialUpdate(True)

        m_bHasTutorialFlag = False

    CNtlPacket packetEnd(len(sGU_AVATAR_INFO_END))
    resEnd = packetEnd.GetPacketData()
    resEnd.wOpCode = GU_AVATAR_INFO_END
    packetEnd.SetPacketLen(len(sGU_AVATAR_INFO_END))
    g_pApp.Send(GetClientSessionID(), packetEnd)

def SendQueryTutorialUpdate(self, bFlag) -> None:
    app = g_pApp

    CNtlPacket packet(len(sGQ_TUTORIAL_DATA_UPDATE_REQ))
    res = packet.GetPacketData()
    res.wOpCode = GQ_TUTORIAL_DATA_UPDATE_REQ
    res.charId = GetCharID()
    res.handle = GetID()
    res.bTutorialFlag = bFlag
    packet.SetPacketLen(len(sGQ_TUTORIAL_DATA_UPDATE_REQ))
    app.SendTo(app.GetQueryServerSession(), packet)


def _SaveItemCooldowns(self) -> None:
    app = g_pApp

    CNtlPacket packet(len(sGQ_SAVE_ITEM_COOL_TIME_DATA_REQ))
    res = packet.GetPacketData()
    res.wOpCode = GQ_SAVE_ITEM_COOL_TIME_DATA_REQ
    res.hSubject = GetID()
    res.charId = GetCharID()

    memcpy(res.aItemCoolTimeData, m_ItemCooldown, len(res.aItemCoolTimeData))

    packet.SetPacketLen(len(sGQ_SAVE_ITEM_COOL_TIME_DATA_REQ))
    app.SendTo(app.GetQueryServerSession(), packet)


#--------------------------------------------------------------------------------------//
#		ON ENTER WORLD
#--------------------------------------------------------------------------------------//
def OnEnterWorld(self, pWorld) -> None:
    CSpawnObject.OnEnterWorld(pWorld)
#--------------------------------------------------------------------------------------//
#		ON LEAVE WORLD
#--------------------------------------------------------------------------------------//
def OnLeaveWorld(self, pWorld) -> None:
    CSpawnObject.OnLeaveWorld(pWorld)
#--------------------------------------------------------------------------------------//
#		ENTER WORLD COMPLETE
#--------------------------------------------------------------------------------------//
def OnEnterWorldComplete(self) -> None:
    CSpawnObject.OnEnterWorldComplete()

#--------------------------------------------------------------------------------------//
#		SET PARTY
#--------------------------------------------------------------------------------------//
def SetParty(self, pkParty) -> None:
    if pkParty == m_pParty:
        return

    if pkParty and m_pParty:
        ERR_LOG(LOG_USER, "%u is trying to reassigning party (current %p, new party %p)", self.GetID(), m_pParty, pkParty)


    m_pParty = pkParty

#--------------------------------------------------------------------------------------//
#		CAN JOIN PARTY
#--------------------------------------------------------------------------------------//
def CanJoinParty(self) -> "WORD":
    result = GAME_SUCCESS

    if GetIsPartyInvite():  #check if already has invitation
        result = GAME_PARTY_TARGET_ALREADY_HAS_INVITATION

    if GetParty():  #check if a party already set
        result = GAME_PARTY_TARGET_ALREADY_IN_PARTY

    if not IsInitialized():
        result = GAME_CHAR_IS_WRONG_STATE

    if GetTMQ() != None or GetTLQ() != None or GetCCBD() != None:
        result = GAME_PARTYMATCHING_ANY_MEMBER_IN_DYNAMIC_WORLD

    #	ERR_LOG(LOG_USER, "%d CanJoinParty check (result %d)", GetCharID(), result);

    return result


def LeaveParty(self) -> None:
    GetParty().LeaveParty(self)

    CNtlPacket packet(len(sGU_PARTY_MEMBER_LEFT_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_MEMBER_LEFT_NFY
    res.hMember = GetID()
    packet.SetPacketLen(len(sGU_PARTY_MEMBER_LEFT_NFY))
    SendPacket(packet)


#--------------------------------------------------------------------------------------//
#		SET GUILD ID
#--------------------------------------------------------------------------------------//
def SetGuildID(self, id) -> None:
    if id == 0 and GetGuildID() != 0:  #leave guild
        g_pGuildManager.UpdateGuildMember(GetID(), GetGuildID(), False)
    elif id != 0 and GetGuildID() == 0:  # join guild
        g_pGuildManager.UpdateGuildMember(GetID(), id, True)
    elif id != 0 and GetGuildID() != 0 and id != GetGuildID():  #already inside guild but join another guild
        g_pGuildManager.UpdateGuildMember(GetID(), GetGuildID(), False)  #leave old
        g_pGuildManager.UpdateGuildMember(GetID(), id, True)  #join new

    m_guildId = id


#--------------------------------------------------------------------------------------//
#		SET GUILD
#--------------------------------------------------------------------------------------//
def SetGuildDogiMark(self, sMark, sDogi) -> None:
    memcpy(player_data.sMark, sMark, len(player_data.sMark))
    memcpy(player_data.sDogi, sDogi, len(player_data.sDogi))

#--------------------------------------------------------------------------------------//
#		LEAVE GUILD
#--------------------------------------------------------------------------------------//
def LeaveGuild(self) -> None:
    g_pGuildManager.UpdateGuildMember(GetID(), GetGuildID(), False)

    ZeroMemory(m_wszGuildName, NTL_MAX_SIZE_GUILD_NAME + 1)
    memset(player_data.sMark, 0xffffffff, len(player_data.sMark))
    memset(player_data.sDogi, 0xffffffff, len(player_data.sDogi))

    SetGuildID(0)

    #update guild name
    CNtlPacket packet(len(sGU_GUILD_NAME_CHANGED_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_GUILD_NAME_CHANGED_NFY
    res.hSubject = GetID()
    packet.SetPacketLen(len(sGU_GUILD_NAME_CHANGED_NFY))
    Broadcast(packet, self)

    #update guild dogi
    CNtlPacket packet2(len(sGU_DOGI_UPDATE_NFY))
    res2 = packet2.GetPacketData()
    res2.wOpCode = GU_DOGI_UPDATE_NFY
    res2.handle = GetID()
    res2.sData = player_data.sDogi
    packet2.SetPacketLen(len(sGU_DOGI_UPDATE_NFY))
    Broadcast(packet2)

    #dojo mark changed
    CNtlPacket packet3(len(sGU_GUILD_MARK_CHANGED_NFY))
    res3 = packet3.GetPacketData()
    res3.wOpCode = GU_GUILD_MARK_CHANGED_NFY
    res3.hSubject = GetID()
    res3.sMark = player_data.sMark
    packet3.SetPacketLen(len(sGU_GUILD_MARK_CHANGED_NFY))
    Broadcast(packet3)


#--------------------------------------------------------------------------------------//
#		CHECK IF CHAR TITLE ALREADY SET
#--------------------------------------------------------------------------------------//
def CheckCharTitle(self, title) -> "bool":
    c = m_TitleIndexFlag[title / NTL_MAX_CHAR_TITLE_FLAG_COUNT]
    cShift = (title % NTL_MAX_CHAR_TITLE_FLAG_COUNT) * 1

    if c & (0x01 << cShift):
        return True

    return False
#--------------------------------------------------------------------------------------//
#		ADD CHARACTER TITLE
#--------------------------------------------------------------------------------------//
def AddCharTitle(self, title) -> None:
    app = g_pApp

    c = m_TitleIndexFlag[title / 8]
    cShift = (title % 8) * 1
    c |= 0x01 << cShift

    CNtlPacket packet(len(sGU_CHARTITLE_ADD))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHARTITLE_ADD
    res.tblIndex = title + 1
    packet.SetPacketLen(len(sGU_CHARTITLE_ADD))
    app.Send(GetClientSessionID(), packet)

    CNtlPacket packetQry(len(sGQ_CHARTITLE_ADD_REQ))
    resQry = packetQry.GetPacketData()
    resQry.wOpCode = GQ_CHARTITLE_ADD_REQ
    resQry.charId = GetCharID()
    resQry.charTitle = title + 1
    memcpy(resQry.TitleIndexFlag, m_TitleIndexFlag, len(m_TitleIndexFlag))
    packetQry.SetPacketLen(len(sGQ_CHARTITLE_ADD_REQ))
    app.SendTo(app.GetQueryServerSession(), packetQry)

def DelCharTitle(self, title) -> None:
    app = g_pApp

    c = m_TitleIndexFlag[title / 8]
    cShift = (title % 8) * 1
    c &= ~(0x01 << cShift)

    CNtlPacket packet(len(sGU_CHARTITLE_DELETE))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHARTITLE_DELETE
    res.tblIndex = title + 1
    packet.SetPacketLen(len(sGU_CHARTITLE_DELETE))
    app.Send(GetClientSessionID(), packet)

    CNtlPacket packetQry(len(sGQ_CHARTITLE_DELETE_REQ))
    resQry = packetQry.GetPacketData()
    resQry.wOpCode = GQ_CHARTITLE_DELETE_REQ
    resQry.charId = GetCharID()
    resQry.charTitle = title + 1
    memcpy(resQry.TitleIndexFlag, m_TitleIndexFlag, len(m_TitleIndexFlag))
    packetQry.SetPacketLen(len(sGQ_CHARTITLE_DELETE_REQ))
    app.SendTo(app.GetQueryServerSession(), packetQry)

    if GetCharTitleID() == title + 1:
        #send to database
        CNtlPacket packet2(len(sGQ_CHARTITLE_SELECT_REQ))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GQ_CHARTITLE_SELECT_REQ
        res2.charId = GetCharID()
        res2.charTitle = INVALID_TBLIDX
        app.SendTo(app.GetQueryServerSession(), packet2)

        #send nfy to other players that my title updated
        CNtlPacket packet3(len(sGU_CHARTITLE_SELECT_NFY))
        res3 = packet3.GetPacketData()
        res3.wOpCode = GU_CHARTITLE_SELECT_NFY
        res3.charTitle = INVALID_TBLIDX
        res3.handle = GetID()
        BroadcastToNeighbor(packet3)

        #update char id
        SetCharTitleID(INVALID_TBLIDX)

        #update attributes
        GetCharAtt().CalculateAll()

#--------------------------------------------------------------------------------------//
#		UPDATE ZENI
#--------------------------------------------------------------------------------------//
def UpdateZeni(self, ChangeType, dwAmount, bIsNew, bDoQuery=True*/, bSendPacket=True*/) -> None:
    app = g_pApp

    if bIsNew:
        m_dwZeni = UnsignedSafeIncrease<DWORD>(m_dwZeni, dwAmount)
    else:
        m_dwZeni = UnsignedSafeDecrease<DWORD>(m_dwZeni, dwAmount)

    if bDoQuery:
        CNtlPacket pQry(len(sGQ_UPDATE_CHAR_ZENNY_REQ))
        qRes = pQry.GetPacketData()
        qRes.wOpCode = GQ_UPDATE_CHAR_ZENNY_REQ
        qRes.handle = GetID()
        qRes.charId = GetCharID()
        qRes.dwZenny = dwAmount
        qRes.bIsNew = bIsNew
        qRes.byZennyChangeType = ChangeType
        pQry.SetPacketLen(len(sGQ_UPDATE_CHAR_ZENNY_REQ))
        app.SendTo(app.GetQueryServerSession(), pQry)

    if bSendPacket:
        CNtlPacket packet(len(sGU_UPDATE_CHAR_ZENNY))
        res = packet.GetPacketData()
        res.wOpCode = GU_UPDATE_CHAR_ZENNY
        res.handle = GetID()
        res.byChangeType = ChangeType
        res.dwZenny = m_dwZeni
        res.bIsNew = bIsNew
        packet.SetPacketLen(len(sGU_UPDATE_CHAR_ZENNY))
        app.Send(GetClientSessionID(), packet)

#--------------------------------------------------------------------------------------//
#		CHECK IF PLAYER CAN RECEIVE ZENI
#--------------------------------------------------------------------------------------//
def CanReceiveZeni(self, dwZeni) -> "bool":
    if GetZeni() >= NTL_CHAR_MAX_SAVE_ZENNY:
        return False

    dwFinal = UnsignedSafeIncrease<DWORD>(GetZeni(), dwZeni)
    if dwFinal > NTL_CHAR_MAX_SAVE_ZENNY or dwFinal == INVALID_DWORD:
        return False

    return True


def AddCashShopItem(self, qwProductID, brief) -> None:
    newbrief = sCASHITEM_BRIEF
    memcpy(newbrief, brief, len(sCASHITEM_BRIEF))
    mapCashShopItems.insert(std.make_pair(qwProductID, newbrief))

def DelCashShopItem(self, qwProductID) -> None:
    dict.iterator it = mapCashShopItems.find(qwProductID)
    if it != mapCashShopItems.end():
        pBrief = it.second

        mapCashShopItems.erase(it)
        del pBrief

def GetCashShopItem(self, qwProductID) -> "sCASHITEM_BRIEF":
    dict.iterator it = mapCashShopItems.find(qwProductID)
    if it != mapCashShopItems.end():
        return it.second

    return None


#--------------------------------------------------------------------------------------//
#		UPDATE MUDOSA POINTS
#--------------------------------------------------------------------------------------//
def UpdateMudosaPoints(self, dwAmount, bQuery=True*/) -> None:
    app = g_pApp

    CNtlPacket packet(len(sGU_UPDATE_CHAR_MUDOSA_POINT))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_MUDOSA_POINT
    res.dwMudosaPoint = dwAmount
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_MUDOSA_POINT))
    app.Send(GetClientSessionID(), packet)

    SetMudosaPoints(dwAmount)

    if bQuery:
        CNtlPacket pQry(len(sGQ_BUDOKAI_UPDATE_MUDOSA_POINT_REQ))
        qRes = pQry.GetPacketData()
        qRes.wOpCode = GQ_BUDOKAI_UPDATE_MUDOSA_POINT_REQ
        qRes.handle = GetID()
        qRes.charId = GetCharID()
        qRes.dwMudosaPoint = dwAmount
        pQry.SetPacketLen(len(sGQ_BUDOKAI_UPDATE_MUDOSA_POINT_REQ))
        app.SendTo(app.GetQueryServerSession(), pQry)

#--------------------------------------------------------------------------------------//
#		UPDATE NETPY
#--------------------------------------------------------------------------------------//
def UpdateNetPy(self, dwNetPy, SessionPoint, bQuery=True*/) -> None:
    app = g_pApp

    CNtlPacket packet(len(sGU_UPDATE_CHAR_NETP))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_NETP
    res.netP = dwNetPy
    res.dwAccumulationNetP = SessionPoint
    res.timeNextGainTime = (NETPY_POINTS_TIME_REWARD * 60)
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_NETP))
    app.Send(GetClientSessionID(), packet)

    SetNetPy(dwNetPy)

    if bQuery:
        CNtlPacket pQry(len(sGQ_UPDATE_CHAR_NETPY_REQ))
        qRes = pQry.GetPacketData()
        qRes.wOpCode = GQ_UPDATE_CHAR_NETPY_REQ
        qRes.handle = GetID()
        qRes.charId = GetCharID()
        qRes.dwPoints = res.netP
        pQry.SetPacketLen(len(sGQ_UPDATE_CHAR_NETPY_REQ))
        app.SendTo(app.GetQueryServerSession(), pQry)


#--------------------------------------------------------------------------------------//
#		UPDATE WAGU WAGO POINTS
#--------------------------------------------------------------------------------------//
def UpdateWaguPoints(self, dwPoints, bQuery=True*/) -> None:
    SetWaguPoints(dwPoints)

    if GetWaguPoints() > NTL_MAX_WAGU_WAGU_SHOPPOINTS:
        SetWaguPoints(NTL_MAX_WAGU_WAGU_SHOPPOINTS)

    if bQuery:
        app = g_pApp

        CNtlPacket pQry(len(sGQ_UPDATE_CHAR_WAGUPOINT_REQ))
        qRes = pQry.GetPacketData()
        qRes.wOpCode = GQ_UPDATE_CHAR_WAGUPOINT_REQ
        qRes.handle = GetID()
        qRes.charId = GetCharID()
        qRes.dwPoints = GetWaguPoints()
        pQry.SetPacketLen(len(sGQ_UPDATE_CHAR_WAGUPOINT_REQ))
        app.SendTo(app.GetQueryServerSession(), pQry)

#--------------------------------------------------------------------------------------//
#		UPDATE MAX RP BALLS
#--------------------------------------------------------------------------------------//
def UpdateMaxRpBalls(self) -> None:
    rpball = CalculateRPBallMaxByLevel(GetLevel())
    if rpball != GetMaxRPBall():
        SetMaxRPBall(rpball)

        CNtlPacket packet(len(sGU_UPDATE_CHAR_RP_BALL_MAX))
        res = packet.GetPacketData()
        res.wOpCode = GU_UPDATE_CHAR_RP_BALL_MAX
        res.byMaxRPBall = rpball
        g_pApp.Send(GetClientSessionID(), packet)

#--------------------------------------------------------------------------------------//
#		CANCEL CHARGING
#--------------------------------------------------------------------------------------//
def CancelCharging(self) -> None:
    CNtlPacket packet(len(sGU_CHAR_CHARGE_CANCELED_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHAR_CHARGE_CANCELED_NFY
    res.hSubject = GetID()
    packet.SetPacketLen(len(sGU_CHAR_CHARGE_CANCELED_NFY))
    Broadcast(packet)

    SendCharStateStanding()



#--------------------------------------------------------------------------------------//
#		START INCREASING RP
#--------------------------------------------------------------------------------------//
def StartIncreaseRP(self) -> None:
    m_bDecreaseRpFlag = False

    CNtlPacket packet(len(sGU_AVATAR_RP_INCREASE_START_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_AVATAR_RP_INCREASE_START_NFY
    packet.SetPacketLen(len(sGU_AVATAR_RP_INCREASE_START_NFY))
    g_pApp.Send(GetClientSessionID(), packet)
#--------------------------------------------------------------------------------------//
#		STOP INCREASING RP
#--------------------------------------------------------------------------------------//
def StopIncreaseRP(self) -> None:
    m_bDecreaseRpFlag = False
    m_dwStartRpDecreaseTickCount = NTL_CHAR_RP_REGEN_WAIT_TIME

    CNtlPacket packet(len(sGU_AVATAR_RP_INCREASE_STOP_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_AVATAR_RP_INCREASE_STOP_NFY
    packet.SetPacketLen(len(sGU_AVATAR_RP_INCREASE_STOP_NFY))
    g_pApp.Send(GetClientSessionID(), packet)

def DecreaseRPTickProcess(self, dwTickCount) -> None:
    if m_bDecreaseRpFlag == False:
        if IsFainting() == False and GetCombatMode() == False and GetCharStateID() != CHARSTATE_CHARGING:
            m_dwStartRpDecreaseTickCount = UnsignedSafeDecrease<DWORD>(m_dwStartRpDecreaseTickCount, dwTickCount)
            if m_dwStartRpDecreaseTickCount == 0:
                m_fRpDecreaseTickCount = 0.0
                m_bDecreaseRpFlag = True
                m_fRpCurrentValue = GetCurRP()
                m_fRPChargingTime = m_fRpCurrentValue / (GetCharAtt().GetRPDimimutionRate() / 4.0)

                CNtlPacket packet(len(sGU_AVATAR_RP_DECREASE_START_NFY))
                res = packet.GetPacketData()
                res.wOpCode = GU_AVATAR_RP_DECREASE_START_NFY
                packet.SetPacketLen(len(sGU_AVATAR_RP_DECREASE_START_NFY))
                g_pApp.Send(GetClientSessionID(), packet)

        return


    if IsFainting() == False and GetCombatMode() == False and GetCharStateID() != CHARSTATE_CHARGING:
        if GetCurRP() > 0 or GetCurRPBall() > 0:
            fDestValue = 0.0

            m_fRpDecreaseTickCount += dwTickCount / 1000.0

            if m_fRpDecreaseTickCount >= m_fRPChargingTime:
                m_fRpDecreaseTickCount = m_fRPChargingTime

            fValue = m_fRpDecreaseTickCount / m_fRPChargingTime
            if fValue > 1.0 or m_fRPChargingTime == 0.0:
                fValue = fDestValue
            elif fValue < 0.0:
                fValue = m_fRpCurrentValue
            else:
                fValue = fValue * fDestValue + (1 - fValue) * m_fRpCurrentValue

            #NTL_PRINT(PRINT_APP, "fValue %f m_fRpCurrentValue %f m_fRpDecreaseTickCount %f m_fRPChargingTime %f, GetCharAtt()->GetLastRPDimimutionRate() %u", fValue, m_fRpCurrentValue, m_fRpDecreaseTickCount, m_fRPChargingTime, GetCharAtt()->GetLastRPDimimutionRate());

            if fValue <= 0:
                m_fRpDecreaseTickCount = 0.0
                m_fRPChargingTime = GetCharAtt().GetMaxRP() / (GetCharAtt().GetRPDimimutionRate() / 4.0)

                if GetCurRPBall() > 0:
                    UpdateRpBall(1, False, True)
                    SetCurRP(GetCharAtt().GetMaxRP())
                    m_fRpCurrentValue = GetCharAtt().GetMaxRP()

                    return

            SetCurRP(fValue)
    else:
        StopIncreaseRP()


#--------------------------------------------------------------------------------------//
#		UPDATE SKILL POINTS
#--------------------------------------------------------------------------------------//
def UpdateCharSP(self, dwSkillPoints) -> None:
    SetSkillPoints(dwSkillPoints)

    CNtlPacket packet(len(sGU_UPDATE_CHAR_SP))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_SP
    res.dwSpPoint = dwSkillPoints
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_SP))
    g_pApp.Send(GetClientSessionID(), packet)
#--------------------------------------------------------------------------------------//
#		UPDATE ADULT
#--------------------------------------------------------------------------------------//
def UpdateAdult(self, bSetAdult) -> None:
    app = g_pApp

    player_data.bIsAdult = bSetAdult

    CNtlPacket packetQry(len(sGQ_SWITCH_CHILD_ADULT))
    resQry = packetQry.GetPacketData()
    resQry.wOpCode = GQ_SWITCH_CHILD_ADULT
    resQry.charId = GetCharID()
    resQry.hSubject = GetID()
    resQry.bIsAdult = bSetAdult
    packetQry.SetPacketLen(len(sGQ_SWITCH_CHILD_ADULT))
    app.SendTo(app.GetQueryServerSession(), packetQry)

    CNtlPacket packet(len(sGU_CHILD_ADULT_SWITCHED_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHILD_ADULT_SWITCHED_NFY
    res.bIsAdult = bSetAdult
    res.hSubject = GetID()
    packet.SetPacketLen(len(sGU_CHILD_ADULT_SWITCHED_NFY))
    Broadcast(packet)
#--------------------------------------------------------------------------------------//
#		UPDATE CLASS
#--------------------------------------------------------------------------------------//
def UpdateClass(self, byClass) -> None:
    pcdata = g_pTableContainer.GetPcTable().GetPcTbldat(GetTbldat().byRace, byClass, GetTbldat().byGender)
    if pcdata:
        app = g_pApp

        m_pTbldat = pcdata

        CNtlPacket packetQry(len(sGQ_CHAR_CONVERT_CLASS_REQ))
        resQry = packetQry.GetPacketData()
        resQry.wOpCode = GQ_CHAR_CONVERT_CLASS_REQ
        resQry.charId = GetCharID()
        resQry.handle = GetID()
        resQry.byClass = byClass
        packetQry.SetPacketLen(len(sGQ_CHAR_CONVERT_CLASS_REQ))
        app.SendTo(app.GetQueryServerSession(), packetQry)

        CNtlPacket packet(len(sGU_CHAR_CONVERT_CLASS))
        res = packet.GetPacketData()
        res.wOpCode = GU_CHAR_CONVERT_CLASS
        res.byClass = byClass
        res.hTarget = GetID()
        packet.SetPacketLen(len(sGU_CHAR_CONVERT_CLASS))
        Broadcast(packet)

#--------------------------------------------------------------------------------------//
#		ADD EXP
#--------------------------------------------------------------------------------------//
def UpdateExp(self, Exp, bIsMonsterKill) -> None:
    app = NtlSfxGetApp()

    if GetLevel() >= app.GetPlayerMaxLevel():
        return  #dont give exp if pc already max level

    bonusexp = 0

    if bIsMonsterKill == True:
        bonusexp = DWORD(Exp * GetCharAtt().GetExpBoost() / 100.)

        bonusexp += DWORD(Exp * g_pExpEvent.GetExpBonus() / 100.)

    #printf("bonusexp %d Exp %d\n", bonusexp, Exp);

    if (GetExp() + Exp + bonusexp) > GetMaxExp():
        newexp = (GetExp() + Exp + bonusexp) - GetMaxExp()  #exp needed until level up

        self.LevelUp(newexp)
        self.SetExp(newexp)

        # Set EXP
        CNtlPacket packet(len(sGU_UPDATE_CHAR_EXP))
        res = packet.GetPacketData()
        res.handle = self.GetID()
        res.wOpCode = GU_UPDATE_CHAR_EXP
        res.dwCurExp = newexp
        res.dwAcquisitionExp = Exp
        res.dwIncreasedExp = Exp + bonusexp
        res.dwBonusExp = bonusexp
        packet.SetPacketLen(len(sGU_UPDATE_CHAR_EXP))
        g_pApp.Send(GetClientSessionID(), packet)

    else:
        # Player didnt lvl up so gain exp
        CNtlPacket packet(len(sGU_UPDATE_CHAR_EXP))
        res = packet.GetPacketData()
        res.handle = self.GetID()
        res.wOpCode = GU_UPDATE_CHAR_EXP
        res.dwCurExp = self.GetExp() + Exp + bonusexp
        res.dwAcquisitionExp = Exp
        res.dwIncreasedExp = Exp + bonusexp
        res.dwBonusExp = bonusexp
        packet.SetPacketLen(len(sGU_UPDATE_CHAR_EXP))
        g_pApp.Send(GetClientSessionID(), packet)

        self.SetExp(res.dwCurExp)
#--------------------------------------------------------------------------------------//
#		LEVEL UP
#--------------------------------------------------------------------------------------//
def LevelUp(self, dwNewExp, byLv=1*/) -> None:
    app = NtlSfxGetApp()
    curlv = GetLevel()

    ExpData = g_pTableContainer.GetExpTable().FindData(curlv + byLv)
    if ExpData:
        CNtlPacket packet(len(sGU_UPDATE_CHAR_LEVEL))
        res = packet.GetPacketData()
        res.byCurLevel = curlv + byLv
        res.byPrevLevel = curlv
        res.dwMaxExpInThisLevel = ExpData.dwNeed_Exp
        res.handle = GetID()
        res.wOpCode = GU_UPDATE_CHAR_LEVEL
        packet.SetPacketLen(len(sGU_UPDATE_CHAR_LEVEL))
        Broadcast(packet)

        PlayMascotEmotion(MASCOT_EMOTION_HOORAY)

        player_data.dwMaxExpInThisLevel = ExpData.dwNeed_Exp

        getsp = Dbo_GetLevelUpGainSP(curlv + byLv, (curlv + byLv) - curlv)
        UpdateCharSP(GetSkillPoints() + getsp)
        SetLevel(curlv + byLv)

        # CALCULATE NEW ATTRIBUTE
        GetCharAtt().CalculateAll()

        # Update max RP Ball
        UpdateMaxRpBalls()

        #send to chat server
        app.GetChatServerSession().SendUpdatePcLevel(self)

        #send to query server

        CNtlPacket packetQry(len(sGQ_PC_UPDATE_LEVEL_REQ))
        resQry = packetQry.GetPacketData()
        resQry.wOpCode = GQ_PC_UPDATE_LEVEL_REQ
        resQry.handle = GetID()
        resQry.charId = GetCharID()
        resQry.dwEXP = dwNewExp
        resQry.byLevel = curlv + byLv
        resQry.dwSP = GetSkillPoints()
        packetQry.SetPacketLen(len(sGQ_PC_UPDATE_LEVEL_REQ))
        app.SendTo(app.GetQueryServerSession(), packetQry)


        # SET LP/EP TO FULL
        UpdateCurLpEp(GetMaxLP(), GetMaxEP(), True, False)

        #update party
        if self.GetPartyID() != INVALID_PARTYID and self.GetParty():
            self.GetParty().UpdateMemberLevel(self)
    else:
        ERR_LOG(LOG_SYSTEM, "Couldnt find exp table for level %u player %u\n", curlv + byLv, GetCharID())


#--------------------------------------------------------------------------------------//
#		CREATE SKILL MANAGER
#--------------------------------------------------------------------------------------//
def CreateSkillManager(self) -> "CSkillManager":
    pManager = CSkillManagerPc

    if not pManager.Create(self, NTL_MAX_PC_HAVE_SKILL):
        ERR_LOG(LOG_SYSTEM, "StateManager Create Fail")
        SAFE_DELETE(pManager)
        return None

    return pManager

#--------------------------------------------------------------------------------------//
#		CREATE BUFF MANAGER
#--------------------------------------------------------------------------------------//
def CreateBuffManager(self) -> "CBuffManager":
    pManager = CBuffManagerPc

    if not pManager.Create(self):
        ERR_LOG(LOG_SYSTEM, "BuffManager Create Fail")
        return None

    return pManager

#--------------------------------------------------------------------------------------//
#		CREATE CHAR ATTRIBUTE MANAGER
#--------------------------------------------------------------------------------------//
def CreateCharAttManager(self) -> "CCharacterAtt":
    pManager = CCharacterAttPC

    if not pManager.Create(self):
        ERR_LOG(LOG_SYSTEM, "CCharacterAtt Create Fail")
        return None

    return pManager


#--------------------------------------------------------------------------------------//
#		UPDATE LP
#--------------------------------------------------------------------------------------//
def UpdateCurLP(self, lpDiff, bIncrease, bAutoRecover, rLpTraceData) -> "bool":
    if CCharacter.UpdateCurLP(lpDiff, bIncrease, bAutoRecover):
        if GetPartyID() != INVALID_PARTYID:
            GetParty().SetMemberLP(self)

        return True

    return False

#--------------------------------------------------------------------------------------//
#		UPDATE EP
#--------------------------------------------------------------------------------------//
def UpdateCurEP(self, wEpDiff, bIncrease, bAutoRecover) -> "bool":
    if CCharacter.UpdateCurEP(wEpDiff, bIncrease, bAutoRecover):
        #update party
        if GetPartyID() != INVALID_PARTYID:
            GetParty().SetMemberEP(self)

        return True

    return False

#--------------------------------------------------------------------------------------//
#		UPDATE EP & LP
#--------------------------------------------------------------------------------------//
def UpdateCurLpEp(self, nLpDiff, wEpDiff, bIncrease, bAutoRecover) -> "bool":
    if CCharacter.UpdateCurLpEp(nLpDiff, wEpDiff, bIncrease, bAutoRecover):
        #update party
        if GetPartyID() != INVALID_PARTYID and GetParty():
            GetParty().SetMemberLpEp(self)


        return True

    return False

#--------------------------------------------------------------------------------------//
#		UPDATE RP
#--------------------------------------------------------------------------------------//
def UpdateCurRP(self, wRpDiff, bIncrease, bHitCharge) -> "bool":
    if CCharacterObject.UpdateCurRP(wRpDiff, bIncrease, bHitCharge):
        if bIncrease:  #check if we receive rp while rp is decreasing. This is required to stop the decreasing.
            m_bDecreaseRpFlag = False
            m_dwStartRpDecreaseTickCount = NTL_CHAR_RP_REGEN_WAIT_TIME

        CNtlPacket packet(len(sGU_UPDATE_CHAR_RP))
        res = packet.GetPacketData()
        res.wOpCode = GU_UPDATE_CHAR_RP
        res.bHitDelay = bHitCharge
        res.wCurRP = GetCurRP()
        res.wMaxRP = GetCharAtt().GetMaxRP()
        SendPacket(packet)

        return True

    return False

#--------------------------------------------------------------------------------------//
#		UPDATE AP
#--------------------------------------------------------------------------------------//
def UpdateCurAP(self, apDiff, bIncrease) -> "bool":
    if CCharacterObject.UpdateCurAP(apDiff, bIncrease):
        CNtlPacket packet(len(sGU_UPDATE_CHAR_AP))
        res = packet.GetPacketData()
        res.wOpCode = GU_UPDATE_CHAR_AP
        res.handle = GetID()
        res.curAP = GetCurAP()
        res.maxAP = GetCharAtt().GetMaxAP()
        packet.SetPacketLen(len(sGU_UPDATE_CHAR_AP))
        SendPacket(packet)

        return True

    return False

#--------------------------------------------------------------------------------------//
#		UPDATE RP BALL
#--------------------------------------------------------------------------------------//
def UpdateRpBall(self, byDiff, bIncrease, bDropByTime) -> "bool":
    if CCharacterObject.UpdateRpBall(byDiff, bIncrease, bDropByTime):
        CNtlPacket packet(len(sGU_UPDATE_CHAR_RP_BALL))
        res = packet.GetPacketData()
        res.wOpCode = GU_UPDATE_CHAR_RP_BALL
        res.byCurRPBall = GetCurRPBall()
        res.bDropByTime = bDropByTime
        g_pApp.Send(GetClientSessionID(), packet)

        return True

    return False


#--------------------------------------------------------------------------------------//
#		UPDATE EXP AND LEVEL
#--------------------------------------------------------------------------------------//
def SetHoiPoiMixExpAndLevel(self, exp) -> None:
    if GetHoiPoiMixLv() >= DBO_HOIPOIMIX_MIX_LEVEL_MAX:  #check if already max level
        return

    mixExp = g_pTableContainer.GetItemMixExpTable().FindData(GetHoiPoiMixLv())
    if mixExp:
        curlevel = GetHoiPoiMixLv()
        curexp = UnsignedSafeIncrease<DWORD>(GetHoiPoiMixExp(), exp)

        if curexp >= mixExp.dwNeedEXP:
            if g_pTableContainer.GetItemMixExpTable().FindData(curlevel + 1):  #check if next level exist
                curlevel += 1

                player_data.sMixData.byLevel = curlevel  #set cur level

                curexp -= mixExp.dwNeedEXP
            else:
                curexp = 0

        SetHoiPoiMixExp(curexp)


#--------------------------------------------------------------------------------------//
#		CREATE PRIVATE SHOP
#--------------------------------------------------------------------------------------//
def CreatePrivateShop(self) -> None:
    app = g_pApp

    wResultCode = GAME_SUCCESS

    if app.GetGsChannel() == DOJO_CHANNEL_INDEX:
        wResultCode = GAME_FAIL
    elif GetCurWorld() == None:
        wResultCode = GAME_WORLD_NOT_EXIST
    elif GetCurWorld().GetTbldat().bDynamic:
        wResultCode = GAME_FAIL
    elif GetDragonballScrambleBallFlag() > 0 or (GetDragonballScramble() and app.GetGsChannel() == 0):
        wResultCode = GAME_FAIL
    elif GetCharStateID() != CHARSTATE_STANDING or GetAirState() == AIR_STATE_ON or GetCombatMode() or GetAspectStateId() != ASPECTSTATE_INVALID:  #Only allow open shop while standing
        wResultCode = GAME_CHAR_IS_WRONG_STATE
    elif GetPrivateShop() or GetVisitPrivateShop():
        wResultCode = GAME_PRIVATESHOP_PRIVATESHOP_ANOTHER_PRIVATESHOP
    elif GetNaviEngine().IsBasicAttributeSet(GetCurWorld().GetNaviInstanceHandle(), GetCurLoc().x, GetCurLoc().z, DBO_WORLD_ATTR_BASIC_FORBID_PC_SHOP):
        wResultCode = GAME_PRIVATESHOP_PRIVATESHOP_NOT_CREATE_PLACE
    elif GetFacingHandle() != INVALID_HOBJECT:
        wResultCode = GAME_FAIL
    elif GetNpcShopHandle() != INVALID_HOBJECT:
        wResultCode = GAME_FAIL

    if wResultCode == GAME_SUCCESS:
        m_pkShop = g_pPShopManager.CreatePrivateShop(self)

        if m_pkShop:
            CNtlPacket packet(len(sGU_PRIVATESHOP_CREATE_RES))
            res = packet.GetPacketData()
            res.wOpCode = GU_PRIVATESHOP_CREATE_RES
            res.wResultCode = GAME_SUCCESS
            res.sPrivateShopData.hOwner = GetID()
            res.sPrivateShopData.sSummaryPrivateShopData.byShopState = PRIVATESHOP_STATE_NULL
            res.sPrivateShopData.sSummaryPrivateShopData.bIsOwnerEmpty = True
            packet.SetPacketLen(len(sGU_PRIVATESHOP_CREATE_RES))
            g_pApp.Send(GetClientSessionID(), packet)

            CNtlPacket packet2(len(sGU_PRIVATESHOP_CREATE_NFY))
            res2 = packet2.GetPacketData()
            res2.wOpCode = GU_PRIVATESHOP_CREATE_NFY
            res2.hOwner = GetID()
            res2.sSummaryPrivateShopData.byShopState = PRIVATESHOP_STATE_NULL
            res2.sSummaryPrivateShopData.bIsOwnerEmpty = True
            packet2.SetPacketLen(len(sGU_PRIVATESHOP_CREATE_NFY))
            Broadcast(packet2, self)

            SendCharStatePrivateShop(False, PRIVATESHOP_STATE_NULL, NTL_W(""))

            return
        else:
            wResultCode = GAME_FAIL

    CNtlPacket packet(len(sGU_PRIVATESHOP_CREATE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PRIVATESHOP_CREATE_RES
    res.wResultCode = wResultCode
    packet.SetPacketLen(len(sGU_PRIVATESHOP_CREATE_RES))
    g_pApp.Send(GetClientSessionID(), packet)
#--------------------------------------------------------------------------------------//
#		CLOSE PRIVATE SHOP
#--------------------------------------------------------------------------------------//
def ClosePrivateShop(self) -> None:
    if GetPrivateShop() and g_pPShopManager.DestroyPrivateShop(self):
        m_pkShop = None

        CNtlPacket packet(len(sGU_PRIVATESHOP_EXIT_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_PRIVATESHOP_EXIT_RES
        res.wResultCode = GAME_SUCCESS
        packet.SetPacketLen(len(sGU_PRIVATESHOP_EXIT_RES))
        SendPacket(packet)

        SendCharStateStanding()
    else:
        CNtlPacket packet(len(sGU_PRIVATESHOP_EXIT_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_PRIVATESHOP_EXIT_RES
        res.wResultCode = GAME_FAIL
        packet.SetPacketLen(len(sGU_PRIVATESHOP_EXIT_RES))
        SendPacket(packet)

def AddWarFogFlag(self, ContentTblidx) -> "bool":
    curWarFlag = self.GetWarFogFlag()
    flagMgr: "CNtlBitFlagManager" = None

    flagMgr.Create(curWarFlag, NTL_MAX_COUNT_WAR_FOG)

    if flagMgr.Set(ContentTblidx) == False:
        ERR_LOG(LOG_USER, "AddWarFogFlag: Unable to set ContentTblidx %d.", ContentTblidx)
        return False

    SetWarFogFlag(flagMgr.GetRawData())

    return True

def CheckWarFog(self, ContentTblidx) -> "bool":
    flagMgr: "CNtlBitFlagManager" = None
    flagMgr.Create(warFogFlag, NTL_MAX_COUNT_WAR_FOG)

    return flagMgr.IsSet(ContentTblidx)

#/////////////////
# clear mails
def ClearMails(self) -> None:
    for d in :map<MAILID, sMAIL_NEW_PROFILE*>.iterator it = m_map_MailInfo.begin(); it != m_map_MailInfo.end(); it += 1:
        pInfo = it.second
        SAFE_DELETE(pInfo)

    m_map_MailInfo.clear()


def AddMail(self, mail) -> "bool":
    if mail == None:
        return False

    dict.iterator it = m_map_MailInfo.find(mail.mailID)
    if m_map_MailInfo.end() != it:
        return False

    newmail = sMAIL_NEW_PROFILE
    memcpy(newmail, mail, len(sMAIL_NEW_PROFILE))

    m_map_MailInfo.insert(std.make_pair(newmail.mailID, newmail))
    return True


def GetMail(self, mailId) -> "sMAIL_NEW_PROFILE":
    dict.iterator it = m_map_MailInfo.find(mailId)
    if m_map_MailInfo.end() == it:
        return None

    return it.second


def DeleteMail(self, mailId) -> None:
    dict.iterator it = m_map_MailInfo.find(mailId)
    if m_map_MailInfo.end() == it:
        return

    mail = it.second

    m_map_MailInfo.erase(it)
    del mail


def ReloadMailsStatistic(self, bCheckTime=True*/) -> None:
    app = g_pApp

    if bCheckTime:
        if app.GetCurTickCount() < m_dwLastMailReloadStatistic:
            return

    m_dwLastMailReloadStatistic = app.GetCurTickCount() + 60000

    CNtlPacket pQry(len(sGQ_MAIL_RELOAD_REQ))
    qRes = pQry.GetPacketData()
    qRes.wOpCode = GQ_MAIL_RELOAD_REQ
    qRes.handle = GetID()
    qRes.hObject = INVALID_HOBJECT
    qRes.charID = GetCharID()
    qRes.bIsSchedule = True
    pQry.SetPacketLen(len(sGQ_MAIL_RELOAD_REQ))
    app.SendTo(app.GetQueryServerSession(), pQry)

def ManualReloadMails(self, hObject) -> None:
    app = g_pApp

    if app.GetCurTickCount() >= m_dwLastMailReload:
        m_dwLastMailReload = app.GetCurTickCount() + 60000

        CNtlPacket pQry(len(sGQ_MAIL_RELOAD_REQ))
        qRes = pQry.GetPacketData()
        qRes.wOpCode = GQ_MAIL_RELOAD_REQ
        qRes.handle = GetID()
        qRes.hObject = hObject
        qRes.charID = GetCharID()
        qRes.bIsSchedule = False
        pQry.SetPacketLen(len(sGQ_MAIL_RELOAD_REQ))
        app.SendTo(app.GetQueryServerSession(), pQry)
    else:
        CNtlPacket packet2(len(sGU_MAIL_RELOAD_RES))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_MAIL_RELOAD_RES
        res2.hObject = hObject
        res2.wResultCode = GAME_FAIL
        packet2.SetPacketLen(len(sGU_MAIL_RELOAD_RES))
        g_pApp.Send(GetClientSessionID(), packet2)


def LoadMails(self, hObject) -> None:
    app = g_pApp

    if app.GetCurTickCount() >= m_dwLastMailLoad:
        m_dwLastMailLoad = app.GetCurTickCount() + 60000

        CNtlPacket pQry(len(sGQ_MAIL_START_REQ))
        qRes = pQry.GetPacketData()
        qRes.wOpCode = GQ_MAIL_START_REQ
        qRes.handle = GetID()
        qRes.hObject = hObject
        qRes.charID = GetCharID()
        pQry.SetPacketLen(len(sGQ_MAIL_START_REQ))
        app.SendTo(app.GetQueryServerSession(), pQry)
    else:
        CNtlPacket packet2(len(sGU_MAIL_START_RES))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_MAIL_START_RES
        res2.hObject = hObject
        res2.bIsAway = IsMailAway()
        res2.wResultCode = GAME_SUCCESS
        packet2.SetPacketLen(len(sGU_MAIL_START_RES))
        app.Send(GetClientSessionID(), packet2)


#--------------------------------------------------------------------------------------//
#		INSERT MASCOT
#--------------------------------------------------------------------------------------//
def InsertMascot(self, mascot) -> None:
    if mascot == None:
        ERR_LOG(LOG_USER, "Mascot data is NULL. Player %u", GetCharID())
        return

    m_mapMascotData.insert(std.make_pair(mascot.GetMascotData().byIndex, mascot))
#--------------------------------------------------------------------------------------//
#		REGISTER MASCOT
#--------------------------------------------------------------------------------------//
def RegisterMascot(self, mascotTblidx) -> "bool":
    if m_mapMascotData.size() >= GMT_MAX_PC_HAVE_MASCOT:
        return False

    i = 0

    dict.iterator it = m_mapMascotData.begin()
    while it != m_mapMascotData.end():
        if it.first == i:
            i += 1
        else:
            break

        it += 1


    mascotTbldat = g_pTableContainer.GetMascotStatusTable().FindData(mascotTblidx)
    if mascotTbldat:
        app = g_pApp

        dwVP = 100 + (RandomRange(mascotTbldat.wVpUpMin, mascotTbldat.wVpUpMax) * (mascotTbldat.byRank - 1))

        CNtlPacket packetQry(len(sGQ_MASCOT_REGISTER_REQ))
        resQry = packetQry.GetPacketData()
        resQry.wOpCode = GQ_MASCOT_REGISTER_REQ
        resQry.charId = GetCharID()
        resQry.slotId = i
        resQry.tblidx = mascotTblidx
        resQry.byRank = mascotTbldat.byRank
        resQry.dwVP = dwVP
        packetQry.SetPacketLen(len(sGQ_MASCOT_REGISTER_REQ))
        app.SendTo(app.GetQueryServerSession(), packetQry)


        mascot = CItemPet

        mascotdata: "sMASCOT_DATA_EX" = None
        mascotdata.tblidx = mascotTblidx
        mascotdata.itemTblidx = mascotTblidx
        mascotdata.byIndex = i
        mascotdata.dwCurVP = dwVP
        mascotdata.dwMaxVP = dwVP
        mascotdata.dwCurExp = 0
        mascotdata.byItemRank = mascotTbldat.byRank
        mascotdata.skillTblidx[0] = INVALID_TBLIDX
        mascotdata.skillTblidx[1] = INVALID_TBLIDX
        mascotdata.skillTblidx[2] = INVALID_TBLIDX
        mascotdata.skillTblidx[3] = INVALID_TBLIDX

        mascot.SetPetData(mascotTbldat, self, mascotdata)

        InsertMascot(mascot)

        CNtlPacket packet(len(sGU_MASCOT_REGISTER_EX_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_MASCOT_REGISTER_EX_NFY
        memcpy(res.mascotdata, mascotdata, len(sMASCOT_DATA_EX))
        packet.SetPacketLen(len(sGU_MASCOT_REGISTER_EX_NFY))
        app.Send(GetClientSessionID(), packet)
    else:
        return False

    return True
#--------------------------------------------------------------------------------------//
#		RESTORE SEALED MASCOT
#--------------------------------------------------------------------------------------//
def RestoreSealedMascot(self, rData) -> "bool":
    if m_mapMascotData.size() >= GMT_MAX_PC_HAVE_MASCOT:
        return False

    mascotTbldat = g_pTableContainer.GetMascotStatusTable().FindData(rData.tblidx)
    if mascotTbldat == None:
        return False

    # first free slot, like a new mascot
    i = 0
    for d in :map<SLOTID, CItemPet*>.iterator it = m_mapMascotData.begin(); it != m_mapMascotData.end() and it.first == i; it += 1:
        i += 1

    rData.byIndex = i

    mascot = CItemPet
    mascot.SetPetData(mascotTbldat, self, rData)

    InsertMascot(mascot)

    return True
#--------------------------------------------------------------------------------------//
#		DELETE MASCOT
#--------------------------------------------------------------------------------------//
def DeleteMascot(self, byIndex) -> None:
    dict.iterator it = m_mapMascotData.find(byIndex)
    if it != m_mapMascotData.end():
        mascot = it.second

        resultcode = GAME_SUCCESS

        #Check if pet is summoned
        if GetCurrentMascot() and GetCurrentMascot().GetMascotData() and GetCurrentMascot().GetMascotData().byIndex == byIndex:
            resultcode = SUMMONING_MASCOT_CANT_DELETE

        app = g_pApp

        CNtlPacket packet(len(sGU_MASCOT_DELETE_EX_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_MASCOT_DELETE_EX_RES
        res.wResultCode = resultcode
        res.byIndex = byIndex
        packet.SetPacketLen(len(sGU_MASCOT_DELETE_EX_RES))
        app.Send(GetClientSessionID(), packet)

        if resultcode == GAME_SUCCESS:
            m_mapMascotData.erase(it)

            CNtlPacket packetQry(len(sGQ_MASCOT_DELETE_REQ))
            resQry = packetQry.GetPacketData()
            resQry.wOpCode = GQ_MASCOT_DELETE_REQ
            resQry.charId = GetCharID()
            resQry.slotId = byIndex
            packetQry.SetPacketLen(len(sGQ_MASCOT_DELETE_REQ))
            app.SendTo(app.GetQueryServerSession(), packetQry)

            SAFE_DELETE(mascot)
    else:
        CNtlPacket packet(len(sGU_MASCOT_DELETE_EX_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_MASCOT_DELETE_EX_RES
        res.wResultCode = MASCOT_NOT_EXIST
        packet.SetPacketLen(len(sGU_MASCOT_DELETE_EX_RES))
        g_pApp.Send(GetClientSessionID(), packet)
def OnlyDeleteMascot(self, byIndex) -> "bool":
    dict.iterator it = m_mapMascotData.find(byIndex)
    if it != m_mapMascotData.end():
        mascot = it.second

        m_mapMascotData.erase(it)

        SAFE_DELETE(mascot)

        return True

    return False
#--------------------------------------------------------------------------------------//
#		FUSION MASCOT (lvl up)
#--------------------------------------------------------------------------------------//
def FusionMascot(self, byItemPlace, byItemPos, byMascotLevelUpSlot, byMascotOfferingSlot) -> None:
    app = g_pApp

    resultcode = GAME_SUCCESS

    nPercent = 70
    itemId = INVALID_ITEMID

    item = None
    mainMascot = None
    offeringMascot = None

    mainMascot = GetMascot(byMascotLevelUpSlot)
    offeringMascot = GetMascot(byMascotOfferingSlot)

    if GetCurrentMascot():  # not allowed to have summoned pet while fusion
        resultcode = MASCOT_FAIL
    elif mainMascot == None or offeringMascot == None:  # check if main mascot exist
        resultcode = MASCOT_NOT_EXIST
    elif mainMascot.GetExp() < mainMascot.GetNeedExp():  # check mascot exp
        resultcode = MASCOT_FAIL
    elif mainMascot.CanLevelUp() == False:  # check if already max level
        resultcode = MASCOT_FAIL
    elif IsInvenContainer(byItemPlace):  # if no item is used game will send 0xFF and 0xFF for byItemPlace and byItemPos
        item = GetPlayerItemContainer().GetItem(byItemPlace, byItemPos)
        if item and item.GetTbldat().byItem_Type == ITEM_TYPE_EVENT_MASCOT_LEVELUP and item.GetCount() > 0:
            nPercent = 100
        else:
            resultcode = MASCOT_ITEM_INVALID

    CNtlPacket packet(len(sGU_MASCOT_FUSION_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_MASCOT_FUSION_RES
    res.wResultCode = resultcode
    res.bIsSuccess = Dbo_CheckProbability(nPercent)
    res.byMascotIndex = byMascotLevelUpSlot
    res.byOfferingMascotIndex = byMascotOfferingSlot
    res.byItemPlace = byItemPlace
    res.byItemPos = byItemPos

    if resultcode == GAME_SUCCESS:
        # remove offering pet
        m_mapMascotData.erase(byMascotOfferingSlot)
        SAFE_DELETE(offeringMascot)

        if item:
            res.byItemCount = item.GetCount() - 1
            itemId = item.GetItemID()
            item.SetCount(res.byItemCount, False, False)

        if res.bIsSuccess:
            mainMascot.LevelUp()

            res.byNewRank = mainMascot.GetTbldat().byRank
            res.dwMaxVP = mainMascot.GetMaxVP()
            res.nextMascotTblidx = mainMascot.GetTblidx()

        # Send packet to query server
        CNtlPacket packetQry(len(sGQ_MASCOT_FUSION_REQ))
        resQry = packetQry.GetPacketData()
        resQry.wOpCode = GQ_MASCOT_FUSION_REQ
        resQry.handle = GetID()
        resQry.charId = GetCharID()
        resQry.byNewRank = res.byNewRank
        resQry.bIsSuccess = res.bIsSuccess
        resQry.dwMaxVP = res.dwMaxVP
        resQry.nextMascotTblidx = res.nextMascotTblidx
        resQry.byMascotIndex = res.byMascotIndex
        resQry.byOfferingMascotIndex = res.byOfferingMascotIndex
        resQry.byItemPlace = res.byItemPlace
        resQry.byItemPos = res.byItemPos
        resQry.byItemCount = res.byItemCount
        resQry.itemId = itemId
        packetQry.SetPacketLen(len(sGQ_MASCOT_FUSION_REQ))
        app.SendTo(app.GetQueryServerSession(), packetQry)

    #send packet to client
    packet.SetPacketLen(len(sGU_MASCOT_FUSION_RES))
    g_pApp.Send(GetClientSessionID(), packet)

def CanOpenRemoteBank(self) -> "bool":
    if m_bRemoteBankSkillUsed:
        m_bRemoteBankSkillUsed = False
        return True

    return False

# tw: the client plays whatever emotion the server sends for the owner's summoned mascot
def PlayMascotEmotion(self, byEmotion) -> None:
    if m_Mascot == None or GetMascotTblidx() == INVALID_TBLIDX:
        return

    CNtlPacket packet(len(sGU_MASCOT_EMOTION_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_MASCOT_EMOTION_NFY
    res.handle = GetID()
    res.tblidx = GetMascotTblidx()
    res.byEmotionType = byEmotion
    packet.SetPacketLen(len(sGU_MASCOT_EMOTION_NFY))
    Broadcast(packet)

def GetSummonPet(self) -> "CSummonPet":
    return g_pObjectManager.GetSummonPet(GetCurrentPetId())

def FindMascot(self, mascotIdx) -> "CItemPet":
    for d in :map<SLOTID, CItemPet*>.iterator it = m_mapMascotData.begin(); it != m_mapMascotData.end(); it += 1:
        pPet = it.second
        if pPet.GetTblidx() == mascotIdx:
            return pPet

    return None

#--------------------------------------------------------------------------------------//
#		GET MASCOT DATA
#--------------------------------------------------------------------------------------//
def GetMascot(self, byIndex) -> "CItemPet":
    dict.iterator it = m_mapMascotData.find(byIndex)
    if it != m_mapMascotData.end():
        return it.second

    return None

#--------------------------------------------------------------------------------------//
#		SEND BATTLE COMBATING STATUS
#--------------------------------------------------------------------------------------//
def UpdateBattleCombatMode(self, status) -> None:
    if GetCombatMode() == True and status == True:  #if we restart the combat mode
        m_dwCombatModeTickCount = NTL_BATTLE_COMBAT_DISABLE
    elif GetCombatMode() != status:
        if status == False:
            #do not allow player get out of combat while having negative condition
            if GetStateManager().IsCharCondition(CHARCOND_TAUNT) or GetStateManager().IsCharCondition(CHARCOND_CONFUSED) or GetStateManager().IsCharCondition(CHARCOND_TERROR) or GetStateManager().IsCharCondition(CHARCOND_TAIYOU_KEN) or GetStateManager().IsCharCondition(CHARCOND_BATTLE_INABILITY) or GetStateManager().IsCharCondition(CHARCOND_SKILL_INABILITY) or GetStateManager().IsCharCondition(CHARCOND_RABIES) or GetStateManager().IsCharCondition(CHARCOND_DRUNK):
                m_dwCombatModeTickCount = NTL_BATTLE_COMBAT_DISABLE
                return

            #do not allow player get out of combat while having negative state
            if (GetCharStateID() >= CHARSTATE_SLIDING and GetCharStateID() <= CHARSTATE_KEEPING_EFFECT) or GetCharStateID() == CHARSTATE_STUNNED or (GetCharStateID() >= CHARSTATE_PARALYZED and GetCharStateID() <= CHARSTATE_SANDBAG):
                m_dwCombatModeTickCount = NTL_BATTLE_COMBAT_DISABLE
                return

            ClearCrowdControlReduction()
        else:
            m_dwCombatModeTickCount = NTL_BATTLE_COMBAT_DISABLE

        SetCombatMode(status)

        CNtlPacket packet(len(sGU_CHAR_IS_BATTLECOMBATING))
        res = packet.GetPacketData()
        res.wOpCode = GU_CHAR_IS_BATTLECOMBATING
        res.bIsBattle = status
        packet.SetPacketLen(len(sGU_CHAR_IS_BATTLECOMBATING))
        g_pApp.Send(GetClientSessionID(), packet)

def LeaveRankBattleQueue(self) -> None:
    if m_RankBattleRoomTblidx == INVALID_TBLIDX:
        return

    CNtlPacket packet(len(sGU_RANKBATTLE_LEAVE_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_RANKBATTLE_LEAVE_NFY
    packet.SetPacketLen(len(sGU_RANKBATTLE_LEAVE_NFY))
    SendPacket(packet)

    m_RankBattleRoomTblidx = INVALID_TBLIDX
    m_RankBattleRegisterObject = INVALID_HOBJECT
    m_RankBattleRoomId = INVALID_ROOMID


def UpdateRankBattleScore(self, dwWin, dwDraw, dwLose, dwMileage, fPoint, bKoWin, byBattlemode) -> None:
    app = g_pApp

    m_sScoreInfo.dwWin += dwWin
    m_sScoreInfo.dwDraw += dwDraw
    m_sScoreInfo.dwLose += dwLose
    m_sScoreInfo.fPoint += fPoint

    if bKoWin:
        m_sScoreInfo.wStraightKOWin += 1

        if m_sScoreInfo.wStraightKOWin > m_sScoreInfo.wMaxStraightKOWin:
            m_sScoreInfo.wMaxStraightKOWin = m_sScoreInfo.wStraightKOWin
    else:
        m_sScoreInfo.wStraightKOWin = 0

    if dwWin:
        m_sScoreInfo.wStraightWin += 1

        if m_sScoreInfo.wStraightWin > m_sScoreInfo.wMaxStraightWin:
            m_sScoreInfo.wMaxStraightWin = m_sScoreInfo.wStraightWin
    else:
        m_sScoreInfo.wStraightWin = 0


    CNtlPacket packet(len(sGU_RANKBATTLE_TOTAL_SCORE_UPDATE_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_RANKBATTLE_TOTAL_SCORE_UPDATE_NFY
    res.byBattlemode = byBattlemode
    memcpy(res.sTotalScore, m_sScoreInfo, len(sRANKBATTLE_SCORE_INFO))
    SendPacket(packet)

    if dwMileage > 0:
        UpdateMudosaPoints(GetMudosaPoints() + dwMileage, False)


    CNtlPacket pQry(len(sGQ_RANKBATTLE_SCORE_UPDATE_REQ))
    qRes = pQry.GetPacketData()
    qRes.wOpCode = GQ_RANKBATTLE_SCORE_UPDATE_REQ
    qRes.handle = GetID()
    qRes.charID = GetCharID()
    qRes.byBattleMode = byBattlemode
    memcpy(qRes.sScoreInfo, m_sScoreInfo, len(sRANKBATTLE_SCORE_INFO))
    qRes.dwMudosaPoint = dwMileage
    pQry.SetPacketLen(len(sGQ_RANKBATTLE_SCORE_UPDATE_REQ))
    app.SendTo(app.GetQueryServerSession(), pQry)

def InitBudokai(self) -> None:
    m_joinId = INVALID_JOINID
    m_byMatchIndex = INVALID_BYTE
    m_byBudokaiPcState = MATCH_MEMBER_STATE_NONE
    m_wBudokaiTeamType = INVALID_TEAMTYPE

def SetServerTeleportWorld(self, worldId, WorldTblidx) -> None:
    m_sServerTeleportInfo.worldId = worldId
    m_sServerTeleportInfo.worldTblidx = WorldTblidx
    GetCurLoc().CopyTo(m_sServerTeleportInfo.vLoc)
    GetCurDir().CopyTo(m_sServerTeleportInfo.vDir)

def SpeedHackCheck(self, fClientAppTime, bSpeedHack) -> None:
    app = g_pApp

    m_fLastAppTime = fClientAppTime

    if bSpeedHack:
        ERR_LOG(LOG_USER, "Player %u is using speed-hack. LastHackCheck (in MS): %u", GetCharID(), m_dwLastHackCheck)
        GetClientSession().Disconnect(False)
        return

    m_dwLastHackCheck = 0
    m_fLastAppTime = fClientAppTime


#--------------------------------------------------------------------------------------//
#		CANCEL GATHERING QUEST OBJ ITEM. USED WHEN PLAYER GETS ATTACKED OR DIE WHILE OPERATING
#--------------------------------------------------------------------------------------//
def CancelOperating(self) -> None:
    SendCharStateStanding()

def UpdateDbScramble(self, dwTickDiff) -> None:
    if GetCurWorld() and GetDragonballScrambleBallFlag() > 0:
        m_dwScrambleUpdateTickCount = UnsignedSafeDecrease<DWORD>(m_dwScrambleUpdateTickCount, dwTickDiff)
        if m_dwScrambleUpdateTickCount == 0:
            m_dwScrambleUpdateTickCount = 2000

            if GetNaviEngine().IsBasicAttributeSet(GetCurWorld().GetNaviInstanceHandle(), GetCurLoc().x, GetCurLoc().z, DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE) == True:
                g_pDragonballScramble.SpawnBall(self)

def CancelDice(self) -> None:
    if HasItemDice():
        if GetParty():
            CNtlPacket packet(len(sGU_ITEM_DICE_RES))
            res = packet.GetPacketData()
            res.wOpCode = GU_ITEM_DICE_RES
            res.hItemHandle = GetParty().GetDiceItemHandle()
            res.wResultCode = GetID()
            res.byDice = DBO_ITEM_DICE_CANCELED
            packet.SetPacketLen(len(sGU_ITEM_DICE_RES))
            SendPacket(packet)

            GetParty().LeaveDice(GetID())
        else:
            ERR_LOG(LOG_USER, "Can not cancel dice. Player is not inside a party.")

        SetItemDice(False)

def AfkCheck(self, dwTickDiff) -> None:
    if GetStateManager().GetCharStateTime() > (60000 * 15):  # 15 minutes
        m_bIsAfk = True
        m_dwAfkTime += dwTickDiff
    else:
        SetLastCameraMoveTick()  # to avoid disconnect when staying afk for a while

        m_bIsAfk = False
        m_dwAfkTime = 0

def SetLastCameraMoveTick(self) -> None:
    app = g_pApp

    m_dwLastCameraMove = app.GetCurTickCount()


def HasEventReward(self, rewardTblidx, charId) -> "bool":
    dict.iterator it = m_mapEventReward.find(rewardTblidx)
    if it != m_mapEventReward.end():
        if it.second.charId == INVALID_CHARACTERID or it.second.charId == charId:
            return True

    return False

def LoadExistingEventReward(self) -> None:
    CNtlPacket packet(len(sGU_EVENT_REWARD_LOAD_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_EVENT_REWARD_LOAD_RES
    res.wResultCode = GAME_SUCCESS
    res.byCount = 0


    CNtlPacket packetInfo(len(sGU_EVENT_REWARD_LOAD_INFO))
    resInfo = packetInfo.GetPacketData()
    resInfo.wOpCode = GU_EVENT_REWARD_LOAD_INFO
    resInfo.nCount = 0


    for d in :map<TBLIDX, sEVENT_PC_NAME>.iterator it = m_mapEventReward.begin(); it != m_mapEventReward.end(); it += 1:
        pInfo = &it.second

        NTL_SAFE_WCSCPY(res.asNameInfo[res.byCount].awchName, pInfo.awchName)
        res.asNameInfo[res.byCount].charId = pInfo.charId

        resInfo.aInfo[res.byCount].charId = pInfo.charId
        resInfo.aInfo[res.byCount].eventTblidx = it.first

        res.byCount += 1
        resInfo.nCount += 1

    g_pApp.Send(GetClientSessionID(), packetInfo)

    g_pApp.Send(GetClientSessionID(), packet)

#---------------------------------------------------------------------//
#		CHECK IF CAN TRANSFORM
#---------------------------------------------------------------------//
def CanTransform(self, effectCode, transformTblidx, bTransformBySkill) -> "bool":
    if effectCode == ACTIVE_KAIOKEN and CannotMoveByBuff():
        return False

    if effectCode == ACTIVE_KAIOKEN and GetAspectStateId() == ASPECTSTATE_KAIOKEN:
        return True

    if GetAspectStateId() != ASPECTSTATE_INVALID:
        return False
    elif g_pTableContainer.GetStatusTransformTable().FindData(transformTblidx) == None:
        return False

    return True

#---------------------------------------------------------------------//
#		TRANSFORMATION
#		return resultcode
#---------------------------------------------------------------------//
def Transform(self, effectCode, transformTblidx, bTransformBySkill, byTransformSkillIndex=INVALID_BYTE*/) -> "WORD":
    m_bTransformBySkill = bTransformBySkill
    m_byTransformSkillIndex = byTransformSkillIndex
    m_pTransformTbldat = g_pTableContainer.GetStatusTransformTable().FindData(transformTblidx)

    CNtlPacket packet(len(sGU_UPDATE_CHAR_ASPECT_STATE))
    res = packet.GetPacketData()
    res.handle = GetID()
    res.wOpCode = GU_UPDATE_CHAR_ASPECT_STATE

    match effectCode:
        case ACTIVE_SUPER_SAIYAN:
            res.aspectState.sAspectStateBase.byAspectStateId = ASPECTSTATE_SUPER_SAIYAN
            res.aspectState.sAspectStateDetail.sSuperSaiyan.bySourceGrade = m_byTransformGrade = 1
        break
        case ACTIVE_PURE_MAJIN:
            res.aspectState.sAspectStateBase.byAspectStateId = ASPECTSTATE_PURE_MAJIN
            res.aspectState.sAspectStateDetail.sPureMajin.bySourceGrade = m_byTransformGrade = 1
        break
        case ACTIVE_KAIOKEN:
            res.aspectState.sAspectStateBase.byAspectStateId = ASPECTSTATE_KAIOKEN
            res.aspectState.sAspectStateDetail.sKaioken.bySourceGrade = m_byTransformGrade += 1
        break
        case ACTIVE_GREAT_NAMEK:
            res.aspectState.sAspectStateBase.byAspectStateId = ASPECTSTATE_GREAT_NAMEK
            res.aspectState.sAspectStateDetail.sGreatNamek.bySourceGrade = m_byTransformGrade = 1
        break

        case _:
            break

    packet.SetPacketLen(len(sGU_UPDATE_CHAR_ASPECT_STATE))
    BroadcastToNeighbor(packet)

    GetStateManager().CopyAspectFrom(res.aspectState)

    if bTransformBySkill:
        GetCharAtt().CalculateAll()

    return GAME_SUCCESS

#---------------------------------------------------------------------//
#		CANCEL TRANSFORMATION
#---------------------------------------------------------------------//
def CancelTransformation(self) -> None:
    if m_pTransformTbldat:
        #if transform by skill
        if m_bTransformBySkill:
            GetSkillManager().StartSkillCoolDown(m_byTransformSkillIndex)
            EndTransformation(True)
        else:  #else transform by item
            match GetAspectStateId():
                case ASPECTSTATE_SUPER_SAIYAN:
                    GetBuffManager().EndBuff(ACTIVE_SUPER_SAIYAN)
                    break
                case ASPECTSTATE_PURE_MAJIN:
                    GetBuffManager().EndBuff(ACTIVE_PURE_MAJIN)
                    break
                case ASPECTSTATE_GREAT_NAMEK:
                    GetBuffManager().EndBuff(ACTIVE_GREAT_NAMEK)
                    break
                case _:
                    break

        CNtlPacket packet(len(sGU_TRANSFORM_CANCEL_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_TRANSFORM_CANCEL_RES
        res.wResultCode = GAME_SUCCESS
        g_pApp.Send(GetClientSessionID(), packet)
    else:
        CNtlPacket packet(len(sGU_TRANSFORM_CANCEL_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_TRANSFORM_CANCEL_RES
        res.wResultCode = GAME_SKILL_NOT_TRANSFORMED
        g_pApp.Send(GetClientSessionID(), packet)


#---------------------------------------------------------------------//
#		END TRANSFORMATION
#---------------------------------------------------------------------//
def EndTransformation(self, bCalculateAttribute=False*/) -> None:
    SendAspectStateInvalid()  #here we set transform id to invalid
    m_pTransformTbldat = None
    m_byTransformGrade = 0
    m_byTransformSkillIndex = INVALID_BYTE

    if bCalculateAttribute:
        GetCharAtt().CalculateAll()


#--------------------------------------------------------------------------------------//
#	ENTER LAVA AREA
#--------------------------------------------------------------------------------------//
def EnterLava(self) -> None:
    if g_pEventMgr.HasEvent(self, EVENT_ON_LAVA):
        return

    #Do damage once enter lava and then let event handle damage
    event_LavaDamage()

    if not IsFainting():
        g_pEventMgr.AddEvent(self, CPlayer.event_LavaDamage, EVENT_ON_LAVA, 2000, 0xFFFFFFFF, 0)
#--------------------------------------------------------------------------------------//
#	LEAVE LAVA AREA
#--------------------------------------------------------------------------------------//
def LeaveLava(self) -> None:
    g_pEventMgr.RemoveEvents(self, EVENT_ON_LAVA)


#--------------------------------------------------------------------------------------//
#	ON TARGET CHANGED
#--------------------------------------------------------------------------------------//
def OnTargetChanged(self, hOldTarget) -> None:
    CCharacter.OnTargetChanged(hOldTarget)

    pTarget = g_pObjectManager.GetChar(GetTargetHandle())
    if pTarget and pTarget.IsInitialized():
        #show targets target
        CNtlPacket packet(len(sGU_CHAR_TARGET_CHANGED))
        res = packet.GetPacketData()
        res.wOpCode = GU_CHAR_TARGET_CHANGED
        res.hTarget = pTarget.GetTargetHandle()
        res.hObject = GetTargetHandle()
        packet.SetPacketLen(len(sGU_CHAR_TARGET_CHANGED))
        g_pApp.Send(GetClientSessionID(), packet)

        if GetPartyID() != INVALID_PARTYID and GetTargetHandle() != INVALID_HOBJECT:
            if pTarget.GetTargetListManager().GetAggroCount() > 0:
                #Show targets aggro
                CNtlPacket packet2(len(sGU_AGGRO_LIST_NFY))
                res2 = packet2.GetPacketData()
                res2.wOpCode = GU_AGGRO_LIST_NFY
                res2.hTarget = pTarget.GetID()
                pTarget.GetTargetListManager().GetAggroList(res2.dwTotalAggroPoint, res2.byCount, res2.aAggroInfo)
                packet2.SetPacketLen(len(sGU_AGGRO_LIST_NFY))
                g_pApp.Send(GetClientSessionID(), packet2)

        #show buffs from target
        if pTarget.GetID() != GetID():  #dont send my buff info to myself
            pTarget.GetBuffManager().SendBuffInfo(self)


def AttackProgress(self, dwTickDiff, fMultiple) -> "bool":
    if CCharacterObject.AttackProgress(dwTickDiff, fMultiple):
        app = g_pApp

        byWeaponType = ITEM_TYPE_UNKNOWN
        pWeapon = GetPlayerItemContainer().GetItem(CONTAINER_TYPE_EQUIP, EQUIP_SLOT_TYPE_HAND)
        if pWeapon:
            byWeaponType = pWeapon.GetTbldat().byItem_Type

        #sCHAR_DATA_INFO* animationInfo = GetAniTbldat()->GetChainAttack(GetTbldat()->byClass, ITEM_TYPE_GLOVE, m_byChainSequence);
        #if (!animationInfo)
        #	return false;

        #	printf("m_dwNextAttackTime %u GetAttackSpeedRate() %u Animation-Duration %f \n", m_dwNextAttackTime, GetAttackSpeedRate(), animationInfo->fDurationTime);

        pVictim = g_pObjectManager.GetChar(GetAttackTarget())
        if not IsAttackable(pVictim):
            return False
        elif not ConsiderAttackRange():
            return False

        UpdateBattleCombatMode(True)  #Start/Reset combat event

        AttackAction(pVictim)

        #float fAnimationTime = animationInfo->fDurationTime * 1000.f; //chain attack duration time (GetChainAttackDurationTime())
        fAnimationTime = GetAniTbldat().GetChainAttackDurationTime(GetTbldat().byClass, ITEM_TYPE_GLOVE, m_byChainSequence)
        fAttackAnimationSpeed = (GetAttackSpeedRate() == 0) ? 1.0 : 1000.0 / GetAttackSpeedRate()
        fRequiredAttackAnimationTime = fAnimationTime / fAttackAnimationSpeed

        m_dwNextAttackTime = app.GetCurTickCount() + fRequiredAttackAnimationTime

        if Dbo_CheckProbability(30 - (GetLevel() - pVictim.GetLevel())):
            UpdateCurRP(GetCharAtt().GetRPRegen(), True, False)

        return True

    return False


def OnAttackAction(self, pAttacker, nDmg, byAttackResult, eReason=FAINT_REASON_HIT*/) -> "bool":
    if byAttackResult != BATTLE_ATTACK_RESULT_REFLECTED_DAMAGE:
        if Dbo_CheckProbability(30 - (GetLevel() - pAttacker.GetLevel())):
            UpdateCurRP(GetCharAtt().GetRPRegen(), True, False)

    UpdateBattleCombatMode(True)  #Start/Reset combat event

    if GetAspectStateId() == ASPECTSTATE_VEHICLE and m_vehicle.bGetOffOnAttack == True:
        EndVehicle(GAME_VEHICLE_END_BY_HIT)


    if GetCharStateID() == CHARSTATE_OPERATING:  #Cancel operating
        CancelOperating()
    elif GetCharStateID() == CHARSTATE_SITTING:  #if sitting, stand up
        SendCharStateStanding()
    elif GetCharStateID() == CHARSTATE_CHARGING:  #Cancel rp charging
        CancelCharging()
        UpdateCurRP(100, False, False)

    #Cancel flight
    if GetAirState() == AIR_STATE_ON:
        SendCharStateFalling(NTL_MOVE_NONE)

    return CCharacter.OnAttackAction(pAttacker, nDmg, byAttackResult, eReason)

def OnSkillAction(self, pAttacker, nDmg, dwAggroPoint, byAttackResult, bWakeUpTarget) -> "bool":
    UpdateBattleCombatMode(True)  #Start/Reset combat event

    if GetAspectStateId() == ASPECTSTATE_VEHICLE:
        EndVehicle(GAME_VEHICLE_END_BY_HIT)

    if GetCharStateID() == CHARSTATE_OPERATING:  #Cancel operating
        CancelOperating()
    elif GetCharStateID() == CHARSTATE_SITTING:  #if sitting, stand up
        SendCharStateStanding()
    elif GetCharStateID() == CHARSTATE_CHARGING:  #Cancel rp charging
        CancelCharging()
        UpdateCurRP(100, False, False)

    #Cancel flight
    if GetAirState() == AIR_STATE_ON:
        SendCharStateFalling(NTL_MOVE_NONE)

    return CCharacter.OnSkillAction(pAttacker, nDmg, dwAggroPoint, byAttackResult, bWakeUpTarget)



#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def Faint(self, pkKiller, byReason) -> "bool":
    app = g_pApp

    if m_pTransformTbldat:  #if transformed then cancel
        CancelTransformation()

    if GetAspectStateId() == ASPECTSTATE_VEHICLE:  #cancel vehicle when faint
        EndVehicle(GAME_VEHICLE_END_BY_HIT)

    if GetPcIsFreeBattle() == False:
        if CCharacterObject.Faint(pkKiller, byReason):
            CCharacter.Faint(pkKiller, byReason)

            UpdateBattleCombatMode(False)

            # the mascot stays out and worries next to its fainted owner
            PlayMascotEmotion(MASCOT_EMOTION_WORRY)

            if GetDragonballScrambleBallFlag() > 0:
                g_pDragonballScramble.SpawnBall(self, True)

            bApply = True

            if GetCurrentPetId() != INVALID_HOBJECT:
                if CSummonPet* pPet = g_pObjectManager.GetSummonPet(GetCurrentPetId()):
                    pPet.Despawn(True)

            if GetCurWorld():
                if GetCurWorld().GetRuleType() == GAMERULE_RANKBATTLE:  #check if player in rank battle)
                    bApply = False
                    g_pRankbattleManager.UpdatePlayerState(GetRankBattleRoomTblidx(), GetRankBattleRoomId(), self, RANKBATTLE_MEMBER_STATE_FAINT)
                elif GetCurWorld().GetRuleType() == GAMERULE_DOJO:  #check if player in rank battle)
                    bApply = False

                    SetCurRP(0)  #just set value is enough because client reset the rp by itself (DO NOT WHEN PLAYER DIE IN RANK BATTLE)
                    SetRPBall(0)  #just set value is enough because client reset the rp ball by itself (DO NOT WHEN PLAYER DIE IN RANK BATTLE)
                elif GetCurWorld().GetRuleType() == GAMERULE_MINORMATCH or GetCurWorld().GetRuleType() == GAMERULE_MAJORMATCH or GetCurWorld().GetRuleType() == GAMERULE_FINALMATCH:  #check if die in budokaiif
                    if GetBudokaiPcState() != MATCH_MEMBER_STATE_FAINT and app.IsDojoChannel():
                        SetBudokaiPcState(MATCH_MEMBER_STATE_FAINT)

                        #update score etc
                        if g_pBudokaiManager.GetMatchDepth() == INVALID_BUDOKAI_MATCH_DEPTH:
                            if pkKiller:
                                g_pBudokaiManager.MinorMatchUpdateScore(GetMatchIndex(), (pkKiller).GetBudokaiTeamType(), pkKiller.GetID(), GetID())
                            else:
                                g_pBudokaiManager.MinorMatchUpdateScore(GetMatchIndex(), INVALID_TEAMTYPE, INVALID_HOBJECT, GetID())
                        elif g_pBudokaiManager.GetMatchDepth() >= BUDOKAI_MATCH_DEPTH_8:
                            g_pBudokaiManager.MajorMatchUpdateScore(GetMatchIndex(), GetBudokaiTeamType(), GetID(), GetJoinID())
                        elif g_pBudokaiManager.GetMatchDepth() <= BUDOKAI_MATCH_DEPTH_4:
                            g_pBudokaiManager.FinalMatchUpdateScore(GetMatchIndex(), GetBudokaiTeamType(), GetID(), GetJoinID())
                        else:
                            ERR_LOG(LOG_SYSTEM, "BudokaiManager: MatchDepth %u not found", g_pBudokaiManager.GetMatchDepth())

                        bApply = False

                    SetCurRP(0)  #just set value is enough because client reset the rp by itself (DO NOT WHEN PLAYER DIE IN RANK BATTLE)
                    SetRPBall(0)  #just set value is enough because client reset the rp ball by itself (DO NOT WHEN PLAYER DIE IN RANK BATTLE)
                else:
                    SetCurRP(0)  #just set value is enough because client reset the rp by itself (DO NOT WHEN PLAYER DIE IN RANK BATTLE)
                    SetRPBall(0)  #just set value is enough because client reset the rp ball by itself (DO NOT WHEN PLAYER DIE IN RANK BATTLE)

            if IsInBattleArena(GetWorldTblidx(), GetCurLoc()):  #check if player is in free pvp arena
                bApply = False

            if bApply:
                if GetCurWorld() and GetCurWorld().GetTbldat().bDynamic == False:
                    AddDeathQuickTeleport()

                if IsGameMaster() == False:  #do not decrease durability when player is a gm..
                    DecreaseEquipmentDurability()

                GetQuests().PlayerDied()  #inform quests that player died. Some quests might fail.

            GetCharAtt().CalculateAll()
            return True
    else:
        SetCurLP(1)  #set current LP to 1 because client-side the lp dont go below 1 if battle ends
        g_pFreeBattleManager.EndFreeBattle(GetFreeBattleID(), GetFreeBattleTarget())

        return True

    return False


#--------------------------------------------------------------------------------------//
#		return true on death
#--------------------------------------------------------------------------------------//
def OnBuffDamage(self, hCaster, fValue) -> "bool":
    if not CCharacter.OnBuffDamage(hCaster, fValue):
        if hCaster != self.GetID():  #Start/Reset combat event
            UpdateBattleCombatMode(True)

        return False

    return True


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def ConsiderAttackRange(self) -> "bool":
    pTarget = g_pObjectManager.GetChar(GetAttackTarget())
    if pTarget:
        if pTarget.GetAirState() == AIR_STATE_ON:
            if IsInRange3(pTarget, GetAttackRange(pTarget)):
                return True
        else:
            if IsInRange(pTarget, GetAttackRange(pTarget)):
                return True

    return False

def GetAttackRange(self, pTarget) -> "float":
    fAttackRange = CCharacterObject.GetAttackRange()

    if GetStateManager().GetAspectStateID() == ASPECTSTATE_GREAT_NAMEK:
        fAttackRange = DBO_GREAT_NAMEK_ATTACK_RANGE

    fAttackRange += CCharacter.GetAttackRange(pTarget)

    fAttackRange += 0.5  # add some padding

    return fAttackRange


def StartTeleport(self, destLoc, destDir, worldid, byTeleType, directPlayIdx, bSyncDirectPlay, bTeleportAnotherServer) -> None:
    if GetAspectStateId() == ASPECTSTATE_VEHICLE:
        EndVehicle(GAME_VEHICLE_END_BY_TELEPORT)

    if GetAirState() == AIR_STATE_ON:
        SetAirState(AIR_STATE_OFF)

    if GetPcIsFreeBattle():
        g_pFreeBattleManager.EndFreeBattle(GetFreeBattleID(), GetFreeBattleTarget())

    if GetCurrentPetId() != INVALID_HOBJECT:
        if CSummonPet* pPet = g_pObjectManager.GetSummonPet(GetCurrentPetId()):
            pPet.Despawn(True)

    m_uiTeleportDirectPlay = directPlayIdx
    m_bTeleportSyncDirectPlay = bSyncDirectPlay
    m_bTeleportAnotherServer = bTeleportAnotherServer

    CCharacter.StartTeleport(destLoc, destDir, worldid, byTeleType)

def TeleportAnotherServer(self, destLoc, destDir, worldIdx, worldid, byTeleType, byChannel, wTime, bProposal=True*/) -> None:
    app = g_pApp

    # players that logged in directly (for example inside a dojo) have no previous channel to go back to
    if byChannel == INVALID_SERVERCHANNELID:
        byChannel = 0

    # the destination is on this server, so a normal teleport is enough
    m_bTeleportAnotherServer = byChannel != app.GetGsChannel()

    if GetAspectStateId() == ASPECTSTATE_VEHICLE:
        EndVehicle(GAME_VEHICLE_END_BY_TELEPORT)

    if GetAirState() == AIR_STATE_ON:
        SetAirState(AIR_STATE_OFF)

    if GetPcIsFreeBattle():
        g_pFreeBattleManager.EndFreeBattle(GetFreeBattleID(), GetFreeBattleTarget())

    if GetCurrentPetId() != INVALID_HOBJECT:
        if CSummonPet* pPet = g_pObjectManager.GetSummonPet(GetCurrentPetId()):
            pPet.Despawn(True)

    CancelDice()

    m_hTeleportProposalRequestor = INVALID_HOBJECT

    if m_bTeleportAnotherServer:
        m_sServerTeleportInfo.byTeleportType = byTeleType
        destDir.CopyTo(m_sServerTeleportInfo.vDir)
        destLoc.CopyTo(m_sServerTeleportInfo.vLoc)
        m_sServerTeleportInfo.worldId = worldid
        m_sServerTeleportInfo.worldTblidx = worldIdx
        m_sServerTeleportInfo.serverChannelId = byChannel
        m_sServerTeleportInfo.serverIndex = 0
    else:
        m_sServerTeleportInfo.Init()

    m_vTeleportProposalLoc = destLoc
    m_vTeleportProposalDir = destDir
    m_teleportProposalWorldID = worldid
    m_byTeleportProposalType = byTeleType

    if bProposal:
        if g_pEventMgr.HasEvent(self, EVENT_TELEPORT_PROPOSAL):  # check if we already have a proposal
            g_pEventMgr.RemoveEvents(self, EVENT_TELEPORT_PROPOSAL)  # remove current proposal

        g_pEventMgr.AddEvent(self, CPlayer.event_TeleportProposal, EVENT_TELEPORT_PROPOSAL, wTime * 1000, 1, 0)

        CNtlPacket packet(len(sGU_TELEPORT_PROPOSAL_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_TELEPORT_PROPOSAL_NFY
        res.worldTblidx = worldIdx
        res.byTeleportType = byTeleType
        res.byInfoIndex = 0
        res.wWaitTime = wTime
        res.dwReserve = INVALID_DWORD
        res.byBudokaiMatchDepth = INVALID_BUDOKAI_MATCH_DEPTH
        packet.SetPacketLen(len(sGU_TELEPORT_PROPOSAL_NFY))
        SendPacket(packet)
    else:
        CCharacter.StartTeleport(destLoc, destDir, worldid, byTeleType)

# the destination channel refused the player (offline, full or locked), so teleport them back in place
# instead of leaving the client waiting on a server change that never comes
def CancelServerTeleport(self) -> None:
    app = g_pApp

    m_bTeleportAnotherServer = False
    m_sServerTeleportInfo.Init()

    if IsTeleporting() == False:
        return

    pWorld = app.GetGameMain().GetWorldManager().FindWorld(GetWorldID())
    if pWorld == None:
        return

    SetTeleportLoc(GetCurLoc())
    SetTeleportDir(GetCurDir())
    SetTeleportWorldID(GetWorldID())

    CNtlPacket packet(len(sGU_CHAR_TELEPORT_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHAR_TELEPORT_RES
    res.wResultCode = GAME_SUCCESS
    res.bIsToMoveAnotherServer = False
    res.bSyncDirectPlay = False
    res.spawnDirectPlay = INVALID_TBLIDX
    GetCurLoc().CopyTo(res.vNewLoc)
    GetCurDir().CopyTo(res.vNewDir)
    pWorld.CopyToInfo(res.sWorldInfo)
    packet.SetPacketLen(len(sGU_CHAR_TELEPORT_RES))
    SendPacket(packet)

def CancelTeleportProposal(self, byTeleportIndex) -> None:
    if g_pEventMgr.HasEvent(self, EVENT_TELEPORT_PROPOSAL):  # check if we already have a proposal
        g_pEventMgr.RemoveEvents(self, EVENT_TELEPORT_PROPOSAL)  # remove current proposal

    CNtlPacket packet(len(sGU_TELEPORT_CONFIRM_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_TELEPORT_CONFIRM_RES
    res.wResultCode = GAME_SUCCESS
    res.bClearInterface = True
    res.bTeleport = False
    res.byTeleportIndex = byTeleportIndex
    packet.SetPacketLen(len(sGU_TELEPORT_CONFIRM_RES))
    SendPacket(packet)

    #reset teleport data
    ResetDirectPlay()
    #reset teleport shit
    event_TeleportProposal()


#--------------------------------------------------------------------------------------//
#	CHECK IF TARGET ATTACK ABLE
#--------------------------------------------------------------------------------------//
def IsAttackable(self, pTarget) -> "bool":
    if CCharacterObject.IsAttackable(pTarget):
        if pTarget.IsPC():
            pPlayerTargt = pTarget

            if GetCurWorld() == None or pPlayerTargt.GetCurWorld() == None:
                return False

            if GetDragonballScramble() and pPlayerTargt.GetDragonballScramble():
                if GetPartyID() != INVALID_PARTYID and GetPartyID() == pPlayerTargt.GetPartyID():
                    return False

                if GetNaviEngine().IsBasicAttributeSet(GetCurWorld().GetNaviInstanceHandle(), GetCurLoc().x, GetCurLoc().z, DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE) == False and GetNaviEngine().IsBasicAttributeSet(pPlayerTargt.GetCurWorld().GetNaviInstanceHandle(), pPlayerTargt.GetCurLoc().x, pPlayerTargt.GetCurLoc().z, DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE) == False:
                    return True

            if GetFreeBattleID() != INVALID_DWORD and GetFreeBattleID() == pPlayerTargt.GetFreeBattleID():
                return True

            if IsPvpZone() == True and IsInBattleArena(pPlayerTargt.GetWorldTblidx(), pPlayerTargt.GetCurLoc()) == True:  #dont allow players attack players who are not in battle arena
                return True

            if m_sRankBattleData.eState == RANKBATTLE_MEMBER_STATE_ATTACKABLE and pPlayerTargt.GetRankBattleData().eState == RANKBATTLE_MEMBER_STATE_ATTACKABLE:
                if m_sRankBattleData.eTeamType != pPlayerTargt.GetRankBattleData().eTeamType:
                    return True

            elif GetCurWorld().GetRuleType() == GAMERULE_DOJO and GetGuildID() != pPlayerTargt.GetGuildID():
                return True

            elif GetBudokaiPcState() == MATCH_MEMBER_STATE_NORMAL and pPlayerTargt.GetBudokaiPcState() == MATCH_MEMBER_STATE_NORMAL and GetBudokaiTeamType() != pPlayerTargt.GetBudokaiTeamType():
                return True

            return False

        return True

    return False

def SetNextAttackTime(self) -> None:
    app = g_pApp

    #sCHAR_DATA_INFO* animationInfo = GetAniTbldat()->GetChainAttack(GetTbldat()->byClass, ITEM_TYPE_GLOVE, m_byChainSequence);
    #if (!animationInfo)
    #	return;

    #float fAnimationTime = animationInfo->fDurationTime * 1000.f; //chain attack duration time (GetChainAttackDurationTime())
    fAnimationTime = GetAniTbldat().GetChainAttackDurationTime(GetTbldat().byClass, ITEM_TYPE_GLOVE, m_byChainSequence)
    fAttackAnimationSpeed = (GetAttackSpeedRate() == 0) ? 1.0 : 1000.0 / GetAttackSpeedRate()
    fRequiredAttackAnimationTime = fAnimationTime / fAttackAnimationSpeed

    m_dwNextAttackTime = app.GetCurTickCount() + fRequiredAttackAnimationTime


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def CrashGuard(self) -> None:
    SendCharStateStanding()

    CNtlPacket packet(len(sGU_CHAR_GUARD_CRASHED_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHAR_GUARD_CRASHED_NFY
    res.hSubject = self.GetID()
    packet.SetPacketLen(len(sGU_CHAR_GUARD_CRASHED_NFY))
    Broadcast(packet)


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def EndGuard(self) -> None:
    pSkill = GetSkillManager().FindSkillWithSystemEffectCode(PASSIVE_BLOCK_MODE)
    if not pSkill:
        ERR_LOG(LOG_USER, "ERROR CAN NOT END GUARD BECAUSE PASSIVE NOT EXIST. PLAYER %u", GetCharID())
        return

    fCoolDown = pSkill.GetOriginalTableData().dwCoolTimeInMilliSecs

    fCoolDown += fCoolDown * GetCharAtt().GetCoolTimeChangePercent() / 100.0

    if fCoolDown < 1.0:
        fCoolDown = 0.0

    CNtlPacket packet(len(sGU_CHAR_BLOCK_MODE_COOL_TIME_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHAR_BLOCK_MODE_COOL_TIME_NFY
    res.dwCoolTimeRemaining = fCoolDown
    packet.SetPacketLen(len(sGU_CHAR_BLOCK_MODE_COOL_TIME_NFY))
    SendPacket(packet)

    pSkill.SetCoolTimeRemaining(res.dwCoolTimeRemaining)


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def StartGuard(self) -> "bool":
    pSkill = GetSkillManager().FindSkillWithSystemEffectCode(PASSIVE_BLOCK_MODE)
    if not pSkill:
        ERR_LOG(LOG_USER, "ERROR CAN NOT START GUARD BECAUSE PASSIVE NOT EXIST. PLAYER %u", GetCharID())
        return False

    if pSkill.GetCoolTimeRemaining() > 0:
        return False

    m_dwGuardDuration = pSkill.GetOriginalTableData().dwKeepTimeInMilliSecs

    fRequireEP = pSkill.GetOriginalTableData().wRequire_EP
        if GetCharAtt().GetRequiredEpChangePercent() != 0.0:
            fRequireEP += fRequireEP * GetCharAtt().GetRequiredEpChangePercent() / 100.0

        if fRequireEP > 1.0:
            UpdateCurEP(fRequireEP, False, False)

        UpdateCurEP(pSkill.GetOriginalTableData().wRequire_EP, False, False)

    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.handle = self.GetID()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_GUARD
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = GetAirState()
    res.sCharState.sCharStateBase.bFightMode = GetFightMode()
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))
    Broadcast(packet)

    GetStateManager().CopyFrom(res.sCharState)

    return True


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def DecreaseGuardTime(self, dwTickDiff) -> None:
    m_dwGuardDuration = UnsignedSafeDecrease<DWORD>(m_dwGuardDuration, dwTickDiff)

    if m_dwGuardDuration == 0:
        SendCharStateStanding()

def IsGuardSuccess(self, byGuardType, rbCanCounterAttack) -> "bool":
    if byGuardType != DBO_GUARD_TYPE_DEFENCE:
        pPerfectGuard = GetBuffManager().FindBuff(ACTIVE_PERFECT_GUARD)
        if pPerfectGuard and pPerfectGuard.IsActive():
            if pPerfectGuard.GetBuffInfo().aBuffParameter[0].buffParameter.dwRemainValue > 0:
                pPerfectGuard.GetBuffInfo().aBuffParameter[0].buffParameter.dwRemainValue -= 1

                if pPerfectGuard.GetBuffInfo().aBuffParameter[0].buffParameter.dwRemainValue == 0:
                    GetBuffManager().RemoveBuff(pPerfectGuard.GetBuffIndex(), pPerfectGuard.GetBuffType(), CBuff.BUFF_REMOVAL_REASON_ETC)  #ETC because we do not need to recalculate the stats

                return True

    nGuardRate = GetCharAtt().GetGuardRate() / 70

    match byGuardType:
        case DBO_GUARD_TYPE_DEFENCE:
            break
        case DBO_GUARD_TYPE_DAMAGE_SKILL:
            nGuardRate += GetCharAtt().GetSkillDamageBlockModeSuccessRate()
            break
        case DBO_GUARD_TYPE_CURSE_SKILL:
            nGuardRate += GetCharAtt().GetCurseBlockModeSuccessRate()
            rbCanCounterAttack = False
            break
        case DBO_GUARD_TYPE_KNOCKDOWN:
            nGuardRate += GetCharAtt().GetKnockDownBlockModeSuccessRate()
            break
        case DBO_GUARD_TYPE_HTB:
            nGuardRate += GetCharAtt().GetHtbKnockDownBlockModeSuccessRate()
            break

        case _:
            break
    #printf("nGuardRate %u, GetLastGuardRate %u, GetSkillDamageBlockModeSuccessRate %f\n", nGuardRate, GetCharAtt()->GetLastGuardRate(), GetCharAtt()->GetSkillDamageBlockModeSuccessRate());
    return Dbo_CheckProbability(nGuardRate)


#--------------------------------------------------------------------------------------//
#	Check if can use DASH PASSIVE SKILL
#--------------------------------------------------------------------------------------//
def GetDashPassiveRequiredEP(self, pSkill, dwCoolTimeInMilliSecs, rwRequire_EP) -> None:
    if pSkill.GetCoolTimeRemaining() > 0:  # check if using dash while in cool-time (increase mana usage)
        m_wDashPassiveRequiredEP = UnsignedSafeIncrease<WORD>(m_wDashPassiveRequiredEP, m_wDashPassiveRequiredEP)
    else:
        m_wDashPassiveRequiredEP = rwRequire_EP

    rwRequire_EP = m_wDashPassiveRequiredEP

    if Dbo_CheckProbability(50):
        pMascot = GetCurrentMascot()
        if pMascot:
            skillIdx = pMascot.GetDashEpReduceSkill()
            if skillIdx != INVALID_TBLIDX:
                pSkillTbldat = g_pTableContainer.GetSkillTable().FindData(skillIdx)
                if pSkillTbldat:
                    rwRequire_EP -= WORD(rwRequire_EP * pSkillTbldat.aSkill_Effect_Value[0] / 100.)

    if GetCurEP() < rwRequire_EP:
        rwRequire_EP = GetCurEP()

    fCoolDown = dwCoolTimeInMilliSecs

    fCoolDown += fCoolDown * GetCharAtt().GetCoolTimeChangePercent() / 100.0

    if fCoolDown < 1.0:
        fCoolDown = 0.0

    pSkill.SetCoolTimeRemaining(fCoolDown)

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def GetMissingDragonball(self) -> "TBLIDX":
    return GetPlayerItemContainer().GetMissingDragonball()

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def Recover(self, dwTickDiff) -> "bool":
    if GetCurWorld() == None:
        return False
    if GetCurWorld().GetRuleType() == GAMERULE_CCBATTLEDUNGEON:
        return False

    if CCharacter.Recover(dwTickDiff) == False:
        return False

    byState = GetCharStateID()

    # RECOVER LP / EP
    if True:  # scoped block (python does not have those, so here is an if)
        NewLP = 0
        NewEP = 0

        if GetCombatMode():
            NewLP += GetCharAtt().GetLPBattleRegen()
            NewEP += GetCharAtt().GetEPBattleRegen()
        elif byState == CHARSTATE_SITTING:
            NewLP += GetCharAtt().GetLPSitdownRegen()
            NewEP += GetCharAtt().GetEPSitdownRegen()
        else:
            NewLP += GetCharAtt().GetLPRegen()
            NewEP += GetCharAtt().GetEPRegen()
        #	printf("recover %u lp %u ep \n", NewLP, NewEP);

        AcquireLpEpEventID()
        UpdateCurLpEp(NewLP, NewEP, True, True)

    # RECOVER/DECREASE AP
    NewAP = 0
    bIncrease = True

    if byState == CHARSTATE_AIR_DASH_ACCEL:
        NewAP = GetCharAtt().GetAPDegen()
        bIncrease = False
    elif byState == CHARSTATE_SITTING:
        NewAP = GetCharAtt().GetAPSitdownRegen()
    else:
        NewAP = GetCharAtt().GetAPRegen()

    #	printf("GetCurAP() %u NewAP %u bIncrease %i\n", GetCurAP(), NewAP, bIncrease);

    if UpdateCurAP(NewAP, bIncrease):
        if GetCurAP() <= 0 and GetAirState() == AIR_STATE_ON:
            SendCharStateFalling(NTL_MOVE_NONE)

    return True

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def LpEmergency(self, dwTickDiff) -> None:
    if IsFainting():
        return

    m_dwLpEmergencyTick = UnsignedSafeDecrease<DWORD>(m_dwLpEmergencyTick, dwTickDiff)

    if m_dwLpEmergencyTick > 0:
        return

    lpPercent = (GetCurLP() / GetMaxLP()) * 100.0

    if IsLpEmergancy() == False and lpPercent <= CFormulaTable.m_afRate[6100][1]:
        CNtlPacket packet(len(sGU_UPDATE_CHAR_LP_STATUS_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_UPDATE_CHAR_LP_STATUS_NFY
        res.handle = GetID()
        res.bEmergency = True
        packet.SetPacketLen(len(sGU_UPDATE_CHAR_LP_STATUS_NFY))
        Broadcast(packet)

        SetLpEmergency(True)
    elif IsLpEmergancy() == True and lpPercent > CFormulaTable.m_afRate[6100][1]:
        CNtlPacket packet(len(sGU_UPDATE_CHAR_LP_STATUS_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_UPDATE_CHAR_LP_STATUS_NFY
        res.handle = GetID()
        res.bEmergency = False
        packet.SetPacketLen(len(sGU_UPDATE_CHAR_LP_STATUS_NFY))
        Broadcast(packet)

        SetLpEmergency(False)

    m_dwLpEmergencyTick = 2000  #reset time

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def ChatServerCoordinateSync(self, dwTickDiff) -> None:
    m_dwChatServerLocationSyncTick = UnsignedSafeDecrease<DWORD>(m_dwChatServerLocationSyncTick, dwTickDiff)

    if m_dwChatServerLocationSyncTick > 0:
        return

    if GetCurWorld() and IsLocInWorldBoundary(GetCurLoc(), GetCurWorld()):
        m_dwChatServerLocationSyncTick = 5000
        app = g_pApp

        #CNtlPacket packet(sizeof(sGU_CHAR_COORDINATE_EACH_TICK_NFY));
        #sGU_CHAR_COORDINATE_EACH_TICK_NFY * res = (sGU_CHAR_COORDINATE_EACH_TICK_NFY *)packet.GetPacketData();
        #res->wOpCode = GU_CHAR_COORDINATE_EACH_TICK_NFY;
        #res->hSubject = GetID();
        #NtlLocationCompress(&res->vCurLoc, GetCurLoc()->x, GetCurLoc()->y, GetCurLoc()->z);
        #NtlDirectionCompress(&res->vCurDir, GetCurDir()->x, GetCurDir()->y, GetCurDir()->z);
        #packet.SetPacketLen( sizeof(sGU_CHAR_COORDINATE_EACH_TICK_NFY) );
        #app->Send(GetClientSessionID(), &packet);

        #set map name tblidx
        SetMapNameTblidx(GetNaviEngine().GetTextAllIndex(GetCurWorld().GetNaviInstanceHandle(), GetCurLoc().x, GetCurLoc().z))

        #send coordinate packet to chat server
        if app.GetChatServerSession():
            CNtlPacket chatPacket(len(sGT_UPDATE_PLAYER_POSITION))
            chatRes = chatPacket.GetPacketData()
            chatRes.wOpCode = GT_UPDATE_PLAYER_POSITION
            chatRes.accountId = GetAccountID()
            chatRes.mapNameTblidx = GetMapNameTblidx()
            GetCurLoc().CopyTo(chatRes.vCurrentPosition)
            chatRes.worldId = GetWorldID()
            app.SendTo(app.GetChatServerSession(), chatPacket)  #Send to chat server

        if GetParty():
            GetParty().UpdateMemberLocation(self)


def Revival(self, rVecLoc, worldID, eRevivalType, eTeleportType=TELEPORT_TYPE_DEFAULT */) -> None:
    SetIsReviving(True)

    if GetStateManager().IsCharCondition(CHARCOND_NULLIFIED_DAMAGE) == False:
        GetStateManager().RemoveConditionState(CHARCOND_NULLIFIED_DAMAGE, None, False)  # if player somehow die while skill usage.. Just to make 100% sure, no immortal bug going to happen

    match eRevivalType:
        case REVIVAL_TYPE_CURRENT_POSITION:  #by TLQ or ITEM
            #If not revived inside TLQ then dont heal. Because you will be healed by the item
            SetIsReviving(False)
            SendCharStateSpawning(eTeleportType)
        break
        case REVIVAL_TYPE_BIND_POINT:
            StartTeleport(rVecLoc, GetCurDir(), worldID, eTeleportType)
        break
        case REVIVAL_TYPE_RESCUED:
            if GetCurWorld():
                if GetCurWorld().GetRuleType() == GAMERULE_RANKBATTLE:  #check if player in rank battle
                    eTeleportType = TELEPORT_TYPE_RANKBATTLE
                elif GetCurWorld().GetRuleType() == GAMERULE_MAJORMATCH:  #check if player in budokai
                    eTeleportType = TELEPORT_TYPE_MAJORMATCH
                    SetBudokaiPcState(MATCH_MEMBER_STATE_RESCUE)
                elif GetCurWorld().GetRuleType() == GAMERULE_FINALMATCH:  #check if player in budokai
                    eTeleportType = TELEPORT_TYPE_FINALMATCH
                    SetBudokaiPcState(MATCH_MEMBER_STATE_RESCUE)

            StartTeleport(rVecLoc, GetCurDir(), worldID, eTeleportType)
        break
        case REVIVAL_TYPE_SPECIFIED_POSITION:
            StartTeleport(rVecLoc, GetCurDir(), worldID, eTeleportType)
        break

        case _:
            break

def DisconnectForSpeedHack(self, dwTickCount) -> "bool":
    if m_dwLastSpeedHackReport > dwTickCount:  # check if last speedhack report was within 3 seconds
        return True

    m_dwLastSpeedHackReport = dwTickCount + 30000

    return False


def CreateStateManager(self, eAirState) -> "CStateManager":
    pManager = CStateManager

    if not pManager.Create(self, eAirState):
        ERR_LOG(LOG_SYSTEM, "StateManager Create Fail")
        return None

    return pManager

#--------------------------------------------------------------------------------------//
#	Check if can begin air accel move
#--------------------------------------------------------------------------------------//
def CheckAirAccel(self) -> None:
    if GetMoveFlag() == NTL_MOVE_FLAG_FLY_DASH and GetCharStateID() == CHARSTATE_AIR_DASH_ACCEL:
        app = g_pApp

        dwTickCount = app.GetCurTickCount()
        if m_dwLastAirAccelStartCheck + 3000 <= dwTickCount:  #start accel after X seconds of dash
            m_dwLastAirAccelStartCheck = dwTickCount + 10000

            if GetMoveDirection() == NTL_MOVE_F or GetMoveDirection() == NTL_MOVE_F_TURN_L or GetMoveDirection() == NTL_MOVE_F_TURN_R:
                m_bCanAccel = True

                SendCharStateAirDashAccel(GetMoveDirection(), NTL_MOVE_FLAG_FLY_ACCEL)

#--------------------------------------------------------------------------------------//
#	Sky dungeon daily entry limit
#--------------------------------------------------------------------------------------//
def GetSkyDungeonCurrentDay() -> "DWORD":
    app = g_pApp

    curTime = app.GetTime() - SKY_DUNGEON_DAILY_RESET_HOUR * 60 * 60  # the daily period begins at the reset hour
    timeStruct = []
    localtime_s(timeStruct, curTime)

    return (timeStruct.tm_year + 1900) * 10000 + (timeStruct.tm_mon + 1) * 100 + timeStruct.tm_mday

def GetSkyDungeonRemainCount(self) -> "BYTE":
    if m_dwSkyDungeonEnterDay != GetSkyDungeonCurrentDay():
        return SKY_DUNGEON_DAILY_ENTER_LIMIT

    if m_bySkyDungeonEnterCount >= SKY_DUNGEON_DAILY_ENTER_LIMIT:
        return 0

    return SKY_DUNGEON_DAILY_ENTER_LIMIT - m_bySkyDungeonEnterCount

def AddSkyDungeonEnterCount(self) -> None:
    dwCurDay = GetSkyDungeonCurrentDay()
    if m_dwSkyDungeonEnterDay != dwCurDay:
        m_dwSkyDungeonEnterDay = dwCurDay
        m_bySkyDungeonEnterCount = 0

    m_bySkyDungeonEnterCount += 1

    app = g_pApp

    CNtlPacket packet(len(sGQ_SKY_DUNGEON_LIMITED_UPDATE_REQ))
    req = packet.GetPacketData()
    req.wOpCode = GQ_SKY_DUNGEON_LIMITED_UPDATE_REQ
    req.charId = GetCharID()
    req.byEnterCount = m_bySkyDungeonEnterCount
    req.dwEnterDay = m_dwSkyDungeonEnterDay
    packet.SetPacketLen(len(sGQ_SKY_DUNGEON_LIMITED_UPDATE_REQ))
    app.SendTo(app.GetQueryServerSession(), packet)

def SendSkyDungeonLimitCountNfy(self) -> None:
    CNtlPacket packet(len(sGU_CHAR_SKY_DUNGEON_LIMIT_COUNT_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHAR_SKY_DUNGEON_LIMIT_COUNT_NFY
    res.byRemainCount = GetSkyDungeonRemainCount()
    packet.SetPacketLen(len(sGU_CHAR_SKY_DUNGEON_LIMIT_COUNT_NFY))
    SendPacket(packet)

#--------------------------------------------------------------------------------------//
#	Dragon World Challenge
#--------------------------------------------------------------------------------------//
def GetDwcCurrentDay() -> "DWORD":
    app = g_pApp

    nResetHour = g_pTableContainer.GetServerConfigTable().GetServerConfigData().byDailyLimitInitialTime
    if nResetHour > 23:
        nResetHour = 4

    curTime = app.GetTime() - nResetHour * 60 * 60  # the daily period begins at the reset hour
    timeStruct = []
    localtime_s(timeStruct, curTime)

    return (timeStruct.tm_year + 1900) * 10000 + (timeStruct.tm_mon + 1) * 100 + timeStruct.tm_mday

def GetDwcDailyLimit() -> "BYTE":
    byLimit = g_pTableContainer.GetServerConfigTable().GetServerConfigData().byDailyLimitDWC

    return byLimit == INVALID_BYTE ? 25 : byLimit

def GetDwcRemainCount(self) -> "BYTE":
    byLimit = GetDwcDailyLimit()

    if m_dwDwcEnterDay != GetDwcCurrentDay():
        return byLimit

    if m_byDwcEnterCount >= byLimit:
        return 0

    return byLimit - m_byDwcEnterCount

def AddDwcEnterCount(self) -> None:
    dwCurDay = GetDwcCurrentDay()
    if m_dwDwcEnterDay != dwCurDay:
        m_dwDwcEnterDay = dwCurDay
        m_byDwcEnterCount = 0

    if m_byDwcEnterCount < INVALID_BYTE - 1:
        m_byDwcEnterCount += 1

    app = g_pApp

    CNtlPacket packet(len(sGQ_DWC_LIMITED_UPDATE_REQ))
    req = packet.GetPacketData()
    req.wOpCode = GQ_DWC_LIMITED_UPDATE_REQ
    req.charId = GetCharID()
    req.byEnterCount = m_byDwcEnterCount
    req.dwEnterDay = m_dwDwcEnterDay
    packet.SetPacketLen(len(sGQ_DWC_LIMITED_UPDATE_REQ))
    app.SendTo(app.GetQueryServerSession(), packet)

def RecvPcDwcLoadRes(self, pData, byCount) -> None:
    m_mapDwcScenario.clear()

    for i in range(0, byCount and i < MAX_DWC_COUNT):
        m_mapDwcScenario[pData[i].dwcTblidx] = pData[i]

    # quests are loaded before, so every condition can be checked now
    RefreshDwcConditions(False)

    CNtlPacket packet(len(sGU_ACHIEVEMENTS_COMPLETE_INFO))
    res = packet.GetPacketData()
    res.wOpCode = GU_ACHIEVEMENTS_COMPLETE_INFO
    res.byIdx = 0
    memcpy(res.abyAchievementsCompleteInfo, m_abyDwcConditionFlag, len(res.abyAchievementsCompleteInfo))
    packet.SetPacketLen(len(sGU_ACHIEVEMENTS_COMPLETE_INFO))
    SendPacket(packet)

def GetDwcScenario(self, dwcTblidx, bCreate=False*/) -> "sDWC_SCENARIO_DATA":
    dict.iterator it = m_mapDwcScenario.find(dwcTblidx)
    if it != m_mapDwcScenario.end():
        return &it.second

    if bCreate == False or m_mapDwcScenario.size() >= MAX_DWC_COUNT:
        return None

    sData: "sDWC_SCENARIO_DATA" = None
    sData.dwcTblidx = dwcTblidx

    for i in range(0, MAX_DWC_MISSION_COUNT_PER_SCENARIO):
        sData.asMission[i].byRewardGrade = INVALID_DWC_REWARD_GRADE
        sData.asMission[i].wClearCount = 0

    return &m_mapDwcScenario.insert(

def SendDwcScenarioInfo(self) -> None:
    CNtlPacket packet(len(sGU_DWC_SCENARIO_INFO_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_DWC_SCENARIO_INFO_RES
    res.byScenarioCount = 0

    for d in :map<TBLIDX, sDWC_SCENARIO_DATA>.iterator it = m_mapDwcScenario.begin(); it != m_mapDwcScenario.end(); it += 1:
        rInfo = res.asScenarioInfo[res.byScenarioCount += 1]
        rInfo.dwcTblidx = it.second.dwcTblidx
        memcpy(rInfo.asMission, it.second.asMission, len(rInfo.asMission))

        if res.byScenarioCount == MAX_DWC_COUNT:
            break

    packet.SetPacketLen(len(sGU_DWC_SCENARIO_INFO_RES))
    SendPacket(packet)

def RewardDwcMission(self, dwcTblidx, byMissionIndex) -> None:
    if byMissionIndex >= MAX_DWC_MISSION_COUNT_PER_SCENARIO:
        return

    pDwcTbldat = g_pTableContainer.GetDwcTable().FindData(dwcTblidx)
    if pDwcTbldat == None:
        return

    missionTblidx = pDwcTbldat.aMissionTblidx[byMissionIndex]

    pMissionTbldat = g_pTableContainer.GetDwcMissionTable().FindData(missionTblidx)
    if pMissionTbldat == None:
        ERR_LOG(LOG_SCRIPT, "DWC %u mission index %u: mission %u not found", dwcTblidx, byMissionIndex, missionTblidx)
        return

    pScenario = GetDwcScenario(dwcTblidx, True)
    if pScenario == None:
        return

    rMission = pScenario.asMission[byMissionIndex]

    if rMission.wClearCount < 0xFFFF:
        rMission.wClearCount += 1

    # the next card is won once the mission was cleared often enough and the acquire roll passes
    bIsBasicReward = False
    byNextGrade = rMission.byRewardGrade == INVALID_DWC_REWARD_GRADE ? 0 : rMission.byRewardGrade + 1

    if byNextGrade < MAX_DWC_REWARD_GRADE_COUNT:
        rNext = pMissionTbldat.asReward[byNextGrade]

        if rNext.cardNameTblidx != INVALID_TBLIDX and rNext.byRequireCount != INVALID_BYTE and rMission.wClearCount >= rNext.byRequireCount and Dbo_CheckProbabilityF(rNext.fAcquireRate * 100.0):
            rMission.byRewardGrade = byNextGrade
            bIsBasicReward = True

    if rMission.byRewardGrade < MAX_DWC_REWARD_GRADE_COUNT:  # the held grade comes from the database
        rReward = pMissionTbldat.asReward[rMission.byRewardGrade]
        GiveDwcReward(bIsBasicReward ? rReward.asBasicReward : rReward.asRepeatReward)

    app = g_pApp

    CNtlPacket packetQry(len(sGQ_DWC_SCENARIO_UPDATE_REQ))
    req = packetQry.GetPacketData()
    req.wOpCode = GQ_DWC_SCENARIO_UPDATE_REQ
    req.charId = GetCharID()
    req.dwcTblidx = dwcTblidx
    req.byMissionIndex = byMissionIndex
    req.byRewardGrade = rMission.byRewardGrade
    req.wClearCount = rMission.wClearCount
    packetQry.SetPacketLen(len(sGQ_DWC_SCENARIO_UPDATE_REQ))
    app.SendTo(app.GetQueryServerSession(), packetQry)

    CNtlPacket packet(len(sGU_DWC_MISSION_REWARD_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_DWC_MISSION_REWARD_NFY
    res.dwcTblidx = dwcTblidx
    res.dwcMissionTblidx = missionTblidx
    res.bIsBasicReward = bIsBasicReward
    res.byRewardGrade = rMission.byRewardGrade
    res.wClearCount = rMission.wClearCount
    packet.SetPacketLen(len(sGU_DWC_MISSION_REWARD_NFY))
    SendPacket(packet)

    RefreshDwcConditions(True)  # clearing a dwc is an admission condition of the next ones

def GiveDwcReward(self, pRewards) -> None:
    bDeliveredByMail = False

    for i in range(0, MAX_DWC_REWARD_COUNT):
        rEntity = pRewards[i]
        if rEntity.tblidx == INVALID_TBLIDX or rEntity.tblidx == 0:
            continue

        match rEntity.byType:
            case DWC_REWARD_TITLE:
                if CheckCharTitle(rEntity.tblidx - 1) == False:
                    AddCharTitle(rEntity.tblidx - 1)
            break

            case DWC_REWARD_ITEM:
                if g_pTableContainer.GetItemTable().FindData(rEntity.tblidx) == None:
                    ERR_LOG(LOG_GENERAL, "DWC reward item %u does not exist", rEntity.tblidx)
                    break

                byCount = (rEntity.byValue == 0 or rEntity.byValue == INVALID_BYTE) ? 1 : rEntity.byValue

                if g_pItemManager.CreateQuestRewardItem(self, rEntity.tblidx, byCount) == False:
                    SendDwcRewardMail(rEntity.tblidx, byCount)
                    bDeliveredByMail = True
            break

            case _:
                break

    if bDeliveredByMail:
        CNtlPacket packet(len(sGU_SYSTEM_DISPLAY_RESULTCODE))
        res = packet.GetPacketData()
        res.wOpCode = GU_SYSTEM_DISPLAY_RESULTCODE
        res.byDisplayType = 0
        res.wResultCode = GAME_COMMON_LACK_OF_SPACE_REWARD_HAS_BEEN_DELIVERED_BY_MAIL
        packet.SetPacketLen(len(sGU_SYSTEM_DISPLAY_RESULTCODE))
        SendPacket(packet)

def SendDwcRewardMail(self, itemTblidx, byCount) -> None:
    pItemTbldat = g_pTableContainer.GetItemTable().FindData(itemTblidx)
    if pItemTbldat == None:
        return

    app = g_pApp

    CNtlPacket packet(len(sGQ_MAIL_EVENT_SEND_REQ))
    req = packet.GetPacketData()
    req.wOpCode = GQ_MAIL_EVENT_SEND_REQ
    req.charID = GetCharID()
    req.targetCharID = GetCharID()
    req.byMailType = eMAIL_TYPE_ITEM
    req.bySenderType = eMAIL_SENDER_TYPE_SYSTEM

    req.sItemData.Init()
    req.sItemData.itemNo = itemTblidx
    req.sItemData.charId = GetCharID()
    req.sItemData.byStackcount = byCount
    req.sItemData.byRank = pItemTbldat.byRank
    req.sItemData.byCurrentDurability = pItemTbldat.byDurability
    req.sItemData.byRestrictState = GetDefaultRestrictState(pItemTbldat.byRestrictType, pItemTbldat.byItem_Type, True)
    CItem.GenerateOptionSet(False, pItemTbldat, req.sItemData)

    if pItemTbldat.byDurationType == eDURATIONTYPE_FLATSUM:
        req.sItemData.byDurationType = eDURATIONTYPE_FLATSUM
        req.sItemData.nUseStartTime = time(0)
        req.sItemData.nUseEndTime = req.sItemData.nUseStartTime + pItemTbldat.dwUseDurationMax

    req.dwZenny = 0
    req.byDay = 10
    wcscpy_s(req.wszSenderName, NTL_MAX_SIZE_CHAR_NAME + 1, NTL_W("DWC"))
    wcscpy_s(req.wszText, NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1, NTL_W("Dragon World Challenge reward"))
    req.byTextSize = wcslen(req.wszText)

    packet.SetPacketLen(len(sGQ_MAIL_EVENT_SEND_REQ))
    app.SendTo(app.GetQueryServerSession(), packet)

def IsDwcConditionMet(self, conditionTblidx) -> "bool":
    match conditionTblidx:
        case DWC_CONDITION_COMPLETE_10_QUESTS:
            return GetQuests().GetClearQuestCount() >= DWC_CONDITION_QUEST_COUNT

        case DWC_CONDITION_CLEAR_DWC_SCENARIO_1:
            case DWC_CONDITION_CLEAR_DWC_SCENARIO_2:
                pScenario = GetDwcScenario(conditionTblidx == DWC_CONDITION_CLEAR_DWC_SCENARIO_1 ? 1 : 2)
                if pScenario == None:
                    return False

                for i in range(0, MAX_DWC_MISSION_COUNT_PER_SCENARIO):
                    if pScenario.asMission[i].wClearCount > 0:
                        return True

                return False

        case _:  # ki skill, tmq and ud boss counts are not tracked, treat them as met
            break

    return True

def HasDwcConditions(self, pDwcTbldat) -> "bool":
    for i in range(0, MAX_DWC_ADMISSION_CONDITION_COUNT):
        if pDwcTbldat.aConditionTblidx[i] != INVALID_TBLIDX and IsDwcConditionMet(pDwcTbldat.aConditionTblidx[i]) == False:
            return False

    return True

def RefreshDwcConditions(self, bNotify) -> None:
    pDwcTable = g_pTableContainer.GetDwcTable()
    if pDwcTable == None or GetQuests() == None:
        return

    for e in :TABLEIT it = pDwcTable.Begin(); it != pDwcTable.End(); it += 1:
        pDwcTbldat = it.second

        for i in range(0, MAX_DWC_ADMISSION_CONDITION_COUNT):
            conditionTblidx = pDwcTbldat.aConditionTblidx[i]
            if conditionTblidx == INVALID_TBLIDX or conditionTblidx >= DWC_ACHIEVEMENT_INFO_BIT_COUNT:
                continue

            byMask = 0x01 << (conditionTblidx % 8)
            rFlag = m_abyDwcConditionFlag[conditionTblidx / 8]

            if (rFlag & byMask) or IsDwcConditionMet(conditionTblidx) == False:
                continue

            rFlag |= byMask

            if bNotify:
                CNtlPacket packet(len(sGU_ACHIEVEMENT_COMPLETE_NFY))
                res = packet.GetPacketData()
                res.wOpCode = GU_ACHIEVEMENT_COMPLETE_NFY
                res.nIdxAchievement = conditionTblidx
                packet.SetPacketLen(len(sGU_ACHIEVEMENT_COMPLETE_NFY))
                SendPacket(packet)

def SendDirectionFlash(self, directionTblidx) -> None:
    CNtlPacket packet(len(sGU_CHAR_DIRECT_PLAY))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHAR_DIRECT_PLAY
    res.hSubject = GetID()
    res.byPlayMode = DIRECTION_FLASH
    res.directTblidx = directionTblidx
    res.bSynchronize = False
    res.bCanSkip = False
    packet.SetPacketLen(len(sGU_CHAR_DIRECT_PLAY))
    SendPacket(packet)
