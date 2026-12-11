# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/PacketGameServer.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/PacketGameServer.cpp` (18030 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from .........NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlPacketUG import *  # noqa: F403 (it is fine)
from NtlPacketGM import *  # noqa: F403 (it is fine)
from NtlPacketGT import *  # noqa: F403 (it is fine)
from NtlPacketGQ import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from GameData import *  # noqa: F403 (it is fine)
from GameMain import *  # noqa: F403 (it is fine)
from SubNeighborServerInfoManager import *  # noqa: F403 (it is fine)
from NtlRandom import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from trade import *  # noqa: F403 (it is fine)
from privateshop import *  # noqa: F403 (it is fine)
from Monster import *  # noqa: F403 (it is fine)
from Guild import *  # noqa: F403 (it is fine)
from ItemPet import *  # noqa: F403 (it is fine)
from SummonPet import *  # noqa: F403 (it is fine)
from item import *  # noqa: F403 (it is fine)
from ItemDrop import *  # noqa: F403 (it is fine)
from ItemManager import *  # noqa: F403 (it is fine)
from TriggerObject import *  # noqa: F403 (it is fine)

from MerchantTable import *  # noqa: F403 (it is fine)
from HLSItemTable import *  # noqa: F403 (it is fine)
from DragonBallRewardTable import *  # noqa: F403 (it is fine)
from UseItemTable import *  # noqa: F403 (it is fine)
from QuestProbabilityTable import *  # noqa: F403 (it is fine)
from ItemDisassembleTable import *  # noqa: F403 (it is fine)
from ItemUpgradeRateNewTable import *  # noqa: F403 (it is fine)
from PortalTable import *  # noqa: F403 (it is fine)
from ItemRecipeTable import *  # noqa: F403 (it is fine)
from QuestRewardSelectTable import *  # noqa: F403 (it is fine)
from QuestRewardTable import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)
from CharTitleTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from EventSystemTable import *  # noqa: F403 (it is fine)
from ActionTable import *  # noqa: F403 (it is fine)

from DojoManager import *  # noqa: F403 (it is fine)
from RankBattle import *  # noqa: F403 (it is fine)
from PartyMatching import *  # noqa: F403 (it is fine)
from freebattle import *  # noqa: F403 (it is fine)
from gm import *  # noqa: F403 (it is fine)
from TriggerManager import *  # noqa: F403 (it is fine)
from DungeonManager import *  # noqa: F403 (it is fine)
from WpsAlgoObject import *  # noqa: F403 (it is fine)
from DynamicFieldSystemEvent import *  # noqa: F403 (it is fine)
from DragonballHunt import *  # noqa: F403 (it is fine)
from DragonballScramble import *  # noqa: F403 (it is fine)
from ExpEvent import *  # noqa: F403 (it is fine)
from HoneyBeeEvent import *  # noqa: F403 (it is fine)
from FairyEvent import *  # noqa: F403 (it is fine)

from NtlNavi import *  # noqa: F403 (it is fine)
from battle import *  # noqa: F403 (it is fine)
from DojoWar import *  # noqa: F403 (it is fine)
from BudokaiManager import *  # noqa: F403 (it is fine)
from BusSystem import *  # noqa: F403 (it is fine)
from scsManager import *  # noqa: F403 (it is fine)



#--------------------------------------------------------------------------------------//
#		WHEN RECEIVE INVALID PACKET
#--------------------------------------------------------------------------------------//
def OnInvalid(self, pPacket) -> None:
    pHeader = pPacket.GetPacketData()

    #printf("Session %u receive invalid opcode %u \n", GetHandle(), pHeader->wOpCode);


#--------------------------------------------------------------------------------------//
#		Log into Game Server
#--------------------------------------------------------------------------------------//
def RecvGameEnterReq(self, pPacket) -> None:
    app = g_pApp

    req = pPacket.GetPacketData()

    # A client that understands shared weather appends a capability tail to the request.
    m_bSharedWeatherCapable = False
    m_weatherDelivery.Reset()
    if pPacket.GetPacketDataSize() >= len(sUG_GAME_ENTER_WEATHER_REQ):
        ext = pPacket.GetPacketData()
        m_bSharedWeatherCapable = ext.dwWeatherMagic == NtlSharedWeather.CapabilityMagic and
        ext.wWeatherVersion == NtlSharedWeather.Version

    resultcode = GAME_SUCCESS
    #ERR_LOG(LOG_USER, "Account %d connected\n", req->accountId);

    if req.accountId == 0 or req.charId == 0:
        ERR_LOG(LOG_USER,"req->charId %d accountId %d invalid \n", req.charId, req.accountId)
        resultcode = GAME_INPUT_PARAMETER_WRONG
    else:
        pPlayer = g_pObjectManager.FindByAccount(req.accountId)
        if pPlayer:
            ERR_LOG(LOG_USER,"req->charId %u accountId %u ALREADY EXIST \n", req.charId, req.accountId)
            resultcode = GAME_USER_EXIST

    if resultcode == GAME_SUCCESS:
        player = g_pObjectManager.CreateCharacter(OBJTYPE_PC, req.charId)
        if player:
            player.SetCharID(req.charId)
            player.SetAccountID(req.accountId)
            player.SetClientSession(self)
            player.SetClientSessionID(self.GetHandle())

            self.SetPlayer(player)

            if req.bTutorialMode:
                player.SetTutorial(True)

            #auth check
            CNtlPacket pMaster(len(sGM_LOGIN_REQ))
            rMaster = pMaster.GetPacketData()
            rMaster.wOpCode = GM_LOGIN_REQ
            rMaster.accountId = req.accountId
            rMaster.handle = player.GetID()
            rMaster.serverChannelId = app.GetGsChannel()
            rMaster.serverId = app.GetGsServerId()
            memcpy(rMaster.abyAuthKey, req.abyAuthKey, NTL_MAX_SIZE_AUTH_KEY)
            pMaster.SetPacketLen(len(sGM_LOGIN_REQ))
            app.SendTo(app.GetMasterServerSession(), pMaster)
        else:
            ERR_LOG(LOG_USER, "Creating player failed. Disconnecting..")
            self.Disconnect(False)
    else:
        CNtlPacket packet(len(sGU_GAME_ENTER_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_GAME_ENTER_RES
        res.wResultCode = resultcode
        app.Send(GetHandle(), packet)

        self.Disconnect(False)


#--------------------------------------------------------------------------------------//
#		Enter World
#--------------------------------------------------------------------------------------//
def RecvEnterWorld(self, pPacket) -> None:
    app = g_pApp

    if not cPlayer or not cPlayer.IsInitialized():
        return

    bSendAvatarWorldInfo = True
    preWorldID = cPlayer.GetWorldID()
    bNewWorldDynamic = False

    if cPlayer.GetCharStateID() == CHARSTATE_TELEPORTING:
        bIsInRange = cPlayer.IsInRange(cPlayer.GetTeleportLoc(), NTL_MAX_RADIUS_OF_VISIBLE_AREA + 50.)

        if cPlayer.GetWorldID() == cPlayer.GetTeleportWorldID() and bIsInRange == True:  #dont send worldinfo when we teleport within 100m range
            bSendAvatarWorldInfo = False

    if bSendAvatarWorldInfo:
        # cancel dice
        cPlayer.CancelDice()

        CNtlPacket packet(len(sGU_AVATAR_WORLD_INFO))
        res = packet.GetPacketData()
        res.wOpCode = GU_AVATAR_WORLD_INFO
        res.worldInfo.sRuleInfo.byRuleType = GAMERULE_NORMAL

        pWorld = None
        bSuccess = False

        if cPlayer.GetCharStateID() == CHARSTATE_TELEPORTING:
            pWorld = app.GetGameMain().GetWorldManager().FindWorld(cPlayer.GetTeleportWorldID())
            if pWorld:
                cPlayer.GetTeleportLoc().CopyTo(res.vCurLoc)
                cPlayer.GetTeleportDir().CopyTo(res.vCurDir)
                pWorld.CopyToInfo(res.worldInfo)

                if cPlayer.GetTMQ():  #send tmq rule info if inside
                    cPlayer.GetTMQ().CopyRuleInfoTo(res.worldInfo.sRuleInfo.sTimeQuestRuleInfo)

                bSuccess = True
            else:
                ERR_LOG(LOG_GENERAL, "ERROR: Could not find WorldID %u. Teleport Failed", cPlayer.GetTeleportWorldID())
        elif cPlayer.GetTMQ() and cPlayer.IsTutorial():
            pWorld = app.GetGameMain().GetWorldManager().FindWorld(cPlayer.GetTMQ().GetWorld().GetID())
            if pWorld:
                pWorld.GetTbldat().vStart1Loc.CopyTo(res.vCurLoc)
                pWorld.GetTbldat().vStart1Dir.CopyTo(res.vCurDir)
                pWorld.CopyToInfo(res.worldInfo)

                cPlayer.GetTMQ().CopyRuleInfoTo(res.worldInfo.sRuleInfo.sTimeQuestRuleInfo)

                bSuccess = True
            else:
                ERR_LOG(LOG_GENERAL, "ERROR: Could not find WorldID %u. Teleport Failed", cPlayer.GetTMQ().GetWorld().GetID())
        else:  #login
            pWorld = app.GetGameMain().GetWorldManager().FindWorld(cPlayer.GetWorldID())
            if pWorld and pWorld.IsInBoundary(cPlayer.GetCurLoc()):
                if pWorld.GetRuleType() == GAMERULE_NORMAL or pWorld.GetRuleType() == GAMERULE_DOJO or pWorld.GetRuleType() == GAMERULE_MINORMATCH or pWorld.GetRuleType() == GAMERULE_MAJORMATCH or pWorld.GetRuleType() == GAMERULE_FINALMATCH or pWorld.GetRuleType() == GAMERULE_TEINKAICHIBUDOKAI:
                    bSuccess = True
                    cPlayer.GetCurLoc().CopyTo(res.vCurLoc)
                    cPlayer.GetCurDir().CopyTo(res.vCurDir)
                    pWorld.CopyToInfo(res.worldInfo)
                else:
                    bSuccess = True

                    pWorld.GetTbldat().outWorldLoc.CopyTo(res.vCurLoc)
                    pWorld.GetTbldat().outWorldDir.CopyTo(res.vCurDir)

                    pOutWorld = app.GetGameMain().GetWorldManager().FindWorld(pWorld.GetTbldat().outWorldTblidx)
                    if pOutWorld:
                        pOutWorld.CopyToInfo(res.worldInfo)
                    else:
                        ERR_LOG(LOG_SYSTEM, "Could not find outworldidx = %u", pWorld.GetTbldat().outWorldTblidx)

        if not bSuccess:  #if failed login/teleport then send to default position
            ERR_LOG(LOG_GENERAL, "Player %u Login/teleport failed. Use default world..", cPlayer.GetCharID())
            if app.GetGsChannel() == DOJO_CHANNEL_INDEX:
                ERR_LOG(LOG_GENERAL, "Failed to login into event channel. Disconnect player... ")
                self.Disconnect(False)
                return

            pWorld = app.GetGameMain().GetWorldManager().FindWorld(cPlayer.GetBindWorldID())
            if pWorld:
                res.vCurLoc = cPlayer.GetBindLoc()
                res.vCurDir = cPlayer.GetBindDir()
                pWorld.CopyToInfo(res.worldInfo)
            else:
                pWorld = app.GetGameMain().GetWorldManager().GetDefaultWorld()
                if pWorld:
                    app.GetGameMain().GetWorldManager().GetDefaultWorldLoc().CopyTo(res.vCurLoc)
                    app.GetGameMain().GetWorldManager().GetDefaultWorldDir().CopyTo(res.vCurDir)
                    pWorld.CopyToInfo(res.worldInfo)
                else:
                    ERR_LOG(LOG_GENERAL, "Cant find default world. Disconnect player.")
                    self.Disconnect(False)
                    return

        ERR_LOG(LOG_USER, "EnterWorld: %f %f %f, bSuccess %i, cPlayer->GetCharStateID() %u", res.vCurLoc.x, res.vCurLoc.y, res.vCurLoc.z, bSuccess, cPlayer.GetCharStateID())

        cPlayer.SetWorldID(res.worldInfo.worldID)
        cPlayer.SetCurLoc(res.vCurLoc, pWorld)
        cPlayer.SetCurDir(res.vCurDir)
        cPlayer.SetMapNameTblidx(GetNaviEngine().GetTextAllIndex(pWorld.GetNaviInstanceHandle(), res.vCurLoc.x, res.vCurLoc.z))

        bNewWorldDynamic = pWorld.GetTbldat().bDynamic

        #load dojos
        res.byDojoCount = 0
        g_pDojoManager.FillDojoData(res.sDojoData, res.byDojoCount)

        packet.SetPacketLen(len(sGU_AVATAR_WORLD_INFO))
        g_pApp.Send(GetHandle(), packet)


        #Enables / Disables sub buffs
        cPlayer.GetBuffManager().CheckSubBuffs(res.worldInfo.sRuleInfo.byRuleType)

        #load zone info
        if cPlayer.GetCurWorldZone():
            CNtlPacket pZone(len(sGU_AVATAR_ZONE_INFO))
            rZone = pZone.GetPacketData()
            rZone.wOpCode = GU_AVATAR_ZONE_INFO
            cPlayer.GetCurWorldZone().CopyToInfo(rZone.zoneInfo)
            pZone.SetPacketLen(len(sGU_AVATAR_ZONE_INFO))
            g_pApp.Send(GetHandle(), pZone)
    else:
        cPlayer.SetCurLoc(cPlayer.GetTeleportLoc(), cPlayer.GetCurWorld())
        cPlayer.SetCurDir(cPlayer.GetTeleportDir())

    CNtlPacket packet2(len(sGU_ENTER_WORLD_RES))
    res2 = packet2.GetPacketData()
    res2.wOpCode = GU_ENTER_WORLD_RES
    res2.wResultCode = GAME_SUCCESS
    packet2.SetPacketLen(len(sGU_ENTER_WORLD_RES))
    g_pApp.Send(GetHandle(), packet2)


    #remove buffs when enter dungeon like UD CCBD etc
    if cPlayer.GetCharStateID() == CHARSTATE_TELEPORTING:
        if bNewWorldDynamic and cPlayer.GetWorldID() != preWorldID:
            cPlayer.GetBuffManager().RemoveAllBuffExceptApplySelf()

    #update attributes // MAKE SURE THIS IS BELOW "REMOVEALLBUFF" to make sure stats getting updated
    cPlayer.GetCharAtt().CalculateAll()

    if bSendAvatarWorldInfo:
        #enter the world
        if app.GetGameMain().GetWorldManager().ChangeWorld(cPlayer, cPlayer.GetWorldID()) != NTL_SUCCESS:
            if app.GetGameMain().GetWorldManager().EnterObject(cPlayer, cPlayer.GetWorldID()) != NTL_SUCCESS:
                #ERR_LOG(LOG_USER, "ERROR: Char %u Enter world failed. WorldTblidx %u WorldID %u Loc(%f,%f,%f)", cPlayer->GetCharID(), res->worldInfo.tblidx, res->worldInfo.worldID, res->vCurLoc.x, res->vCurLoc.y, res->vCurLoc.z);
                return

    #we have to do this after we entered world or issues when enter rank battle
    if cPlayer.GetCharStateID() == CHARSTATE_TELEPORTING:
        cPlayer.ResetDirectPlay()  #reset teleport data
        cPlayer.event_TeleportProposal()  #reset teleport shit

    cPlayer.SendCharStateSpawning(cPlayer.GetTeleportType())  #if we dont send spawning, then player will always faint after revivin

    CNtlPacket packetEnd(len(sGU_ENTER_WORLD_COMPLETE))
    resEnd = packetEnd.GetPacketData()
    resEnd.wOpCode = GU_ENTER_WORLD_COMPLETE
    packetEnd.SetPacketLen(len(sGU_ENTER_WORLD_COMPLETE))
    g_pApp.Send(GetHandle(), packetEnd)


#--------------------------------------------------------------------------------------//
#		Character loading complete
#--------------------------------------------------------------------------------------//
def RecvLoadingCompleteNfy(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp
    #ERR_LOG(LOG_USER, "RecvLoadingCompleteNfy player %d \n", this->GetClientAccID());
    cPlayer.SetSkipSave(False)  #only start storing player data when login complete

    if m_bCashItemInfoLoaded == False:
        m_bCashItemInfoLoaded = True

        # SEND REQUEST TO DB SERVER TO LOAD CASH ITEMS
        CNtlPacket packet(len(sGQ_CASHITEM_INFO_REQ))
        res = packet.GetPacketData()
        res.wOpCode = GQ_CASHITEM_INFO_REQ
        res.accountId = cPlayer.GetAccountID()
        res.charId = cPlayer.GetCharID()
        res.handle = cPlayer.GetID()
        packet.SetPacketLen(len(sGQ_CASHITEM_INFO_REQ))
        app.SendTo(app.GetQueryServerSession(), packet)

#--------------------------------------------------------------------------------------//
#		Character ready to spawn
#--------------------------------------------------------------------------------------//
def RecvCharReadyToSpawn(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    cPlayer.InitNpcShopData()  # init npc shop data in case we teleported.
    cPlayer.SetFacingHandle(INVALID_HOBJECT)  # init facing info

    if GetUserState() == NTL_USER_STATE_ENTERING_GAME:
        SetUserState(NTL_USER_STATE_IN_GAME)

        cPlayer.UpdateMaxRpBalls()

        #anti-air stuck fix
        if cPlayer.GetAirState() == AIR_STATE_ON:
            if cPlayer.GetSkillManager().FindSkillWithSystemEffectCode(PASSIVE_AIR_MASTERY) == None and cPlayer.GetBuffManager().HasAirSkillBuff() == False:
                cPlayer.SendCharStateFalling(NTL_MOVE_NONE)

        g_pDragonballHuntEvent.LoadEvent(cPlayer)

        if cPlayer.GetDragonballScramble() == False:
            g_pDragonballScramble.LoadEvent(cPlayer)
        else:
            g_pDragonballScramble.RefreshEvent(cPlayer)

        g_pDynamicFieldSystemEvent.LoadDynamicField(cPlayer)
        g_pExpEvent.LoadEvent(cPlayer)
        g_pBudokaiManager.LoadBudokaiStateInfo(cPlayer)
        g_pHoneyBeeEvent.LoadEvent(GetHandle())
        g_pFairyEvent.LoadEvent(GetHandle())

        if cPlayer.GetCurWorld():
            if cPlayer.GetCurWorld().GetRuleType() == GAMERULE_DOJO:  #if enter dojo, then add item
                if CDojo * pDojo = g_pDojoWarManager.GetDojo(cPlayer.GetGuildID()):
                    if cPlayer.GetPlayerItemContainer().GetItemByIdx(19451) == None:
                        g_pItemManager.CreateItem(cPlayer, 19451, 1)

                    pDojo.SendSealState(GetHandle())

        #set buff states/conditions
        cPlayer.GetBuffManager().OnLoginApplyBuffs()
    else:
        cPlayer.StandUpIfPossible(cPlayer.GetCharStateID())

#--------------------------------------------------------------------------------------//
#		CHAR READY FOR COMMUNITY SERVER
#--------------------------------------------------------------------------------------//
def RecCharReadyForCommunityServerNfy(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    CNtlPacket packet(len(sGT_CHAR_READY_FOR_COMMUNITY_SERVER_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GT_CHAR_READY_FOR_COMMUNITY_SERVER_NFY
    res.charId = cPlayer.GetCharID()
    packet.SetPacketLen(len(sGT_CHAR_READY_FOR_COMMUNITY_SERVER_NFY))
    app.SendTo(app.GetChatServerSession(), packet)

#--------------------------------------------------------------------------------------//
#		Auth community Server
#--------------------------------------------------------------------------------------//
def RecvAuthKeyForCumminityServerReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    CNtlPacket packet(len(sGT_USER_AUTH_KEY_CREATED_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GT_USER_AUTH_KEY_CREATED_NFY
    res.accountId = cPlayer.GetAccountID()
    g_pServerInfoManager.GenerateAuthKey(res.abyAuthKey)  #generate auth key
    app.SendTo(app.GetChatServerSession(), packet )

#--------------------------------------------------------------------------------------//
#		TUTORIAL HINT
#--------------------------------------------------------------------------------------//
def RecvTutorialHintReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_TUTORIAL_HINT_UPDATE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_TUTORIAL_HINT_UPDATE_RES
    res.wResultCode = GAME_SUCCESS
    res.dwTutorialHint = req.dwTutorialHint
    packet.SetPacketLen( len(sGU_TUTORIAL_HINT_UPDATE_RES) )
    g_pApp.Send( GetHandle(), packet )

    cPlayer.SetTutorialHint(req.dwTutorialHint)
#--------------------------------------------------------------------------------------//
#		TUTORIAL CANCEL WAIT
#--------------------------------------------------------------------------------------//
def RecvTutorialWaitCancelReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_TUTORIAL_WAIT_CANCEL_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_TUTORIAL_WAIT_CANCEL_RES
    res.wResultCode = GAME_SUCCESS
    packet.SetPacketLen( len(sGU_TUTORIAL_WAIT_CANCEL_RES) )
    g_pApp.Send(GetHandle(), packet )
#--------------------------------------------------------------------------------------//
#		TUTORIAL QUIT
#--------------------------------------------------------------------------------------//
def RecvTutorialQuitReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_TUTORIAL_PLAY_QUIT_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_TUTORIAL_PLAY_QUIT_RES
    res.wResultCode = GAME_SUCCESS

    if cPlayer.GetTMQ() and cPlayer.GetTMQ().GetMode() == TIMEQUEST_MODE_INDIVIDUAL:  #check if inside tmq and check if inside tutorial
        if cPlayer.GetTMQ().GetState() != TIMEQUEST_GAME_STATE_END and cPlayer.GetTMQ().GetState() != TIMEQUEST_GAME_STATE_LEAVE and cPlayer.GetTMQ().GetState() != TIMEQUEST_GAME_STATE_FAIL and cPlayer.GetTMQ().GetState() != TIMEQUEST_GAME_STATE_CLOSE:
            cPlayer.GetTMQ().SetState(TIMEQUEST_GAME_STATE_LEAVE)
        else:
            res.wResultCode = GAME_FAIL
    else:
        res.wResultCode = GAME_FAIL

    packet.SetPacketLen(len(sGU_TUTORIAL_PLAY_QUIT_RES))
    g_pApp.Send(GetHandle(), packet )


#--------------------------------------------------------------------------------------//
#		GET RANK BATTLE INFO
#--------------------------------------------------------------------------------------//
def RecvRankBattleInfoReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    g_pRankbattleManager.LoadRankBattleInfo(cPlayer, req.byBattleMode)

#--------------------------------------------------------------------------------------//
#		JOIN RANK BATTLE
#--------------------------------------------------------------------------------------//
def RecvJoinRankBattleReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    g_pRankbattleManager.JoinRoom(cPlayer, req.rankBattleTblidx, req.hBoardObject)

#--------------------------------------------------------------------------------------//
#		LEAVE RANK BATTLE
#--------------------------------------------------------------------------------------//
def RecvLeaveRankBattleReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    g_pRankbattleManager.LeaveRoom(cPlayer, req.rankBattleTblidx)

#--------------------------------------------------------------------------------------//
#		Char Ready
#--------------------------------------------------------------------------------------//
def RecvCharReady(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    if cPlayer.GetCurWorld():
        if cPlayer.GetCurWorld().GetRuleType() == GAMERULE_RANKBATTLE:
            if cPlayer.GetRankBattleData().eState == RANKBATTLE_MEMBER_STATE_NONE:
                g_pRankbattleManager.EnterBattle(cPlayer)
            elif cPlayer.GetRankBattleData().eState == RANKBATTLE_MEMBER_STATE_FAINT and cPlayer.IsReviving():
                g_pRankbattleManager.UpdatePlayerState(cPlayer.GetRankBattleRoomTblidx(), cPlayer.GetRankBattleRoomId(), cPlayer, RANKBATTLE_MEMBER_STATE_ATTACKABLE)
        elif cPlayer.GetCurWorld().GetRuleType() == GAMERULE_HUNT:  #if entered ultimate dungeon and player dont have party then kick out again. Not sure if code needed.
            if cPlayer.GetUD() and cPlayer.GetUD().GetWorld() and cPlayer.GetParty() == None:
                ERR_LOG(LOG_USER, "Player %u entered ultimate dungeon without a party..", cPlayer.GetCharID())
                pWorld = cPlayer.GetUD().GetWorld()
                cPlayer.StartTeleport(pWorld.GetTbldat().outWorldLoc, pWorld.GetTbldat().outWorldDir, pWorld.GetTbldat().outWorldTblidx, TELEPORT_TYPE_DUNGEON)
        elif cPlayer.GetCurWorld().GetRuleType() == GAMERULE_SKD:  #tell how many sky dungeon entries are left today
            if cPlayer.IsReviving() == False:
                cPlayer.SendSkyDungeonLimitCountNfy()
        elif cPlayer.GetCurWorld().GetRuleType() == GAMERULE_DOJO:  #when spawn in dojo map, then fill lp and ep
            cPlayer.UpdateCurLP(cPlayer.GetMaxLP(), True, False)
            cPlayer.UpdateCurEP(cPlayer.GetMaxEP(), True, False)

            if CDojo * pDojo = g_pDojoWarManager.GetDojo(cPlayer.GetGuildID()):
                pDojo.SendSealState(GetHandle())
        elif cPlayer.GetCurWorld().GetRuleType() == GAMERULE_MINORMATCH:
            if cPlayer.GetBudokaiPcState() == MATCH_MEMBER_STATE_RESCUE and cPlayer.IsReviving():
                g_pBudokaiManager.MinorMatchUpdatePlayerState(MATCH_MEMBER_STATE_NORMAL, cPlayer)

                cPlayer.UpdateCurLP(cPlayer.GetMaxLP(), True, False)
                cPlayer.UpdateCurEP(cPlayer.GetMaxEP(), True, False)
        elif cPlayer.GetCurWorld().GetRuleType() == GAMERULE_MAJORMATCH:
            if cPlayer.GetBudokaiPcState() == MATCH_MEMBER_STATE_RESCUE and cPlayer.IsReviving():
                g_pBudokaiManager.MajorMatchUpdatePlayerState(MATCH_MEMBER_STATE_NORMAL, cPlayer)
        elif cPlayer.GetCurWorld().GetRuleType() == GAMERULE_FINALMATCH:
            if cPlayer.GetBudokaiPcState() == MATCH_MEMBER_STATE_RESCUE and cPlayer.IsReviving():
                g_pBudokaiManager.FinalMatchUpdatePlayerState(MATCH_MEMBER_STATE_NORMAL, cPlayer)

    if cPlayer.GetCharStateID() != CHARSTATE_FALLING:  #if dont do this, then char will be unable to attack after spawning with "sendcharstatespawning"
        cPlayer.StandUpIfPossible(cPlayer.GetCharStateID())

    cPlayer.SetIsReviving(False)

    # The client has loaded the world: send its weather now instead of waiting for the next change.
    if cPlayer.GetCurWorld():
        cPlayer.GetCurWorld().SendSharedWeather(cPlayer, True)

    cPlayer.SetTeleportLoc(CNtlVector.ZERO)
    cPlayer.SetTeleportDir(CNtlVector.ZERO)
    cPlayer.SetTeleportWorldID(INVALID_WORLDID)

#--------------------------------------------------------------------------------------//
#		REVIVE CHARACTER
#--------------------------------------------------------------------------------------//
def RecvCharRevivalReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    wResultcode = GAME_SUCCESS

    if not cPlayer.IsFainting():
        wResultcode = GAME_FAIL
        ERR_LOG(LOG_GENERAL, "ERROR: USER IS NOT IN FAINT. CHAR ID %u STATE ID %u", cPlayer.GetCharID(), cPlayer.GetCharStateID())
    else:
        if cPlayer.GetCurWorld():
            if cPlayer.GetCurWorld().GetRuleType() == GAMERULE_RANKBATTLE or cPlayer.GetCurWorld().GetRuleType() == GAMERULE_MINORMATCH or cPlayer.GetCurWorld().GetRuleType() == GAMERULE_MAJORMATCH or cPlayer.GetCurWorld().GetRuleType() == GAMERULE_FINALMATCH:
                wResultcode = GAME_FAIL
            elif cPlayer.GetCurWorld().GetRuleType() == GAMERULE_DOJO:
                pDojo = g_pDojoManager.GetDojo(cPlayer.GetGuildID())
                if pDojo:
                    cPlayer.Revival(cPlayer.GetCurWorld().GetTbldat().vStart2Loc, cPlayer.GetWorldID(), REVIVAL_TYPE_SPECIFIED_POSITION, TELEPORT_TYPE_DOJO)  #if dojo found then spawn at defender loc
                else:
                    cPlayer.Revival(cPlayer.GetCurWorld().GetTbldat().vStart1Loc, cPlayer.GetWorldID(), REVIVAL_TYPE_SPECIFIED_POSITION, TELEPORT_TYPE_DOJO)  #if no dojo found then spawn at attacker loc
            elif cPlayer.GetCurWorld().GetRuleType() == GAMERULE_CCBATTLEDUNGEON:
                if cPlayer.GetCCBD():
                    pWorld = cPlayer.GetCCBD().GetWorld()
                    if pWorld:
                        if cPlayer.GetParty():
                            cPlayer.LeaveParty()  #here we leave party and get teleported out
                        else:
                            cPlayer.StartTeleport(pWorld.GetTbldat().outWorldLoc, cPlayer.GetCurDir(), pWorld.GetTbldat().outWorldTblidx, TELEPORT_TYPE_WORLD_MOVE)
                    else:
                        wResultcode = GAME_WORLD_NOT_FOUND
                else:
                    wResultcode = GAME_FAIL
            elif cPlayer.GetCurWorld().GetRuleType() == GAMERULE_DWC:  #the dwc goes on, get up where the player fell
                if cPlayer.GetDWC():
                    cPlayer.Revival(cPlayer.GetCurLoc(), cPlayer.GetWorldID(), REVIVAL_TYPE_CURRENT_POSITION, TELEPORT_TYPE_DUNGEON)
                else:
                    wResultcode = GAME_FAIL
            elif cPlayer.GetCurWorld().GetRuleType() == GAMERULE_HUNT:
                if cPlayer.GetUD():
                    pWorld = cPlayer.GetUD().GetWorld()
                    if pWorld:
                        cPlayer.Revival(pWorld.GetTbldat().vStart1Loc, pWorld.GetID(), REVIVAL_TYPE_SPECIFIED_POSITION, TELEPORT_TYPE_DUNGEON)
                    else:
                        wResultcode = GAME_WORLD_NOT_FOUND
                else:
                    wResultcode = GAME_FAIL
            elif req.byRevivalRequestType == DBO_REVIVAL_REQUEST_TYPE_CURRENT_POSITION:  #only allow respawn in current pos while in TLQ
                if cPlayer.GetTLQ():
                    cPlayer.Revival(cPlayer.GetCurLoc(), cPlayer.GetWorldID(), REVIVAL_TYPE_CURRENT_POSITION, TELEPORT_TYPE_DUNGEON)
                else:
                    wResultcode = GAME_FAIL
                    ERR_LOG(LOG_USER, "Can not revival. req->byRevivalRequestType = DBO_REVIVAL_REQUEST_TYPE_CURRENT_POSITION. WorldTblidx %u, Location (%f,%f,%f)", cPlayer.GetWorldTblidx(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().y, cPlayer.GetCurLoc().z)
            else:
                pass  # TODO(snake): port the rest of this
        else:
            wResultcode = GAME_FAIL

    CNtlPacket packet(len(sGU_CHAR_REVIVAL_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHAR_REVIVAL_RES
    res.wResultCode = wResultcode
    packet.SetPacketLen(len(sGU_CHAR_REVIVAL_RES))
    g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#	Char Move         (THIS FUNCTION CALLED WHEN PLAYER START AND STOP MOVING)
#--------------------------------------------------------------------------------------//
def RecvCharMove(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp
    req = pPacket.GetPacketData()

    if cPlayer.GetFacingHandle() != INVALID_HOBJECT:
        #ERR_LOG(LOG_USER, "Player %u received move packet while facing an NPC", cPlayer->GetCharID());
        return  # error handling

    if cPlayer.GetAirState() == AIR_STATE_ON:
        #ERR_LOG(LOG_USER, "Player %u received move packet while air state", cPlayer->GetCharID());
        return

    if req.byMoveDirection > NTL_MOVE_R_TURN_R:
        #ERR_LOG(LOG_USER, "Player %u send wrong movedirection %u", cPlayer->GetCharID(), req->byMoveDirection);
        return

    # check move flag
    if req.byMoveDirection > NTL_MOVE_NONE:  # start move or change move
        if cPlayer.GetStateManager().CanCharStateTransition(CHARSTATE_MOVING) == False:
            #ERR_LOG(LOG_USER, "Player %u cant go CHARSTATE_MOVING with current state %u", cPlayer->GetCharID(), cPlayer->GetCharStateID());
            return

        if cPlayer.GetMoveFlag() != NTL_MOVE_FLAG_INVALID and cPlayer.GetMoveFlag() > NTL_MOVE_FLAG_SWIM:
            #ERR_LOG(LOG_USER, "Player %u is wrong move flag %u", cPlayer->GetCharID(), cPlayer->GetMoveFlag());
            return

        # check char-condition
        qwCondition = cPlayer.GetStateManager().GetConditionState()
        if BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_TAUNT) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_DIRECT_PLAY) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_CONFUSED) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_TERROR) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_AFTEREFFECT):
            #ERR_LOG(LOG_USER, "Player %u tried moving in wrong condition (flag)%u", cPlayer->GetCharID(), qwCondition);
            return
    elif req.byMoveDirection == NTL_MOVE_NONE:  # stop move
        #
        # here we must check state because when leaving movement state (example go stun), the move flag is invalid (same as standing)
        if cPlayer.GetMoveFlag() == NTL_MOVE_FLAG_FLY or cPlayer.GetMoveFlag() == NTL_MOVE_FLAG_FLY_DASH or cPlayer.GetMoveFlag() == NTL_MOVE_FLAG_FLY_ACCEL or cPlayer.GetMoveFlag() == NTL_MOVE_FLAG_FLY_QUICK_DOWN or cPlayer.GetMoveFlag() == NTL_MOVE_FLAG_JUMP or cPlayer.GetMoveFlag() == NTL_MOVE_FLAG_FALLING:
            #ERR_LOG(LOG_USER, "Player %u is wrong move flag %u", cPlayer->GetCharID(), cPlayer->GetMoveFlag());
            return

        if cPlayer.GetCharStateID() != CHARSTATE_SITTING and cPlayer.GetCharStateID() != CHARSTATE_MOVING and cPlayer.GetCharStateID() != CHARSTATE_DESTMOVE and cPlayer.GetCharStateID() != CHARSTATE_FOLLOWING and cPlayer.GetCharStateID() != CHARSTATE_DASH_PASSIVE:
            #ERR_LOG(LOG_USER, "Player %u is wrong state %u", cPlayer->GetCharID(), cPlayer->GetCharStateID());
            return

    vLoc: "CNtlVector" = None
    NtlLocationDecompress(req.vCurLoc, vLoc.x, vLoc.y, vLoc.z)

    #to do: speed hack check

    if cPlayer.SetCurLoc(vLoc, cPlayer.GetCurWorld()):
        vDir: "CNtlVector" = None
        NtlDirectionDecompress(req.vCurDir, vDir.x, vDir.y, vDir.z)

        if vDir.IsInvalid() == False:
            cPlayer.SetCurDir(vDir)

        if req.byMoveDirection == 0:
            cPlayer.SendCharStateStanding()
        else:
            byNewMoveFlag = cPlayer.GetMoveFlag()

            if cPlayer.GetMoveFlag() == NTL_MOVE_FLAG_INVALID:  # to do: add swimming check
                byNewMoveFlag = NTL_MOVE_FLAG_RUN

            cPlayer.SendCharStateMoving(req.byMoveDirection, byNewMoveFlag, True)
    else:
        ERR_LOG(LOG_HACK, "Player: %u seems to be location hacking. CurLoc: %f, %f, %f NewLoc: %f %f %f", cPlayer.GetCharID(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().y, cPlayer.GetCurLoc().z, vLoc.x, vLoc.y, vLoc.z)

#--------------------------------------------------------------------------------------//
#		Char Air Move
#--------------------------------------------------------------------------------------//
def RecvCharAirMove(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    if cPlayer.GetAirState() == AIR_STATE_OFF:
        ERR_LOG(LOG_USER, "Player %u received air move packet while not air state", cPlayer.GetCharID())
        return

    if req.byMoveDirection > NTL_MOVE_R_TURN_R:
        ERR_LOG(LOG_USER, "Player %u send wrong movedirection %u", cPlayer.GetCharID(), req.byMoveDirection)
        return

    # check move flag
    if req.byMoveDirection > NTL_MOVE_NONE:
        if cPlayer.GetStateManager().CanCharStateTransition(CHARSTATE_MOVING) == False:
            ERR_LOG(LOG_USER, "Player %u cant go CHARSTATE_MOVING with current state %u", cPlayer.GetCharID(), cPlayer.GetCharStateID())
            return

        if cPlayer.GetMoveFlag() != NTL_MOVE_FLAG_INVALID and (cPlayer.GetMoveFlag() < NTL_MOVE_FLAG_FLY or cPlayer.GetMoveFlag() > NTL_MOVE_FLAG_FLY_ACCEL):
            #ERR_LOG(LOG_USER, "Player %u is wrong move flag %u", cPlayer->GetCharID(), cPlayer->GetMoveFlag());
            return
    elif req.byMoveDirection == NTL_MOVE_NONE:
        if cPlayer.GetCharStateID() != CHARSTATE_MOVING and cPlayer.GetCharStateID() != CHARSTATE_DESTMOVE and cPlayer.GetCharStateID() != CHARSTATE_FOLLOWING and cPlayer.GetCharStateID() != CHARSTATE_AIR_JUMP and cPlayer.GetCharStateID() != CHARSTATE_AIR_DASH_ACCEL:
            #ERR_LOG(LOG_USER, "Player %u is wrong state %u", cPlayer->GetCharID(), cPlayer->GetCharStateID());
            return

        if cPlayer.GetMoveFlag() < NTL_MOVE_FLAG_FLY or cPlayer.GetMoveFlag() > NTL_MOVE_FLAG_FLY_ACCEL:
            #ERR_LOG(LOG_USER, "Player %u is wrong move flag %u", cPlayer->GetCharID(), cPlayer->GetMoveFlag());
            return

    #to do: speed hack check

    vLoc: "CNtlVector" = None
    NtlLocationDecompress(req.vCurLoc, vLoc.x, vLoc.y, vLoc.z)

    if cPlayer.SetCurLoc(vLoc, cPlayer.GetCurWorld()):
        vDir: "CNtlVector" = None
        NtlDirectionDecompress(req.vCurDir, vDir.x, vDir.y, vDir.z)

        if vDir.IsInvalid() == False:
            cPlayer.SetCurDir(vDir)

        if req.byMoveDirection == NTL_MOVE_NONE:
            cPlayer.SendCharStateStanding()
        else:
            cPlayer.SendCharStateMoving(req.byMoveDirection, NTL_MOVE_FLAG_FLY, True)
    else:
        ERR_LOG(LOG_HACK, "Player: %u seems to be location hacking. CurLoc: %f, %f, %f NewLoc: %f %f %f", cPlayer.GetCharID(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().y, cPlayer.GetCurLoc().z, vLoc.x, vLoc.y, vLoc.z)
#--------------------------------------------------------------------------------------//
#		Char Destination Move
#--------------------------------------------------------------------------------------//
def RecvCharDestMove(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    if cPlayer.GetStateManager().CanCharStateTransition(CHARSTATE_DESTMOVE) == False:
        ERR_LOG(LOG_USER, "Player %u cant go CHARSTATE_DESTMOVE with current state %u", cPlayer.GetCharID(), cPlayer.GetCharStateID())
        return

    if cPlayer.GetFacingHandle() != INVALID_HOBJECT:
        ERR_LOG(LOG_USER, "Player %u received move packet while facing an NPC", cPlayer.GetCharID())
        return  # error handling

    # check char-condition
    qwCondition = cPlayer.GetStateManager().GetConditionState()
    if BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_TAUNT) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_DIRECT_PLAY) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_CONFUSED) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_TERROR) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_AFTEREFFECT):
        ERR_LOG(LOG_USER, "Player %u tried moving in wrong condition (flag)%u", cPlayer.GetCharID(), qwCondition)
        return

    vLoc: "CNtlVector" = None
    NtlLocationDecompress(req.vCurLoc, vLoc.x, vLoc.y, vLoc.z)

    # to do: speed hack check


    if cPlayer.SetCurLoc(vLoc, cPlayer.GetCurWorld()):
        destloc: "sVECTOR3" = None
        NtlLocationDecompress(req.vDestLoc, destloc.x, destloc.y, destloc.z)

        CNtlPacket pStatePacket(len(sGU_UPDATE_CHAR_STATE))
        res2 = pStatePacket.GetPacketData()
        res2.wOpCode = GU_UPDATE_CHAR_STATE
        res2.handle = cPlayer.GetID()
        res2.sCharState.sCharStateBase.byStateID = CHARSTATE_DESTMOVE
        cPlayer.GetStateManager().CopyAspectTo(res2.sCharState.sCharStateBase.aspectState)
        vLoc.CopyTo(res2.sCharState.sCharStateBase.vCurLoc)
        cPlayer.GetCurDir().CopyTo(res2.sCharState.sCharStateBase.vCurDir)
        res2.sCharState.sCharStateBase.eAirState = cPlayer.GetAirState()
        res2.sCharState.sCharStateBase.bFightMode = cPlayer.GetFightMode()
        res2.sCharState.sCharStateBase.dwConditionFlag = cPlayer.GetConditionState()
        res2.sCharState.sCharStateBase.dwStateTime = 0
        res2.sCharState.sCharStateDetail.sCharStateDestMove.actionPatternIndex = INVALID_ACTIONPATTERNID
        res2.sCharState.sCharStateDetail.sCharStateDestMove.avDestLoc[0].x = destloc.x
        res2.sCharState.sCharStateDetail.sCharStateDestMove.avDestLoc[0].y = destloc.y
        res2.sCharState.sCharStateDetail.sCharStateDestMove.avDestLoc[0].z = destloc.z
        res2.sCharState.sCharStateDetail.sCharStateDestMove.bHaveSecondDestLoc = False
        res2.sCharState.sCharStateDetail.sCharStateDestMove.byDestLocCount = 1
        res2.sCharState.sCharStateDetail.sCharStateDestMove.byMoveFlag = NTL_MOVE_FLAG_RUN  # to do: check if swimming
        pStatePacket.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

        if cPlayer.GetStateManager().CopyFrom(res2.sCharState):
            cPlayer.Broadcast(pStatePacket)
    else:
        ERR_LOG(LOG_HACK, "Player: %u seems to be location hacking. CurLoc: %f, %f, %f NewLoc: %f %f %f", cPlayer.GetCharID(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().y, cPlayer.GetCurLoc().z, vLoc.x, vLoc.y, vLoc.z)

#--------------------------------------------------------------------------------------//
#		Char air move sync
#--------------------------------------------------------------------------------------//
def RecvCharAirMoveSync(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if not cPlayer or not cPlayer.IsInitialized():
        return

    vLoc: "CNtlVector" = None
    NtlLocationDecompress(req.vCurLoc, vLoc.x, vLoc.y, vLoc.z)

    if cPlayer.SetCurLoc(vLoc, cPlayer.GetCurWorld()):
        sDir: "CNtlVector" = None
        NtlDirectionDecompress(req.vCurDir, sDir.x, sDir.y, sDir.z)

        if sDir.IsInvalid():
            return

        cPlayer.SetCurDir(sDir)

        CNtlPacket packet(len(sGU_CHAR_AIR_MOVE_SYNC))
        res = packet.GetPacketData()
        res.wOpCode = GU_CHAR_AIR_MOVE_SYNC
        res.handle = cPlayer.GetID()
        res.vCurDir = req.vCurDir
        res.vCurLoc = req.vCurLoc
        packet.SetPacketLen(len(sGU_CHAR_AIR_MOVE_SYNC))
        cPlayer.Broadcast(packet, cPlayer)
    else:
        ERR_LOG(LOG_HACK, "Player: %u seems to be location hacking. CurLoc: %f, %f, %f NewLoc: %f %f %f", cPlayer.GetCharID(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().y, cPlayer.GetCurLoc().z, vLoc.x, vLoc.y, vLoc.z)

#--------------------------------------------------------------------------------------//
#		Char location sync
#--------------------------------------------------------------------------------------//
def RecvCharLocationSync(self, pPacket) -> None:
    app = g_pApp
    req = pPacket.GetPacketData()

    if not cPlayer or not cPlayer.IsInitialized():
        return

    vLoc: "CNtlVector" = None
    NtlLocationDecompress(req.vCurLoc, vLoc.x, vLoc.y, vLoc.z)

    # The client sends this every half second while it runs. One still on its way when the server
    # stopped the player (pulled, stunned, knocked down, ...) must not move it back.
    byState = cPlayer.GetCharStateID()
    if cPlayer.GetAirState() != AIR_STATE_OFF or (byState != CHARSTATE_MOVING and byState != CHARSTATE_DESTMOVE and byState != CHARSTATE_FOLLOWING):
        return

    # A server side move can still be on its way to the client, so like tw a far position is only
    # logged and dropped.
    fMovedDistance = NtlGetDistance(cPlayer.GetCurLoc(), vLoc)  # get distance from server and client
    if fMovedDistance > DBO_DISTANCE_CHECK_TOLERANCE * 2.:
        ERR_LOG(LOG_HACK, "Player: %u seems to be speed hacking. Distance: %f CurLoc: %f, %f, %f NewLoc: %f %f %f", cPlayer.GetCharID(), fMovedDistance, cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().y, cPlayer.GetCurLoc().z, vLoc.x, vLoc.y, vLoc.z)
        return

    if cPlayer.SetCurLoc(vLoc, cPlayer.GetCurWorld()):
        sDir: "CNtlVector" = None
        NtlDirectionDecompress(req.vCurDir, sDir.x, sDir.y, sDir.z)

        if sDir.IsInvalid() == False:
            cPlayer.SetCurDir(sDir)

        # let the others correct their copy of the moving player (the client handles this packet as
        # a move sync, on the ground as well as in the air)
        if True:  # scoped block (python does not have those, so here is an if)
            CNtlPacket packet(len(sGU_CHAR_AIR_MOVE_SYNC))
            res = packet.GetPacketData()
            res.wOpCode = GU_CHAR_AIR_MOVE_SYNC
            res.handle = cPlayer.GetID()
            res.vCurLoc = req.vCurLoc
            res.vCurDir = req.vCurDir
            packet.SetPacketLen(len(sGU_CHAR_AIR_MOVE_SYNC))
            cPlayer.Broadcast(packet, cPlayer)
    else:
        ERR_LOG(LOG_HACK, "Player: %u seems to be location hacking. CurLoc: %f, %f, %f NewLoc: %f %f %f", cPlayer.GetCharID(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().y, cPlayer.GetCurLoc().z, vLoc.x, vLoc.y, vLoc.z)
        self.Disconnect(False)

#--------------------------------------------------------------------------------------//
#		Char Change Heading
#--------------------------------------------------------------------------------------//
def RecvCharChangeHeading(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if not cPlayer or not cPlayer.IsInitialized():
        return

    if cPlayer.IsFainting():
        return

    sDir: "CNtlVector" = None
    NtlDirectionDecompress(req.vCurrentHeading, sDir.x, sDir.y, sDir.z)

    if sDir.IsInvalid():
        return

    cPlayer.SetLastCameraMoveTick()  # set last camera tick | << ANTI BOT CHECK

    cPlayer.SetCurDir(sDir)

    CNtlPacket packet(len(sGU_CHAR_CHANGE_HEADING))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHAR_CHANGE_HEADING
    res.handle = cPlayer.GetID()
    res.vNewHeading = req.vCurrentHeading
    cPlayer.Broadcast(packet, cPlayer)  #dont send to ourself or there will be issues when dashing


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecvCharMoveCollision(self, pPacket) -> None:
    app = g_pApp
    req = pPacket.GetPacketData()

    if not cPlayer or not cPlayer.IsInitialized():
        return

    # The tw client reports the collision again every half second while it stays blocked, every
    # report moves the others' copy of the character (and stops the server move prediction).
    vLoc: "CNtlVector" = None
    NtlLocationDecompress(req.vCurLoc, vLoc.x, vLoc.y, vLoc.z)

    # same tolerance as the location sync, a collision report must not move the player far away
    fMovedDistance = NtlGetDistance(cPlayer.GetCurLoc(), vLoc)
    if fMovedDistance > DBO_DISTANCE_CHECK_TOLERANCE * 2.:
        ERR_LOG(LOG_HACK, "Player: %u move collision too far. Distance: %f CurLoc: %f, %f, %f NewLoc: %f %f %f", cPlayer.GetCharID(), fMovedDistance, cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().y, cPlayer.GetCurLoc().z, vLoc.x, vLoc.y, vLoc.z)
        return

    if cPlayer.SetCurLoc(vLoc, cPlayer.GetCurWorld()):
        cPlayer.SetCollision(True)

        vDir: "CNtlVector" = None
        NtlDirectionDecompress(req.vCurDir, vDir.x, vDir.y, vDir.z)

        if vDir.IsInvalid():
            return

        cPlayer.SetCurDir(vDir)

        fForcedSpeed = req.fMoveRate
        if not (fForcedSpeed >= 0.0):  # negative or NaN
            fForcedSpeed = 0.0
        elif fForcedSpeed > 1.0:
            fForcedSpeed = 1.0

        CNtlPacket packet(len(sGU_CHAR_MOVE_COLLISION))
        res = packet.GetPacketData()
        res.wOpCode = GU_CHAR_MOVE_COLLISION
        res.handle = cPlayer.GetID()
        res.vCurLoc = req.vCurLoc
        res.vCurDir = req.vCurDir
        res.vDirForced = req.vCurDir  # the tw client keeps moving the character along its heading
        res.fForcedSpeed = fForcedSpeed
        packet.SetPacketLen(len(sGU_CHAR_MOVE_COLLISION))
        cPlayer.Broadcast(packet, cPlayer)  # the reporting client moved itself already
    else:
        ERR_LOG(LOG_HACK, "Player: %u seems to be location hacking. CurLoc: %f, %f, %f NewLoc: %f %f %f", cPlayer.GetCharID(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().y, cPlayer.GetCurLoc().z, vLoc.x, vLoc.y, vLoc.z)

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecvCharMoveCollisionEnd(self, pPacket) -> None:
    app = g_pApp

    req = pPacket.GetPacketData()

    if not cPlayer or not cPlayer.IsInitialized():
        return

    if cPlayer.GetCollision():
        vLoc: "CNtlVector" = None
        NtlLocationDecompress(req.vCurLoc, vLoc.x, vLoc.y, vLoc.z)

        if cPlayer.SetCurLoc(vLoc, cPlayer.GetCurWorld()):
            cPlayer.SetCollision(False)

            CNtlPacket packet(len(sGU_CHAR_MOVE_COLLISION_END))
            res = packet.GetPacketData()
            res.wOpCode = GU_CHAR_MOVE_COLLISION_END
            res.handle = cPlayer.GetID()
            res.vCurLoc = req.vCurLoc
            packet.SetPacketLen(len(sGU_CHAR_MOVE_COLLISION_END))
            cPlayer.Broadcast(packet)
        else:
            ERR_LOG(LOG_HACK, "Player: %u seems to be location hacking. CurLoc: %f, %f, %f NewLoc: %f %f %f", cPlayer.GetCharID(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().y, cPlayer.GetCurLoc().z, vLoc.x, vLoc.y, vLoc.z)

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecvCharStandingSlip(self, pPacket) -> None:
    pass  # TODO(snake): port the rest of this
    #sUG_CHAR_STANDING_SLIP * req = (sUG_CHAR_STANDING_SLIP *)pPacket->GetPacketData();

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecvCharStandingSlipEnd(self, pPacket) -> None:
    pass  # TODO(snake): port the rest of this
    #sUG_CHAR_STANDING_SLIP_END * req = (sUG_CHAR_STANDING_SLIP_END *)pPacket->GetPacketData();


#--------------------------------------------------------------------------------------//
#		Char Jump
#--------------------------------------------------------------------------------------//
def RecvCharJump(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    #printf("sUG_CHAR_JUMP: byMoveDirection = %u \n", req->byMoveDirection);

    if cPlayer.GetFacingHandle() != INVALID_HOBJECT:
        ERR_LOG(LOG_USER, "Player %u received jump packet while facing an NPC", cPlayer.GetCharID())
        return  # error handling

    match req.byMoveDirection:
        case NTL_MOVE_NONE:  # jump up
            case NTL_MOVE_F:  #jump front
                case NTL_MOVE_B:  # jump back
                    case NTL_MOVE_L:  #jump left
                        case NTL_MOVE_R:  # jump right
                            case NTL_MOVE_TURN_L:  # jump up & turn left
                                case NTL_MOVE_TURN_R:  # jump up & turn right
                                    case NTL_MOVE_L_TURN_L_JUMP:
                                        case NTL_MOVE_L_TURN_R_JUMP:
                                            case NTL_MOVE_R_TURN_L_JUMP:
                                                case NTL_MOVE_R_TURN_R_JUMP:
                                                    case NTL_MOVE_F_TURN_L_JUMP:  # Forward + Turning Left + Jump
                                                        case NTL_MOVE_F_TURN_R_JUMP:  # Forward + Turning Right + Jump
                                                            case NTL_MOVE_B_TURN_L_JUMP:  # Backward + Turning Left + Jump
                                                                case NTL_MOVE_B_TURN_R_JUMP:  # Backward + Turning Right + Jump
                                                                    break

        case _:
            ERR_LOG(LOG_USER, "Player %u send wrong move-direction %u", cPlayer.GetCharID(), req.byMoveDirection)
            return

    # check aspect state
    byAspect = cPlayer.GetAspectStateId()
    if byAspect != ASPECTSTATE_SUPER_SAIYAN and byAspect != ASPECTSTATE_PURE_MAJIN and byAspect != ASPECTSTATE_KAIOKEN and byAspect != ASPECTSTATE_INVALID:
        ERR_LOG(LOG_USER, "Player %u has invalid aspectstate ID", cPlayer.GetCharID(), byAspect)
        return

    # check if valid state
    if cPlayer.GetCharStateID() == CHARSTATE_STANDING:
        if req.byMoveDirection != NTL_MOVE_NONE:
            ERR_LOG(LOG_USER, "Player %u tried illegal jumping (dir: %u) while standing", cPlayer.GetCharID(), req.byMoveDirection)
            return
    elif cPlayer.GetCharStateID() == CHARSTATE_MOVING:
        if req.byMoveDirection == NTL_MOVE_NONE:
            ERR_LOG(LOG_USER, "Player %u tried jumping into air while moving", cPlayer.GetCharID())
            return

        if req.byMoveDirection != cPlayer.GetMoveDirection():
            byFixedDir = Dbo_MoveDirectionToJumpDirection(cPlayer.GetMoveDirection(), NTL_MOVE_NONE)

            if byFixedDir != req.byMoveDirection:
                ERR_LOG(LOG_USER, "Player %u move direction %u is different than requested jump direction %u (byFixedDir: %u)", cPlayer.GetCharID(), cPlayer.GetMoveDirection(), req.byMoveDirection, byFixedDir)
                return
    elif cPlayer.GetCharStateID() == CHARSTATE_DESTMOVE:
        if req.byMoveDirection != NTL_MOVE_F:
            ERR_LOG(LOG_USER, "Player %u requested jump direction %u is not allowed", cPlayer.GetCharID(), req.byMoveDirection)
            return
    elif cPlayer.GetCharStateID() == CHARSTATE_FOLLOWING:
        if req.byMoveDirection == NTL_MOVE_NONE:
            ERR_LOG(LOG_USER, "Player %u tried jumping into air while following", cPlayer.GetCharID())
            return

        if req.byMoveDirection != NTL_MOVE_F:
            ERR_LOG(LOG_USER, "Player %u requested jump direction %u is not allowed", cPlayer.GetCharID(), req.byMoveDirection)
            return
    elif cPlayer.GetStateManager().CanCharStateTransition(CHARSTATE_MOVING) == False:  # check current char state)
        ERR_LOG(LOG_USER, "Player %u cant go CHARSTATE_MOVING with current state %u", cPlayer.GetCharID(), cPlayer.GetCharStateID())
        return

    vLoc: "CNtlVector" = None
    NtlLocationDecompress(req.vCurLoc, vLoc.x, vLoc.y, vLoc.z)

    # to do: check time for anti speed-hack

    if cPlayer.SetCurLoc(vLoc, cPlayer.GetCurWorld()):
        sDir: "CNtlVector" = None
        NtlDirectionDecompress(req.vCurDir, sDir.x, sDir.y, sDir.z)

        if sDir.IsInvalid():  # check direction
            ERR_LOG(LOG_USER, "Player %u jumps illegal direction (%f,%f,%f)", cPlayer.GetCharID(), sDir.x, sDir.y, sDir.z)
            return

        cPlayer.SetCurDir(sDir)

        CNtlVector vCurDir(cPlayer.GetCurDir())
        if cPlayer.JumpStart(vCurDir):
            svHeading: "CNtlVector" = None
            cPlayer.GetJumpHeading().CopyTo(svHeading.x, svHeading.y, svHeading.z)

            CNtlPacket packet(len(sGU_CHAR_JUMP))
            res = packet.GetPacketData()
            res.wOpCode = GU_CHAR_JUMP
            res.handle = cPlayer.GetID()
            NtlDirectionCompress(res.vJumpDir, svHeading.x, svHeading.y, svHeading.z)
            res.vCurrentHeading = req.vCurDir
            res.byMoveDirection = req.byMoveDirection
            packet.SetPacketLen(len(sGU_CHAR_JUMP))
            cPlayer.BroadcastToNeighbor(packet)  # broadcast to others
    else:
        ERR_LOG(LOG_HACK, "Player: %u seems to be location hacking. CurLoc: %f, %f, %f NewLoc: %f %f %f", cPlayer.GetCharID(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().y, cPlayer.GetCurLoc().z, vLoc.x, vLoc.y, vLoc.z)
#--------------------------------------------------------------------------------------//
#		Char Jump END
#--------------------------------------------------------------------------------------//
def RecvCharJumpEnd(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    if cPlayer.GetMoveFlag() != NTL_MOVE_FLAG_JUMP:  # check if char is jumping
        ERR_LOG(LOG_USER, "player %u is not jumping state (cur move flag: %u)", cPlayer.GetCharID(), cPlayer.GetMoveFlag())

        return

    if cPlayer.GetAirState() == AIR_STATE_OFF:  # check if we are currently NOT flying
        cPlayer.JumpEnd()

        cPlayer.SendCharStateStanding()

    CNtlPacket packet(len(sGU_CHAR_JUMP_END))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHAR_JUMP_END
    res.handle = cPlayer.GetID()
    packet.SetPacketLen(len(sGU_CHAR_JUMP_END))
    cPlayer.BroadcastToNeighbor(packet)

#--------------------------------------------------------------------------------------//
#		Char AIR Jump
#--------------------------------------------------------------------------------------//
def RecvCharAirJump(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    qwCondition = cPlayer.GetStateManager().GetConditionState()
    wResultCode = GAME_FAIL

    if req.byMoveDirection < NTL_MOVE_HEIGHT_UP or req.byMoveDirection > NTL_MOVE_HEIGHT_UP_R:  # check direction
        ERR_LOG(LOG_USER, "Player %u send wrong movedirection %u", cPlayer.GetCharID(), req.byMoveDirection)
    elif cPlayer.GetSkillManager().FindSkillWithSystemEffectCode(PASSIVE_AIR_MASTERY) == None and cPlayer.GetBuffManager().HasAirSkillBuff() == False:
        ERR_LOG(LOG_USER, "Player %u does not have air mastery or buff", cPlayer.GetCharID())
        wResultCode = GAME_SKILL_YOU_DONT_HAVE_THE_SKILL
    elif cPlayer.GetCurWorld() == None:  # check if we inside world
        ERR_LOG(LOG_USER, "Player %u not inside a world", cPlayer.GetCharID())
        wResultCode = GAME_WORLD_NOT_FOUND
    elif cPlayer.GetCurWorld().CanFly() == False:  # check if world allows flight
        ERR_LOG(LOG_USER, "Player %u cant fly in current world %u", cPlayer.GetCharID(), cPlayer.GetWorldTblidx())
        wResultCode = GAME_MATCH_CAN_NOT_USE_SKILL_IN_THIS_WORLD
    elif cPlayer.GetDragonballScramble():  # check scramble
        ERR_LOG(LOG_USER, "Player %u is in db scramble", cPlayer.GetCharID())
        wResultCode = SCRAMBLE_CANNOT_DO_WHILE_JOINED
    elif cPlayer.GetCombatMode():  # check combat
        ERR_LOG(LOG_USER, "Player %u is in combat mode", cPlayer.GetCharID())
    elif cPlayer.GetFreeBattleTarget() != INVALID_CHARACTERID:  # check free battle
        ERR_LOG(LOG_USER, "Player %u is in free battle", cPlayer.GetCharID())
        wResultCode = GAME_GAMERULE_REG_CANT_PLAY_IN_FREEBATTLE
    elif cPlayer.GetStateManager().CanCharStateTransition(CHARSTATE_AIR_JUMP) == False:  # check state
        ERR_LOG(LOG_USER, "Player %u cant go to CHARSTATE_AIR_JUMP with current state %u", cPlayer.GetCharID(), cPlayer.GetCharStateID())
    elif cPlayer.GetAspectStateId() != ASPECTSTATE_SUPER_SAIYAN and cPlayer.GetAspectStateId() != ASPECTSTATE_PURE_MAJIN and cPlayer.GetAspectStateId() != ASPECTSTATE_KAIOKEN and cPlayer.GetAspectStateId() != ASPECTSTATE_INVALID:  # check aspect state
        ERR_LOG(LOG_USER, "Player %u cant go to CHARSTATE_AIR_JUMP with current aspect-state-id %u", cPlayer.GetCharID(), cPlayer.GetAspectStateId())
    elif BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_TAUNT) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_DIRECT_PLAY) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_CONFUSED) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_TERROR) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_FAKE_DEATH) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_RABIES) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_DRUNK):
        ERR_LOG(LOG_USER, "Player %u has invalid char_condition %u", cPlayer.GetCharID(), qwCondition)
    else:
        wResultCode = GAME_SUCCESS

        CNtlVector vLoc, sDir
        NtlLocationDecompress(req.vCurLoc, vLoc.x, vLoc.y, vLoc.z)
        NtlDirectionDecompress(req.vCurDir, sDir.x, sDir.y, sDir.z)

        cPlayer.SetCurLoc(vLoc, cPlayer.GetCurWorld())  # set location (if possible)

        if sDir.IsInvalid() == False:
            cPlayer.SetCurDir(sDir)

        CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
        res = packet.GetPacketData()
        res.handle = cPlayer.GetID()
        res.wOpCode = GU_UPDATE_CHAR_STATE
        res.sCharState.sCharStateBase.byStateID = CHARSTATE_AIR_JUMP
        cPlayer.GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
        vLoc.CopyTo(res.sCharState.sCharStateBase.vCurLoc)
        cPlayer.GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
        res.sCharState.sCharStateBase.bFightMode = cPlayer.GetFightMode()
        res.sCharState.sCharStateBase.dwConditionFlag = cPlayer.GetConditionState()
        res.sCharState.sCharStateBase.dwStateTime = 0
        res.sCharState.sCharStateBase.eAirState = AIR_STATE_ON
        res.sCharState.sCharStateDetail.sCharStateAirJumping.byMoveDirection = req.byMoveDirection

        cPlayer.GetStateManager().CopyFrom(res.sCharState)
        cPlayer.Broadcast(packet)

    if wResultCode != GAME_SUCCESS:
        cPlayer.SendCharStateFalling(NTL_MOVE_NONE)  # go falling

#--------------------------------------------------------------------------------------//
#		Change Char Direction on floating
#--------------------------------------------------------------------------------------//
def RecvCharChangeDirOnFloating(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if not cPlayer or not cPlayer.IsInitialized():
        return

    #check current move flag
    if cPlayer.GetMoveFlag() != NTL_MOVE_FLAG_JUMP and cPlayer.GetMoveFlag() != NTL_MOVE_FLAG_FALLING:
        ERR_LOG(LOG_USER, "Player %u is in wrong move flag %u", cPlayer.GetCharID(), cPlayer.GetMoveFlag())
        return

    match cPlayer.GetMoveDirection():
        case NTL_MOVE_NONE:
            case NTL_MOVE_TURN_L:
                case NTL_MOVE_TURN_R:
                    if req.byMoveDirection == NTL_MOVE_NONE or req.byMoveDirection == NTL_MOVE_TURN_L or req.byMoveDirection == NTL_MOVE_TURN_R:
                        cPlayer.SetMoveDirection(req.byMoveDirection)
                    else:
                        ERR_LOG(LOG_USER, "Player %u has requested wrong move direction %u", cPlayer.GetCharID(), req.byMoveDirection)
                        return
        break
        case NTL_MOVE_F:
            case NTL_MOVE_F_TURN_L:
                case NTL_MOVE_F_TURN_R:
                    case NTL_MOVE_F_TURN_L_JUMP:
                        case NTL_MOVE_F_TURN_R_JUMP:
                            if req.byMoveDirection == NTL_MOVE_NONE or req.byMoveDirection == NTL_MOVE_F:
                                cPlayer.SetMoveDirection(NTL_MOVE_F)
                            elif req.byMoveDirection == NTL_MOVE_F_TURN_L or req.byMoveDirection == NTL_MOVE_F_TURN_R or req.byMoveDirection == NTL_MOVE_F_TURN_L_JUMP or req.byMoveDirection == NTL_MOVE_F_TURN_R_JUMP:
                                cPlayer.SetMoveDirection(req.byMoveDirection)
                            else:
                                ERR_LOG(LOG_USER, "Player %u has requested wrong move direction %u", cPlayer.GetCharID(), req.byMoveDirection)
                                return
        break

        case NTL_MOVE_B:
            case NTL_MOVE_B_TURN_L:
                case NTL_MOVE_B_TURN_R:
                    case NTL_MOVE_B_TURN_L_JUMP:
                        case NTL_MOVE_B_TURN_R_JUMP:
                            if req.byMoveDirection == NTL_MOVE_NONE or req.byMoveDirection == NTL_MOVE_B:
                                cPlayer.SetMoveDirection(NTL_MOVE_B)
                            elif req.byMoveDirection == NTL_MOVE_B_TURN_L or req.byMoveDirection == NTL_MOVE_B_TURN_R or req.byMoveDirection == NTL_MOVE_B_TURN_L_JUMP or req.byMoveDirection == NTL_MOVE_B_TURN_R_JUMP:
                                cPlayer.SetMoveDirection(req.byMoveDirection)
                            else:
                                ERR_LOG(LOG_USER, "Player %u has requested wrong move direction %u. Current move diration: %u", cPlayer.GetCharID(), req.byMoveDirection, cPlayer.GetMoveDirection())
                                return
        break
        case NTL_MOVE_L:
            case NTL_MOVE_L_TURN_L:
                case NTL_MOVE_L_TURN_R:
                    case NTL_MOVE_L_TURN_L_JUMP:
                        case NTL_MOVE_L_TURN_R_JUMP:
                            if req.byMoveDirection == NTL_MOVE_NONE or req.byMoveDirection == NTL_MOVE_L:
                                cPlayer.SetMoveDirection(NTL_MOVE_L)
                            elif req.byMoveDirection == NTL_MOVE_L_TURN_L or req.byMoveDirection == NTL_MOVE_L_TURN_R or req.byMoveDirection == NTL_MOVE_L_TURN_L_JUMP or req.byMoveDirection == NTL_MOVE_L_TURN_R_JUMP:
                                cPlayer.SetMoveDirection(req.byMoveDirection)
                            else:
                                ERR_LOG(LOG_USER, "Player %u has requested wrong move direction %u", cPlayer.GetCharID(), req.byMoveDirection)
                                return
        break
        case NTL_MOVE_R:
            case NTL_MOVE_R_TURN_L:
                case NTL_MOVE_R_TURN_R:
                    case NTL_MOVE_R_TURN_L_JUMP:
                        case NTL_MOVE_R_TURN_R_JUMP:
                            if req.byMoveDirection == NTL_MOVE_NONE or req.byMoveDirection == NTL_MOVE_R:
                                cPlayer.SetMoveDirection(NTL_MOVE_R)
                            elif req.byMoveDirection == NTL_MOVE_R_TURN_L or req.byMoveDirection == NTL_MOVE_R_TURN_R or req.byMoveDirection == NTL_MOVE_R_TURN_L_JUMP or req.byMoveDirection == NTL_MOVE_R_TURN_R_JUMP:
                                cPlayer.SetMoveDirection(req.byMoveDirection)
                            else:
                                ERR_LOG(LOG_USER, "Player %u has requested wrong move direction %u", cPlayer.GetCharID(), req.byMoveDirection)
                                return
        break

        case _:
            ERR_LOG(LOG_USER, "Player %u has wrong move direction %u, new move direction %u", cPlayer.GetCharID(), cPlayer.GetMoveDirection(), req.byMoveDirection)
            return

    sDir: "CNtlVector" = None
    NtlDirectionDecompress(req.vCurDir, sDir.x, sDir.y, sDir.z)

    if sDir.IsInvalid() == False:
        cPlayer.SetCurDir(sDir)

    CNtlPacket packet(len(sGU_CHAR_CHANGE_DIRECTION_ON_FLOATING))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHAR_CHANGE_DIRECTION_ON_FLOATING
    res.hSubject = cPlayer.GetID()
    res.byMoveDirection = req.byMoveDirection
    packet.SetPacketLen(len(sGU_CHAR_CHANGE_DIRECTION_ON_FLOATING))
    cPlayer.BroadcastToNeighbor(packet)
#--------------------------------------------------------------------------------------//
#		Char falling
#--------------------------------------------------------------------------------------//
def RecvCharFalling(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    if req.byMoveDirection >= NTL_MOVE_COUNT:
        ERR_LOG(LOG_USER, "Player %u send wrong movedirection %u", cPlayer.GetCharID(), req.byMoveDirection)
        return

    app = g_pApp

    vLoc: "CNtlVector" = None
    NtlLocationDecompress(req.vCurLoc, vLoc.x, vLoc.y, vLoc.z)

    if cPlayer.SetCurLoc(vLoc, cPlayer.GetCurWorld()):
        sDir: "CNtlVector" = None
        NtlDirectionDecompress(req.vCurDir, sDir.x, sDir.y, sDir.z)

        if sDir.IsInvalid() == False:
            cPlayer.SetCurDir(sDir)

        if req.bIsFalling:
            cPlayer.SendCharStateFalling(req.byMoveDirection)
        elif cPlayer.GetCharStateID() == CHARSTATE_FALLING:
            cPlayer.SendCharStateStanding(False)
    else:
        ERR_LOG(LOG_HACK, "Player: %u seems to be location hacking. CurLoc: %f, %f, %f NewLoc: %f %f %f", cPlayer.GetCharID(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().y, cPlayer.GetCurLoc().z, vLoc.x, vLoc.y, vLoc.z)

#--------------------------------------------------------------------------------------//
#		Char AIR falling called when flying to ground
#--------------------------------------------------------------------------------------//
def RecvCharAirFalling(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    if req.byMoveDirection != NTL_MOVE_NONE:
        ERR_LOG(LOG_USER, "Player %u send wrong movedirection %u", cPlayer.GetCharID(), req.byMoveDirection)
        return

    vLoc: "CNtlVector" = None
    NtlLocationDecompress(req.vCurLoc, vLoc.x, vLoc.y, vLoc.z)

    if cPlayer.SetCurLoc(vLoc, cPlayer.GetCurWorld()):
        sDir: "CNtlVector" = None
        NtlDirectionDecompress(req.vCurDir, sDir.x, sDir.y, sDir.z)

        if sDir.IsInvalid() == False:
            cPlayer.SetCurDir(sDir)

        cPlayer.SendCharStateFalling(req.byMoveDirection)
    else:
        ERR_LOG(LOG_HACK, "Player: %u seems to be location hacking. CurLoc: %f, %f, %f NewLoc: %f %f %f", cPlayer.GetCharID(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().y, cPlayer.GetCurLoc().z, vLoc.x, vLoc.y, vLoc.z)

#--------------------------------------------------------------------------------------//
#		CHAR AIR END
#--------------------------------------------------------------------------------------//
def RecvCharAirEnd(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    if cPlayer.GetAirState() == AIR_STATE_OFF:
        ERR_LOG(LOG_USER, "Player %u send air_end but is not in air-state", cPlayer.GetCharID())
        return

    vLoc: "CNtlVector" = None
    NtlLocationDecompress(req.vCurLoc, vLoc.x, vLoc.y, vLoc.z)

    if cPlayer.SetCurLoc(vLoc, cPlayer.GetCurWorld()):
        sDir: "CNtlVector" = None
        NtlDirectionDecompress(req.vCurDir, sDir.x, sDir.y, sDir.z)

        if sDir.IsInvalid() == False:
            cPlayer.SetCurDir(sDir)

        CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
        res = packet.GetPacketData()
        res.wOpCode = GU_UPDATE_CHAR_STATE
        res.handle = cPlayer.GetID()
        res.sCharState.sCharStateBase.byStateID = CHARSTATE_STANDING
        cPlayer.GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
        cPlayer.GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
        cPlayer.GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
        res.sCharState.sCharStateBase.eAirState = AIR_STATE_OFF
        res.sCharState.sCharStateBase.bFightMode = cPlayer.GetFightMode()
        res.sCharState.sCharStateBase.dwConditionFlag = cPlayer.GetConditionState()
        res.sCharState.sCharStateBase.dwStateTime = 0
        packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

        if cPlayer.GetStateManager().CopyFrom(res.sCharState):
            cPlayer.Broadcast(packet)
    else:
        ERR_LOG(LOG_HACK, "Player: %u seems to be location hacking. CurLoc: %f, %f, %f NewLoc: %f %f %f", cPlayer.GetCharID(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().y, cPlayer.GetCurLoc().z, vLoc.x, vLoc.y, vLoc.z)


#--------------------------------------------------------------------------------------//
#		face target
#--------------------------------------------------------------------------------------//
def RecvCharTargetFacing(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    if req.hTarget != INVALID_HOBJECT:
        pNpc = g_pObjectManager.GetNpc(req.hTarget)
        if pNpc and pNpc.IsNPC():
            if pNpc.GetTbldat().dwFunc_Bit_Flag & NPC_FUNC_FLAG_FACING:
                #NTL_PRINT(PRINT_APP,"Face Target: %u, Handle: %u, GetFacingHandle: %u", pNpc->GetTblidx(), pNpc->GetID(), cPlayer->GetFacingHandle());

                if req.bStart == True:
                    if cPlayer.GetFacingHandle() == INVALID_HOBJECT:
                        #set facing handle
                        cPlayer.SetFacingHandle(req.hTarget)

                        pMsg: "CObjMsg_YouFaced" = None
                        pMsg.hSource = cPlayer.GetID()
                        pNpc.SendObjectMsg(pMsg)
                    else:
                        ERR_LOG(LOG_USER, "Player %u tried to face NPC IDX: %u but already has facing target", cPlayer.GetCharID(), pNpc.GetTbldat().tblidx)
                else:
                    if cPlayer.GetFacingHandle() == req.hTarget:
                        cPlayer.SetFacingHandle(INVALID_HOBJECT)
                    else:
                        ERR_LOG(LOG_USER, "Player %u tried to un-face NPC IDX: %u but facing different target handle: %u", cPlayer.GetCharID(), pNpc.GetTbldat().tblidx, req.hTarget)
#--------------------------------------------------------------------------------------//
#		target info
#--------------------------------------------------------------------------------------//
def RecvCharTargetInfo(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    #cPlayer->SetTargetUniqueID(req->hTarget);
    #NTL_PRINT(PRINT_APP,"UG_CHAR_TARGET_INFO TARGET UNIQUE ID %i ", req->hTarget);
#--------------------------------------------------------------------------------------//
#		Send game leave request
#--------------------------------------------------------------------------------------//
def RecvGameLeaveReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return



def RecvCharServerChangeReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    if cPlayer.GetServerTeleportInfo().worldId != INVALID_WORLDID:
        CNtlPacket packet(len(sGM_CHAR_SERVER_TELEPORT_REQ))
        res = packet.GetPacketData()
        res.wOpCode = GM_CHAR_SERVER_TELEPORT_REQ
        res.accountId = cPlayer.GetAccountID()
        res.destServerChannelId = cPlayer.GetServerTeleportInfo().serverChannelId
        res.serverId = app.GetGsServerId()
        res.serverChannelId = app.GetGsChannel()
        packet.SetPacketLen(len(sGM_CHAR_SERVER_TELEPORT_REQ))
        app.SendTo(app.GetMasterServerSession(), packet)
    else:
        ERR_LOG(LOG_USER, "Player %u tried to teleport to another server with invalid dest world id..", cPlayer.GetCharID())

        cPlayer.CancelServerTeleport()


#--------------------------------------------------------------------------------------//
#		Exit game (Exit)
#--------------------------------------------------------------------------------------//
def RecvGameExitReq(self, pPacket) -> None:
    CNtlPacket packet2(len(sGU_GAME_EXIT_RES))
    res2 = packet2.GetPacketData()
    res2.wOpCode = GU_GAME_EXIT_RES
    packet2.SetPacketLen( len(sGU_GAME_EXIT_RES) )
    g_pApp.Send( GetHandle(), packet2 )

#--------------------------------------------------------------------------------------//
#		Char exit to char server (Log Out)
#--------------------------------------------------------------------------------------//
def RecvCharExitReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    #	WORD wResultcode = GAME_SUCCESS;

    #if (cPlayer->GetCombatMode())
    #	wResultcode = GAME_CHAR_IS_WRONG_STATE;


    #if (wResultcode == GAME_SUCCESS)
    if True:  # scoped block (python does not have those, so here is an if)
        CNtlPacket packet(len(sGM_MOVE_REQ))
        res = packet.GetPacketData()
        res.wOpCode = GM_MOVE_REQ
        res.accountId = cPlayer.GetAccountID()
        packet.SetPacketLen(len(sGM_MOVE_REQ))
        app.SendTo(app.GetMasterServerSession(), packet)
    #	else
    #	{
    #		CNtlPacket packet(sizeof(sGU_CHAR_EXIT_RES));
    #		sGU_CHAR_EXIT_RES* res = (sGU_CHAR_EXIT_RES *)packet.GetPacketData();
    #		res->wOpCode = GU_CHAR_EXIT_RES;
    #		res->wResultCode = wResultcode;
    #	packet.SetPacketLen(sizeof(sGU_CHAR_EXIT_RES));
    #	app->Send(GetHandle(), &packet);
    #	}

#--------------------------------------------------------------------------------------//
#		SWITCH CHANNEL REQUEST
#--------------------------------------------------------------------------------------//
def RecvChangeChannelReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    wResultcode = GAME_FAIL
    app = g_pApp

    # if(cPlayer->IsGameMaster() == false) //check if player is game master
    # wResultcode = GAME_FAIL;
    # else
    if cPlayer.IsStanding() == False:
        wResultcode = GAME_CHAR_IS_WRONG_STATE
    elif cPlayer.GetCombatMode():
        wResultcode = GAME_CHAR_IS_WRONG_STATE
    elif cPlayer.GetCurWorld() == None or cPlayer.GetCurWorld().GetTbldat().bDynamic:  #dont allow to change channel if not inside a world or inside dynamic world
        wResultcode = GAME_FAIL
    elif req.destServerChannelId == app.GetGsChannel():
        wResultcode = GAME_WRONG_SERVER_CHANNEL_HAS_BEEN_SPECIFIED
    elif app.GetGsChannel() == DOJO_CHANNEL_INDEX:
        wResultcode = GAME_FAIL
    else:
        pChannel = g_pServerInfoManager.GetServerChannelInfo(app.GetGsServerId(), req.destServerChannelId)
        if pChannel == None:
            wResultcode = GAME_WRONG_SERVER_CHANNEL_HAS_BEEN_SPECIFIED
        elif pChannel.byServerStatus != DBO_SERVER_STATUS_UP or pChannel.bIsVisible == False:
            wResultcode = GAME_SERVER_LOCKED
        elif pChannel.dwLoad >= pChannel.dwMaxLoad:
            wResultcode = GAME_CANNOT_CONNECT_TARGET_CHANNEL_FULL
        elif strcmp(pChannel.sChannelBuff.szServerChannelName, "DEV") == 0 and cPlayer.IsGameMaster() == False:
            wResultcode = GAME_SERVER_LOCKED
        else:
            CNtlPacket packet2(len(sGM_PLAYER_SWITCH_CHANNEL_REQ))
            res2 = packet2.GetPacketData()
            res2.wOpCode = GM_PLAYER_SWITCH_CHANNEL_REQ
            res2.accountId = cPlayer.GetAccountID()
            res2.serverChannelId = app.GetGsChannel()
            res2.serverId = app.GetGsServerId()
            res2.destServerChannelId = req.destServerChannelId
            packet2.SetPacketLen(len(sGM_PLAYER_SWITCH_CHANNEL_REQ))
            app.SendTo(app.GetMasterServerSession(), packet2)

            return

    CNtlPacket packet(len(sGU_CHAR_CHANNEL_CHANGE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHAR_CHANNEL_CHANGE_RES
    res.wResultCode = wResultcode
    packet.SetPacketLen(len(sGU_CHAR_CHANNEL_CHANGE_RES))
    app.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		SELECT TARGET
#--------------------------------------------------------------------------------------//
def RecvCharTargetSelect(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    app = g_pApp

    if cPlayer and cPlayer.IsInitialized() and cPlayer.GetCurWorld():
        pTarget = g_pObjectManager.GetChar(req.hTarget)
        if pTarget:
            if pTarget.GetStateManager().IsCharCondition(CHARCOND_CANT_BE_TARGETTED):
                return

        #	printf("RecvCharTargetSelect: req->hTarget: %u \n", req->hTarget);

        if req.hTarget == INVALID_HOBJECT or g_pObjectManager.GetObjectA(req.hTarget) or cPlayer.GetCurWorld().FindStaticObject(req.hTarget):
            cPlayer.ChangeTarget(req.hTarget)


#--------------------------------------------------------------------------------------//
#		Char sit down
#--------------------------------------------------------------------------------------//
def RecvCharSitDown(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    if req.bSitDown:
        byAspectStateID = cPlayer.GetAspectStateId()
        if byAspectStateID == ASPECTSTATE_SPINNING_ATTACK or byAspectStateID == ASPECTSTATE_VEHICLE or byAspectStateID == ASPECTSTATE_ROLLING_ATTACK:  # check aspect state
            ERR_LOG(LOG_USER, "Player %u tried to sit while invalid aspectstateID: %u", cPlayer.GetCharID(), byAspectStateID)
            return

        qwCondition = cPlayer.GetStateManager().GetConditionState()
        if BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_CONFUSED) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_TERROR) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_FAKE_DEATH) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_RABIES) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_DRUNK):
            ERR_LOG(LOG_USER, "Player %u tried to sit while invalid condition: %I64u", cPlayer.GetCharID(), qwCondition)
            return

        cPlayer.GetStateManager().ChangeCharState(CHARSTATE_SITTING, None, True)
    else:
        if cPlayer.GetCharStateID() == CHARSTATE_SITTING:  #if already sit then stand up
            cPlayer.SendCharStateStanding()


#--------------------------------------------------------------------------------------//
#		Char togg fight
#--------------------------------------------------------------------------------------//
def RecvCharToggFight(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if cPlayer and cPlayer.IsInitialized():
        cPlayer.ChangeFightMode(req.bFightMode)


#--------------------------------------------------------------------------------------//
#		CHAR START MAIL
#--------------------------------------------------------------------------------------//
def RecvMailStartReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    #ERR_LOG(LOG_USER, "User %u load mails. hObject %u byPartsType %u\n", cPlayer->GetCharID(), req->hObject, req->byPartsType);

    cPlayer.LoadMails(req.hObject)

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecvMailLoadReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

#--------------------------------------------------------------------------------------//
#		reload mail
#--------------------------------------------------------------------------------------//
def RecvMailReloadReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    cPlayer.ManualReloadMails(req.hObject)

#--------------------------------------------------------------------------------------//
#		read mails
#--------------------------------------------------------------------------------------//
def RecvMailReadReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    app = g_pApp

    mail = cPlayer.GetMail(req.mailID)

    CNtlPacket packet(len(sGU_MAIL_READ_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_MAIL_READ_RES
    res.hObject = req.hObject
    res.mailID = req.mailID

    if mail:
        res.wResultCode = GAME_SUCCESS
        res.byRemainDay = mail.byExpired
        res.endTime = mail.endTime

        if mail.bIsRead == False:
            CNtlPacket pQry(len(sGQ_MAIL_READ_REQ))
            qRes = pQry.GetPacketData()
            qRes.wOpCode = GQ_MAIL_READ_REQ
            qRes.handle = cPlayer.GetID()
            qRes.hObject = req.hObject
            qRes.charID = cPlayer.GetCharID()
            qRes.mailID = req.mailID
            pQry.SetPacketLen(len(sGQ_MAIL_READ_REQ))
            app.SendTo(app.GetQueryServerSession(), pQry)

            mail.bIsRead = True
    else:
        res.wResultCode = GAME_MAIL_NOT_FOUND

    packet.SetPacketLen(len(sGU_MAIL_READ_RES))
    g_pApp.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#		send mails
#--------------------------------------------------------------------------------------//
def RecvMailSendReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    itemid = 0
    sendmailres = GAME_SUCCESS


    chname = Ntl_WC2MB(req.wszTargetName)
    charname = chname

    if charname.length() < NTL_MIN_SIZE_CHAR_NAME:
        sendmailres = CHARACTER_TOO_SHORT_NAME
        Ntl_CleanUpHeapString(chname)
        raise GotoError('_end')  # python does not do goto. we are sorry.
    elif charname.length() > NTL_MAX_SIZE_CHAR_NAME:
        sendmailres = CHARACTER_TOO_LONG_NAME
        Ntl_CleanUpHeapString(chname)
        raise GotoError('_end')  # python does not do goto. we are sorry.
    elif charname.find_first_not_of("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ01234567890") != str.npos:
        sendmailres = CHARACTER_BLOCK_STRING_INCLUDED
        Ntl_CleanUpHeapString(chname)
        raise GotoError('_end')  # python does not do goto. we are sorry.

    #dont allow sending mail while trading or while having private shop
    if cPlayer.IsTrading() or cPlayer.HasPrivateShop():
        sendmailres = GAME_FAIL
        raise GotoError('_end')  # python does not do goto. we are sorry.

    #send mail limit per time
    if cPlayer.CanSendMail(app.GetCurTickCount()) == False:
        sendmailres = GAME_FAIL
        raise GotoError('_end')  # python does not do goto. we are sorry.

    if cPlayer.GetLevel() < MAIL_SEND_REQUIRED_LEVEL:  #only lv 29 and higher can send mails
        sendmailres = GAME_FAIL
        raise GotoError('_end')  # python does not do goto. we are sorry.

    char* chText; chText = Ntl_WC2MB(req.wszText)
    BYTE byTextSize; byTextSize = strlen(chText)
    Ntl_CleanUpHeapString(chText)

    #check mail size
    if byTextSize != req.byTextSize or req.byTextSize > NTL_MAX_LENGTH_OF_MAIL_MESSAGE:
        sendmailres = GAME_FAIL
        raise GotoError('_end')  # python does not do goto. we are sorry.

    if _wcsicmp(cPlayer.GetCharName(), req.wszTargetName) == 0:
        sendmailres = GAME_MAIL_CANT_SEND_MAIL_TO_YOURSELF
        raise GotoError('_end')  # python does not do goto. we are sorry.

    dwFee: "DWORD" = None
    dwFee = NTL_MAX_BASIC_MAIL_SEND_ZENNY
    if req.byMailType != eMAIL_TYPE_BASIC:
        dwFee = NTL_MAX_ATTACH_MAIL_SEND_ZENNY

    if req.byMailType != eMAIL_TYPE_ITEM_ZENNY_REQ and req.byMailType != eMAIL_TYPE_ZENNY_REQ:
        dwFee += req.dwZenny

    # dont allow to send mails with request zeni (Only used to scam)
    if req.byMailType == eMAIL_TYPE_ZENNY_REQ:
        sendmailres = GAME_FAIL
        raise GotoError('_end')  # python does not do goto. we are sorry.

    #check zeni
    if cPlayer.GetZeni() < dwFee:
        sendmailres = GAME_ZENNY_NOT_ENOUGH
        raise GotoError('_end')  # python does not do goto. we are sorry.

    if req.dwZenny > NTL_MAX_MAIL_SEND_ZENNY_AMOUNTS:
        ERR_LOG(LOG_USER, "HACK ALERT. User %u added more zeni than possible. [%u]", cPlayer.GetCharID(), req.dwZenny)
        sendmailres = GAME_FAIL
        raise GotoError('_end')  # python does not do goto. we are sorry.

    item: "CItem" = None
    item = None
    if req.byMailType == eMAIL_TYPE_ITEM or req.byMailType == eMAIL_TYPE_ITEM_ZENNY or req.byMailType == eMAIL_TYPE_ITEM_ZENNY_REQ:
        if IsInvenContainer(req.sItemData.byPlace):
            item = cPlayer.GetPlayerItemContainer().GetItem(req.sItemData.byPlace, req.sItemData.byPos)
            if not item or item.GetCount() == 0:
                sendmailres = GAME_MAIL_MAILING_PARTS_NOT_FOUND
            elif item.GetCount() > item.GetTbldat().byMax_Stack:
                sendmailres = GAME_ITEM_STACK_FAIL
            elif not item.CanMail() or item.IsLocked():
                sendmailres = GAME_FAIL
        else:
            sendmailres = GAME_FAIL

    if sendmailres == GAME_SUCCESS:
        CNtlPacket pQry(len(sGQ_MAIL_SEND_REQ))
        qRes = pQry.GetPacketData()
        qRes.wOpCode = GQ_MAIL_SEND_REQ
        qRes.handle = cPlayer.GetID()
        qRes.hObject = req.hObject
        qRes.charID = cPlayer.GetCharID()
        wcscpy_s(qRes.wszName, NTL_MAX_SIZE_CHAR_NAME + 1, cPlayer.GetCharName())
        qRes.byMailType = req.byMailType
        if item:
            qRes.sItemData.byPlace = item.GetPlace()
            qRes.sItemData.byPos = item.GetPos()
            qRes.sItemData.itemID = item.GetItemID()
            item.SetLocked(True)
        qRes.dwZenny = req.dwZenny
        qRes.byDay = req.byDay
        NTL_SAFE_WCSCPY(qRes.wszTargetName, req.wszTargetName)
        qRes.byTextSize = req.byTextSize
        NTL_SAFE_WCSCPY(qRes.wszText, req.wszText)
        pQry.SetPacketLen(len(sGQ_MAIL_SEND_REQ))
        app.SendTo(app.GetQueryServerSession(), pQry)

        cPlayer.SetMailSentTime(app.GetCurTickCount() + 30000)

        return

    _end:
        pass  # TODO(snake): port the rest of this

    CNtlPacket packet(len(sGU_MAIL_SEND_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_MAIL_SEND_RES
    res.hObject = req.hObject
    res.wResultCode = sendmailres
    NTL_SAFE_WCSCPY(res.wszTargetName, req.wszTargetName)
    packet.SetPacketLen(len(sGU_MAIL_SEND_RES))
    app.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#		delete mails
#--------------------------------------------------------------------------------------//
def RecvMailDelReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_MAIL_DEL_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_MAIL_DEL_RES
    res.hObject = req.hObject
    res.wResultCode = GAME_SUCCESS

    if sMAIL_NEW_PROFILE* mail = cPlayer.GetMail(req.mailID):
        if mail.bIsRead == False or mail.bIsLock == False:
            CNtlPacket pQry(len(sGQ_MAIL_DEL_REQ))
            qRes = pQry.GetPacketData()
            qRes.wOpCode = GQ_MAIL_DEL_REQ
            qRes.charID = cPlayer.GetCharID()
            qRes.mailID = req.mailID
            pQry.SetPacketLen(len(sGQ_MAIL_DEL_REQ))
            app.SendTo(app.GetQueryServerSession(), pQry)

            cPlayer.DeleteMail(req.mailID)
        else:
            res.wResultCode = GAME_MAIL_INVALID_DEL
    else:
        res.wResultCode = GAME_MAIL_NOT_FOUND

    res.mailID = req.mailID
    packet.SetPacketLen(len(sGU_MAIL_DEL_RES))
    app.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#		receive item with mail
#--------------------------------------------------------------------------------------//
def RecvMailItemReceiveReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    wResultCode = GAME_SUCCESS

    mail = cPlayer.GetMail(req.mailID)
    if mail:
        if mail.bIsAccept == True:  #check if already taken
            wResultCode = GAME_MAIL_INVALID_ACCEPT
            raise GotoError('END')  # python does not do goto. we are sorry.

        std.pair<BYTE, BYTE> inv = std.make_pair(INVALID_BYTE, INVALID_BYTE)

        match mail.byMailType:
            case eMAIL_TYPE_ITEM:  #receive item
                inv = cPlayer.GetPlayerItemContainer().GetEmptyInventory()
                if inv.first == INVALID_BYTE:
                    wResultCode = GAME_ITEM_INVEN_FULL
            break
            case eMAIL_TYPE_ZENNY:  #receive zeni
                case eMAIL_TYPE_ITEM_ZENNY:  #receive item and zeni
                    if mail.dwZenny == INVALID_DWORD:  #check zeni
                        wResultCode = GAME_MAIL_INVALID_ZENNY
                    elif mail.dwZenny > 0:
                        if not cPlayer.CanReceiveZeni(mail.dwZenny):
                            wResultCode = GAME_ZENNY_OVER

                    if mail.byMailType == eMAIL_TYPE_ITEM_ZENNY:
                        inv = cPlayer.GetPlayerItemContainer().GetEmptyInventory()
                        if inv.first == INVALID_BYTE:
                            wResultCode = GAME_ITEM_INVEN_FULL
            break
            case eMAIL_TYPE_ITEM_ZENNY_REQ:  #request zeni(send zeni to mail-sender) and give item as reward
                case eMAIL_TYPE_ZENNY_REQ:  #request zeni(send zeni to mail-sender)
                    if mail.bySenderType != eMAIL_SENDER_TYPE_RETURN:  # only need to check zeni if NOT returned.
                        if cPlayer.GetZeni() < mail.dwZenny:  #check if enough zeni
                            wResultCode = GAME_MAIL_INVALID_ZENNY

                    if mail.byMailType == eMAIL_TYPE_ITEM_ZENNY_REQ:
                        inv = cPlayer.GetPlayerItemContainer().GetEmptyInventory()
                        if inv.first == INVALID_BYTE:
                            wResultCode = GAME_ITEM_INVEN_FULL
            break

            case _:
                break

        if wResultCode == GAME_SUCCESS:
            mail.bIsAccept = True  #accept now or people can bug by sending this packet multiple times in row while query server is processing the mail

            if inv.first != INVALID_BYTE:
                cPlayer.GetPlayerItemContainer().AddReservedInventory(inv.first, inv.second)

            CNtlPacket pQry(len(sGQ_MAIL_ITEM_RECEIVE_REQ))
            qRes = pQry.GetPacketData()
            qRes.wOpCode = GQ_MAIL_ITEM_RECEIVE_REQ
            qRes.byMailType = mail.byMailType
            qRes.charID = cPlayer.GetCharID()
            qRes.handle = cPlayer.GetID()
            qRes.hObject = req.hObject
            qRes.mailID = mail.mailID
            qRes.sInven.byPlace = inv.first
            qRes.sInven.byPos = inv.second
            pQry.SetPacketLen(len(sGQ_MAIL_ITEM_RECEIVE_REQ))
            app.SendTo(app.GetQueryServerSession(), pQry)

            return
    else:
        wResultCode = GAME_MAIL_NOT_FOUND


    END:
        pass  # TODO(snake): port the rest of this

    CNtlPacket packet(len(sGU_MAIL_ITEM_RECEIVE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_MAIL_ITEM_RECEIVE_RES
    res.hObject = req.hObject
    res.wResultCode = wResultCode
    res.mailID = req.mailID
    packet.SetPacketLen(len(sGU_MAIL_ITEM_RECEIVE_RES))
    app.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		delete multiple mails //dont know if this still exist
#--------------------------------------------------------------------------------------//
def RecvCharMailMultiDelReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_MAIL_MULTI_DEL_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_MAIL_MULTI_DEL_RES
    res.wResultCode = GAME_SUCCESS
    res.hObject = req.hObject
    res.byCount = 0

    if req.byCount <= NTL_MAX_COUNT_OF_MULTI_DEL:
        for i in range(0, req.byCount):
            if sMAIL_NEW_PROFILE* mail = cPlayer.GetMail(req.aMailID[i]):
                if mail.bIsRead == False or mail.bIsLock == False:
                    CNtlPacket pQry(len(sGQ_MAIL_DEL_REQ))
                    qRes = pQry.GetPacketData()
                    qRes.wOpCode = GQ_MAIL_DEL_REQ
                    qRes.charID = cPlayer.GetCharID()
                    qRes.mailID = req.aMailID[i]
                    pQry.SetPacketLen(len(sGQ_MAIL_DEL_REQ))
                    app.SendTo(app.GetQueryServerSession(), pQry)


                    res.aMailID[i] = req.aMailID[i]

                    cPlayer.DeleteMail(req.aMailID[i])
                    res.byCount += 1

        if res.byCount == 0:
            res.wResultCode = GAME_FAIL
    else:
        res.wResultCode = GAME_FAIL

    packet.SetPacketLen(len(sGU_MAIL_MULTI_DEL_RES))
    app.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#		lock mail
#--------------------------------------------------------------------------------------//
def RecvMailLockReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_MAIL_LOCK_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_MAIL_LOCK_RES
    res.hObject = req.hObject

    if sMAIL_NEW_PROFILE* mail = cPlayer.GetMail(req.mailID):
        res.wResultCode = GAME_SUCCESS
        res.byExpiredDay = mail.byExpired
        res.endTime = mail.endTime

        if mail.bIsLock != req.bIsLock:
            CNtlPacket pQry(len(sGQ_MAIL_LOCK_REQ))
            qRes = pQry.GetPacketData()
            qRes.wOpCode = GQ_MAIL_LOCK_REQ
            qRes.handle = cPlayer.GetID()
            qRes.hObject = req.hObject
            qRes.charID = cPlayer.GetCharID()
            qRes.mailID = mail.mailID
            qRes.bIsLock = req.bIsLock
            pQry.SetPacketLen(len(sGQ_MAIL_LOCK_REQ))
            app.SendTo(app.GetQueryServerSession(), pQry)

        mail.bIsLock = req.bIsLock
    else:
        res.wResultCode = GAME_MAIL_NOT_FOUND

    res.bIsLock = req.bIsLock
    res.mailID = req.mailID
    packet.SetPacketLen(len(sGU_MAIL_LOCK_RES))
    app.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#		RETURN MAIL
#--------------------------------------------------------------------------------------//
def RecvCharMailReturnReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    wResultcode = GAME_SUCCESS

    if sMAIL_NEW_PROFILE* mail = cPlayer.GetMail(req.mailID):
        if mail.bIsAccept == False and mail.bIsLock == False:
            if mail.bySenderType == eMAIL_SENDER_TYPE_BASIC:
                mail.bIsLock = True  #set temp lock because return can fail.

                CNtlPacket pQry(len(sGQ_MAIL_RETURN_REQ))
                qRes = pQry.GetPacketData()
                qRes.wOpCode = GQ_MAIL_RETURN_REQ
                qRes.handle = cPlayer.GetID()
                qRes.hObject = req.hObject
                qRes.charID = cPlayer.GetCharID()
                qRes.mailID = mail.mailID
                pQry.SetPacketLen(len(sGQ_MAIL_RETURN_REQ))
                app.SendTo(app.GetQueryServerSession(), pQry)

                return
            else:
                wResultcode = GAME_MAIL_INVALID_RETURN
        else:
            wResultcode = GAME_FAIL
    else:
        wResultcode = GAME_MAIL_NOT_FOUND

    CNtlPacket packet(len(sGU_MAIL_RETURN_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_MAIL_RETURN_RES
    res.hObject = req.hObject
    res.mailID = req.mailID
    res.wResultCode = wResultcode
    packet.SetPacketLen(len(sGU_MAIL_RETURN_RES))
    app.Send(GetHandle(), packet)  #Send to player
#--------------------------------------------------------------------------------------//
#		char away req
#--------------------------------------------------------------------------------------//
def RecvCharAwayReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_CHAR_AWAY_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHAR_AWAY_RES
    res.wResultCode = GAME_SUCCESS
    res.bIsAway = req.bIsAway
    packet.SetPacketLen( len(sGU_CHAR_AWAY_RES) )
    g_pApp.Send( GetHandle(), packet )

    #update database
    if cPlayer.IsMailAway() != req.bIsAway:
        CNtlPacket pQry(len(sGQ_CHAR_AWAY_REQ))
        qRes = pQry.GetPacketData()
        qRes.wOpCode = GQ_CHAR_AWAY_REQ
        qRes.handle = cPlayer.GetID()
        qRes.charID = cPlayer.GetCharID()
        qRes.bIsAway = req.bIsAway
        pQry.SetPacketLen(len(sGQ_CHAR_AWAY_REQ))
        app.SendTo(app.GetQueryServerSession(), pQry)

    cPlayer.SetIsMailAway(req.bIsAway)
#--------------------------------------------------------------------------------------//
#		char follow move
#--------------------------------------------------------------------------------------//
def RecvCharFollowMove(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if not cPlayer or not cPlayer.IsInitialized() or cPlayer.GetCurWorld() == None:
        return

    if cPlayer.GetStateManager().CanCharStateTransition(CHARSTATE_FOLLOWING) == False:
        ERR_LOG(LOG_USER, "Player %u cant go CHARSTATE_FOLLOWING with current state %u", cPlayer.GetCharID(), cPlayer.GetCharStateID())
        return

    if req.byMovementReason >= DBO_MOVE_FOLLOW_COUNT:
        ERR_LOG(LOG_USER, "Player %u send invalid movement reason: %u", cPlayer.GetCharID(), req.byMovementReason)
        return

    if req.hTarget == cPlayer.GetID():
        ERR_LOG(LOG_USER, "Player %u tried auto-follow himself", cPlayer.GetCharID())
        return

    if cPlayer.GetAirState() == AIR_STATE_ON:
        ERR_LOG(LOG_USER, "Player %u tried auto-follow while in air", cPlayer.GetCharID())
        return

    byGameRuleType = cPlayer.GetCurWorld().GetRuleType()
    # check if we can move to target
    match byGameRuleType:
        case GAMERULE_DOJO:
            if req.byMovementReason == DBO_MOVE_FOLLOW_FRIENDLY:  # dont allow friendly follow in dojo
                ERR_LOG(LOG_USER, "Player %u tried friendly-follow in dojo", cPlayer.GetCharID())
                return

            # to do: check if battle active
        break
        case GAMERULE_RANKBATTLE:
            if req.byMovementReason == DBO_MOVE_FOLLOW_FRIENDLY:  # dont allow friendly follow in ranking
                ERR_LOG(LOG_USER, "Player %u tried friendly-follow in ranking", cPlayer.GetCharID())
                return

            # to do: check if battle active
        break

        case GAMERULE_MINORMATCH:
            case GAMERULE_MAJORMATCH:
                case GAMERULE_FINALMATCH:
                    if req.byMovementReason == DBO_MOVE_FOLLOW_FRIENDLY:  # dont allow friendly follow in budokai
                        ERR_LOG(LOG_USER, "Player %u tried friendly-follow in budokai", cPlayer.GetCharID())
                        return

                    # to do: check if battle active
        break

        case _:
            pass  # TODO(snake): port the rest of this

        break

    newdestloc: "sVECTOR3" = None

    pChar = g_pObjectManager.GetChar(req.hTarget)
    if pChar and pChar.IsInitialized():
        pChar.GetCurLoc().CopyTo(newdestloc)
        cPlayer.SendCharStateFollowing(req.hTarget, req.fDistance, req.byMovementReason, newdestloc, True)
    else:
        pObject = cPlayer.GetCurWorld().FindStaticObject(req.hTarget)
        if pObject:
            pObject.GetCurLoc().CopyTo(newdestloc)
            cPlayer.SendCharStateFollowing(req.hTarget, req.fDistance, req.byMovementReason, newdestloc, True)
        else:
            pDrop = g_pItemManager.FindDrop(req.hTarget)
            if pDrop:
                pDrop.GetCurLoc().CopyTo(newdestloc)
                cPlayer.SendCharStateFollowing(req.hTarget, req.fDistance, req.byMovementReason, newdestloc, True)

#--------------------------------------------------------------------------------------//
#		char follow move air
#--------------------------------------------------------------------------------------//
def RecvCharAirFollowMove(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    pChar = g_pObjectManager.GetChar(req.hTarget)
    if pChar == None or pChar.IsInitialized() == False:
        return

    if req.fDistance > 100.:
        ERR_LOG(LOG_HACK, "Player: %u cant start follow because range is over 100f", cPlayer.GetID())

    if req.byMovementReason > DBO_MOVE_FOLLOW_SKILL_ATTACK:
        ERR_LOG(LOG_HACK, "Player: %u cant start follow because range is over 100f")
        return

    newdestloc: "sVECTOR3" = None
    pChar.GetCurLoc().CopyTo(newdestloc)

    cPlayer.SendCharStateFollowing(req.hTarget, req.fDistance, req.byMovementReason, newdestloc, True)

#--------------------------------------------------------------------------------------//
#		char follow move sync
#--------------------------------------------------------------------------------------//
def RecvCharFollowMoveSync(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    #CNtlPacket packet(sizeof(sGU_CHAR_FOLLOW_MOVE_SYNC));
    #sGU_CHAR_FOLLOW_MOVE_SYNC * res = (sGU_CHAR_FOLLOW_MOVE_SYNC *)packet.GetPacketData();
    #res->wOpCode = GU_CHAR_FOLLOW_MOVE_SYNC;
    #res->handle = req->hSubject;
    #packet.SetPacketLen( sizeof(sGU_CHAR_FOLLOW_MOVE_SYNC) );
    #cPlayer->SendPacket(&packet);

#--------------------------------------------------------------------------------------//
#		Create Guild
#--------------------------------------------------------------------------------------//
def RecvGuildCreateReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    guildname = Ntl_WC2MB(req.wszGuildName)
    result = GAME_SUCCESS

    pNpc = g_pObjectManager.GetNpc(req.hGuildManagerNpc)

    if pNpc == None:  #check if npc exist
        result = GAME_GUILD_NO_GUILD_MANAGER_NPC_FOUND
    elif pNpc.GetTbldat().byJob != NPC_JOB_GUILD_MANAGER:  #check if npc is a guild manager
        result = GAME_GUILD_NOT_GUILD_MANAGER_NPC
    elif not cPlayer.IsInRange(pNpc, DBO_DISTANCE_CHECK_TOLERANCE):  #check if npc is in distance
        result = GAME_GUILD_GUILD_MANAGER_IS_TOO_FAR
    elif guildname.length() < NTL_MIN_SIZE_GUILD_NAME or guildname.length() > NTL_MAX_SIZE_GUILD_NAME:  #check guild name length
        result = GAME_GUILD_NOT_PROPER_GUILD_NAME_LENGTH
    elif cPlayer.GetGuildID() > 0:  #check if has guild
        result = COMMUNITY_GUILD_YOU_ARE_ALREADY_IN_A_GUILD
    elif cPlayer.GetZeni() < DBO_ZENNY_FOR_NEW_GUILD:  #check if enough zeni
        result = GAME_GUILD_NEED_MORE_ZENNY_FOR_NEW_GUILD
    elif cPlayer.GetLevel() < DBO_LEVEL_FOR_NEW_GUILD:
        result = GAME_CHAR_LEVEL_FAIL
    elif guildname.find_first_not_of("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ01234567890") != str.npos:  #check guild name
        result = GAME_GUILD_GUILD_NAME_HAS_INVALID_CHARACTER
    elif cPlayer.GetParty() == None:  #check if has no party
        result = GAME_COMMON_YOU_ARE_NOT_IN_A_PARTY
    elif cPlayer.GetParty().GetPartyMemberCount() < NTL_MAX_MEMBER_IN_PARTY:  #check if party member count less than max member count
        result = COMMUNITY_GUILD_NEED_MORE_PARTY_MEMBER_FOR_NEW_GUILD
    elif cPlayer.GetParty().GetPartyLeaderID() != cPlayer.GetID():  #check if player is not party leader
        result = GAME_COMMON_YOU_ARE_NOT_A_PARTY_LEADER
    elif cPlayer.GetParty().IsMemberInsideGuild():  #check if a party member already inside a guild
        result = COMMUNITY_GUILD_NEED_MORE_PARTY_MEMBER_FOR_NEW_GUILD

    if result == GAME_SUCCESS:
        CNtlPacket cPacket(len(sGT_GUILD_CREATE))
        cRes = cPacket.GetPacketData()
        cRes.wOpCode = GT_GUILD_CREATE
        cRes.creatorCharId = cPlayer.GetCharID()
        NTL_SAFE_WCSCPY(cRes.wszGuildName, req.wszGuildName )
        cPacket.SetPacketLen( len(sGT_GUILD_CREATE) )
        app.SendTo(app.GetChatServerSession(), cPacket)  #Send to chat server
    else:
        CNtlPacket packet(len(sGU_GUILD_CREATE_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_GUILD_CREATE_RES
        res.wResultCode = result
        packet.SetPacketLen(len(sGU_GUILD_CREATE_RES))
        app.Send(GetHandle(), packet)

    #clear string
    guildname.erase()

#--------------------------------------------------------------------------------------//
#		INVITE Guild
#--------------------------------------------------------------------------------------//
def RecvGuildInviteReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    CNtlPacket packet(len(sGU_GUILD_INVITE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_GUILD_INVITE_RES

    if cPlayer.GetGuildID() > 0:  #check if player has guild
        target = g_pObjectManager.GetPC(req.hTarget)
        if target and target.IsInitialized():  #check if target is online
            wcscpy_s(res.wszTargetName, NTL_MAX_SIZE_CHAR_NAME + 1, target.GetCharName())

            if target.GetGuildID() == 0:  #check if has no guild.
                if NtlGetDistance(cPlayer.GetCurLoc(), target.GetCurLoc()) < 50.0:  #check target range
                    CNtlPacket cPacket(len(sGT_GUILD_INVITE_REQ))
                    cRes = cPacket.GetPacketData()
                    cRes.wOpCode = GT_GUILD_INVITE_REQ
                    cRes.invitorCharId = cPlayer.GetCharID()
                    cRes.targetCharId = target.GetCharID()
                    wcscpy_s(cRes.wszTargetName, NTL_MAX_SIZE_CHAR_NAME + 1, target.GetCharName())
                    cPacket.SetPacketLen(len(sGT_GUILD_INVITE_REQ))
                    app.SendTo(app.GetChatServerSession(), cPacket)  #Send to chat server

                    return
                else:
                    resultcode = GAME_TARGET_TOO_FAR
            else:
                resultcode = COMMUNITY_GUILD_TARGET_IS_ALREADY_IN_A_GUILD
        else:
            resultcode = GAME_TARGET_NOT_FOUND
    else:
        resultcode = GAME_GUILD_NO_GUILD_FOUND

    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_GUILD_INVITE_RES))
    app.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		ADD GUILD FUNCTION REQUEST
#--------------------------------------------------------------------------------------//
def RecvAddGuildFunctionReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp
    resultcode = GAME_SUCCESS
    req = pPacket.GetPacketData()

    pNpc = g_pObjectManager.GetNpc(req.hGuildManagerNpc)
    eGuildFunction = eDBO_GUILD_FUNCTION(req.byFunction)
    dwNeedZeni = 0

    if pNpc == None:  #check if npc exist
        resultcode = GAME_GUILD_NO_GUILD_MANAGER_NPC_FOUND
    elif pNpc.GetTbldat().byJob != NPC_JOB_GUILD_MANAGER:  #check if npc is a guild manager
        resultcode = GAME_GUILD_NOT_GUILD_MANAGER_NPC
    elif not cPlayer.IsInRange(pNpc, DBO_DISTANCE_CHECK_TOLERANCE):  #check if npc is in distance
        resultcode = GAME_GUILD_GUILD_MANAGER_IS_TOO_FAR
    elif cPlayer.GetGuildID() == 0:  #check if has guild
        resultcode = GAME_GUILD_NO_GUILD_FOUND
    elif not IsGuildFunction(eGuildFunction):  #check if function exist
        resultcode = GAME_GUILD_NON_EXISTING_GUILD_FUNCTION
    else:
        if CGuild* pGuild = g_pGuildManager.GetGuild(cPlayer.GetGuildID()):
            if BIT_FLAG_TEST(pGuild.GetGuildFunctionFlag(), MAKE_BIT_FLAG64(req.byFunction)) == False:
                dwNeedZeni = Dbo_GetGuildFunctionInfo(eGuildFunction).dwRequiredZenny

                if cPlayer.GetZeni() < dwNeedZeni:
                    resultcode = GAME_GUILD_NEED_MORE_ZENNY
                else:
                    CNtlPacket cPacket(len(sGT_GUILD_FUNCTION_ADD_REQ))
                    cRes = cPacket.GetPacketData()
                    cRes.wOpCode = GT_GUILD_FUNCTION_ADD_REQ
                    cRes.masterCharId = cPlayer.GetCharID()
                    cRes.byFunction = req.byFunction
                    cRes.dwZenny = dwNeedZeni
                    cPacket.SetPacketLen(len(sGT_GUILD_FUNCTION_ADD_REQ))
                    app.SendTo(app.GetChatServerSession(), cPacket)  #Send to chat server

                    return
            else:
                resultcode = GAME_GUILD_ALREADY_HAS_GUILD_FUNCTION
        else:
            resultcode = GAME_GUILD_NO_GUILD_FOUND

    CNtlPacket packet(len(sGU_GUILD_FUNCTION_ADD_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_GUILD_FUNCTION_ADD_RES
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_GUILD_FUNCTION_ADD_RES))
    app.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		GUILD DONATE ZENNY
#--------------------------------------------------------------------------------------//
def RecvGuildGiveZeniReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    dwZeni = req.dwZenny

    pNpc = g_pObjectManager.GetNpc(req.hGuildManagerNpc)

    if pNpc == None:  #check if npc exist
        resultcode = GAME_GUILD_NO_GUILD_MANAGER_NPC_FOUND
    elif pNpc.GetTbldat().byJob != NPC_JOB_GUILD_MANAGER:  #check if npc is a guild manager
        resultcode = GAME_GUILD_NOT_GUILD_MANAGER_NPC
    elif not cPlayer.IsInRange(pNpc, DBO_DISTANCE_CHECK_TOLERANCE):  #check if npc is in distance
        resultcode = GAME_GUILD_GUILD_MANAGER_IS_TOO_FAR
    elif cPlayer.GetZeni() < dwZeni:  #check if has enough zeni
        resultcode = GAME_GUILD_GIVE_ZENNY_NOT_MATCHED
    elif cPlayer.GetGuildID() == 0:  #check if has guild
        resultcode = GAME_GUILD_NO_GUILD_FOUND
    else:
        CNtlPacket cPacket(len(sGT_GUILD_GIVE_ZENNY_REQ))
        cRes = cPacket.GetPacketData()
        cRes.wOpCode = GT_GUILD_GIVE_ZENNY_REQ
        cRes.charId = cPlayer.GetCharID()
        cRes.dwZenny = dwZeni
        cPacket.SetPacketLen( len(sGT_GUILD_GIVE_ZENNY_REQ) )
        app.SendTo(app.GetChatServerSession(), cPacket)  #Send to chat server

        return


    CNtlPacket packet(len(sGU_GUILD_GIVE_ZENNY_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_GUILD_GIVE_ZENNY_RES
    res.wResultCode = resultcode
    packet.SetPacketLen( len(sGU_GUILD_GIVE_ZENNY_RES) )
    app.Send(GetHandle(), packet )


def RecvGuildBankStartReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    wResultCode = GAME_SUCCESS

    pNpc = g_pObjectManager.GetNpc(req.handle)
    if pNpc == None:  #check if NPC exist
        wResultCode = GAME_TARGET_NOT_FOUND
    elif cPlayer.IsInRange(pNpc, DBO_DISTANCE_CHECK_TOLERANCE) == False:  #check if npc is in range
        wResultCode = GAME_TARGET_TOO_FAR
    elif pNpc.GetTbldat().byJob != NPC_JOB_BANKER:  #check if npc is a banker
        wResultCode = GAME_TARGET_HAS_DIFFERENT_JOB
    elif cPlayer.IsUsingBank() == True:  #check if has the bank open
        wResultCode = GAME_FAIL
    elif cPlayer.IsBankLoaded() == False:  #bank is loaded before this packet is received
        wResultCode = GAME_FAIL
    elif app.GetChatServerSession() == None:
        wResultCode = GAME_FAIL
    elif cPlayer.GetGuildID() == 0:
        wResultCode = GAME_GUILD_NOT_EXIST
    elif cPlayer.GetPlayerItemContainer().IsUsingGuildBank() == True:
        wResultCode = GAME_FAIL
    else:
        #send open guild bank request to character server

        CNtlPacket packetChat(len(sGT_GUILD_BANK_START_REQ))
        resChat = packetChat.GetPacketData()
        resChat.wOpCode = GT_GUILD_BANK_START_REQ
        resChat.hNpcHandle = req.handle
        resChat.charId = cPlayer.GetCharID()
        packetChat.SetPacketLen(len(sGT_GUILD_BANK_START_REQ))
        g_pApp.SendTo(app.GetChatServerSession(), packetChat)

        return

    CNtlPacket packet(len(sGU_GUILD_BANK_START_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_GUILD_BANK_START_RES
    res.wResultCode = wResultCode
    res.handle = req.handle
    packet.SetPacketLen(len(sGU_GUILD_BANK_START_RES))
    g_pApp.Send(GetHandle(), packet)


def RecvGuildBankMoveReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()
    item_move_res = GAME_SUCCESS

    CNtlPacket pQry(len(sGQ_GUILD_BANK_MOVE_REQ))
    rQry = pQry.GetPacketData()
    rQry.wOpCode = GQ_GUILD_BANK_MOVE_REQ
    rQry.handle = cPlayer.GetID()
    rQry.charId = cPlayer.GetCharID()
    rQry.guildID = cPlayer.GetGuildID()
    rQry.bySrcPlace = req.bySrcPlace
    rQry.bySrcPos = req.bySrcPos
    rQry.byDstPlace = req.byDestPlace
    rQry.byDstPos = req.byDestPos
    rQry.hNpcHandle = req.handle

    if cPlayer.IsUsingBank() == False or cPlayer.IsBankLoaded() == False or cPlayer.GetPlayerItemContainer().IsUsingGuildBank() == False:
        item_move_res = GAME_FAIL
        raise GotoError('END')  # python does not do goto. we are sorry.

    if cPlayer.GetPlayerItemContainer().IsInventoryReserved(req.bySrcPlace, req.bySrcPos) or cPlayer.GetPlayerItemContainer().IsInventoryReserved(req.byDestPlace, req.byDestPos):
        item_move_res = GAME_FAIL
        raise GotoError('END')  # python does not do goto. we are sorry.

    CItem* src_item; src_item = cPlayer.GetPlayerItemContainer().GetItem(req.bySrcPlace, req.bySrcPos)
    if src_item and src_item.GetCount() > 0:
        #check if source item can be stored in guild bank
        if src_item.CanGuildWarehouse() == False:
            item_move_res = GAME_ITEM_NOT_GO_THERE
            raise GotoError('END')  # python does not do goto. we are sorry.

        if src_item.IsLocked(False) or src_item.GetOwner() == None:
            item_move_res = GAME_ITEM_IS_LOCK
            raise GotoError('END')  # python does not do goto. we are sorry.

        dest_item = cPlayer.GetPlayerItemContainer().GetItem(req.byDestPlace, req.byDestPos)

        pItemDataSrc = src_item.GetTbldat()
        if pItemDataSrc:
            if src_item.GetCount() < 1 or src_item.GetCount() > pItemDataSrc.byMax_Stack:
                item_move_res = GAME_FAIL
                raise GotoError('END')  # python does not do goto. we are sorry.

        if dest_item:
            pItemDataDest = dest_item.GetTbldat()
            if dest_item.GetCount() < 1 or dest_item.GetCount() > pItemDataDest.byMax_Stack:
                item_move_res = GAME_FAIL
                raise GotoError('END')  # python does not do goto. we are sorry.

        if dest_item:  #check if dest item can be stored in guild bank
            if dest_item.CanGuildWarehouse() == False:
                item_move_res = GAME_ITEM_NOT_GO_THERE
                raise GotoError('END')  # python does not do goto. we are sorry.
            if dest_item and (dest_item.IsLocked(False) or dest_item.GetOwner() == None):
                item_move_res = GAME_ITEM_IS_LOCK
                raise GotoError('END')  # python does not do goto. we are sorry.

        if req.bySrcPlace == CONTAINER_TYPE_BAGSLOT:  #switch bag from bag slot
            if req.bySrcPos == BAGSLOT_POSITION_BAGSLOT_POSITION_0:  #DONT ALLOW TO MOVE THE FIRST BAG SLOT.
                item_move_res = GAME_ITEM_IS_LOCK
                raise GotoError('END')  # python does not do goto. we are sorry.

            if not cPlayer.GetPlayerItemContainer().IsBagEmpty(req.bySrcPos):  #check if bag is empty
                item_move_res = GAME_ITEM_IS_LOCK
                raise GotoError('END')  # python does not do goto. we are sorry.

        if req.bySrcPlace == CONTAINER_TYPE_BANKSLOT or req.byDestPlace == CONTAINER_TYPE_BANKSLOT:  #dont allow moving anything from/to bankslot
            item_move_res = GAME_ITEM_IS_LOCK
            raise GotoError('END')  # python does not do goto. we are sorry.

        #check if can move into dest inventory
        if IsInvenContainer(req.byDestPlace):
            pBagItem = cPlayer.GetPlayerItemContainer().GetActiveBag(req.byDestPlace - 1)
            if pBagItem:
                if req.byDestPos >= pBagItem.GetBagSize():
                    item_move_res = GAME_ITEM_POSITION_FAIL
                    raise GotoError('END')  # python does not do goto. we are sorry.

                if pBagItem.IsExpired():
                    item_move_res = GAME_FAIL
                    raise GotoError('END')  # python does not do goto. we are sorry.
            else:
                item_move_res = GAME_ITEM_POSITION_FAIL
                raise GotoError('END')  # python does not do goto. we are sorry.

        #check if guild bag pos is valid
        if IsGuildContainer(req.byDestPlace) and req.byDestPos >= NTL_MAX_GUILD_ITEM_SLOT:
            item_move_res = GAME_ITEM_POSITION_FAIL
            raise GotoError('END')  # python does not do goto. we are sorry.

        if req.byDestPlace == CONTAINER_TYPE_BAGSLOT:  #move bag to bag slot
            if dest_item:
                item_move_res = GAME_ITEM_NOT_GO_THERE
                raise GotoError('END')  # python does not do goto. we are sorry.

            if not src_item.IsBag():  #check if item is bag
                item_move_res = GAME_ITEM_NOT_GO_THERE
                raise GotoError('END')  # python does not do goto. we are sorry.
            elif dest_item and dest_item.IsBag():  #check if dest item exist and if its a bag
                if not cPlayer.GetPlayerItemContainer().IsBagEmpty(req.byDestPos):  #check if dest bag is empty
                    item_move_res = GAME_FAIL
                    raise GotoError('END')  # python does not do goto. we are sorry.

        if req.bySrcPlace == CONTAINER_TYPE_EQUIP:  #unequip item
            if dest_item == None:
                if cPlayer.UnequipItem(src_item) == False:  #unequip
                    item_move_res = GAME_FAIL
            else:
                item_move_res = GAME_ITEM_INVEN_FULL
        if req.byDestPlace == CONTAINER_TYPE_EQUIP:  #check if equip item
            if cPlayer.GetLevel() < pItemDataSrc.byNeed_Min_Level:  #check level
                item_move_res = GAME_ITEM_NEED_MORE_LEVEL
            elif cPlayer.GetLevel() > pItemDataSrc.byNeed_Max_Level:
                item_move_res = GAME_ITEM_TOO_HIGH_LEVEL_TO_USE_ITEM

            elif Dbo_CheckClass(cPlayer.GetClass(), pItemDataSrc.dwNeed_Class_Bit_Flag) == False:  #check class
                item_move_res = GAME_ITEM_CLASS_FAIL

            elif BIT_FLAG_TEST(MAKE_BIT_FLAG(cPlayer.GetGender()), pItemDataSrc.dwNeed_Gender_Bit_Flag) == False:  #check gender
                item_move_res = GAME_ITEM_GENDER_DOESNT_MATCH

            elif pItemDataSrc.byRace_Special != cPlayer.GetRace() and pItemDataSrc.byRace_Special != INVALID_BYTE:  #check race
                item_move_res = GAME_CHAR_RACE_FAIL

            elif BIT_FLAG_TEST(MAKE_BIT_FLAG(req.byDestPos), pItemDataSrc.dwEquip_Slot_Type_Bit_Flag) == False:  #check if item can go to that position
                item_move_res = GAME_ITEM_POSITION_FAIL

            elif src_item.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_SEAL:
                item_move_res = GAME_FAIL

            elif dest_item and dest_item.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_SEAL:
                item_move_res = GAME_FAIL

            if item_move_res == GAME_SUCCESS:
                if cPlayer.GetPlayerItemContainer().IsInventoryReserved(req.byDestPlace, req.byDestPos):
                    item_move_res = GAME_FAIL
                else:
                    cPlayer.EquipItem(src_item, req.byDestPos)

                    if src_item.GetRestrictState() == 0 and src_item.GetTbldat().byRestrictType > 0:  #check if must restrict item
                        rQry.bRestrictUpdate = True

                        if src_item.GetTbldat().byRestrictType == ITEM_RESTRICT_TYPE_EQUIP:
                            rQry.bySrcRestrictState = ITEM_RESTRICT_STATE_TYPE_LIMIT
                        else:
                            rQry.bySrcRestrictState = GetDefaultRestrictState(src_item.GetTbldat().byRestrictType, src_item.GetTbldat().byItem_Type, True)

                        src_item.SetRestrictState(rQry.bySrcRestrictState)

                        CNtlPacket packetItemUpdate(len(sGU_ITEM_UPDATE))
                        resIU = packetItemUpdate.GetPacketData()
                        resIU.wOpCode = GU_ITEM_UPDATE
                        resIU.handle = src_item.GetID()
                        resIU.sItemData = src_item.GetItemData()
                        packetItemUpdate.SetPacketLen(len(sGU_ITEM_UPDATE))
                        app.Send(GetHandle(), packetItemUpdate)

        # Update item in map and database if move success
        if item_move_res == GAME_SUCCESS:
            src_item.SetLocked(True)

            rQry.srcItemID = src_item.GetItemID()
            rQry.hSrcItem = src_item.GetID()

            if dest_item:
                dest_item.SetLocked(True)

                rQry.dstItemId = dest_item.GetItemID()
                rQry.hDstItem = dest_item.GetID()

                if req.byDestPlace == CONTAINER_TYPE_EQUIP:
                    dest_item.SetEquipped(False)
            else:
                rQry.hDstItem = INVALID_HOBJECT
                rQry.dstItemId = INVALID_ITEMID

                #reseve dest place/pos to avoid item getting there while moving. Only need to do this when moving to a free slot
                cPlayer.GetPlayerItemContainer().AddReservedInventory(req.byDestPlace, req.byDestPos)

            pQry.SetPacketLen(len(sGQ_GUILD_BANK_MOVE_REQ))
            app.SendTo(app.GetQueryServerSession(), pQry)

            return

    else:
        item_move_res = GAME_ITEM_NOT_FOUND


    END:
        pass  # TODO(snake): port the rest of this
    CNtlPacket packet(len(sGU_GUILD_BANK_MOVE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_GUILD_BANK_MOVE_RES
    res.handle = req.handle
    res.wResultCode = item_move_res
    packet.SetPacketLen(len(sGU_GUILD_BANK_MOVE_RES))
    app.Send(GetHandle(), packet)


def RecvGuildBankMoveStackReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()
    resultcode = GAME_SUCCESS

    CNtlPacket packet(len(sGQ_GUILD_BANK_MOVE_STACK_REQ))
    res = packet.GetPacketData()
    res.wOpCode = GQ_GUILD_BANK_MOVE_STACK_REQ
    res.handle = cPlayer.GetID()
    res.hNpcHandle = req.handle
    res.charId = cPlayer.GetCharID()
    res.guildID = cPlayer.GetGuildID()
    res.bySrcPlace = req.bySrcPlace
    res.bySrcPos = req.bySrcPos
    res.byDstPlace = req.byDestPlace
    res.byDstPos = req.byDestPos

    if res.bySrcPlace == res.byDstPlace and res.bySrcPos == res.byDstPos:
        resultcode = GAME_FAIL
        raise GotoError('END')  # python does not do goto. we are sorry.

    if cPlayer.IsUsingBank() == False or cPlayer.IsBankLoaded() == False or cPlayer.GetPlayerItemContainer().IsUsingGuildBank() == False:
        resultcode = GAME_FAIL
        raise GotoError('END')  # python does not do goto. we are sorry.

    if cPlayer.GetPlayerItemContainer().IsInventoryReserved(req.bySrcPlace, req.bySrcPos) or cPlayer.GetPlayerItemContainer().IsInventoryReserved(req.byDestPlace, req.byDestPos):
        resultcode = GAME_FAIL
        raise GotoError('END')  # python does not do goto. we are sorry.

    CItem* pSrcItem; pSrcItem = cPlayer.GetPlayerItemContainer().GetItem(req.bySrcPlace, req.bySrcPos)
    CItem* pDestItem; pDestItem = cPlayer.GetPlayerItemContainer().GetItem(req.byDestPlace, req.byDestPos)

    if pSrcItem == None or pSrcItem.GetCount() == 0:
        resultcode = GAME_ITEM_NOT_FOUND
        raise GotoError('END')  # python does not do goto. we are sorry.

    if pSrcItem.IsLocked() or pSrcItem.GetOwner() == None:
        resultcode = GAME_ITEM_IS_LOCK
        raise GotoError('END')  # python does not do goto. we are sorry.

    if (not IsInvenContainer(req.bySrcPlace) and not IsGuildContainer(req.byDestPlace)) and (not IsGuildContainer(req.bySrcPlace) and not IsInvenContainer(req.byDestPlace)):
        resultcode = GAME_ITEM_STACK_FAIL
        raise GotoError('END')  # python does not do goto. we are sorry.


    if pDestItem == None:  #UNSTACK ITEM
        if pSrcItem.GetTbldat().byMax_Stack == 1 or req.byStackCount == 0 or req.byStackCount < 0 or req.byStackCount > pSrcItem.GetTbldat().byMax_Stack:  #is the item even stack-able?
            resultcode = GAME_ITEM_STACK_FAIL
        elif pSrcItem.GetCount() <= req.byStackCount:  #check if has enough stack
            resultcode = GAME_ITEM_STACK_FAIL
        else:
            pSrcItem.SetLocked(True)

            cPlayer.GetPlayerItemContainer().AddReservedInventory(req.byDestPlace, req.byDestPos)  #reserve dest place & pos

            res.srcItemID = pSrcItem.GetItemID()
            res.dstItemID = INVALID_ITEMID
            res.hSrcItem = pSrcItem.GetID()
            res.hDstItem = INVALID_HOBJECT
            res.byStackCount1 = UnsignedSafeDecrease<BYTE>(pSrcItem.GetCount(), req.byStackCount)
            res.byStackCount2 = req.byStackCount
    else:  # STACK ITEM
        if pDestItem.IsLocked():
            resultcode = GAME_ITEM_IS_LOCK
        elif pSrcItem.GetTblidx() != pDestItem.GetTblidx():  #is source and dest item even same?
            resultcode = GAME_ITEM_NOT_SAME
        elif pSrcItem.GetTbldat().byMax_Stack == 1 or pDestItem.GetTbldat().byMax_Stack == 1:  #is item stack-able
            resultcode = GAME_ITEM_STACK_FAIL
        elif pSrcItem.GetCount() < req.byStackCount or pSrcItem.GetTbldat().byMax_Stack == 1 or req.byStackCount == 0 or req.byStackCount < 0 or req.byStackCount > pSrcItem.GetTbldat().byMax_Stack:  #check: has less than required items? is item possible to stack? is the stack request == 0
            resultcode = GAME_ITEM_STACK_FAIL
        elif pDestItem.GetCount() == 0 or pDestItem.GetCount() == pDestItem.GetTbldat().byMax_Stack:  #check if dest item already max stack
            resultcode = GAME_ITEM_STACK_FULL
        elif pDestItem.GetRestrictState() != pSrcItem.GetRestrictState():
            resultcode = GAME_ITEM_STACK_FAIL
        else:
            stackCount1 = pSrcItem.GetCount() - req.byStackCount
            stackCount2 = req.byStackCount + pDestItem.GetCount()

            if stackCount2 > pSrcItem.GetTbldat().byMax_Stack:
                stackCount1 = stackCount2 - pSrcItem.GetTbldat().byMax_Stack
                stackCount2 = pSrcItem.GetTbldat().byMax_Stack

            pSrcItem.SetLocked(True)
            pDestItem.SetLocked(True)

            res.srcItemID = pSrcItem.GetItemID()
            res.dstItemID = pDestItem.GetItemID()
            res.hSrcItem = pSrcItem.GetID()
            res.hDstItem = pDestItem.GetID()
            res.byStackCount1 = stackCount1
            res.byStackCount2 = stackCount2

    if resultcode == GAME_SUCCESS:
        packet.SetPacketLen(len(sGQ_GUILD_BANK_MOVE_STACK_REQ))
        g_pApp.SendTo(app.GetQueryServerSession(), packet)
    else:
        END:
            pass  # TODO(snake): port the rest of this
        CNtlPacket packetEnd(len(sGU_GUILD_BANK_MOVE_STACK_RES))
        resEnd = packetEnd.GetPacketData()
        resEnd.wOpCode = GU_GUILD_BANK_MOVE_STACK_RES
        resEnd.wResultCode = resultcode
        g_pApp.Send(GetHandle(), packetEnd)


def RecvGuildBankEndReq(self, pPacket) -> None:
    app = g_pApp

    if not cPlayer or not cPlayer.IsInitialized():
        return

    if cPlayer.IsUsingBank() and app.GetChatServerSession() and cPlayer.GetGuildID() > 0 and cPlayer.GetPlayerItemContainer().IsUsingGuildBank():
        #send notification to character server

        CNtlPacket packetChat(len(sGT_GUILD_BANK_END_NFY))
        resChat = packetChat.GetPacketData()
        resChat.wOpCode = GT_GUILD_BANK_END_NFY
        resChat.charId = cPlayer.GetCharID()
        packetChat.SetPacketLen(len(sGT_GUILD_BANK_END_NFY))
        app.SendTo(app.GetChatServerSession(), packetChat)
    else:
        CNtlPacket packet(len(sGU_BANK_END_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_BANK_END_RES
        res.wResultCode = GAME_FAIL
        packet.SetPacketLen(len(sGU_BANK_END_RES))
        app.Send(GetHandle(), packet)


def RecvGuildBankZeniReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    wResultCode = GAME_SUCCESS

    pNpc = g_pObjectManager.GetNpc(req.handle)

    if pNpc == None:  #check if NPC exist
        wResultCode = GAME_TARGET_NOT_FOUND

    elif cPlayer.IsInRange(pNpc, DBO_DISTANCE_CHECK_TOLERANCE) == False:  #check if npc is in range
        wResultCode = GAME_TARGET_TOO_FAR

    elif pNpc.GetTbldat().byJob != NPC_JOB_BANKER:  #check if npc is a banker
        wResultCode = GAME_TARGET_HAS_DIFFERENT_JOB

    elif cPlayer.IsUsingBank() == False:  #check if bank is not open
        wResultCode = GAME_FAIL

    elif cPlayer.IsBankLoaded() == False:  #bank is loaded before this packet is received
        wResultCode = GAME_FAIL

    elif app.GetChatServerSession() == None:
        wResultCode = GAME_FAIL

    elif cPlayer.GetGuildID() == 0:
        wResultCode = GAME_GUILD_NOT_EXIST

    elif cPlayer.GetPlayerItemContainer().IsUsingGuildBank() == False:  #check if is not using guild bank
        wResultCode = GAME_FAIL

    elif req.dwZenny == 0 or req.dwZenny == INVALID_DWORD:
        wResultCode = GAME_FAIL

    elif req.bIsSave and req.dwZenny > cPlayer.GetZeni():  #쨈save zeni | check if player has enough zeni
        wResultCode = GAME_FAIL

    elif req.bIsSave and (NTL_CHAR_MAX_SAVE_ZENNY < cPlayer.GetPlayerItemContainer().GetGuildBankZeni() + req.dwZenny or cPlayer.GetPlayerItemContainer().GetGuildBankZeni() + req.dwZenny == INVALID_DWORD):  #save zeni | check if zeni over
        wResultCode = GAME_ZENNY_OVER

    elif req.bIsSave == False and req.dwZenny > cPlayer.GetPlayerItemContainer().GetGuildBankZeni():  # take zeni | check if enough zeni in bank
        wResultCode = GAME_FAIL

    elif req.bIsSave == False and cPlayer.CanReceiveZeni(req.dwZenny) == False:  # take zeni | check if zeni over
        wResultCode = GAME_ZENNY_OVER

    else:
        CNtlPacket packetQry(len(sGQ_GUILD_BANK_ZENNY_REQ))
        resQry = packetQry.GetPacketData()
        resQry.wOpCode = GQ_GUILD_BANK_ZENNY_REQ
        resQry.handle = cPlayer.GetID()
        resQry.npchandle = req.handle
        resQry.guildID = cPlayer.GetGuildID()
        resQry.dwZenny = req.dwZenny
        resQry.bIsSave = req.bIsSave
        #	resQry->byType = req->byt
        resQry.charId = cPlayer.GetCharID()
        packetQry.SetPacketLen(len(sGQ_GUILD_BANK_ZENNY_REQ))
        g_pApp.SendTo(app.GetQueryServerSession(), packetQry)

        return

    CNtlPacket packet(len(sGU_GUILD_BANK_ZENNY_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_GUILD_BANK_ZENNY_RES
    res.wResultCode = wResultCode
    res.handle = req.handle
    packet.SetPacketLen(len(sGU_GUILD_BANK_ZENNY_RES))
    g_pApp.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		CREATE GUILD MARK
#--------------------------------------------------------------------------------------//
def RecvGuildCreateMarkReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    if cPlayer.GetGuildID() == 0:
        resultcode = GAME_GUILD_NO_GUILD_FOUND
    elif cPlayer.GetGuildMark().IsIntialized():
        resultcode = GAME_GUILD_MARK_ARLEADY_CREATED
    else:
        CNtlPacket cPacket(len(sGT_GUILD_CREATE_MARK_REQ))
        cRes = cPacket.GetPacketData()
        cRes.wOpCode = GT_GUILD_CREATE_MARK_REQ
        cRes.charId = cPlayer.GetCharID()
        memcpy(cRes.sMark, req.sMark, len(sDBO_GUILD_MARK))
        cPacket.SetPacketLen(len(sGT_GUILD_CREATE_MARK_REQ))
        app.SendTo(app.GetChatServerSession(), cPacket)  #Send to chat server

        return

    CNtlPacket packet(len(sGU_GUILD_CREATE_MARK_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_GUILD_CREATE_MARK_RES
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_GUILD_CREATE_MARK_RES))
    app.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#		UPDATE GUILD MARK
#--------------------------------------------------------------------------------------//
def RecvGuildChangeMarkReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    if cPlayer.GetZeni() < DBO_ZENNY_FOR_GUILD_CHANGE_MARK:
        resultcode = GAME_GUILD_NEED_MORE_ZENNY
    elif cPlayer.GetGuildID() == 0:
        resultcode = GAME_GUILD_NO_GUILD_FOUND
    else:
        CNtlPacket cPacket(len(sGT_GUILD_CHANGE_MARK_REQ))
        cRes = cPacket.GetPacketData()
        cRes.wOpCode = GT_GUILD_CHANGE_MARK_REQ
        cRes.charId = cPlayer.GetCharID()
        memcpy(cRes.sMark, req.sMark, len(sDBO_GUILD_MARK))
        cRes.dwZenny = DBO_ZENNY_FOR_GUILD_CHANGE_MARK
        cPacket.SetPacketLen(len(sGT_GUILD_CHANGE_MARK_REQ))
        app.SendTo(app.GetChatServerSession(), cPacket)  #Send to chat server

        return

    CNtlPacket packet(len(sGU_GUILD_CHANGE_MARK_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_GUILD_CHANGE_MARK_RES
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_GUILD_CHANGE_MARK_RES))
    app.Send(GetHandle(), packet)

def RecvGuildChangeNameReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS
    pItem = None

    if IsInvenContainer(req.byPlace):
        pItem = cPlayer.GetPlayerItemContainer().GetItem(req.byPlace, req.byPos)
        if pItem == None or pItem.GetCount() == 0:
            resultcode = GAME_ITEM_NOT_FOUND
        elif pItem.IsLocked():
            resultcode = GAME_ITEM_IS_LOCK
        elif pItem.GetTbldat().byItem_Type != ITEM_TYPE_GUILD_NAME_CHANGE:
            resultcode = GAME_ITEM_TYPE_NOT_MISMATCHED
        elif cPlayer.GetGuildID() == 0:
            resultcode = GAME_GUILD_NO_GUILD_FOUND
        else:
            guildname = Ntl_WC2MB(req.wszGuildName)

            if guildname.length() < NTL_MIN_SIZE_GUILD_NAME or guildname.length() > NTL_MAX_SIZE_GUILD_NAME:  #check guild name length
                resultcode = GAME_GUILD_NOT_PROPER_GUILD_NAME_LENGTH
            elif guildname.find_first_not_of("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ01234567890") != str.npos:  #check guild name
                resultcode = GAME_GUILD_GUILD_NAME_HAS_INVALID_CHARACTER

            guildname.erase()
    else:
        resultcode = GAME_FAIL

    if resultcode == GAME_SUCCESS:
        CNtlPacket cPacket(len(sGT_GUILD_CHANGE_NAME_REQ))
        cRes = cPacket.GetPacketData()
        cRes.wOpCode = GT_GUILD_CHANGE_NAME_REQ
        cRes.charId = cPlayer.GetCharID()
        NTL_SAFE_WCSCPY(cRes.wszGuildName, req.wszGuildName)
        cRes.byPlace = req.byPlace
        cRes.byPos = req.byPos
        cRes.itemId = pItem.GetItemID()
        cPacket.SetPacketLen(len(sGT_GUILD_CHANGE_NAME_REQ))
        app.SendTo(app.GetChatServerSession(), cPacket)  #Send to chat server
    else:
        CNtlPacket packet(len(sGU_GUILD_CHANGE_NAME_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_GUILD_CHANGE_NAME_RES
        res.wResultCode = resultcode
        packet.SetPacketLen(len(sGU_GUILD_CHANGE_NAME_RES))
        app.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		Create Party
#--------------------------------------------------------------------------------------//
def RecvCreatePartyReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_PARTY_CREATE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_CREATE_RES

    chname = Ntl_WC2MB(req.wszPartyName)
    charname = chname

    if charname.length() < NTL_MIN_SIZE_PARTY_NAME:
        res.wResultCode = CHARACTER_TOO_SHORT_NAME
    elif charname.length() > NTL_MAX_SIZE_PARTY_NAME:
        res.wResultCode = CHARACTER_TOO_LONG_NAME
    elif charname.find_first_not_of("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ01234567890") != str.npos:
        res.wResultCode = CHARACTER_BLOCK_STRING_INCLUDED
    elif app.GetGsChannel() == DOJO_CHANNEL_INDEX:
        res.wResultCode = GAME_FAIL
    elif cPlayer.GetParty() == None:
        wmemcpy(res.wszPartyName, req.wszPartyName, NTL_MAX_SIZE_PARTY_NAME + 1)

        party = g_pPartyManager.CreateParty(cPlayer, req.wszPartyName)
        if party:
            res.wResultCode = GAME_SUCCESS
            res.partyID = party.GetPartyID()
        else:
            res.wResultCode = GAME_PARTY_NOT_CREATED_FOR_SOME_REASON
    else:
        res.wResultCode = GAME_PARTY_ALREADY_IN_PARTY

    packet.SetPacketLen( len(sGU_PARTY_CREATE_RES) )
    g_pApp.Send(GetHandle(), packet )

#--------------------------------------------------------------------------------------//
#		Disband Party
#--------------------------------------------------------------------------------------//
def RecvDisbandPartyReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    wResultCode = GAME_SUCCESS

    if cPlayer.GetParty() == None:
        wResultCode = GAME_PARTY_YOU_ARE_NOT_IN_PARTY
    elif cPlayer.GetParty().GetPartyLeaderID() != cPlayer.GetID():
        wResultCode = GAME_PARTY_ONLY_ALLOWED_TO_PARTY_LEADER
    elif cPlayer.GetParty().GetRankBattleRoomId() != INVALID_ROOMID:
        wResultCode = GAME_TIMEQUEST_CANNOT_LEAVE_IN_PARTY_WHEN_PLAYING_RANKBATTLE
    elif cPlayer.GetTMQ() or cPlayer.GetCCBD():
        wResultCode = GAME_FAIL
    else:
        g_pPartyManager.DisbandParty(cPlayer.GetParty())

    CNtlPacket packet(len(sGU_PARTY_DISBAND_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_DISBAND_RES
    res.wResultCode = wResultCode
    packet.SetPacketLen(len(sGU_PARTY_DISBAND_RES))
    g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		Send party invite request
#--------------------------------------------------------------------------------------//
def RecvPartyInviteReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    resultcode = GAME_FAIL
    target = None

    #Invite player
    CNtlPacket packet(len(sGU_PARTY_INVITE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_INVITE_RES
    res.partyID = cPlayer.GetPartyID()

    if cPlayer.GetTMQ() == None and cPlayer.GetTLQ() == None and cPlayer.GetCCBD() == None:
        target = g_pObjectManager.GetPC(req.hTarget)
        if target:
            resultcode = target.CanJoinParty()
            if resultcode == GAME_SUCCESS:
                if cPlayer.GetParty() != None:
                    if cPlayer.GetParty().GetPartyLeaderID() != cPlayer.GetID():
                        resultcode = GAME_PARTY_ONLY_ALLOWED_TO_PARTY_LEADER
                    else:
                        resultcode = GAME_SUCCESS
                        wcscpy_s(res.wszTargetName, NTL_MAX_SIZE_CHAR_NAME + 1, target.GetCharName())
                        target.SetIsPartyInvite(True)
                        target.SetPartyInviteID(res.partyID)
                        target.SetPartyInvitedByID(cPlayer.GetCharID())
                else:
                    resultcode = GAME_SUCCESS
                    wcscpy_s(res.wszTargetName, NTL_MAX_SIZE_CHAR_NAME + 1, target.GetCharName())
                    target.SetIsPartyInvite(True)
                    target.SetPartyInviteID(res.partyID)
                    target.SetPartyInvitedByID(cPlayer.GetCharID())
        else:
            resultcode = GAME_PARTY_NO_SUCH_A_PLAYER
    else:
        resultcode = GAME_PARTYMATCHING_ANY_MEMBER_IN_DYNAMIC_WORLD

    res.wResultCode = resultcode
    packet.SetPacketLen( len(sGU_PARTY_INVITE_RES) )
    g_pApp.Send(GetHandle(), packet )

    if resultcode == GAME_SUCCESS:
        CNtlPacket packet2(len(sGU_PARTY_INVITE_NFY))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_PARTY_INVITE_NFY
        wcscpy_s(res2.wszInvitorPcName, NTL_MAX_SIZE_CHAR_NAME + 1, cPlayer.GetCharName() )
        packet2.SetPacketLen( len(sGU_PARTY_INVITE_NFY))
        g_pApp.Send( target.GetClientSessionID(), packet2 )
#--------------------------------------------------------------------------------------//
#		Send party invite request (char id)
#--------------------------------------------------------------------------------------//
def RecvPartyInviteCharIdReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    resultcode = GAME_FAIL
    target = None

    #Invite player
    CNtlPacket packet(len(sGU_PARTY_INVITE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_INVITE_RES
    res.partyID = cPlayer.GetPartyID()

    if cPlayer.GetTMQ() == None and cPlayer.GetTLQ() == None and cPlayer.GetCCBD() == None:
        target = g_pObjectManager.FindByChar(req.targetCharId)
        if target:
            resultcode = target.CanJoinParty()
            if resultcode == GAME_SUCCESS:
                if cPlayer.GetParty() != None:
                    if cPlayer.GetParty().GetPartyLeaderID() != cPlayer.GetID():
                        resultcode = GAME_PARTY_ONLY_ALLOWED_TO_PARTY_LEADER
                    else:
                        resultcode = GAME_SUCCESS
                        wcscpy_s(res.wszTargetName, NTL_MAX_SIZE_CHAR_NAME + 1, target.GetCharName())
                        target.SetIsPartyInvite(True)
                        target.SetPartyInviteID(res.partyID)
                        target.SetPartyInvitedByID(cPlayer.GetCharID())
                else:
                    resultcode = GAME_SUCCESS
                    wcscpy_s(res.wszTargetName, NTL_MAX_SIZE_CHAR_NAME + 1, target.GetCharName() )
                    target.SetIsPartyInvite(True)
                    target.SetPartyInviteID(res.partyID)
                    target.SetPartyInvitedByID(cPlayer.GetCharID())
        else:
            resultcode = GAME_PARTY_NO_SUCH_A_PLAYER
    else:
        resultcode = GAME_PARTYMATCHING_ANY_MEMBER_IN_DYNAMIC_WORLD

    res.wResultCode = resultcode
    packet.SetPacketLen( len(sGU_PARTY_INVITE_RES) )
    g_pApp.Send(GetHandle(), packet )

    if resultcode == GAME_SUCCESS:
        CNtlPacket packet2(len(sGU_PARTY_INVITE_NFY))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_PARTY_INVITE_NFY
        wcscpy_s(res2.wszInvitorPcName, NTL_MAX_SIZE_CHAR_NAME + 1, cPlayer.GetCharName())
        packet2.SetPacketLen( len(sGU_PARTY_INVITE_NFY))
        g_pApp.Send(target.GetClientSessionID(), packet2 )
#--------------------------------------------------------------------------------------//
#		Send party invite request (char name)
#--------------------------------------------------------------------------------------//
def RecvPartyInviteCharNameReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    resultcode = GAME_FAIL
    target = None

    #Invite player
    CNtlPacket packet(len(sGU_PARTY_INVITE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_INVITE_RES
    res.partyID = cPlayer.GetPartyID()


    chname = Ntl_WC2MB(req.wszTargetName)
    charname = chname

    if charname.length() < NTL_MIN_SIZE_CHAR_NAME:
        resultcode = CHARACTER_TOO_SHORT_NAME
    elif charname.length() > NTL_MAX_SIZE_CHAR_NAME:
        resultcode = CHARACTER_TOO_LONG_NAME
    elif charname.find_first_not_of("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ01234567890") != str.npos:
        resultcode = CHARACTER_BLOCK_STRING_INCLUDED

    elif cPlayer.GetTMQ() == None and cPlayer.GetTLQ() == None and cPlayer.GetCCBD() == None:
        target = g_pObjectManager.FindByName(req.wszTargetName)
        if target:
            resultcode = target.CanJoinParty()
            if resultcode == GAME_SUCCESS:
                if cPlayer.GetParty() != None:
                    if cPlayer.GetParty().GetPartyLeaderID() != cPlayer.GetID():
                        resultcode = GAME_PARTY_ONLY_ALLOWED_TO_PARTY_LEADER
                    else:
                        resultcode = GAME_SUCCESS
                        wcscpy_s(res.wszTargetName, NTL_MAX_SIZE_CHAR_NAME + 1, target.GetCharName() )
                        target.SetIsPartyInvite(True)
                        target.SetPartyInviteID(res.partyID)
                        target.SetPartyInvitedByID(cPlayer.GetCharID())
                else:
                    resultcode = GAME_SUCCESS
                    wcscpy_s(res.wszTargetName, NTL_MAX_SIZE_CHAR_NAME + 1, target.GetCharName())
                    target.SetIsPartyInvite(True)
                    target.SetPartyInviteID(res.partyID)
                    target.SetPartyInvitedByID(cPlayer.GetCharID())
        else:
            resultcode = GAME_PARTY_NO_SUCH_A_PLAYER
    else:
        resultcode = GAME_PARTYMATCHING_ANY_MEMBER_IN_DYNAMIC_WORLD

    res.wResultCode = resultcode
    packet.SetPacketLen( len(sGU_PARTY_INVITE_RES) )
    g_pApp.Send(GetHandle(), packet )

    Ntl_CleanUpHeapString(chname)

    if resultcode == GAME_SUCCESS:
        CNtlPacket packet2(len(sGU_PARTY_INVITE_NFY))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_PARTY_INVITE_NFY
        wcscpy_s(res2.wszInvitorPcName, NTL_MAX_SIZE_CHAR_NAME + 1, cPlayer.GetCharName())
        packet2.SetPacketLen( len(sGU_PARTY_INVITE_NFY))
        g_pApp.Send( target.GetClientSessionID(), packet2 )
#--------------------------------------------------------------------------------------//
#		Party invitation response
#--------------------------------------------------------------------------------------//
def RecvPartyResponse(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_PARTY_RESPONSE_INVITATION_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_RESPONSE_INVITATION_RES
    res.wResultCode = GAME_FAIL

    if cPlayer.GetIsPartyInvite():
        if cPlayer.GetTMQ() == None and cPlayer.GetTLQ() == None and cPlayer.GetCCBD() == None:
            invitor = g_pObjectManager.FindByChar(cPlayer.GetPartyInvitedByID())
            if invitor and invitor.IsInitialized():
                if req.byResponse == NTL_INVITATION_RESPONSE_ACCEPT:
                    if invitor.GetTMQ() == None and invitor.GetTLQ() == None and invitor.GetCCBD() == None:
                        if cPlayer.GetParty() == None and cPlayer.GetPartyID() == INVALID_PARTYID:
                            #check if a party already exist. if not then create one and make invitor to leader
                            if invitor.GetParty() == None and cPlayer.GetPartyID() == INVALID_PARTYID:
                                party = g_pPartyManager.CreateParty(invitor, NTL_W("Unnamed"), True)
                                if party:
                                    if party.AddPartyMember(cPlayer) == True:
                                        res.wResultCode = GAME_SUCCESS
                                    else:
                                        res.wResultCode = GAME_PARTY_NO_ROOM_FOR_NEW_MEMBER
                                else:
                                    res.wResultCode = GAME_PARTY_NOT_CREATED_FOR_SOME_REASON
                            else:
                                party = g_pPartyManager.GetParty(invitor.GetPartyID())
                                if party:
                                    if party.GetPartyLeaderID() == invitor.GetID():
                                        if party.GetPlayer(0) and party.GetPlayer(0).GetTMQ():  #dont allow new members to join while in tmq
                                            res.wResultCode = GAME_FAIL
                                        else:
                                            if party.AddPartyMember(cPlayer) == True:
                                                res.wResultCode = GAME_SUCCESS
                                            else:
                                                res.wResultCode = GAME_PARTY_NO_ROOM_FOR_NEW_MEMBER
                                    else:
                                        res.wResultCode = GAME_FAIL
                                else:
                                    res.wResultCode = GAME_PARTY_NO_SUCH_A_PARTY

                        else:
                            res.wResultCode = GAME_PARTY_ALREADY_IN_PARTY
                    else:
                        res.wResultCode = GAME_PARTYMATCHING_ANY_MEMBER_IN_DYNAMIC_WORLD
                elif req.byResponse == NTL_INVITATION_RESPONSE_DECLINE:
                    CNtlPacket packet2(len(sGU_PARTY_INVITATION_DECLINED_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_PARTY_INVITATION_DECLINED_NFY
                    wcscpy_s(res2.wszPlayerName, NTL_MAX_SIZE_CHAR_NAME + 1, cPlayer.GetCharName())
                    packet2.SetPacketLen(len(sGU_PARTY_INVITATION_DECLINED_NFY))
                    g_pApp.Send(invitor.GetClientSessionID(), packet2)

                    res.wResultCode = GAME_SUCCESS
                else:  # req->byResponse == NTL_INVITATION_RESPONSE_EXPIRE
                    CNtlPacket packet2(len(sGU_PARTY_INVITATION_EXPIRED_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_PARTY_INVITATION_EXPIRED_NFY
                    wcscpy_s(res2.wszPlayerName, NTL_MAX_SIZE_CHAR_NAME + 1, cPlayer.GetCharName())
                    packet2.SetPacketLen(len(sGU_PARTY_INVITATION_EXPIRED_NFY))
                    g_pApp.Send(invitor.GetClientSessionID(), packet2)

                    res.wResultCode = GAME_SUCCESS
            else:
                res.wResultCode = GAME_PARTY_COULDNT_JOIN_FOR_SOME_REASON
        else:
            res.wResultCode = GAME_PARTYMATCHING_ANY_MEMBER_IN_DYNAMIC_WORLD

    cPlayer.SetIsPartyInvite(False)
    cPlayer.SetPartyInviteID(INVALID_PARTYID)

    packet.SetPacketLen( len(sGU_PARTY_RESPONSE_INVITATION_RES) )
    g_pApp.Send( GetHandle(), packet )
#--------------------------------------------------------------------------------------//
#		Leave Party
#--------------------------------------------------------------------------------------//
def RecvPartyLeaveReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    resultcode = GAME_SUCCESS

    if cPlayer.GetParty():
        if cPlayer.HasEventType(EVENT_TELEPORT_PROPOSAL):
            resultcode = GAME_PARTY_LEAVING_IS_NOT_ALLOWED
        elif cPlayer.GetCurWorld() == None or cPlayer.GetCurWorld().GetRuleType() == GAMERULE_RANKBATTLE:
            resultcode = GAME_TIMEQUEST_CANNOT_LEAVE_IN_PARTY_WHEN_PLAYING_RANKBATTLE
        elif cPlayer.GetTMQ() or cPlayer.GetCCBD():
            resultcode = GAME_FAIL
        else:
            cPlayer.GetParty().LeaveParty(cPlayer)
    else:
        resultcode = GAME_COMMON_YOU_ARE_NOT_IN_A_PARTY

    CNtlPacket packet(len(sGU_PARTY_LEAVE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_LEAVE_RES
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_PARTY_DISBAND_RES))
    g_pApp.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#		UPDATE PARTY LEADER
#--------------------------------------------------------------------------------------//
def RecvChangePartyLeaderReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_PARTY_CHANGE_LEADER_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_CHANGE_LEADER_RES
    res.wResultCode = GAME_SUCCESS
    res.hNewLeader = req.hTargetMember
    packet.SetPacketLen( len(sGU_PARTY_CHANGE_LEADER_RES) )
    g_pApp.Send(GetHandle(), packet )

    if cPlayer.GetParty():
        cPlayer.GetParty().UpdatePartyLeader(req.hTargetMember)
#--------------------------------------------------------------------------------------//
#		KICK PARTY MEMBER
#--------------------------------------------------------------------------------------//
def RecvKickPartyMemberReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    target = g_pObjectManager.GetPC(req.hTargetMember)
    if target:
        if target.GetParty() and cPlayer.GetParty():
            if target.HasEventType(EVENT_TELEPORT_PROPOSAL):
                resultcode = GAME_PARTY_KICKING_OUT_IS_NOT_ALLOWED
            elif cPlayer.GetParty().GetPartyLeaderID() != cPlayer.GetID():
                resultcode = GAME_COMMON_YOU_ARE_NOT_A_PARTY_LEADER
            elif cPlayer.GetRankBattleRoomId() != INVALID_ROOMID and cPlayer.GetRankBattleRoomId() == target.GetRankBattleRoomId():
                resultcode = GAME_TIMEQUEST_CANNOT_LEAVE_IN_PARTY_WHEN_PLAYING_RANKBATTLE
            elif cPlayer.GetTMQ():
                resultcode = GAME_FAIL
        else:
            resultcode = GAME_COMMON_YOU_ARE_NOT_IN_A_PARTY
    else:
        resultcode = GAME_PARTY_NO_SUCH_A_PLAYER_IN_THE_PARTY

    CNtlPacket packet(len(sGU_PARTY_KICK_OUT_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_KICK_OUT_RES
    res.wResultCode = resultcode
    res.hTargetMember = req.hTargetMember
    packet.SetPacketLen( len(sGU_PARTY_KICK_OUT_RES) )
    g_pApp.Send(GetHandle(), packet )

    if resultcode == GAME_SUCCESS:
        cPlayer.GetParty().KickPartyMember(target)
#--------------------------------------------------------------------------------------//
#		SHARE PARTY TARGET
#--------------------------------------------------------------------------------------//
def RecvPartyShareTargetReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_PARTY_SHARETARGET_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_SHARETARGET_RES
    res.wResultCode = GAME_SUCCESS

    if cPlayer.GetParty():
        pChar = g_pObjectManager.GetChar(req.hTarget)
        if pChar and pChar.IsInitialized() and not pChar.IsFainting():
            cPlayer.GetParty().ShareTarget(pChar, req.bySlot)
        else:
            res.wResultCode = GAME_TARGET_NOT_FOUND
    else:
        res.wResultCode = GAME_PARTY_YOU_ARE_NOT_IN_PARTY

    packet.SetPacketLen( len(sGU_PARTY_SHARETARGET_RES) )
    g_pApp.Send(GetHandle(), packet )

#--------------------------------------------------------------------------------------//
#		CHANGE PARTY ITEM LOOTING METHOD
#--------------------------------------------------------------------------------------//
def RecvPartyChangeItemLootMethodReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    wRes = GAME_SUCCESS

    if cPlayer.GetParty() == None:
        wRes = GAME_COMMON_YOU_ARE_NOT_IN_A_PARTY
    elif cPlayer.GetParty().GetPartyLeaderID() != cPlayer.GetID():
        wRes = GAME_COMMON_YOU_ARE_NOT_A_PARTY_LEADER
    elif req.byLootingMethod > NTL_PARTY_ITEM_LOOTING_LAST:
        wRes = GAME_PARTY_UNKNOWN_ITEM_LOOTING_METHOD
    else:
        cPlayer.GetParty().SetItemLootingMethod(req.byLootingMethod)

    CNtlPacket packet(len(sGU_PARTY_CHANGE_ITEM_LOOTING_METHOD_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_CHANGE_ITEM_LOOTING_METHOD_RES
    res.wResultCode = wRes
    res.byNewLootingMethod = req.byLootingMethod
    packet.SetPacketLen(len(sGU_PARTY_CHANGE_ITEM_LOOTING_METHOD_RES))
    g_pApp.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#		CHANGE PARTY ZENI LOOTING METHOD
#--------------------------------------------------------------------------------------//
def RecvPartyChangeZeniLootMethodReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    wRes = GAME_SUCCESS

    if cPlayer.GetParty() == None:
        wRes = GAME_COMMON_YOU_ARE_NOT_IN_A_PARTY
    elif cPlayer.GetParty().GetPartyLeaderID() != cPlayer.GetID():
        wRes = GAME_COMMON_YOU_ARE_NOT_A_PARTY_LEADER
    elif req.byLootingMethod > NTL_PARTY_ZENNY_LOOTING_LAST:
        wRes = GAME_PARTY_UNKNOWN_ZENNY_LOOTING_METHOD
    else:
        cPlayer.GetParty().SetZeniLootingMethod(req.byLootingMethod)

    CNtlPacket packet(len(sGU_PARTY_CHANGE_ZENNY_LOOTING_METHOD_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_CHANGE_ZENNY_LOOTING_METHOD_RES
    res.wResultCode = wRes
    res.byNewLootingMethod = req.byLootingMethod
    packet.SetPacketLen(len(sGU_PARTY_CHANGE_ZENNY_LOOTING_METHOD_RES))
    g_pApp.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#		CHANGE PARTY ITEM RANK LOOTING
#--------------------------------------------------------------------------------------//
def RecvPartyChangeItemLottingankMethodReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    wRes = GAME_SUCCESS

    if cPlayer.GetParty() == None:
        wRes = GAME_COMMON_YOU_ARE_NOT_IN_A_PARTY
    elif cPlayer.GetParty().GetPartyLeaderID() != cPlayer.GetID():
        wRes = GAME_COMMON_YOU_ARE_NOT_A_PARTY_LEADER
    elif req.byRank > ITEM_RANK_LAST:
        wRes = GAME_FAIL
    else:
        cPlayer.GetParty().SetItemLootingMethodRank(req.byRank)

    CNtlPacket packet(len(sGU_PARTY_CHANGE_ITEM_LOOTING_RANK_METHOD_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_CHANGE_ITEM_LOOTING_RANK_METHOD_RES
    res.wResultCode = wRes
    res.byRank = req.byRank
    packet.SetPacketLen(len(sGU_PARTY_CHANGE_ITEM_LOOTING_RANK_METHOD_RES))
    g_pApp.Send(GetHandle(), packet)


def RecvItemDiceReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    wRes = GAME_SUCCESS

    if cPlayer.GetParty() == None:
        wRes = GAME_COMMON_YOU_ARE_NOT_IN_A_PARTY
    elif req.byDice < DBO_ITEM_DICE_DICE or req.byDice > DBO_ITEM_DICE_CANCELED:
        wRes = GAME_ITEM_DICE_FAIL_INVALID_DICE
    elif cPlayer.HasItemDice() == False:
        wRes = GAME_ITEM_DICE_FAIL_NOT_FIND
    else:
        if req.byDice != DBO_ITEM_DICE_CANCELED and cPlayer.GetPlayerItemContainer().CountEmptyInventory() == 0:
            req.byDice = DBO_ITEM_DICE_CANCELED
            wRes = GAME_ITEM_INVEN_FULL

        if req.byDice == DBO_ITEM_DICE_CANCELED:
            cPlayer.GetParty().LeaveDice(cPlayer.GetID())
        else:
            cPlayer.GetParty().RollDice(cPlayer.GetID(), req.byDice)

    CNtlPacket packet(len(sGU_ITEM_DICE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_ITEM_DICE_RES
    res.wResultCode = wRes
    res.byDice = req.byDice
    res.hItemHandle = req.hItemHandle
    packet.SetPacketLen(len(sGU_ITEM_DICE_RES))
    g_pApp.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		INIT PARTY DUNGEON
#--------------------------------------------------------------------------------------//
def RecvInitPartyDungeonReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    wRes = GAME_SUCCESS

    if cPlayer.GetParty() == None:
        wRes = GAME_COMMON_YOU_ARE_NOT_IN_A_PARTY
    elif cPlayer.GetParty().GetPartyLeaderID() != cPlayer.GetID():
        wRes = GAME_COMMON_YOU_ARE_NOT_A_PARTY_LEADER
    else:
        cPlayer.GetParty().InitDungeon()

    CNtlPacket packet(len(sGU_PARTY_DUNGEON_INIT_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_DUNGEON_INIT_RES
    res.wResultCode = wRes
    packet.SetPacketLen(len(sGU_PARTY_DUNGEON_INIT_RES))
    g_pApp.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#		UPDATE PARTY DUNGEON DIFFICULTY
#--------------------------------------------------------------------------------------//
def RecvPartyChangeDiffReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    wRes = GAME_SUCCESS

    if cPlayer.GetParty() == None:
        wRes = GAME_COMMON_YOU_ARE_NOT_IN_A_PARTY
    elif cPlayer.GetParty().GetPartyLeaderID() != cPlayer.GetID():
        wRes = GAME_COMMON_YOU_ARE_NOT_A_PARTY_LEADER
    elif req.eDiff > PARTY_DUNGEON_STATE_LAST:
        wRes = GAME_FAIL
    else:
        cPlayer.GetParty().SetDungeonDiff(req.eDiff)

    CNtlPacket packet(len(sGU_PARTY_DUNGEON_DIFF_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_DUNGEON_DIFF_RES
    res.wResultCode = wRes
    res.eDiff = req.eDiff
    packet.SetPacketLen(len(sGU_PARTY_DUNGEON_DIFF_RES))
    g_pApp.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//

#--------------------------------------------------------------------------------------//
#--------------------------------------------------------------------------------------//
#		START PARTY MATCHING

def RecPartyMatchingRegisterReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    g_pPartyMatching.Register(cPlayer, req.byDifficulty, req.byDungeonType, req.byRegionType, req.hItem, req.rankBattleWorldTblidx)

def RecPartyMatchingJoinReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    g_pPartyMatching.Join(cPlayer, req.partyId, req.byDungeonType, req.byRegionType)

def RecPartyMatchingRoleplayReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()



def RecPartyMatchingUnregisterReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    g_pPartyMatching.Unregister(cPlayer)

def RecPartyMatchingListReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    g_pPartyMatching.LoadPartyMatchingList(cPlayer, req.byPageNumber, req.bySelectDungeonType, req.bySelectRegion)

def RecPartyMatchingInfoReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    g_pPartyMatching.GetPartyInfo(cPlayer, req.partyId, req.byDungeonType, req.byRegionType)

def RecPartyMatchingEnterDungeonReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

def RecPartyMatchingEnterDungeonAgreeNfy(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

#		END PARTY MATCHING
#--------------------------------------------------------------------------------------//
#--------------------------------------------------------------------------------------//

#--------------------------------------------------------------------------------------//


#--------------------------------------------------------------------------------------//
#		Character bind to world
#--------------------------------------------------------------------------------------//
def RecvCharBindReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    wResultCode = GAME_SUCCESS
    pPopoObject = None

    if cPlayer.GetBindObjectTblidx() == req.bindObjectTblidx:
        wResultCode = GAME_COMMON_ALREADY_REGISTERED
    elif cPlayer.GetCurWorld() == None:
        wResultCode = GAME_WORLD_NOT_FOUND
    else:
        pPopoObject = cPlayer.GetCurWorld().FindStaticObjectByIdx(req.bindObjectTblidx)

        if pPopoObject == None:
            wResultCode = GAME_TARGET_NOT_FOUND
        elif not cPlayer.IsInRange(pPopoObject.GetCurLoc(), DBO_DISTANCE_CHECK_TOLERANCE):
            wResultCode = GAME_TARGET_TOO_FAR
        elif BIT_FLAG_TEST(pPopoObject.GetFunc(), eDBO_TRIGGER_OBJECT_FUNC_BIND) == False:
            wResultCode = GAME_TARGET_HAS_NOT_FUNCTION


    app = g_pApp

    CNtlPacket packet(len(sGU_CHAR_BIND_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHAR_BIND_RES
    res.wResultCode = wResultCode
    res.byBindType = DBO_BIND_TYPE_POPO_STONE
    res.bindObjectTblidx = req.bindObjectTblidx
    res.bindWorldId = cPlayer.GetWorldID()
    app.Send(GetHandle(), packet )

    if wResultCode == GAME_SUCCESS:
        sVECTOR3 loc, dir

        loc.x = pPopoObject.GetTbldat().vMax.x
        loc.y = pPopoObject.GetTbldat().vMax.y
        loc.z = pPopoObject.GetTbldat().vMax.z

        dir.x = cPlayer.GetCurDir().x
        dir.y = cPlayer.GetCurDir().y
        dir.z = cPlayer.GetCurDir().z

        CNtlPacket packetQry(len(sGQ_PC_UPDATE_BIND_REQ))
        resQry = packetQry.GetPacketData()
        resQry.wOpCode = GQ_PC_UPDATE_BIND_REQ
        resQry.charId = cPlayer.GetCharID()
        resQry.handle = cPlayer.GetID()
        resQry.byBindType = DBO_BIND_TYPE_POPO_STONE
        resQry.bindObjectTblidx = req.bindObjectTblidx
        resQry.bindWorldId = cPlayer.GetWorldID()
        resQry.vBindDir.x = dir.x
        resQry.vBindDir.y = dir.y
        resQry.vBindDir.z = dir.z
        resQry.vBindLoc.x = loc.x
        resQry.vBindLoc.y = loc.y
        resQry.vBindLoc.z = loc.z
        packetQry.SetPacketLen(len(sGQ_PC_UPDATE_BIND_REQ))
        app.SendTo(app.GetQueryServerSession(), packetQry)

        cPlayer.SetBindLoc(loc)
        cPlayer.SetBindDir(dir)
        cPlayer.SetBindObjectTblidx(req.bindObjectTblidx)
        cPlayer.SetBindWorldID(cPlayer.GetWorldID())
        cPlayer.SetBindType(DBO_BIND_TYPE_POPO_STONE)

#--------------------------------------------------------------------------------------//
#		PORTAL ADD REQUEST
#--------------------------------------------------------------------------------------//
def RecvPortalAddReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_PORTAL_ADD_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PORTAL_ADD_RES
    res.wResultCode = GAME_SUCCESS
    res.hNpcHandle = req.handle

    pNpc = g_pObjectManager.GetNpc(req.handle)
    if pNpc:
        if not cPlayer.IsInRange(pNpc.GetCurLoc(), DBO_DISTANCE_CHECK_TOLERANCE * DBO_DISTANCE_CHECK_TOLERANCE):
            res.wResultCode = GAME_TARGET_TOO_FAR
        elif pNpc.GetTbldat().byJob != NPC_JOB_PORTAL_MAN:
            res.wResultCode = GAME_TARGET_TOO_FAR
        elif cPlayer.HasPortalPoint(pNpc.GetTbldat().contentsTblidx):
            res.wResultCode = GAME_PORTAL_ARLEADY_ADDED
        else:
            pPortalData = g_pTableContainer.GetPortalTable().FindData(pNpc.GetTbldat().contentsTblidx)
            if pPortalData:
                res.PortalID = pPortalData.tblidx

                cPlayer.AddPortalPoint(res.PortalID)

                CNtlPacket packetQry(len(sGQ_PORTAL_ADD_REQ))
                resQry = packetQry.GetPacketData()
                resQry.wOpCode = GQ_PORTAL_ADD_REQ
                resQry.hNpcHandle = req.handle
                resQry.charID = cPlayer.GetCharID()
                resQry.handle = cPlayer.GetID()
                resQry.PortalID = res.PortalID
                packetQry.SetPacketLen(len(sGQ_PORTAL_ADD_REQ))
                app.SendTo(app.GetQueryServerSession(), packetQry)
            else:
                res.wResultCode = GAME_PORTAL_NOT_EXIST
    else:
        res.wResultCode = GAME_TARGET_NOT_FOUND

    packet.SetPacketLen(len(sGU_PORTAL_ADD_RES))
    app.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		TELEPORT USING PORTAL
#--------------------------------------------------------------------------------------//
def RecvPortalReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    pPortalTblData = g_pTableContainer.GetPortalTable().FindData( req.byPoint+1 )
    CNtlVector dir, loc

    CNtlPacket packet(len(sGU_PORTAL_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PORTAL_RES
    res.hNpcHandle = req.handle
    res.wResultCode = GAME_SUCCESS

    if cPlayer.HasPortalPoint(req.byPoint + 1):
        pNpc = g_pObjectManager.GetNpc(req.handle)
        if pNpc and pPortalTblData:
            #check distance
            if not cPlayer.IsInRange(pNpc.GetCurLoc(), DBO_DISTANCE_CHECK_TOLERANCE):
                res.wResultCode = GAME_TARGET_TOO_FAR
            elif pNpc.GetTbldat().byJob != NPC_JOB_PORTAL_MAN:
                res.wResultCode = GAME_TARGET_TOO_FAR
            elif cPlayer.GetZeni() < pPortalTblData.adwPointZenny[pNpc.GetTbldat().contentsTblidx - 1]:
                res.wResultCode = GAME_ZENNY_NOT_ENOUGH
            elif cPlayer.GetDragonballScrambleBallFlag() > 0:
                res.wResultCode = GAME_CAN_NOT_TELEPORT
            else:
                res.vDir = pPortalTblData.vDir
                res.vLoc = pPortalTblData.vLoc
                res.byPoint = pPortalTblData.tblidx
                res.worldID = pPortalTblData.worldId

                dir = pPortalTblData.vDir
                loc = pPortalTblData.vLoc

                cPlayer.UpdateZeni(ZENNY_CHANGE_TYPE_PORTAL_ADD, pPortalTblData.adwPointZenny[pNpc.GetTbldat().contentsTblidx - 1], False, True)
        else:
            res.wResultCode = GAME_TARGET_NOT_FOUND
    else:
        res.wResultCode = GAME_PORTAL_NOT_EXIST

    packet.SetPacketLen(len(sGU_PORTAL_RES))
    g_pApp.Send(GetHandle(), packet)

    if res.wResultCode == GAME_SUCCESS:
        cPlayer.StartTeleport(loc, dir, pPortalTblData.worldId, TELEPORT_TYPE_NPC_PORTAL)

#--------------------------------------------------------------------------------------//
#		TELEPORT
#--------------------------------------------------------------------------------------//
def RecvCharTeleportReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    app = g_pApp


    CNtlPacket packet(len(sGU_CHAR_TELEPORT_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHAR_TELEPORT_RES
    res.bIsToMoveAnotherServer = cPlayer.GetTeleportAnotherServer()
    res.bSyncDirectPlay = cPlayer.GetTeleportSyncDirectPlay()
    res.spawnDirectPlay = cPlayer.GetTeleportDirectPlay()
    res.wResultCode = GAME_SUCCESS

    if cPlayer.GetTeleportWorldID() == INVALID_WORLDID:
        res.wResultCode = GAME_FAIL
    elif cPlayer.GetStateManager().CanCharStateTransition(CHARSTATE_TELEPORTING) == False:  #check if can go into teleport state
        res.wResultCode = GAME_CHAR_IS_WRONG_STATE
    elif cPlayer.GetTeleportAnotherServer():
        if cPlayer.GetTeleportProposalType() != TELEPORT_TYPE_BUDOKAI and cPlayer.GetTeleportProposalType() != TELEPORT_TYPE_MINORMATCH and cPlayer.GetTeleportProposalType() != TELEPORT_TYPE_MAJORMATCH and cPlayer.GetTeleportProposalType() != TELEPORT_TYPE_FINALMATCH and cPlayer.GetTeleportProposalType() != TELEPORT_TYPE_DOJO:
            res.wResultCode = GAME_FAIL
    else:
        pWorld = app.GetGameMain().GetWorldManager().FindWorld(cPlayer.GetTeleportWorldID())
        if pWorld:
            bIsInRange = cPlayer.IsInRange(cPlayer.GetTeleportLoc(), NTL_MAX_RADIUS_OF_VISIBLE_AREA + 50.)
            cPlayer.GetTeleportLoc().CopyTo(res.vNewLoc)
            cPlayer.GetTeleportDir().CopyTo(res.vNewDir)

            #	printf("cPlayer->GetTeleportWorldID() %u, pWorld->GetIdx() %u, %f %f\n", cPlayer->GetTeleportWorldID(), pWorld->GetIdx(), cPlayer->GetCurLoc().x, cPlayer->GetTeleportLoc().x);

            if cPlayer.GetWorldID() != cPlayer.GetTeleportWorldID() or bIsInRange == True:  # if we move different world or not further than 100m then send world info. Otherwise loading screen forever
                pWorld.CopyToInfo(res.sWorldInfo)
        else:
            res.wResultCode = GAME_FAIL

    if res.wResultCode == GAME_SUCCESS:
        #send char state teleporting
        cPlayer.SendCharStateTeleporting()

        if cPlayer.GetCurWorld():
            #if teleport out of TLQ (or SKD) then destroy.
            if cPlayer.GetTeleportWorldID() != cPlayer.GetWorldID() and (cPlayer.GetCurWorld().GetRuleType() == GAMERULE_TLQ or cPlayer.GetCurWorld().GetRuleType() == GAMERULE_SKD):
                cPlayer.GetQuests().GetEventMap().Clear()

                cPlayer.RemAllScript()

                cPlayer.GetQuests().LeaveWorld()

                g_pDungeonManager.DestroyTimeLeapDungeon(cPlayer.GetCharID(), cPlayer.GetTLQ())
                cPlayer.SetTLQ(None)

            #if teleport out of ultimate dungeon
            elif cPlayer.GetTeleportWorldID() != cPlayer.GetWorldID() and cPlayer.GetCurWorld().GetRuleType() == GAMERULE_HUNT:
                cPlayer.GetQuests().GetEventMap().Clear()

                cPlayer.RemAllScript()

                if cPlayer.GetUD():
                    cPlayer.GetUD().LeaveDungeon(cPlayer.GetID())

                cPlayer.SetUD(None)

            #if teleport out of battle dungeon
            elif cPlayer.GetTeleportWorldID() != cPlayer.GetWorldID() and cPlayer.GetCurWorld().GetRuleType() == GAMERULE_CCBATTLEDUNGEON:
                cPlayer.GetQuests().GetEventMap().Clear()

                cPlayer.RemAllScript()

                if cPlayer.GetCCBD():
                    cPlayer.GetCCBD().LeaveDungeon(cPlayer.GetID())

                cPlayer.SetCCBD(None)

                if cPlayer.GetParty():
                    cPlayer.LeaveParty()  #when we leave ccbd then we will be removed from party. ALWAYS.

            #if teleport out of dragon world challenge
            elif cPlayer.GetTeleportWorldID() != cPlayer.GetWorldID() and cPlayer.GetCurWorld().GetRuleType() == GAMERULE_DWC:
                cPlayer.GetQuests().GetEventMap().Clear()

                cPlayer.RemAllScript()
                cPlayer.GetQuests().ResetQuestRange(DWC_SYSTEM_QUEST_MIN, DWC_SYSTEM_QUEST_MAX)

                if cPlayer.GetDWC():
                    cPlayer.GetDWC().LeaveDungeon(cPlayer)

                cPlayer.SetDWC(None)

            #if teleport out of rank battle
            elif cPlayer.GetTeleportWorldID() != cPlayer.GetWorldID() and cPlayer.GetCurWorld().GetRuleType() == GAMERULE_RANKBATTLE:
                g_pRankbattleManager.LeaveBattle(cPlayer)

            #if teleport out of time machine dungeon
            elif cPlayer.GetTeleportWorldID() != cPlayer.GetWorldID() and (cPlayer.GetCurWorld().GetRuleType() == GAMERULE_TIMEQUEST or cPlayer.GetCurWorld().GetRuleType() == GAMERULE_TUTORIAL):
                cPlayer.GetQuests().GetEventMap().Clear()

                cPlayer.RemAllScript()
                cPlayer.GetQuests().LeaveWorld(False, True)  #remove all active quests

                if cPlayer.GetTMQ():
                    cPlayer.GetTMQ().RemoveMember(cPlayer.GetID())

                cPlayer.SetTMQ(None)
    #printf("res->wResultCode %u, new loc %f %f %f \n", res->wResultCode, res->vNewLoc.x, res->vNewLoc.y, res->vNewLoc.z);

    packet.SetPacketLen(len(sGU_CHAR_TELEPORT_RES))
    app.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		ATTACK BEGIN
#--------------------------------------------------------------------------------------//
def RecvAttackBegin(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    #byType 0 = player / 1 = pet

    if req.byType == 0:
        hTarget = cPlayer.GetTargetHandle()

        if hTarget == cPlayer.GetID():
            return

        victim = g_pObjectManager.GetChar(hTarget)
        if victim == None or victim.IsInitialized() == False:
            return

        if cPlayer.GetCurWorld() == None:
            return

        byWorldRuleType = cPlayer.GetCurWorld().GetTbldat().byWorldRuleType

        if byWorldRuleType == GAMERULE_RANKBATTLE:
            if cPlayer.GetRankBattleData().eState != RANKBATTLE_MEMBER_STATE_ATTACKABLE:
                return
        elif byWorldRuleType == GAMERULE_MINORMATCH or byWorldRuleType == GAMERULE_MAJORMATCH or byWorldRuleType == GAMERULE_FINALMATCH:
            if cPlayer.GetBudokaiPcState() != MATCH_MEMBER_STATE_NORMAL:
                return

        if cPlayer.GetCurrentPetId() != INVALID_HOBJECT:
            if CSummonPet* pPet = cPlayer.GetSummonPet():
                if pPet.GetToggleAttack():
                    pPet.SetAttackTarget(victim.GetID())

        if cPlayer.IsKnockedDown():
            return

        cPlayer.SetAttackTarget(victim.GetID())
        cPlayer.ChangeAttackProgress(True)
    elif req.byType == 1:
        ERR_LOG(LOG_USER,"An error is occured in RecvAttackBegin: req->byType == 1")
#--------------------------------------------------------------------------------------//
#		ATTACK END
#---------------------------------------------------------------------------------------//
def RecvAttackEnd(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    if req.byType == 0:
        cPlayer.ChangeAttackProgress(False)
        cPlayer.SetAttackTarget(INVALID_HOBJECT)
    elif req.byType == 1:
        ERR_LOG(LOG_USER,"An error is occured in RecvAttackEnd: req->byType == 1")



def RecvCharSkillReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()
    resultcode = GAME_SUCCESS
    app = g_pApp

    #printf("byAvatarType:%u, ahApplyTarget:%u, byApplyTargetCount:%u, byAvatarType:%u, byRpBonusType:%u, bySlotIndex:%u, hTarget:%u\n", req->byAvatarType, req->ahApplyTarget[0], req->byApplyTargetCount, req->byAvatarType, req->byRpBonusType, req->bySlotIndex, req->hTarget);

    vLoc: "CNtlVector" = None
    NtlLocationDecompress(req.vCurLoc, vLoc.x, vLoc.y, vLoc.z)

    fMovedDistance = NtlGetDistance(cPlayer.GetCurLoc(), vLoc)  # get distance from server and client
    if fMovedDistance > DBO_DISTANCE_CHECK_TOLERANCE * 2:
        ERR_LOG(LOG_HACK, "Player: %u seems to be speed hacking. Distance: %f CurLoc: %f, %f, %f NewLoc: %f %f %f", cPlayer.GetCharID(), fMovedDistance, cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().y, cPlayer.GetCurLoc().z, vLoc.x, vLoc.y, vLoc.z)

        # refuse the skill instead of disconnecting (as dbo-tw): client and server positions can drift apart after a rejected jump or dash
        CNtlPacket packet(len(sGU_CHAR_SKILL_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_CHAR_SKILL_RES
        res.wResultCode = GAME_SKILL_CANT_USE_FOR_SOME_REASON
        packet.SetPacketLen(len(sGU_CHAR_SKILL_RES))
        g_pApp.Send(GetHandle(), packet)
        return

    sDir: "sVECTOR3" = None
    NtlDirectionDecompress(req.vCurDir, sDir.x, sDir.y, sDir.z)
    cPlayer.SetCurDir(sDir)

    pSkillManager = cPlayer.GetSkillManager()
    if pSkillManager:
        pSkill = pSkillManager.GetSkillWithSkillIndex(req.bySlotIndex)
        if pSkill:
            if pSkill.GetOriginalTableData().byRequire_Epuip_Slot_Type != INVALID_BYTE:  #check if has required item
                pRequireItem = cPlayer.GetPlayerItemContainer().GetItem(CONTAINER_TYPE_EQUIP, pSkill.GetOriginalTableData().byRequire_Epuip_Slot_Type)
                if pRequireItem == None or pRequireItem.GetTbldat().byItem_Type != pSkill.GetOriginalTableData().byRequire_Item_Type:
                    resultcode = GAME_SKILL_NO_REQUIRED_ITEM

            if cPlayer.GetCurWorld():
                #check ep
                if pSkill.GetOriginalTableData().wRequire_EP > 0:
                    fRequireEP = pSkill.GetOriginalTableData().wRequire_EP

                    if cPlayer.GetCharAtt().GetRequiredEpChangePercent() != 0.0:
                        fRequireEP += fRequireEP * cPlayer.GetCharAtt().GetRequiredEpChangePercent() / 100.0

                    if req.byRpBonusType == DBO_RP_BONUS_TYPE_EP_MINUS:
                        fRequireEP -= fRequireEP * pSkill.GetOriginalTableData().afRpEffectValue[DBO_RP_BONUS_SLOT_EP_MINUS] / 100.0

                    if fRequireEP > 1.0:
                        if fRequireEP > cPlayer.GetCurEP():
                            resultcode = GAME_SKILL_NOT_ENOUGH_EP

                #check LP
                if pSkill.GetOriginalTableData().dwRequire_LP > 0:
                    if pSkill.GetOriginalTableData().dwRequire_LP > cPlayer.GetCurLP():
                        resultcode = GAME_SKILL_NOT_ENOUGH_LP

                if resultcode == GAME_SUCCESS:
                    byWorldRuleType = cPlayer.GetCurWorld().GetTbldat().byWorldRuleType

                    if byWorldRuleType == GAMERULE_RANKBATTLE:
                        if cPlayer.GetRankBattleData().eState != RANKBATTLE_MEMBER_STATE_ATTACKABLE:
                            resultcode = GAME_SKILL_CANT_CAST_NOW
                    elif byWorldRuleType == GAMERULE_MINORMATCH or byWorldRuleType == GAMERULE_MAJORMATCH or byWorldRuleType == GAMERULE_FINALMATCH:
                        if cPlayer.GetBudokaiPcState() != MATCH_MEMBER_STATE_NORMAL:
                            resultcode = GAME_SKILL_CANT_CAST_NOW

                    bIsHarmful = Dbo_IsHarmfulEffectType(pSkill.GetOriginalTableData().bySkill_Active_Type) and pSkill.GetOriginalTableData().byApply_Target != DBO_SKILL_APPLY_TARGET_PARTY

                    if bIsHarmful and cPlayer.IsPvpZone() == False and cPlayer.GetPcIsFreeBattle() == False and cPlayer.GetCurWorld().GetTbldat().bDynamic == False and GetNaviEngine().IsBasicAttributeSet(cPlayer.GetCurWorld().GetNaviInstanceHandle(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().z, DBO_WORLD_ATTR_BASIC_FORBID_PC_BATTLE):
                        resultcode = GAME_SKILL_INVALID_TARGET_APPOINTED
                    elif pSkill.GetOriginalTableData().bySkill_Class == NTL_SKILL_CLASS_PASSIVE:  #do this check here and not inside skill class because we can use counter-attack(passive)
                        resultcode = GAME_SKILL_NOT_ACTIVE_TYPE
                    elif req.byRpBonusType != DBO_RP_BONUS_TYPE_INVALID:  #check RP
                        resultcode = GAME_SKILL_CANT_USE_THAT_RP_BONUS_IN_SKILL

                        for i in range(0, DBO_MAX_RP_BONUS_COUNT_PER_SKILL):
                            if pSkill.GetOriginalTableData().abyRpEffect[i] == req.byRpBonusType:
                                resultcode = GAME_SUCCESS
                                break
            else:
                resultcode = GAME_SKILL_CANT_CAST_NOW


            if resultcode == GAME_SUCCESS:
                #RP Ball Shit
                byRpBonusType = (req.byRpBonusType != DBO_RP_BONUS_TYPE_INVALID and cPlayer.GetCurRPBall() > 0) ? req.byRpBonusType : DBO_RP_BONUS_TYPE_INVALID

                sFinalSubjectLoc: "CNtlVector" = None
                NtlLocationDecompress(req.vFinalSubjectLoc, sFinalSubjectLoc.x, sFinalSubjectLoc.y, sFinalSubjectLoc.z)

                sFinalLoc: "CNtlVector" = None
                NtlLocationDecompress(req.vFinalLoc, sFinalLoc.x, sFinalLoc.y, sFinalLoc.z)

                byTargetCount = req.byApplyTargetCount

                if byTargetCount > pSkill.GetOriginalTableData().byApply_Target_Max:
                    byTargetCount = pSkill.GetOriginalTableData().byApply_Target_Max

                #	NTL_PRINT(PRINT_APP,"StartSkill: %f %f %f | %f %f %f | %f %f %f | %u\n", vLoc.x, vLoc.y, vLoc.z, sFinalSubjectLoc.x, sFinalSubjectLoc.y, sFinalSubjectLoc.z, cPlayer->GetCurLoc().x, cPlayer->GetCurLoc().y, cPlayer->GetCurLoc().z, cPlayer->GetCharStateID());
                pSkill.UseSkill(byRpBonusType, req.hTarget, sFinalSubjectLoc, sFinalLoc, byTargetCount, req.ahApplyTarget, resultcode)
        else:
            resultcode = GAME_SKILL_YOU_DONT_HAVE_THE_SKILL
    else:
        resultcode = GAME_SKILL_YOU_DONT_HAVE_THE_SKILL

    CNtlPacket packet(len(sGU_CHAR_SKILL_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHAR_SKILL_RES
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_CHAR_SKILL_RES))
    g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		Char learn skill
#--------------------------------------------------------------------------------------//
def RecvLearnSkillReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if not cPlayer or not cPlayer.IsInitialized():
        return

    CNtlPacket packet(len(sGU_SKILL_LEARN_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_SKILL_LEARN_RES

    if cPlayer.GetSkillManager():
        cPlayer.GetSkillManager().LearnSkill(req.skillTblidx, res.wResultCode)
    else:
        res.wResultCode = GAME_FAIL

    packet.SetPacketLen( len(sGU_SKILL_LEARN_RES) )
    g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		Char learn skill by item
#--------------------------------------------------------------------------------------//
def RecvLearnSkillByItemReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if not cPlayer or not cPlayer.IsInitialized():
        return

    wResultcode = GAME_SUCCESS
    item = None

    if IsInvenContainer(req.byRequiredItemPlace):
        item = cPlayer.GetPlayerItemContainer().GetItem(req.byRequiredItemPlace, req.byRequiredItemPos)
        if item and item.GetCount() > 0:
            itemTbl = item.GetTbldat()

            if item.IsLocked():
                wResultcode = GAME_ITEM_IS_LOCK
            elif cPlayer.GetLevel() < itemTbl.byNeed_Min_Level:
                wResultcode = GAME_ITEM_TOO_LOW_LEVEL_TO_USE_ITEM
            elif cPlayer.GetLevel() > itemTbl.byNeed_Max_Level:
                wResultcode = GAME_ITEM_TOO_HIGH_LEVEL_TO_USE_ITEM
            else:
                useitem = g_pTableContainer.GetUseItemTable().FindData(itemTbl.Use_Item_Tblidx)
                if useitem:
                    cPlayer.GetSkillManager().LearnSkill(useitem.aSystem_Effect_Value[0], wResultcode, False)
                else:
                    wResultcode = GAME_FAIL
                    ERR_LOG(LOG_SYSTEM, "COULD NOT FIND %u IN USE_ITEM_TABLE", itemTbl.Use_Item_Tblidx)
        else:
            wResultcode = GAME_ITEM_NOT_FOUND
    else:
        wResultcode = GAME_FAIL

    CNtlPacket packet(len(sGU_SKILL_LEARN_BY_ITEM_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_SKILL_LEARN_BY_ITEM_RES
    res.wResultCode = wResultcode
    packet.SetPacketLen(len(sGU_SKILL_LEARN_BY_ITEM_RES))
    g_pApp.Send(GetHandle(), packet)

    if wResultcode == GAME_SUCCESS:
        item.SetCount(item.GetCount() - 1, False, True)

#--------------------------------------------------------------------------------------//
#		Char learn HTB skill
#--------------------------------------------------------------------------------------//
def RecvHTBLearnReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()
    resultcode = GAME_FAIL
    #sHTB_SET_TBLDAT *pHTBSetTblData = (sHTB_SET_TBLDAT*)g_pTableContainer->GetHTBSetTable()->FindData(req->skillId);

    #///////////////
    #//TO-DO: CHECK IF HTB ALREADY LEARNED ETC
    #///////////////

    CNtlPacket packetHTB(len(sGU_HTB_LEARN_RES))
    res = packetHTB.GetPacketData()
    res.wOpCode = GU_HTB_LEARN_RES
    res.skillId = req.skillId
    res.bySkillSlot = INVALID_BYTE
    res.wResultCode = resultcode
    packetHTB.SetPacketLen(len(sGU_HTB_LEARN_RES))
    g_pApp.Send(GetHandle(), packetHTB)

#--------------------------------------------------------------------------------------//
#		MOVE ITEM
#--------------------------------------------------------------------------------------//
def RecvItemMoveReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    item_move_res = GAME_SUCCESS
    req = pPacket.GetPacketData()

    CNtlPacket pQry(len(sGQ_ITEM_MOVE_REQ))
    rQry = pQry.GetPacketData()
    rQry.wOpCode = GQ_ITEM_MOVE_REQ
    rQry.handle = cPlayer.GetID()
    rQry.charId = cPlayer.GetCharID()
    rQry.bySrcPlace = req.bySrcPlace
    rQry.bySrcPos = req.bySrcPos
    rQry.byDstPlace = req.byDestPlace
    rQry.byDstPos = req.byDestPos

    if cPlayer.GetPlayerItemContainer().IsInventoryReserved(req.bySrcPlace, req.bySrcPos) or cPlayer.GetPlayerItemContainer().IsInventoryReserved(req.byDestPlace, req.byDestPos):
        item_move_res = GAME_FAIL
        raise GotoError('END')  # python does not do goto. we are sorry.

    CItem* src_item; src_item = cPlayer.GetPlayerItemContainer().GetItem(req.bySrcPlace, req.bySrcPos)
    if src_item:
        dest_item = cPlayer.GetPlayerItemContainer().GetItem(req.byDestPlace, req.byDestPos)

        pItemDataSrc = src_item.GetTbldat()
        if pItemDataSrc:
            if src_item.GetCount() < 1 or src_item.GetCount() > pItemDataSrc.byMax_Stack:
                item_move_res = GAME_FAIL
                raise GotoError('END')  # python does not do goto. we are sorry.
        if dest_item:
            pItemDataDest = dest_item.GetTbldat()
            if dest_item.GetCount() < 1 or dest_item.GetCount() > pItemDataDest.byMax_Stack:
                item_move_res = GAME_FAIL
                raise GotoError('END')  # python does not do goto. we are sorry.

        if src_item.IsLocked(False):  #only check if not equiped
            item_move_res = GAME_ITEM_IS_LOCK
            raise GotoError('END')  # python does not do goto. we are sorry.

        if dest_item and (dest_item.IsLocked(False) or dest_item.GetOwner() == None):
            item_move_res = GAME_ITEM_IS_LOCK
            raise GotoError('END')  # python does not do goto. we are sorry.

        if req.bySrcPlace == CONTAINER_TYPE_BAGSLOT:  #switch bag from bag slot
            if req.bySrcPos == BAGSLOT_POSITION_BAGSLOT_POSITION_0:  #DONT ALLOW TO MOVE THE FIRST BAG SLOT.
                item_move_res = GAME_ITEM_IS_LOCK
                raise GotoError('END')  # python does not do goto. we are sorry.

            if not cPlayer.GetPlayerItemContainer().IsBagEmpty(req.bySrcPos):  #check if bag is empty
                item_move_res = GAME_ITEM_IS_LOCK
                raise GotoError('END')  # python does not do goto. we are sorry.

        if req.byDestPlace == CONTAINER_TYPE_BAGSLOT:  #move bag to bag slot
            if not src_item.IsBag():  #check if item is bag
                item_move_res = GAME_ITEM_NOT_GO_THERE
                raise GotoError('END')  # python does not do goto. we are sorry.
            elif dest_item and dest_item.IsBag():  #check if dest item exist and if its a bag
                if not cPlayer.GetPlayerItemContainer().IsBagEmpty(req.byDestPos):  #check if dest bag is empty
                    item_move_res = GAME_FAIL
                    raise GotoError('END')  # python does not do goto. we are sorry.


        #check if can move into dest inventory
        if IsInvenContainer(req.byDestPlace):
            pBagItem = cPlayer.GetPlayerItemContainer().GetActiveBag(req.byDestPlace - 1)
            if pBagItem:
                if req.byDestPos >= pBagItem.GetBagSize():
                    item_move_res = GAME_ITEM_POSITION_FAIL
                    raise GotoError('END')  # python does not do goto. we are sorry.

                if pBagItem.IsExpired():
                    item_move_res = GAME_FAIL
                    raise GotoError('END')  # python does not do goto. we are sorry.
            else:
                item_move_res = GAME_ITEM_POSITION_FAIL
                raise GotoError('END')  # python does not do goto. we are sorry.


        if req.byDestPlace == CONTAINER_TYPE_EQUIP:
            if cPlayer.GetLevel() < pItemDataSrc.byNeed_Min_Level:  #check level
                item_move_res = GAME_ITEM_NEED_MORE_LEVEL
            elif cPlayer.GetLevel() > pItemDataSrc.byNeed_Max_Level:
                item_move_res = GAME_ITEM_TOO_HIGH_LEVEL_TO_USE_ITEM

            elif Dbo_CheckClass(cPlayer.GetClass(), pItemDataSrc.dwNeed_Class_Bit_Flag) == False:  #check class
                item_move_res = GAME_ITEM_CLASS_FAIL

            elif BIT_FLAG_TEST( MAKE_BIT_FLAG(cPlayer.GetGender()), pItemDataSrc.dwNeed_Gender_Bit_Flag ) == False:  #check gender
                item_move_res = GAME_ITEM_GENDER_DOESNT_MATCH

            elif pItemDataSrc.byRace_Special != cPlayer.GetRace() and pItemDataSrc.byRace_Special != INVALID_BYTE:  #check race
                item_move_res = GAME_CHAR_RACE_FAIL

            elif BIT_FLAG_TEST(MAKE_BIT_FLAG(req.byDestPos), pItemDataSrc.dwEquip_Slot_Type_Bit_Flag) == False:  #check if item can go to that position
                item_move_res = GAME_ITEM_POSITION_FAIL

            elif src_item.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_SEAL:
                item_move_res = GAME_FAIL

            elif dest_item and dest_item.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_SEAL:
                item_move_res = GAME_FAIL

            if item_move_res == GAME_SUCCESS:
                cPlayer.EquipItem(src_item, req.byDestPos)

                if src_item.GetRestrictState() == 0 and src_item.GetTbldat().byRestrictType > 0:  #check if must restrict item
                    rQry.bRestrictUpdate = True

                    if src_item.GetTbldat().byRestrictType == ITEM_RESTRICT_TYPE_EQUIP:
                        rQry.bySrcRestrictState = ITEM_RESTRICT_STATE_TYPE_LIMIT
                    else:
                        rQry.bySrcRestrictState = GetDefaultRestrictState(src_item.GetTbldat().byRestrictType, src_item.GetTbldat().byItem_Type, True)

                    src_item.SetRestrictState(rQry.bySrcRestrictState)

                    CNtlPacket packetItemUpdate(len(sGU_ITEM_UPDATE))
                    resIU = packetItemUpdate.GetPacketData()
                    resIU.wOpCode = GU_ITEM_UPDATE
                    resIU.handle = src_item.GetID()
                    resIU.sItemData = src_item.GetItemData()
                    packetItemUpdate.SetPacketLen(len(sGU_ITEM_UPDATE))
                    app.Send(GetHandle(), packetItemUpdate)
        elif req.bySrcPlace == CONTAINER_TYPE_EQUIP:  #unequip
            if req.bySrcPos == EQUIP_SLOT_TYPE_HAND:
                cPlayer.GetCharAtt().SetBattleAttributeOffence(BATTLE_ATTRIBUTE_NONE)
            elif req.bySrcPos == EQUIP_SLOT_TYPE_JACKET:

                cPlayer.GetCharAtt().SetBattleAttributeDefence(BATTLE_ATTRIBUTE_NONE)

            if dest_item == None:
                if cPlayer.UnequipItem(src_item) == False:
                    item_move_res = GAME_FAIL
            else:
                item_move_res = GAME_ITEM_INVEN_FULL

        # Update item in map and database if move success
        if item_move_res == GAME_SUCCESS:
            src_item.SetLocked(True)

            rQry.srcItemId = src_item.GetItemID()
            rQry.hSrcItem = src_item.GetID()

            if dest_item:
                dest_item.SetLocked(True)

                rQry.dstItemId = dest_item.GetItemID()
                rQry.hDstItem = dest_item.GetID()


                if req.byDestPlace == CONTAINER_TYPE_EQUIP:
                    dest_item.SetEquipped(False)
            else:
                rQry.dstItemId = INVALID_ITEMID
                rQry.hDstItem = INVALID_HOBJECT

                #reseve dest place/pos to avoid item getting there while moving. Only need to do this when moving to a free slot
                cPlayer.GetPlayerItemContainer().AddReservedInventory(req.byDestPlace, req.byDestPos)

            pQry.SetPacketLen(len(sGQ_ITEM_MOVE_REQ))
            app.SendTo(app.GetQueryServerSession(), pQry)

            return

    else:
        item_move_res = GAME_ITEM_NOT_FOUND


    END:
        pass  # TODO(snake): port the rest of this
    CNtlPacket packet(len(sGU_ITEM_MOVE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_ITEM_MOVE_RES
    res.bySrcPlace = req.bySrcPlace
    res.bySrcPos = req.bySrcPos
    res.byDestPlace = req.byDestPlace
    res.byDestPos = req.byDestPos
    res.wResultCode = item_move_res
    app.Send( GetHandle() , packet )
#--------------------------------------------------------------------------------------//
#		DELETE ITEM
#--------------------------------------------------------------------------------------//
def RecvItemDeleteReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()
    resultcode = GAME_SUCCESS

    if IsInvenContainer(req.bySrcPlace):
        pItem = cPlayer.GetPlayerItemContainer().GetItem(req.bySrcPlace, req.bySrcPos)
        if pItem == None:
            resultcode = GAME_ITEM_NOT_FOUND
        elif pItem.GetTblidx() >= DBO_BATTLE_DRAGONBALL_FIRST_TBLIDX and pItem.GetTblidx() <= DBO_BATTLE_DRAGONBALL_LAST_TBLIDX:
            # dragonball scramble: a discarded ball goes back to the ground. Balls left over from a finished scramble are simply deleted.
            if g_pDragonballScramble.ThrowBall(cPlayer, pItem) == False:
                if pItem.IsLocked():
                    resultcode = GAME_ITEM_CANNOT_DELETE
                else:
                    pItem.SetCount(0, False, True)
        elif not pItem.CanDelete():
            resultcode = GAME_ITEM_CANNOT_DELETE
        elif IsBagContainer(req.bySrcPlace) and cPlayer.GetPlayerItemContainer().IsBagEmpty(req.bySrcPos) == False:
            resultcode = GAME_ITEM_CANNOT_DELETE
        else:
            pItem.SetCount(0, False, True)
    else:
        resultcode = GAME_FAIL

    CNtlPacket packet(len(sGU_ITEM_DELETE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_ITEM_DELETE_RES
    res.wResultCode = resultcode
    res.byPlace = req.bySrcPlace
    res.byPos = req.bySrcPos
    packet.SetPacketLen( len(sGU_ITEM_DELETE_RES) )
    g_pApp.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#		STACK ITEM
#--------------------------------------------------------------------------------------//
def RecvItemStackReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()
    resultcode = GAME_SUCCESS

    CNtlPacket packet(len(sGQ_ITEM_MOVE_STACK_REQ))
    res = packet.GetPacketData()
    res.wOpCode = GQ_ITEM_MOVE_STACK_REQ
    res.handle = cPlayer.GetID()
    res.charId = cPlayer.GetCharID()
    res.bySrcPlace = req.bySrcPlace
    res.bySrcPos = req.bySrcPos
    res.byDstPlace = req.byDestPlace
    res.byDstPos = req.byDestPos

    if res.bySrcPlace == res.byDstPlace and res.bySrcPos == res.byDstPos:
        resultcode = GAME_FAIL
        raise GotoError('END')  # python does not do goto. we are sorry.

    if cPlayer.GetPlayerItemContainer().IsInventoryReserved(req.bySrcPlace, req.bySrcPos) or cPlayer.GetPlayerItemContainer().IsInventoryReserved(req.byDestPlace, req.byDestPos):
        resultcode = GAME_FAIL
        raise GotoError('END')  # python does not do goto. we are sorry.

    CItem* pSrcItem; pSrcItem = cPlayer.GetPlayerItemContainer().GetItem(req.bySrcPlace, req.bySrcPos)
    CItem* pDestItem; pDestItem = cPlayer.GetPlayerItemContainer().GetItem(req.byDestPlace, req.byDestPos)

    if pSrcItem == None or pSrcItem.GetCount() == 0:
        resultcode = GAME_ITEM_NOT_FOUND
        raise GotoError('END')  # python does not do goto. we are sorry.

    if pSrcItem.IsLocked() or pSrcItem.GetOwner() == None:
        resultcode = GAME_ITEM_IS_LOCK
        raise GotoError('END')  # python does not do goto. we are sorry.

    if not IsInvenContainer(req.bySrcPlace) or not IsInvenContainer(req.byDestPlace):  #only allow to stack items inside inventory with this packet
        resultcode = GAME_ITEM_STACK_FAIL
        raise GotoError('END')  # python does not do goto. we are sorry.

    if pDestItem == None:  #UNSTACK ITEM
        if pSrcItem.GetTbldat().byMax_Stack == 1 or req.byStackCount == 0 or req.byStackCount < 0 or req.byStackCount > pSrcItem.GetTbldat().byMax_Stack:  #is the item even stack-able?
            resultcode = GAME_ITEM_STACK_FAIL
        elif pSrcItem.GetCount() <= req.byStackCount:  #check if has enough stack
            resultcode = GAME_ITEM_STACK_FAIL
        else:
            pSrcItem.SetLocked(True)

            #reseve dest place/pos to avoid item getting there while moving. Only need to do this when moving to a free slot
            cPlayer.GetPlayerItemContainer().AddReservedInventory(req.byDestPlace, req.byDestPos)

            res.srcItemId = pSrcItem.GetItemID()
            res.dstItemId = INVALID_ITEMID
            res.hSrcItem = pSrcItem.GetID()
            res.hDstItem = INVALID_HOBJECT
            res.byStackCount1 = UnsignedSafeDecrease<BYTE>(pSrcItem.GetCount(), req.byStackCount)
            res.byStackCount2 = req.byStackCount
    else:  # STACK ITEM
        if pDestItem.IsLocked():
            resultcode = GAME_ITEM_IS_LOCK
        elif pSrcItem.GetTblidx() != pDestItem.GetTblidx():  #is source and dest item even same?
            resultcode = GAME_ITEM_NOT_SAME
        elif pSrcItem.GetTbldat().byMax_Stack == 1 or pDestItem.GetTbldat().byMax_Stack == 1:  #is item stack-able
            resultcode = GAME_ITEM_STACK_FAIL
        elif pSrcItem.GetCount() < req.byStackCount or pSrcItem.GetTbldat().byMax_Stack == 1 or req.byStackCount == 0 or req.byStackCount < 0 or req.byStackCount > pSrcItem.GetTbldat().byMax_Stack:  #check: has less than required items? is item possible to stack? is the stack request == 0
            resultcode = GAME_ITEM_STACK_FAIL
        elif pDestItem.GetCount() == 0 or pDestItem.GetCount() == pDestItem.GetTbldat().byMax_Stack:  #check if dest item already max stack
            resultcode = GAME_ITEM_STACK_FULL
        elif pDestItem.GetRestrictState() != pSrcItem.GetRestrictState():
            resultcode = GAME_ITEM_STACK_FAIL
        else:
            stackCount1 = pSrcItem.GetCount() - req.byStackCount
            stackCount2 = req.byStackCount + pDestItem.GetCount()

            if stackCount2 > pSrcItem.GetTbldat().byMax_Stack:
                stackCount1 = stackCount2 - pSrcItem.GetTbldat().byMax_Stack
                stackCount2 = pSrcItem.GetTbldat().byMax_Stack

            pSrcItem.SetLocked(True)
            pDestItem.SetLocked(True)

            res.srcItemId = pSrcItem.GetItemID()
            res.dstItemId = pDestItem.GetItemID()
            res.hSrcItem = pSrcItem.GetID()
            res.hDstItem = pDestItem.GetID()
            res.byStackCount1 = stackCount1
            res.byStackCount2 = stackCount2

    if resultcode == GAME_SUCCESS:
        packet.SetPacketLen(len(sGQ_ITEM_MOVE_STACK_REQ))
        g_pApp.SendTo(app.GetQueryServerSession(), packet)
    else:
        END:
            pass  # TODO(snake): port the rest of this
        CNtlPacket packetEnd(len(sGU_ITEM_MOVE_STACK_RES))
        resEnd = packetEnd.GetPacketData()
        resEnd.wOpCode = GU_ITEM_MOVE_STACK_RES
        resEnd.wResultCode = resultcode
        packetEnd.SetPacketLen(len(sGU_ITEM_MOVE_STACK_RES))
        g_pApp.Send(GetHandle(), packetEnd)

def RecvShopStartReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    wResultCode = GAME_FAIL

    if req.byType >= NPC_SHOP_TYPE_COUNT:  # check shop type
        wResultCode = GAME_FAIL
    elif cPlayer.GetNpcShopHandle() != INVALID_HOBJECT:  # check if already viewing npc shop
        wResultCode = GAME_FAIL
    elif cPlayer.IsTrading() or cPlayer.HasPrivateShop():
        wResultCode = GAME_FAIL
    else:
        pNPC = g_pObjectManager.GetNpc(req.handle)
        if pNPC:
            if not cPlayer.IsInRange(pNPC, DBO_DISTANCE_CHECK_TOLERANCE):
                wResultCode = GAME_TARGET_TOO_FAR
            else:
                pTableData = pNPC.GetTbldat()

                match req.byType:
                    case NPC_SHOP_TYPE_DEFAULT:
                        if pTableData.dwFunc_Bit_Flag & NPC_FUNC_FLAG_MERCHANT or pTableData.dwFunc_Bit_Flag & NPC_FUNC_FLAG_DOJO_MERCHANT:
                            # The First Prize Merchant has the NPC_FUNC_FLAG_MERCHANT and NPC_FUNC_FLAG_BUDOHSI_MERCHANT flags
                            if pTableData.byJob != NPC_JOB_BUDOHSI_MERCHANT and pTableData.byJob != NPC_JOB_BUDOHSI_MERCHANT2 and pTableData.byJob != NPC_JOB_BUDOHSI_MERCHANT3:
                                wResultCode = GAME_SUCCESS
                            else:
                                wResultCode = GAME_TARGET_HAS_DIFFERENT_JOB
                        else:
                            wResultCode = GAME_TARGET_HAS_NOT_FUNCTION
                    break

                    case NPC_SHOP_TYPE_EXCHANGE:
                        if pTableData.dwFunc_Bit_Flag & NPC_FUNC_FLAG_ITEM_EXCHANGE:
                            wResultCode = GAME_SUCCESS
                        else:
                            wResultCode = GAME_TARGET_HAS_NOT_FUNCTION
                    break

                    case _:
                        break

                # check if all good
                if wResultCode == GAME_SUCCESS:
                    cPlayer.SetNpcShopData(req.handle, req.byType)
        else:
            wResultCode = GAME_TARGET_NOT_FOUND

    CNtlPacket packet(len(sGU_SHOP_START_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_SHOP_START_RES
    res.wResultCode = wResultCode
    res.handle = req.handle
    res.byType = req.byType
    g_pApp.Send(GetHandle(), packet )

def RecvShopBuyReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    app = g_pApp

    buy_item_result = GAME_SUCCESS
    price = 0

    if req.byBuyCount == 0 or req.byBuyCount > NTL_MAX_BUY_SHOPPING_CART:
        buy_item_result = GAME_FAIL
    elif cPlayer.GetNpcShopHandle() != req.handle:  # check if viewing the same NPC
        buy_item_result = GAME_FAIL
    elif cPlayer.IsTrading() or cPlayer.HasPrivateShop():  # check if trading or selling in private shop
        buy_item_result = GAME_FAIL
    elif cPlayer.GetNpcShopType() != NPC_SHOP_TYPE_DEFAULT:  # check if same type
        buy_item_result = GAME_FAIL
    else:
        NPC = g_pObjectManager.GetNpc(req.handle)
        if NPC == None:
            buy_item_result = GAME_TARGET_NOT_FOUND
        elif not cPlayer.IsInRange(NPC, DBO_DISTANCE_CHECK_TOLERANCE):
            buy_item_result = GAME_TARGET_TOO_FAR
        else:
            pTableData = NPC.GetTbldat()

            if BIT_FLAG_TEST(pTableData.dwFunc_Bit_Flag, NPC_FUNC_FLAG_MERCHANT) == False and BIT_FLAG_TEST(pTableData.dwFunc_Bit_Flag, NPC_FUNC_FLAG_DOJO_MERCHANT) == False:
                buy_item_result = GAME_TARGET_HAS_NOT_FUNCTION
            elif pTableData.byJob == NPC_JOB_BUDOHSI_MERCHANT or pTableData.byJob == NPC_JOB_BUDOHSI_MERCHANT2 or pTableData.byJob == NPC_JOB_BUDOHSI_MERCHANT3:
                buy_item_result = GAME_TARGET_HAS_DIFFERENT_JOB
            else:
                pMerchantItemTable = g_pTableContainer.GetMerchantTable()
                itemTbl = g_pTableContainer.GetItemTable()

                byNeedInventory = 0

                #check if enough zenny + byNeedInventory counter
                for ii in range(0, req.byBuyCount):
                    if req.sBuyData[ii].byMerchantTab >= NTL_MAX_MERCHANT_TAB_COUNT or req.sBuyData[ii].byItemPos >= NTL_MAX_MERCHANT_COUNT:
                        buy_item_result = GAME_FAIL
                        break

                    pMerchantData = pMerchantItemTable.FindData(NPC.GetMerchant(req.sBuyData[ii].byMerchantTab))
                    if pMerchantData:
                        if pMerchantData.bySell_Type == MERCHANT_SELL_TYPE_ITEM:
                            pItemData = itemTbl.FindData(pMerchantData.aitem_Tblidx[req.sBuyData[ii].byItemPos])
                            if pItemData:
                                if req.sBuyData[ii].byStack > 0:
                                    price = UnsignedSafeIncrease<DWORD>(price, pItemData.dwCost * req.sBuyData[ii].byStack)
                                    byNeedInventory += 1
                                else:
                                    buy_item_result = GAME_ITEM_STACK_FAIL
                                    break
                            else:
                                buy_item_result = GAME_ITEM_NOT_FOUND
                                break
                        else:
                            buy_item_result = GAME_FAIL
                            break
                    else:
                        buy_item_result = GAME_FAIL
                        break

                if buy_item_result == GAME_SUCCESS:
                    if price == 0:  #check if it was possible to get any items.
                        buy_item_result = GAME_FAIL
                    elif byNeedInventory > cPlayer.GetPlayerItemContainer().CountEmptyInventory():
                        buy_item_result = GAME_ITEM_INVEN_FULL

                    elif cPlayer.GetZeni() < price:
                        buy_item_result = GAME_ZENNY_NOT_ENOUGH

                    else:
                        CNtlPacket pQry(len(sGQ_SHOP_BUY_REQ))
                        qRes = pQry.GetPacketData()
                        qRes.wOpCode = GQ_SHOP_BUY_REQ
                        qRes.hNpchandle = req.handle
                        qRes.charId = cPlayer.GetCharID()
                        qRes.handle = cPlayer.GetID()
                        qRes.dwMoney = price

                        for i in range(0, req.byBuyCount):
                            pMerchantData = pMerchantItemTable.FindData(NPC.GetMerchant(req.sBuyData[i].byMerchantTab))
                            if pMerchantData:
                                if pMerchantData.bySell_Type == MERCHANT_SELL_TYPE_ITEM:
                                    pItemTbldat = itemTbl.FindData(pMerchantData.aitem_Tblidx[req.sBuyData[i].byItemPos])
                                    if pItemTbldat:
                                        std.pair<BYTE, BYTE> pairInv = cPlayer.GetPlayerItemContainer().GetEmptyInventory()
                                        if pairInv.first != INVALID_BYTE:
                                            cPlayer.GetPlayerItemContainer().AddReservedInventory(pairInv.first, pairInv.second)  #mark that place and pos is reserved

                                            .ZeroMemory(qRes.sInven[qRes.byBuyCount].awchMaker, len(qRes.sInven[qRes.byBuyCount].awchMaker))
                                            qRes.sInven[qRes.byBuyCount].byCurrentDurability = pItemTbldat.byDurability
                                            qRes.sInven[qRes.byBuyCount].byDurationType = pItemTbldat.byDurationType

                                            if qRes.sInven[qRes.byBuyCount].byDurationType == eDURATIONTYPE_FLATSUM:
                                                qRes.sInven[qRes.byBuyCount].nUseStartTime = app.GetTime()
                                                qRes.sInven[qRes.byBuyCount].nUseEndTime = qRes.sInven[i].nUseStartTime + pItemTbldat.dwUseDurationMax

                                            qRes.sInven[qRes.byBuyCount].byGrade = ITEM_GRADE_LEVEL_0
                                            qRes.sInven[qRes.byBuyCount].byPlace = pairInv.first
                                            qRes.sInven[qRes.byBuyCount].byPos = pairInv.second
                                            qRes.sInven[qRes.byBuyCount].byRank = pItemTbldat.byRank
                                            qRes.sInven[qRes.byBuyCount].byRestrictState = ITEM_RESTRICT_STATE_TYPE_NONE
                                            qRes.sInven[qRes.byBuyCount].byStack = req.sBuyData[i].byStack
                                            qRes.sInven[qRes.byBuyCount].sOptionSet.Init()
                                            qRes.sInven[qRes.byBuyCount].tblItem = pItemTbldat.tblidx
                                            qRes.sInven[qRes.byBuyCount].sOptionSet.aOptionTblidx[0] = pItemTbldat.Item_Option_Tblidx

                                            qRes.byBuyCount += 1

                        if qRes.byBuyCount > 0:
                            cPlayer.UpdateZeni(ZENNY_CHANGE_TYPE_ITEM_SELL, price, False, False)

                            pQry.SetPacketLen(len(sGQ_SHOP_BUY_REQ))
                            app.SendTo(app.GetQueryServerSession(), pQry)

                            return
                        else:
                            buy_item_result = GAME_FAIL

    CNtlPacket packet(len(sGU_SHOP_BUY_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_SHOP_BUY_RES
    res.wResultCode = buy_item_result
    res.handle = req.handle
    packet.SetPacketLen( len(sGU_SHOP_BUY_RES) )
    app.Send(GetHandle(), packet )

def RecvShopEndReq(self, pPacket) -> None:
    wResultCode = GAME_FAIL

    if cPlayer.GetNpcShopHandle() == INVALID_HOBJECT:
        wResultCode = GAME_FAIL
    elif cPlayer.GetNpcShopType() != NPC_SHOP_TYPE_DEFAULT and cPlayer.GetNpcShopType() != NPC_SHOP_TYPE_EXCHANGE:  # check if same type
        wResultCode = GAME_FAIL
    else:
        wResultCode = GAME_SUCCESS

        cPlayer.InitNpcShopData()

    CNtlPacket packet(len(sGU_SHOP_END_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_SHOP_END_RES
    res.wResultCode = wResultCode
    packet.SetPacketLen( len(sGU_SHOP_END_RES) )
    g_pApp.Send(GetHandle(), packet )

def RecvShopSellReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    if req.bySellCount == 0 or req.bySellCount > NTL_MAX_BUY_SHOPPING_CART:
        resultcode = GAME_FAIL
    elif cPlayer.GetNpcShopHandle() != req.handle:  # check if viewing the same NPC
        resultcode = GAME_FAIL
    elif cPlayer.IsTrading() or cPlayer.HasPrivateShop():  # check if trading or selling in private shop
        resultcode = GAME_FAIL
    else:
        dwZeni = 0
        itemidx = 0

        pNpc = g_pObjectManager.GetNpc(req.handle)
        if pNpc == None:
            resultcode = GAME_TARGET_NOT_FOUND
        elif not cPlayer.IsInRange(pNpc, DBO_DISTANCE_CHECK_TOLERANCE):
            resultcode = GAME_TARGET_TOO_FAR
        else:
            CNtlPacket pQry(len(sGQ_SHOP_SELL_REQ))
            rQry = pQry.GetPacketData()
            rQry.wOpCode = GQ_SHOP_SELL_REQ
            rQry.charId = cPlayer.GetCharID()
            rQry.handle = cPlayer.GetID()
            rQry.hNpchandle = req.handle

            for i in range(0, req.bySellCount):
                if IsInvenContainer(req.sSellData[i].byPlace):
                    pItem = cPlayer.GetPlayerItemContainer().GetItem(req.sSellData[i].byPlace, req.sSellData[i].byPos)
                    if pItem and pItem.GetCount() > 0:
                        if pItem.CanSell():
                            if pItem.GetCount() >= req.sSellData[i].byStack:
                                itemidx = pItem.GetTblidx()

                                rQry.sInven[rQry.bySellCount].byPlace = pItem.GetPlace()
                                rQry.sInven[rQry.bySellCount].byPos = pItem.GetPos()
                                rQry.sInven[rQry.bySellCount].byStack = req.sSellData[i].byStack
                                rQry.sInven[rQry.bySellCount += 1].itemID = pItem.GetItemID()

                                pItem.SetCount(pItem.GetCount() - req.sSellData[i].byStack, False, False)
                                dwZeni += pItem.GetTbldat().dwSell_Price * req.sSellData[i].byStack

            if cPlayer.CanReceiveZeni(dwZeni):
                ERR_LOG(LOG_USER, "Player %u sell items for zeni: %u. Last itemidx: %u", cPlayer.GetCharID(), dwZeni, itemidx)
                cPlayer.UpdateZeni(ZENNY_CHANGE_TYPE_ITEM_SELL, dwZeni, True, False)

            rQry.dwMoney = dwZeni
            pQry.SetPacketLen(len(sGQ_SHOP_SELL_REQ))
            app.SendTo(app.GetQueryServerSession(), pQry)

    CNtlPacket packet(len(sGU_SHOP_SELL_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_SHOP_SELL_RES
    res.handle = req.handle
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_SHOP_SELL_RES))
    app.Send(GetHandle(), packet)

def RecvRollDiceReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    CNtlPacket packet(len(sGU_DICE_ROLL_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_DICE_ROLL_RES
    res.wDiceResult = RandomRange(1, 100)
    res.wResultCode = GAME_SUCCESS
    g_pApp.Send(GetHandle(), packet )

    CNtlPacket packet2(len(sGU_DICE_ROLLED_NFY))
    res2 = packet2.GetPacketData()
    res2.wDiceResult = res.wDiceResult
    res2.wOpCode = GU_DICE_ROLLED_NFY
    res2.hSubject = cPlayer.GetID()
    cPlayer.Broadcast(packet2, cPlayer)

def RecvScouterIndicatorReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_SCOUTER_INDICATOR_RES))
    res = packet.GetPacketData()
    res.hTarget = req.hTarget
    res.wOpCode = GU_SCOUTER_INDICATOR_RES

    pScouter = cPlayer.GetPlayerItemContainer().GetItem(CONTAINER_TYPE_EQUIP, EQUIP_SLOT_TYPE_SCOUTER)
    if pScouter:
        pc = g_pObjectManager.GetCharacterObject(req.hTarget)
        if pc:
            byMobGrade = 0

            if pc.IsMonster():
                byMobGrade = (pc).GetMobRank()

            res.dwRetValue = Dbo_CalculatePowerLevel(pc.GetCharAtt().GetPhysicalOffence(), pc.GetCharAtt().GetPhysicalDefence(), pc.GetCharAtt().GetEnergyOffence(), pc.GetCharAtt().GetEnergyDefence(), pc.GetCharAtt().GetAttackRate(), pc.GetCharAtt().GetDodgeRate(), pc.GetCharAtt().GetCurseSuccessRate(), pc.GetCharAtt().GetCurseToleranceRate(), pc.GetCharAtt().GetPhysicalCriticalRate(), pc.GetCharAtt().GetEnergyCriticalRate(), pc.GetCharAtt().GetAttackSpeedRate(), pc.GetMaxLP(), pc.GetMaxEP(), pc.GetLevel(), byMobGrade)


            if pScouter.HasScouterEffect(ACTIVE_SCOUTER_CHECK_ABILITY_ATTACK):
                res.wEnergyDefence = pc.GetCharAtt().GetEnergyDefence()
                res.wEnergyOffence = pc.GetCharAtt().GetEnergyOffence()
                res.wPhysicalDefence = pc.GetCharAtt().GetPhysicalDefence()
                res.wPhysicalOffence = pc.GetCharAtt().GetPhysicalOffence()
                res.wDodgeRate = pc.GetCharAtt().GetDodgeRate()
                res.wAttackRate = pc.GetCharAtt().GetAttackRate()
            else:
                res.wDodgeRate = 0
                res.wAttackRate = 0
                res.wEnergyDefence = 0
                res.wEnergyOffence = 0
                res.wPhysicalDefence = 0
                res.wPhysicalOffence = 0

            res.wResultCode = GAME_SUCCESS
        else:
            res.wResultCode = GAME_SCOUTER_TARGET_FAIL
    else:
        res.wResultCode = GAME_NEEDITEM_NOT_FOUND

    packet.SetPacketLen( len(sGU_SCOUTER_INDICATOR_RES) )
    g_pApp.Send(GetHandle(), packet )

def RecvScouterEquipCheckReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    # to do:
    # check if player has option enabled/disabled to disable equipment check

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_SCOUTER_EQUIP_CHECK_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_SCOUTER_EQUIP_CHECK_RES
    res.hTarget = req.hTarget
    res.wResultCode = GAME_TARGET_NOT_FOUND

    target = g_pObjectManager.GetPC(req.hTarget)
    if target:
        pScouter = cPlayer.GetPlayerItemContainer().GetItem(CONTAINER_TYPE_EQUIP, EQUIP_SLOT_TYPE_SCOUTER)
        if pScouter and pScouter.HasScouterEffect(ACTIVE_SCOUTER_CHECK_DRAGONBALL):
            res.wResultCode = GAME_SUCCESS
            byItemCount = 0

            for i in range(0, EQUIP_SLOT_TYPE_COUNT):
                item = target.GetPlayerItemContainer().GetItem(CONTAINER_TYPE_EQUIP, i)
                if item:
                    data = &item.GetItemData()
                    res.aItemProfile[byItemCount].handle = item.GetID()
                    res.aItemProfile[byItemCount].tblidx = data.itemNo
                    res.aItemProfile[byItemCount].byPlace = data.byPlace
                    res.aItemProfile[byItemCount].byPos = data.byPosition
                    res.aItemProfile[byItemCount].byStackcount = data.byStackcount
                    res.aItemProfile[byItemCount].byRank = data.byRank
                    res.aItemProfile[byItemCount].byCurDur = data.byCurrentDurability
                    res.aItemProfile[byItemCount].byGrade = data.byGrade
                    res.aItemProfile[byItemCount].bNeedToIdentify = data.bNeedToIdentify
                    res.aItemProfile[byItemCount].byBattleAttribute = data.byBattleAttribute
                    res.aItemProfile[byItemCount].byRestrictState = data.byRestrictState
                    wcscpy_s(res.aItemProfile[byItemCount].awchMaker, NTL_MAX_SIZE_CHAR_NAME + 1, data.awchMaker)
                    memcpy(res.aItemProfile[byItemCount].sOptionSet, data.sOptionSet, len(sITEM_OPTION_SET))
                    res.aItemProfile[byItemCount].byDurationType = data.byDurationType
                    res.aItemProfile[byItemCount].nUseStartTime = data.nUseStartTime
                    res.aItemProfile[byItemCount].nUseEndTime = data.nUseEndTime

                    byItemCount += 1

            res.byItemCount = byItemCount
        else:
            res.wResultCode = GAME_NEEDITEM_NOT_FOUND
    else:
        res.wResultCode = GAME_FAIL

    packet.SetPacketLen(len(sGU_SCOUTER_EQUIP_CHECK_RES))
    g_pApp.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		PC CHECK DRAGON BALLS
#--------------------------------------------------------------------------------------//
def RecvDragonBallCheckReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    app = g_pApp
    dbcount = 0
    byBalltype = DRAGON_BALL_TYPE_NONE
    resultcode = GAME_SUCCESS

    if cPlayer.GetCurWorld() and app.GetGsChannel() != DOJO_CHANNEL_INDEX:
        if g_pShenronManager.CanSummonShenron(req.hObject):
            if cPlayer.GetRankBattleRoomTblidx() == INVALID_TBLIDX:
                obj = cPlayer.GetCurWorld().FindStaticObject(req.hObject)
                if obj:
                    if cPlayer.IsInRange(obj.GetCurLoc(), DBO_DISTANCE_CHECK_TOLERANCE):
                        for i in range(0, NTL_ITEM_MAX_DRAGONBALL):
                            if CItem* db = cPlayer.GetPlayerItemContainer().GetItem(req.sData[i].hItem):
                                if db.GetPos() == req.sData[i].byPos and db.GetPlace() == req.sData[i].byPlace and db.GetTbldat().byItem_Type == ITEM_TYPE_DRAGONBALL and db.GetCount() > 0 and db.IsLocked() == False and IsInvenContainer(db.GetPlace()):
                                    lastDbId = ((db.GetTblidx() / 10) * 10) + 8

                                    if i == 0:  # only get ball type once
                                        byBalltype = g_pTableContainer.GetDragonBallTable().GetDropItemType(lastDbId)

                                    if byBalltype == g_pTableContainer.GetDragonBallTable().GetDropItemType(lastDbId):  #check if all dragonballs are the same type
                                        db.SetLocked(True)
                                        dbcount += 1
                                    else:
                                        resultcode = GAME_FAIL
                                        break
                                else:
                                    resultcode = GAME_FAIL
                                    break
                            else:
                                resultcode = GAME_FAIL
                                break

                        if dbcount < NTL_ITEM_MAX_DRAGONBALL:  #check if 7 dragonballs inserted
                            resultcode = GAME_DRAGONBALL_NOT_FOUND
                    else:
                        resultcode = GAME_TARGET_TOO_FAR
                else:
                    resultcode = GAME_FAIL
            else:
                resultcode = GAME_FAIL
        else:
            resultcode = GAME_DRAGONBALL_OBJECT_ARLEADY_USED
    else:
        resultcode = GAME_FAIL

    CNtlPacket packet(len(sGU_DRAGONBALL_CHECK_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_DRAGONBALL_CHECK_RES
    res.hObject = req.hObject
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_DRAGONBALL_CHECK_RES))
    g_pApp.Send(GetHandle(), packet)

    if resultcode == GAME_SUCCESS:
        g_pShenronManager.SpawnShenron(byBalltype, req.hObject, cPlayer, req.sData)

#--------------------------------------------------------------------------------------//
#		RECEIVE REWARD FROM SHENRON
#--------------------------------------------------------------------------------------//
def RecvDragonBallRewardReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    if cPlayer.GetShenronID() != INVALID_HOBJECT:
        pDBtData = g_pTableContainer.GetDragonBallRewardTable().FindData(req.rewardTblidx)
        if pDBtData:
            if g_pShenronManager.GetBallType(cPlayer.GetCharID()) == pDBtData.byBallType:
                match pDBtData.byRewardType:
                    case DRAGONBALL_REWARD_TYPE_SKILL:
                        pSkillManager = cPlayer.GetSkillManager()
                        pSkillManager.LearnSkill(pDBtData.rewardLinkTblidx, resultcode, False)
                    break
                    case DRAGONBALL_REWARD_TYPE_ITEM:
                        if g_pItemManager.CreateShenronRewardItem(cPlayer, pDBtData.rewardLinkTblidx, 1) == False:
                            resultcode = GAME_ITEM_INVEN_FULL
                    break
                    case DRAGONBALL_REWARD_TYPE_ZENNY:
                        zennyreward = pDBtData.dwRewardZenny * cPlayer.GetLevel()
                        if cPlayer.CanReceiveZeni(zennyreward):

                            ERR_LOG(LOG_USER, "Player: %u receive %u zeni from db wish reward", cPlayer.GetCharID(), zennyreward)

                            cPlayer.UpdateZeni(ZENNY_CHANGE_TYPE_REWARD, zennyreward, True, True)
                        else:
                            resultcode = GAME_ZENNY_OVER
                    break
                    case DRAGONBALL_REWARD_TYPE_HTB:
                        cPlayer.GetHtbSkillManager().LearnHtbSkill(pDBtData.rewardLinkTblidx, resultcode)
                    break

                    case _:
                        resultcode = GAME_FAIL
                        break
            else:
                resultcode = GAME_DRAGONBALL_REWARD_NOT_FOUND
                ERR_LOG(LOG_HACK, "Player: %u tried to cheat dragon ball wish", cPlayer.GetCharID())
        else:
            resultcode = GAME_DRAGONBALL_REWARD_NOT_FOUND
    else:
        resultcode = GAME_FAIL

    CNtlPacket packet(len(sGU_DRAGONBALL_REWARD_RES))
    res = packet.GetPacketData()
    res.hObject = req.hObject
    res.wOpCode = GU_DRAGONBALL_REWARD_RES
    res.wResultCode = resultcode
    packet.SetPacketLen( len(sGU_DRAGONBALL_REWARD_RES) )
    app.Send(GetHandle() , packet )

    if resultcode == GAME_SUCCESS:
        cPlayer.SetShenronID(INVALID_HOBJECT)
        g_pShenronManager.DespawnShenron(cPlayer)

def RecvSendGambleBuyReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    CNtlPacket packet(len(sGU_SHOP_GAMBLE_BUY_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_SHOP_GAMBLE_BUY_RES
    res.handle = req.handle
    res.hItem = INVALID_HOBJECT

    #check inventory
    if cPlayer.GetPlayerItemContainer().CountEmptyInventory() > 0:
        pNPCtData = g_pObjectManager.GetNpc(req.handle)
        if pNPCtData:
            if pNPCtData.GetTbldat().byJob == NPC_JOB_GAMBLE_MERCHANT or pNPCtData.GetTbldat().byJob == NPC_JOB_MASCOT_GAMBLE_MERCHANT or pNPCtData.GetTbldat().byJob == NPC_JOB_MASCOT_GAMBLE_MERCHANT_2 or pNPCtData.GetTbldat().byJob == NPC_JOB_AIR_GAMBLE_MERCHANT:
                pMerchantData = g_pTableContainer.GetMerchantTable().FindData(pNPCtData.GetMerchant(0))
                if pMerchantData:
                    if pMerchantData.bySell_Type == MERCHANT_SELL_TYPE_GAMBLE or pMerchantData.bySell_Type == MERCHANT_SELL_TYPE_GAMBLE_ZENNY:
                        pProbabilityData = g_pTableContainer.GetQuestProbabilityTable().FindData(pMerchantData.aitem_Tblidx[0])
                        if pProbabilityData:
                            match pMerchantData.bySell_Type:
                                case MERCHANT_SELL_TYPE_GAMBLE:
                                    if pMerchantData.dwNeedMileage == 0 or cPlayer.GetMudosaPoints() < pMerchantData.dwNeedMileage:
                                        resultcode = GAME_MUDOSA_POINT_NOT_ENOUGH
                                    elif cPlayer.GetZeni() < ZENI_GAMBLE_FEE:
                                        resultcode = GAME_ZENNY_NOT_ENOUGH
                                break
                                case MERCHANT_SELL_TYPE_GAMBLE_ZENNY:
                                    if pMerchantData.dwNeedMileage == 0 or cPlayer.GetZeni() < pMerchantData.dwNeedMileage:
                                        resultcode = GAME_ZENNY_NOT_ENOUGH
                                break

                                case _:
                                    ERR_LOG(LOG_USER, "RecvSendGambleBuyReq FAIL! sell_type %d doesnt exist \n", pMerchantData.bySell_Type)
                                    resultcode = GAME_FAIL

                            #only process this when everything fine//
                            if resultcode == GAME_SUCCESS:
                                bRewardReceived = False
                                nCount = 0
                                nReward = [None] * NTL_QUEST_PROBABILITY_MAX_COUNT  # was int[NTL_QUEST_PROBABILITY_MAX_COUNT]
                                memset(nReward, None, len(nReward))

                                LOOP_REPEAT:
                                    pass  # TODO(snake): port the rest of this
                                for c in range(0, pProbabilityData.byCount):
                                    if nCount >= NTL_QUEST_PROBABILITY_MAX_COUNT:
                                        nCount = NTL_QUEST_PROBABILITY_MAX_COUNT - 1

                                    if Dbo_CheckProbability(pProbabilityData.asProbabilityData[c].dwRate / 10000):
                                        nReward[nCount += 1] = c
                                        bRewardReceived = True
                                        continue

                                    if c == pProbabilityData.byCount - 1 and not bRewardReceived:
                                        ERR_LOG(LOG_GENERAL, "Repeat loop.")
                                        raise GotoError('LOOP_REPEAT')  # python does not do goto. we are sorry.

                                if bRewardReceived == True:
                                    nRandomReward = 0

                                    if nCount > 1:
                                        nRandomReward = RandomRange(0, nCount - 1)

                                    if nRandomReward >= NTL_QUEST_PROBABILITY_MAX_COUNT:
                                        nRandomReward = NTL_QUEST_PROBABILITY_MAX_COUNT - 1

                                    match pProbabilityData.asProbabilityData[nReward[nRandomReward]].byType:
                                        case eREWARD_TYPE_NORMAL_ITEM:
                                            randomCount = RandomRange(pProbabilityData.asProbabilityData[nReward[nRandomReward]].dwMinValue, pProbabilityData.asProbabilityData[nReward[nRandomReward]].dwMaxValue)
                                            if randomCount > 0:
                                                itemreward = g_pTableContainer.GetItemTable().FindData(pProbabilityData.asProbabilityData[nReward[nRandomReward]].tblidx)
                                                if itemreward:
                                                    CNtlPacket packetQry(len(sGQ_SHOP_GAMBLE_BUY_REQ))
                                                    resQry = packetQry.GetPacketData()
                                                    resQry.wOpCode = GQ_SHOP_GAMBLE_BUY_REQ
                                                    resQry.handle = cPlayer.GetID()
                                                    resQry.charId = cPlayer.GetCharID()
                                                    resQry.dwPoint = pMerchantData.dwNeedMileage
                                                    resQry.hNpchandle = req.handle

                                                    match pMerchantData.bySell_Type:
                                                        case MERCHANT_SELL_TYPE_GAMBLE:
                                                            cPlayer.UpdateMudosaPoints(cPlayer.GetMudosaPoints() - pMerchantData.dwNeedMileage, False)
                                                            cPlayer.UpdateZeni(ZENNY_CHANGE_TYPE_SHOP_ZENNY_GAMBLE_BUY, ZENI_GAMBLE_FEE, False, False)
                                                            resQry.bIsZeni = False
                                                        break
                                                        case MERCHANT_SELL_TYPE_GAMBLE_ZENNY:
                                                            cPlayer.UpdateZeni(ZENNY_CHANGE_TYPE_SHOP_ZENNY_GAMBLE_BUY, pMerchantData.dwNeedMileage, False, False)
                                                            resQry.bIsZeni = True
                                                        break

                                                        case _:
                                                            ERR_LOG(LOG_USER, "RecvSendGambleBuyReq FAIL! sell_type %d doesnt exist \n", pMerchantData.bySell_Type)
                                                            resultcode = GAME_FAIL
                                                        break

                                                    if resultcode == GAME_SUCCESS:
                                                        std.pair<BYTE, BYTE> inv = cPlayer.GetPlayerItemContainer().GetEmptyInventory()

                                                        cPlayer.GetPlayerItemContainer().AddReservedInventory(inv.first, inv.second)

                                                        resQry.sInven.Init()
                                                        resQry.sInven.byCurrentDurability = itemreward.byDurability
                                                        resQry.sInven.byDurationType = itemreward.byDurationType
                                                        resQry.sInven.byPlace = inv.first
                                                        resQry.sInven.byPosition = inv.second
                                                        resQry.sInven.byRank = itemreward.byRank
                                                        resQry.sInven.byRestrictState = GetDefaultRestrictState(itemreward.byRestrictType, itemreward.byItem_Type, True)
                                                        resQry.sInven.byStackcount = randomCount

                                                        if itemreward.byDurationType == eDURATIONTYPE_FLATSUM:
                                                            resQry.sInven.nUseStartTime = app.GetTime()
                                                            resQry.sInven.nUseEndTime = resQry.sInven.nUseStartTime + itemreward.dwUseDurationMax

                                                        resQry.sInven.itemNo = itemreward.tblidx
                                                        resQry.sInven.charId = cPlayer.GetCharID()

                                                        packetQry.SetPacketLen(len(sGQ_SHOP_GAMBLE_BUY_REQ))
                                                        app.SendTo(app.GetQueryServerSession(), packetQry)

                                                        return
                                                else:
                                                    resultcode = GAME_FAIL
                                                    ERR_LOG(LOG_USER, "Couldnt find %d item ", pProbabilityData.asProbabilityData[nReward[nRandomReward]].tblidx)
                                        break

                                        case _:
                                            ERR_LOG(LOG_GENERAL, "ERROR: RecvSendGambleBuyReq: NO REWARD TYPE DEFINED ! REWARD TYPE %d TBLIDX \n", pProbabilityData.asProbabilityData[nReward[nRandomReward]].byType, pProbabilityData.asProbabilityData[nReward[nRandomReward]].tblidx)
                                            resultcode = GAME_FAIL
                                        break
                        else:
                            resultcode = GAME_FAIL
                    else:
                        resultcode = GAME_FAIL
                else:
                    resultcode = GAME_FAIL
            else:
                resultcode = GAME_TARGET_HAS_DIFFERENT_JOB
        else:
            resultcode = GAME_FAIL
    else:
        resultcode = GAME_ITEM_INVEN_FULL

    #printf("result %u \n", resultcode);

    res.wResultCode = resultcode
    app.Send(GetHandle() , packet )

#------------------------------------------------
# Character Skill Upgrade
#------------------------------------------------
def RecvCharSkillUpgradeReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if not cPlayer or not cPlayer.IsInitialized():
        return

    cPlayer.GetSkillManager().UpgradeSkill(req.skillIndex)

#------------------------------------------------
# UPDATE SKILL RP ABILITY
#------------------------------------------------
def RecvRpBonusSettingReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if not cPlayer or not cPlayer.IsInitialized():
        return

    cPlayer.GetSkillManager().UpdateRpSetting(req.skillIndex, req.byRpBonusType, req.bIsRpBonusAuto)

#-------------------------------------------------
#      Quick Slot Update
#-------------------------------------------------
def RecvQuickSlotUpdateReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()
    resultcode = GAME_SUCCESS

    CNtlPacket pQry(len(sGQ_QUICK_SLOT_UPDATE_REQ))
    rQry = pQry.GetPacketData()
    rQry.wOpCode = GQ_QUICK_SLOT_UPDATE_REQ
    rQry.charId = cPlayer.GetCharID()
    rQry.tblidx = req.tblidx
    rQry.bySlotID = req.bySlotID
    rQry.byType = req.byType
    rQry.byPlace = req.byPlace
    rQry.byPos = req.byPos

    if req.byType == QUICK_SLOT_TYPE_ITEM:
        if IsInvenContainer(req.byPlace):
            item = cPlayer.GetPlayerItemContainer().GetItem(req.byPlace, req.byPos)
            if item and item.GetCount() > 0:
                if item.IsLocked() == False:
                    rQry.itemID = item.GetItemID()
                else:
                    resultcode = GAME_ITEM_IS_LOCK
            else:
                resultcode = GAME_ITEM_NOT_FOUND
        else:
            resultcode = GAME_FAIL

    if resultcode == GAME_SUCCESS:
        pQry.SetPacketLen(len(sGQ_QUICK_SLOT_UPDATE_REQ))
        app.SendTo(app.GetQueryServerSession(), pQry)

    CNtlPacket packet(len(sGU_QUICK_SLOT_UPDATE_RES))
    res = packet.GetPacketData()
    res.byPlace = req.byPlace
    res.byPos = req.byPos
    res.bySlotID = req.bySlotID
    res.byType = req.byType
    res.tblidx = req.tblidx
    res.wResultCode = resultcode
    res.wOpCode = GU_QUICK_SLOT_UPDATE_RES
    packet.SetPacketLen(len(sGU_QUICK_SLOT_UPDATE_RES))
    app.Send(GetHandle(), packet)
#-------------------------------------------------
#      Quick Slot Delete
#-------------------------------------------------
def RecvQuickSlotDelReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    CNtlPacket pQry(len(sGQ_QUICK_SLOT_DEL_REQ))
    rQry = pQry.GetPacketData()
    rQry.wOpCode = GQ_QUICK_SLOT_DEL_REQ
    rQry.charId = cPlayer.GetCharID()
    rQry.bySlotID = req.bySlotID
    rQry.bIsServer = False
    pQry.SetPacketLen(len(sGQ_QUICK_SLOT_DEL_REQ))
    app.SendTo(app.GetQueryServerSession(), pQry)


    CNtlPacket packet(len(sGU_QUICK_SLOT_DEL_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_QUICK_SLOT_DEL_NFY
    res.bySlotID = req.bySlotID
    packet.SetPacketLen(len(sGU_QUICK_SLOT_DEL_NFY))
    app.Send(GetHandle(), packet)

def RecvPetDismissPetReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_PET_DISMISS_PET_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PET_DISMISS_PET_RES
    res.byAvatarType = req.byAvatarType
    res.wResultCode = GAME_PET_TARGET_IS_NOT_SPAWNED

    if cPlayer.GetCurrentPetId() != INVALID_HOBJECT:
        if CSummonPet* pPet = g_pObjectManager.GetSummonPet(cPlayer.GetCurrentPetId()):
            pPet.Despawn()

            res.wResultCode = GAME_SUCCESS

    packet.SetPacketLen(len(sGU_PET_DISMISS_PET_RES))
    g_pApp.Send(GetHandle(), packet)


def RecvZennyPickUpReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    wRes = GAME_FAIL

    if cPlayer.IsTrading():
        wRes = GAME_LOOTING_FAIL
    elif cPlayer.HasPrivateShop():
        wRes = GAME_LOOTING_FAIL
    elif cPlayer.GetCurWorld() == None:
        wRes = GAME_WORLD_NOT_FOUND
    elif cPlayer.IsFainting():
        wRes = GAME_CHAR_IS_WRONG_STATE
    elif cPlayer.GetAspectStateId() == ASPECTSTATE_SPINNING_ATTACK or cPlayer.GetAspectStateId() == ASPECTSTATE_ROLLING_ATTACK:
        wRes = GAME_CHAR_IS_WRONG_STATE
    else:
        item = g_pItemManager.FindDrop(req.handle)
        if item and item.IsInitialized():
            #check if still on ground
            if item.GetCurWorld() == None:
                wRes = GAME_LOOTING_FAIL

            #check distance
            elif cPlayer.IsInRange(item, NTL_MAX_LOOTING_DISTANCE) == False:
                wRes = GAME_LOOTING_FAIL

            #check ownership
            elif item.IsOwnership(cPlayer) == False:
                wRes = GAME_LOOTING_FAIL

            elif item.GetObjType() != OBJTYPE_DROPMONEY:
                wRes = GAME_LOOTING_FAIL

            else:
                item.PickUpZeni(cPlayer)
                return  #return because we send zeni_pick_res in pickupzeni function

    CNtlPacket packet(len(sGU_ZENNY_PICK_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_ZENNY_PICK_RES
    res.wResultCode = wRes
    packet.SetPacketLen(len(sGU_ZENNY_PICK_RES))
    g_pApp.Send(GetHandle(), packet)

def RecvFreeBattleChallengeReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    CNtlVector arenaLoc(DBO_ARENA_BASE_LOC_X, DBO_ARENA_BASE_LOC_Y, DBO_ARENA_BASE_LOC_Z)

    target = g_pObjectManager.GetPC(req.hTarget)
    if target == None or not target.IsInitialized():
        resultcode = GAME_TARGET_NOT_FOUND
    elif target.GetFreeBattleTarget() != INVALID_CHARACTERID:
        resultcode = GAME_FREEBATTLE_TARGET_ALREADY_HAS_MATCH
    elif cPlayer.GetFreeBattleTarget() != INVALID_CHARACTERID:
        resultcode = GAME_FREEBATTLE_ALREADY_HAS_MATCH
    elif cPlayer.GetCurWorld() == None or GetNaviEngine().IsBasicAttributeSet(cPlayer.GetCurWorld().GetNaviInstanceHandle(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().z, DBO_WORLD_ATTR_BASIC_FORBID_PC_BATTLE):
        resultcode = GAME_FREEBATTLE_WRONG_PLACE
    elif cPlayer.GetAirState() == AIR_STATE_ON or target.GetAirState() == AIR_STATE_ON:
        resultcode = GAME_COMMON_CANT_DO_THAT_IN_AIR_MODE_STATE
    elif not cPlayer.IsInRange(target, DBO_FREEBATTLE_CHALLENGE_RANGE):
        resultcode = GAME_TARGET_TOO_FAR
    elif target.IsFainting() or cPlayer.IsFainting():
        resultcode = GAME_FAIL
    elif target.IsInRange(arenaLoc, DBO_ARENA_FREEBATTLELOC_RANGE) or cPlayer.IsInRange(arenaLoc, DBO_ARENA_FREEBATTLELOC_RANGE):
        resultcode = GAME_FREEBATTLE_WRONG_PLACE
    elif cPlayer.GetDragonballScramble() or target.GetDragonballScramble():
        resultcode = SCRAMBLE_CANNOT_DO_WHILE_JOINED

    CNtlPacket packet(len(sGU_FREEBATTLE_CHALLENGE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_FREEBATTLE_CHALLENGE_RES
    res.hTarget = req.hTarget
    res.wResultCode = resultcode
    packet.SetPacketLen( len(sGU_FREEBATTLE_CHALLENGE_RES) )
    app.Send( GetHandle(), packet )


    if resultcode == GAME_SUCCESS:
        g_pFreeBattleManager.CreateFreeBattle(cPlayer,target)

        CNtlPacket packet2(len(sGU_FREEBATTLE_ACCEPT_REQ))
        res2 = packet2.GetPacketData()
        res2.hChallenger = cPlayer.GetID()
        res2.wOpCode = GU_FREEBATTLE_ACCEPT_REQ
        packet2.SetPacketLen( len(sGU_FREEBATTLE_ACCEPT_REQ) )
        app.Send( target.GetClientSessionID(), packet2 )
def RecvFreeBattleAccpetReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    invitor = g_pObjectManager.FindByChar(cPlayer.GetFreeBattleTarget())
    if invitor:
        req = pPacket.GetPacketData()

        if req.byAccept == 1:
            resultcode = GAME_SUCCESS

            CNtlVector arenaLoc(DBO_ARENA_BASE_LOC_X, DBO_ARENA_BASE_LOC_Y, DBO_ARENA_BASE_LOC_Z)

            if invitor == None or not invitor.IsInitialized():
                resultcode = GAME_TARGET_NOT_FOUND
            elif cPlayer.GetCurWorld() == None or GetNaviEngine().IsBasicAttributeSet(cPlayer.GetCurWorld().GetNaviInstanceHandle(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().z, DBO_WORLD_ATTR_BASIC_FORBID_PC_BATTLE):
                resultcode = GAME_FREEBATTLE_WRONG_PLACE
            elif cPlayer.GetAirState() == AIR_STATE_ON or invitor.GetAirState() == AIR_STATE_ON:
                resultcode = GAME_COMMON_CANT_DO_THAT_IN_AIR_MODE_STATE
            elif not cPlayer.IsInRange(invitor, DBO_FREEBATTLE_CHALLENGE_RANGE):
                resultcode = GAME_TARGET_TOO_FAR
            elif invitor.IsFainting() or cPlayer.IsFainting():
                resultcode = GAME_FAIL
            elif invitor.IsInRange(arenaLoc, DBO_ARENA_FREEBATTLELOC_RANGE) or cPlayer.IsInRange(arenaLoc, DBO_ARENA_FREEBATTLELOC_RANGE):
                resultcode = GAME_FREEBATTLE_WRONG_PLACE
            elif invitor.GetDragonballScramble() or cPlayer.GetDragonballScramble():
                resultcode = SCRAMBLE_CANNOT_DO_WHILE_JOINED

            if resultcode == GAME_SUCCESS:
                if g_pFreeBattleManager.BeginFreeBattle(invitor.GetFreeBattleID()):
                    #send packet to player me
                    CNtlPacket packet(len(sGU_FREEBATTLE_START_NFY))
                    res = packet.GetPacketData()
                    res.hTarget = invitor.GetID()
                    res.vRefreeLoc.y = invitor.GetCurLoc().y
                    res.vRefreeLoc.x = invitor.GetCurLoc().x + 10
                    res.vRefreeLoc.z = invitor.GetCurLoc().z + 10
                    res.wOpCode = GU_FREEBATTLE_START_NFY
                    packet.SetPacketLen(len(sGU_FREEBATTLE_START_NFY))
                    app.Send(GetHandle(), packet)

                    #send packet to invitor
                    CNtlPacket packet2(len(sGU_FREEBATTLE_START_NFY))
                    res2 = packet2.GetPacketData()
                    res2.hTarget = cPlayer.GetID()
                    res2.vRefreeLoc.y = invitor.GetCurLoc().y
                    res2.vRefreeLoc.x = invitor.GetCurLoc().x + 10
                    res2.vRefreeLoc.z = invitor.GetCurLoc().z + 10
                    res2.wOpCode = GU_FREEBATTLE_START_NFY
                    packet2.SetPacketLen(len(sGU_FREEBATTLE_START_NFY))
                    app.Send(invitor.GetClientSessionID(), packet2)
                else:
                    CNtlPacket packet(len(sGU_FREEBATTLE_CANCEL_NFY))
                    res = packet.GetPacketData()
                    res.wOpCode = GU_FREEBATTLE_CANCEL_NFY
                    res.wResultCode = resultcode
                    packet.SetPacketLen(len(sGU_FREEBATTLE_CANCEL_NFY))
                    app.Send(invitor.GetClientSessionID(), packet)

                    CNtlPacket packet2(len(sGU_FREEBATTLE_CANCEL_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_FREEBATTLE_CANCEL_NFY
                    res2.wResultCode = GAME_SUCCESS
                    packet2.SetPacketLen(len(sGU_FREEBATTLE_CANCEL_NFY))
                    app.Send(GetHandle(), packet2)

                    cPlayer.InitFreeBattle()
                    invitor.InitFreeBattle()
            else:
                g_pFreeBattleManager.DeleteFreeBattle(invitor.GetFreeBattleID())

                CNtlPacket packet(len(sGU_FREEBATTLE_CANCEL_NFY))
                res = packet.GetPacketData()
                res.wOpCode = GU_FREEBATTLE_CANCEL_NFY
                res.wResultCode = resultcode
                packet.SetPacketLen( len(sGU_FREEBATTLE_CANCEL_NFY) )
                app.Send( invitor.GetClientSessionID(), packet )

                CNtlPacket packet2(len(sGU_FREEBATTLE_CANCEL_NFY))
                res2 = packet2.GetPacketData()
                res2.wOpCode = GU_FREEBATTLE_CANCEL_NFY
                res2.wResultCode = GAME_SUCCESS
                packet2.SetPacketLen( len(sGU_FREEBATTLE_CANCEL_NFY) )
                app.Send(GetHandle(), packet2 )
        else:
            g_pFreeBattleManager.DeleteFreeBattle(invitor.GetFreeBattleID())

            CNtlPacket packet(len(sGU_FREEBATTLE_CANCEL_NFY))
            res = packet.GetPacketData()
            res.wOpCode = GU_FREEBATTLE_CANCEL_NFY
            res.wResultCode = GAME_FREEBATTLE_CHALLENGE_ACCEPT_DENIED
            packet.SetPacketLen( len(sGU_FREEBATTLE_CANCEL_NFY) )
            app.Send( invitor.GetClientSessionID(), packet )

            CNtlPacket packet2(len(sGU_FREEBATTLE_CANCEL_NFY))
            res2 = packet2.GetPacketData()
            res2.wOpCode = GU_FREEBATTLE_CANCEL_NFY
            res2.wResultCode = GAME_SUCCESS
            packet2.SetPacketLen( len(sGU_FREEBATTLE_CANCEL_NFY) )
            app.Send(GetHandle(), packet2 )

def RecvRideOnBusReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    wResultCode = GAME_SUCCESS

    pBus = g_pObjectManager.GetNpc(req.hTarget)
    if pBus and pBus.HasFunction(NPC_FUNC_FLAG_BUS):
        if pBus.GetCurWorld() == None:
            wResultCode = GAME_FAIL
        elif pBus.IsSitting() == False and pBus.IsStanding() == False and pBus.IsDestMoving() == False:
            wResultCode = GAME_TARGET_IS_WRONG_STATE
        elif cPlayer.GetZeni() < pBus.GetTbldat().amerchant_Tblidx[0]:
            wResultCode = GAME_ZENNY_NOT_ENOUGH
        elif cPlayer.IsInRange(pBus, 20.) == False:
            wResultCode = GAME_TARGET_TOO_FAR
        elif cPlayer.GetDragonballScramble():
            wResultCode = SCRAMBLE_CANNOT_RIDE_BUS_WHILE_JOINED
        elif cPlayer.GetStateManager().CanCharStateTransition(CHARSTATE_RIDEON) == False:
            wResultCode = GAME_CHAR_IS_WRONG_STATE
        elif cPlayer.GetAspectStateId() != ASPECTSTATE_INVALID and cPlayer.GetAspectStateId() != ASPECTSTATE_VEHICLE:
            wResultCode = GAME_CHAR_IS_WRONG_STATE
        else:
            if cPlayer.GetAspectStateId() == ASPECTSTATE_VEHICLE:
                cPlayer.EndVehicle(GAME_VEHICLE_END_BY_FORCED)

            if g_pBusSystem.AddPlayerToBus(req.hTarget, cPlayer):
                cPlayer.UpdateZeni(ZENNY_CHANGE_TYPE_RIDE_ON_BUS, pBus.GetTbldat().amerchant_Tblidx[0], False)
                cPlayer.SetBusID(req.hTarget)
            else:
                wResultCode = GAME_FAIL
    else:
        wResultCode = GAME_TARGET_NOT_FOUND

    CNtlPacket packet(len(sGU_RIDE_ON_BUS_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_RIDE_ON_BUS_RES
    res.hTarget = req.hTarget
    res.wResultCode = wResultCode
    packet.SetPacketLen(len(sGU_RIDE_ON_BUS_RES))
    g_pApp.Send(GetHandle(), packet)

def RecvRideOffBusReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    wResultCode = GAME_SUCCESS

    if cPlayer.GetBusID() == INVALID_HOBJECT:
        wResultCode = GAME_FAIL
    else:
        g_pBusSystem.RemovePlayerFromBus(cPlayer, cPlayer.GetBusID(), True)
        cPlayer.SetBusID(INVALID_HOBJECT)

    CNtlPacket packet(len(sGU_RIDE_OFF_BUS_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_RIDE_OFF_BUS_RES
    res.wResultCode = wResultCode
    packet.SetPacketLen(len(sGU_RIDE_OFF_BUS_RES))
    g_pApp.Send(GetHandle(), packet)


def RecvCharKnockdownReleaseNfy(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    #if (cPlayer->GetKnockDownTime() >= NTL_BATTLE_KNOCKDOWN_MIN_WAKEUP_TIME)
    if True:  # scoped block (python does not have those, so here is an if)
        if cPlayer.GetBuffManager().CheckAndApplyOtherStun(CHARSTATE_KNOCKDOWN, INVALID_WORD) == False:  #check if any previous stuns exist. If yes, then apply them and return true. Otherwise return false.
            app = g_pApp

            dwAnimationLength = cPlayer.GetAniTbldat().GetAnimationLength(BTL_DEF_KD_STAND_UP)

            #printf("dwAnimationLength: %u \n", dwAnimationLength);

            cPlayer.SetLastAttackTime(app.GetCurTickCount() + dwAnimationLength)
            cPlayer.SendCharStateStanding()


def RecvCancelTransformationReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    if cPlayer.IsStanding() or cPlayer.IsMoving() or cPlayer.IsDestMoving():
        cPlayer.CancelTransformation()
    else:
        CNtlPacket packet(len(sGU_TRANSFORM_CANCEL_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_TRANSFORM_CANCEL_RES
        res.wResultCode = GAME_CHAR_IS_WRONG_STATE
        g_pApp.Send(cPlayer.GetClientSessionID(), packet)


def RecvSocialSkill(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    if cPlayer.GetCharStateID() != CHARSTATE_STANDING:
        ERR_LOG(LOG_USER, "Player %u unable to use social action skill. Player state %u", cPlayer.GetCharID(), cPlayer.GetCharStateID())
        return

    if cPlayer.GetAirState() == AIR_STATE_ON:
        ERR_LOG(LOG_USER, "Player %u unable to use social action skill during air state", cPlayer.GetCharID())
        return

    if app.GetCurTickCount() < m_dwLastActionUse + 3000:  # only allow every 3 seconds
        return

    byAspectState = cPlayer.GetAspectStateId()
    if byAspectState == ASPECTSTATE_SPINNING_ATTACK or byAspectState == ASPECTSTATE_ROLLING_ATTACK or byAspectState == ASPECTSTATE_VEHICLE:
        ERR_LOG(LOG_USER, "Player %u unable to use social action skill. Player aspect state %u", cPlayer.GetCharID(), byAspectState)
        return

    m_dwLastActionUse = app.GetCurTickCount()

    pActionTbldat = g_pTableContainer.GetActionTable().FindData(req.socialActionId)
    if pActionTbldat == None:
        ERR_LOG(LOG_HACK, "Player: %u could not play social-action: %u", cPlayer.GetCharID(), req.socialActionId)
        return

    if pActionTbldat.byAction_Type != ACTION_TYPE_SOCIAL_ACTION:
        return

    CNtlPacket packet(len(sGU_SOCIAL_ACTION))
    res = packet.GetPacketData()
    res.wOpCode = GU_SOCIAL_ACTION
    res.hSubject = cPlayer.GetID()
    res.socialActionId = req.socialActionId
    packet.SetPacketLen(len(sGU_SOCIAL_ACTION))
    cPlayer.Broadcast(packet, cPlayer)



#-----------------------------------------------------------------//
#-------------------Skill/Item BUFF Drop--------------------------//
#-----------------------------------------------------------------//
def RecvBuffDropReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if not cPlayer or not cPlayer.IsInitialized():
        return

    CNtlPacket packet(len(sGU_BUFF_DROP_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_BUFF_DROP_RES
    res.wResultCode = GAME_SUCCESS

    buff = cPlayer.GetBuffManager().FindBuff(req.buffIndex)
    if buff and cPlayer.GetCurWorld():
        if buff.GetSourceTblidx() == req.tblidx and buff.GetSourceType() == req.bySourceType:
            #anti bug for lp/ep auto recover pot
            if buff.GetSourceType() == DBO_OBJECT_SOURCE_ITEM:
                if buff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_1) == ACTIVE_LP_AUTO_RECOVER or buff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_1) == ACTIVE_EP_AUTO_RECOVER:
                    if buff.GetRemainTime(0) > 0:  #dont allow to remove auto pot while its on cooldown
                        res.wResultCode = GAME_FAIL
                    else:
                        pItemTbldat = g_pTableContainer.GetItemTable().FindData(buff.GetSourceTblidx())
                        if pItemTbldat:
                            pUseItemTbldat = g_pTableContainer.GetUseItemTable().FindData(pItemTbldat.Use_Item_Tblidx)
                            if pUseItemTbldat:
                                bIsActive = buff.GetBuffInfo().bActive
                                bCanEnableBuff = True
                                byWorldRuleType = cPlayer.GetCurWorld().GetTbldat().byWorldRuleType

                                if bIsActive == False:  #if disabled.. check if can enable it
                                    if byWorldRuleType == GAMERULE_CCBATTLEDUNGEON and BIT_FLAG_TEST(pUseItemTbldat.dwUse_Restriction_Rule_Bit_Flag, MAKE_BIT_FLAG(GAMERULE_NORMAL)) == False:
                                        bCanEnableBuff = False
                                    elif pUseItemTbldat.dwUse_Restriction_Rule_Bit_Flag > 0 and BIT_FLAG_TEST(pUseItemTbldat.dwUse_Restriction_Rule_Bit_Flag, MAKE_BIT_FLAG(byWorldRuleType)):  #check if buff is not allowed in current world
                                        bCanEnableBuff = False


                                if bCanEnableBuff:
                                    cPlayer.GetBuffManager().EnableDisableBuff(req.buffIndex, buff.GetBuffType())
                                else:
                                    res.wResultCode = GAME_FAIL
                            else:
                                res.wResultCode = GAME_FAIL
                        else:
                            res.wResultCode = GAME_FAIL
                elif buff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_1) == ACTIVE_EXCITATION_MALE and buff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_2) == ACTIVE_EXCITATION_FEMALE:  #check if drop turtle book buff
                    if cPlayer.GetGender() != GENDER_MALE:  #only nemkian and female
                        #remove all rp and rp balls
                        cPlayer.UpdateRpBall(cPlayer.GetMaxRPBall(), False, False)
                        cPlayer.UpdateCurRP(cPlayer.GetCharAtt().GetMaxRP(), False, False)

                    cPlayer.GetBuffManager().RemoveBuff(req.buffIndex, buff.GetBuffType(), CBuff.BUFF_REMOVAL_REASON_BY_ITSELF)
                else:
                    cPlayer.GetBuffManager().RemoveBuff(req.buffIndex, buff.GetBuffType(), CBuff.BUFF_REMOVAL_REASON_BY_ITSELF)
            else:
                if buff.IsCurseBuff():
                    res.wResultCode = GAME_SKILL_NO_BUFF_TO_DROP_FOUND
                else:
                    cPlayer.GetBuffManager().RemoveBuff(req.buffIndex, buff.GetBuffType(), CBuff.BUFF_REMOVAL_REASON_BY_ITSELF)
        else:
            res.wResultCode = GAME_SKILL_NO_BUFF_TO_DROP_FOUND
    else:
        res.wResultCode = GAME_SKILL_NO_BUFF_TO_DROP_FOUND


    packet.SetPacketLen(len(sGU_BUFF_DROP_RES))
    g_pApp.Send(GetHandle(), packet)

#-----------------------------------------------------------//
# START HTB SKILL
#-----------------------------------------------------------//
def RecvHTBStartReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    resultcode = GAME_SKILL_NO_TARGET_APPOINTED

    if CCharacter* pTarget = g_pObjectManager.GetChar(req.hTarget):
        if NTL_HTB_MAX_PC_HAVE_HTB_SKILL <= req.bySkillSlot:
            resultcode = GAME_FAIL
        elif pTarget.GetObjType() != OBJTYPE_PC and pTarget.GetObjType() != OBJTYPE_MOB:
            resultcode = GAME_SKILL_INVALID_TARGET_APPOINTED
        elif cPlayer.GetCurRPBall() < DBO_HTB_PREREQUISITE_RP_BALL:
            resultcode = GAME_HTB_NOT_ENOUGH_RP_BALL
        else:
            if CHtbSkill* pHtb = cPlayer.GetHtbSkillManager().GetHtbSkill(req.bySkillSlot):
                #NTL_PRINT(PRINT_APP,"pHTBSetTblData->wNeed_EP %d ( %d %d %d %d %d %d %d %d %d %d )\n", pHtb->GetTbldat()->wNeed_EP, pHtb->GetTbldat()->aHTBAction[0].skillTblidx, pHtb->GetTbldat()->aHTBAction[1].skillTblidx, pHtb->GetTbldat()->aHTBAction[2].skillTblidx, pHtb->GetTbldat()->aHTBAction[3].skillTblidx, pHtb->GetTbldat()->aHTBAction[4].skillTblidx, pHtb->GetTbldat()->aHTBAction[5].skillTblidx, pHtb->GetTbldat()->aHTBAction[6].skillTblidx, pHtb->GetTbldat()->aHTBAction[7].skillTblidx, pHtb->GetTbldat()->aHTBAction[8].skillTblidx, pHtb->GetTbldat()->aHTBAction[9].skillTblidx);
                #NTL_PRINT(PRINT_APP,"tbldata->byStop_Point %d tbldata->bySetCount %d \n", pHtb->GetTbldat()->byStop_Point, pHtb->GetTbldat()->bySetCount);

                if pHtb.GetTbldat().wNeed_EP != INVALID_WORD and cPlayer.GetCurEP() < pHtb.GetTbldat().wNeed_EP:
                    resultcode = GAME_SKILL_NOT_ENOUGH_EP
                elif pHtb.GetCoolTimeRemaining() == 0:
                    if cPlayer.IsAttackable(pTarget) == False:
                        resultcode = GAME_SKILL_INVALID_TARGET_APPOINTED
                    elif pTarget.IsValidTarget(0) == False:
                        resultcode = GAME_SKILL_INVALID_TARGET_APPOINTED
                    elif pTarget.GetStateManager().IsCharCondition(CHARCOND_NULLIFIED_DAMAGE):
                        resultcode = GAME_SKILL_INVALID_TARGET_APPOINTED
                    elif pTarget.IsMonster() and (pTarget).GetMobRank() >= MOB_GRADE_BOSS:
                        resultcode = GAME_SKILL_INVALID_TARGET_APPOINTED
                    elif pTarget.GetStateManager().CanCharStateTransition(CHARSTATE_SANDBAG) == False:
                        resultcode = GAME_SKILL_INVALID_TARGET_APPOINTED
                    elif cPlayer.GetStateManager().CanCharStateTransition(CHARSTATE_HTB) == False:
                        resultcode = GAME_CHAR_IS_WRONG_STATE
                    elif cPlayer.GetStateManager().GetAspectStateID() == ASPECTSTATE_PURE_MAJIN or cPlayer.GetStateManager().GetAspectStateID() == ASPECTSTATE_GREAT_NAMEK or cPlayer.GetStateManager().GetAspectStateID() == ASPECTSTATE_SPINNING_ATTACK or cPlayer.GetStateManager().GetAspectStateID() == ASPECTSTATE_VEHICLE or cPlayer.GetStateManager().GetAspectStateID() == ASPECTSTATE_ROLLING_ATTACK:
                        resultcode = GAME_SKILL_CANT_USE_HTB_WHEN_TRANSFORMED
                    else:
                        resultcode = GAME_SUCCESS

                        cPlayer.UpdateBattleCombatMode(True)  #go into battle mode

                        cPlayer.SetCurrentHtbSkill(req.bySkillSlot)
                        cPlayer.UpdateCurEP(pHtb.GetTbldat().wNeed_EP, False, False)

                        if pTarget.IsPC() == False:
                            cPlayer.UpdateRpBall(1, False, False)
                            cPlayer.SetHtbUseBalls(1)

                        pHtb.SetAttackFailed(False)
                        pHtb.SetHitCount(0)
                        pHtb.SetCurrentStep(0)
                        pHtb.SetTarget(req.hTarget)
                        pHtb.SetCoolTimeRemaining(pHtb.GetTbldat().dwCoolTimeInMilliSecs)


                        CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
                        res = packet.GetPacketData()
                        res.wOpCode = GU_UPDATE_CHAR_STATE
                        res.handle = cPlayer.GetID()
                        res.sCharState.sCharStateBase.byStateID = CHARSTATE_HTB
                        cPlayer.GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
                        cPlayer.GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
                        cPlayer.GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
                        res.sCharState.sCharStateBase.bFightMode = cPlayer.GetFightMode()
                        res.sCharState.sCharStateBase.dwConditionFlag = cPlayer.GetConditionState()
                        res.sCharState.sCharStateBase.eAirState = AIR_STATE_OFF
                        res.sCharState.sCharStateDetail.sCharStateHTB.hTarget = pTarget.GetID()
                        res.sCharState.sCharStateDetail.sCharStateHTB.byStepCount = pHtb.GetTbldat().bySetCount
                        res.sCharState.sCharStateDetail.sCharStateHTB.byCurStep = 0
                        res.sCharState.sCharStateDetail.sCharStateHTB.HTBId = pHtb.GetHtbID()
                        res.sCharState.sCharStateDetail.sCharStateHTB.bIsSuccess = True
                        res.sCharState.sCharStateDetail.sCharStateHTB.byResultCount = pHtb.GetTbldat().bySetCount

                        CNtlVector vShift(pTarget.GetCurLoc() - cPlayer.GetCurLoc())
                        vShift.y = 0.0
                        vShift.SafeNormalize()

                        bCanCounterAttack = True

                        if pTarget.GetCharStateID() == CHARSTATE_GUARD:
                            if (pTarget).IsGuardSuccess(DBO_GUARD_TYPE_HTB, bCanCounterAttack):
                                for i in range(0, NTL_HTB_MAX_SKILL_COUNT_IN_SET):
                                    res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i].byStep = i
                                    res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i].sSkillResult.byBlockedAction = DBO_GUARD_TYPE_HTB
                                    res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i].sSkillResult.byAttackResult = BATTLE_ATTACK_RESULT_BLOCK
                                    res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i].sSkillResult.hTarget = req.hTarget

                                    vShift.CopyTo(res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i].sSkillResult.vShift)
                                    pTarget.GetCurLoc().CopyTo(res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i].sSkillResult.vFinalSubjectLoc)

                                #	res->sCharState.sCharStateDetail.sCharStateHTB.byStepCount = 0;
                                #	res->sCharState.sCharStateDetail.sCharStateHTB.byResultCount = 1;
                                res.sCharState.sCharStateDetail.sCharStateHTB.bIsSuccess = False

                        if res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[0].sSkillResult.byAttackResult != BATTLE_ATTACK_RESULT_BLOCK:
                            for i in range(0, NTL_HTB_MAX_SKILL_COUNT_IN_SET):
                                res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i].byStep = i
                                res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i].sSkillResult.hTarget = req.hTarget
                                res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i].sSkillResult.byAttackResult = BATTLE_ATTACK_RESULT_HIT
                                res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i].sSkillResult.byBlockedAction = DBO_GUARD_TYPE_INVALID
                                vShift.CopyTo(res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i].sSkillResult.vShift)
                                pTarget.GetCurLoc().CopyTo(res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i].sSkillResult.vFinalSubjectLoc)
                                res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i].sSkillResult.effectResult[0].eResultType = DBO_SYSTEM_EFFECT_RESULT_TYPE_GENERAL

                                if pHtb.GetTbldat().aHTBAction[i].skillTblidx != INVALID_TBLIDX:
                                    pSkillTblData = g_pTableContainer.GetSkillTable().FindData(pHtb.GetTbldat().aHTBAction[i].skillTblidx)
                                    res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i].sSkillResult.effectResult[0].eResultType = DBO_SYSTEM_EFFECT_RESULT_TYPE_DD_DOT

                                    if i == pHtb.GetTbldat().bySetCount - 1:
                                        res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i].sSkillResult.byAttackResult = BATTLE_ATTACK_RESULT_KNOCKDOWN


                                    if res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i].sSkillResult.byAttackResult != BATTLE_ATTACK_RESULT_KNOCKDOWN:
                                        if pSkillTblData.bySkill_Type == NTL_SKILL_TYPE_PHYSICAL:  #check if physical dmg
                                            if BattleIsCrit(cPlayer.GetCharAtt(), pTarget.GetCharAtt(), True):
                                                res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i].sSkillResult.byAttackResult = BATTLE_ATTACK_RESULT_CRITICAL_HIT
                                        elif pSkillTblData.bySkill_Type == NTL_SKILL_TYPE_ENERGY:  #check if energy dmg
                                            if BattleIsCrit(cPlayer.GetCharAtt(), pTarget.GetCharAtt(), False):
                                                res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i].sSkillResult.byAttackResult = BATTLE_ATTACK_RESULT_CRITICAL_HIT

                                    #calculate the damage
                                    CalcSkillDamage(cPlayer, pTarget, pSkillTblData, 0, pSkillTblData.aSkill_Effect_Value[0], res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i].sSkillResult.effectResult[0].DD_DOT_fDamage, res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i].sSkillResult.byAttackResult, res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i].sSkillResult.damageByReflectingCurse, res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i].sSkillResult.effectResult[0].DD_DOT_lpEpRecovered)
                                else:
                                    res.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i].sSkillResult.effectResult[0].fResultValue = 0

                            pTarget.SetHtbSkillCaster(cPlayer.GetID())
                            pTarget.SendCharStateSandbag()

                        packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))
                        cPlayer.GetStateManager().CopyFrom(res.sCharState)
                        cPlayer.Broadcast(packet)
                else:
                    resultcode = GAME_SKILL_CANT_CAST_NOW
            else:
                resultcode = GAME_SKILL_YOU_DONT_HAVE_THE_SKILL


    CNtlPacket packetEnd(len(sGU_HTB_START_RES))
    resEnd = packetEnd.GetPacketData()
    resEnd.wOpCode = GU_HTB_START_RES
    resEnd.wResultCode = resultcode
    resEnd.bySkillSlot = req.bySkillSlot
    packetEnd.SetPacketLen(len(sGU_HTB_START_RES))
    g_pApp.Send(GetHandle(), packetEnd)


#-----------------------------------------------------------//
#
#-----------------------------------------------------------//
def RecvHTBRpBallUseReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    if req.byRpBallCount > 0 and cPlayer.GetCurRPBall() < req.byRpBallCount:
        resultcode = GAME_HTB_NOT_ENOUGH_RP_BALL

    CNtlPacket packet(len(sGU_HTB_RP_BALL_USE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_HTB_RP_BALL_USE_RES
    res.byRpBallCount = req.byRpBallCount
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_HTB_RP_BALL_USE_RES))
    g_pApp.Send(GetHandle(), packet)

    if resultcode == GAME_SUCCESS:
        cPlayer.UpdateRpBall(req.byRpBallCount, False, False)
        cPlayer.SetHtbUseBalls(req.byRpBallCount)

        CNtlPacket packet2(len(sGU_HTB_RP_BALL_USED_NFY))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_HTB_RP_BALL_USED_NFY
        res2.hSubject = cPlayer.GetID()
        res2.byRpBallCount = req.byRpBallCount
        packet2.SetPacketLen(len(sGU_HTB_RP_BALL_USED_NFY))
        cPlayer.Broadcast(packet2)

#-----------------------------------------------------------//
# HTB FORWARD REQ
#-----------------------------------------------------------//
def RecvHTBForwardReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    wResultcode = GAME_SUCCESS

    if cPlayer.GetCharStateID() == CHARSTATE_HTB:
        if cPlayer.GetCurrentHtbSkill() < NTL_HTB_MAX_PC_HAVE_HTB_SKILL:
            pHtb = cPlayer.GetHtbSkillManager().GetHtbSkill(cPlayer.GetCurrentHtbSkill())
            if pHtb:
                if pHtb.GetCurrentStep() > pHtb.GetTbldat().bySetCount:
                    wResultcode = GAME_HTB_CANT_FORWARD_ANYMORE
                else:
                    pHtb.SetCurrentStep(pHtb.GetCurrentStep() + 1)

                    pTarget = g_pObjectManager.GetChar(pHtb.GetTarget())
                    if pTarget and pTarget.IsInitialized() and (pTarget.GetCharStateID() == CHARSTATE_SANDBAG or pTarget.GetCharStateID() == CHARSTATE_KNOCKDOWN):
                        #decide htb ball winner
                        if pHtb.GetCurrentStep() == pHtb.GetTbldat().byStop_Point:
                            CNtlPacket packet3(len(sGU_HTB_RP_BALL_RESULT_DECIDED_NFY))
                            res3 = packet3.GetPacketData()
                            res3.wOpCode = GU_HTB_RP_BALL_RESULT_DECIDED_NFY
                            res3.hAttacker = cPlayer.GetID()
                            res3.hWinner = cPlayer.GetID()
                            res3.bHasSubjectRpBallUsed = True
                            res3.bHasTargetRpBallUsed = False
                            res3.bySubjectRpBallUsed = cPlayer.GetHtbUseBalls()
                            res3.byTargetRpBallUsed = 0

                            # decide rp winner
                            if pTarget.IsPC():
                                res3.byTargetRpBallUsed = (pTarget).GetHtbUseBalls()

                                if res3.byTargetRpBallUsed:
                                    res3.bHasTargetRpBallUsed = True

                                    if res3.byTargetRpBallUsed >= res3.bySubjectRpBallUsed:
                                        res3.hWinner = pTarget.GetID()
                                        pHtb.SetAttackFailed(True)

                                pTarget.SendPacket(packet3)

                            cPlayer.SendPacket(packet3)

                            if res3.hWinner != cPlayer.GetID():
                                pHtb.SetHitCount(pHtb.GetTbldat().byStop_Point)

                                CNtlPacket packet2(len(sGU_HTB_LAST_STEP_CHANGED_NFY))
                                res2 = packet2.GetPacketData()
                                res2.wOpCode = GU_HTB_LAST_STEP_CHANGED_NFY
                                res2.byLastStep = pHtb.GetTbldat().byStop_Point
                                res2.hSubject = cPlayer.GetID()
                                packet2.SetPacketLen(len(sGU_HTB_LAST_STEP_CHANGED_NFY))
                                cPlayer.Broadcast(packet2)
                            else:
                                pHtb.SetHitCount(pHtb.GetTbldat().bySetCount + 1)

                        if not pHtb.GetAttackFailed():
                            curState: "sCHARSTATE" = None
                            cPlayer.GetStateManager().CopyTo(curState)

                            # Apply reflect.
                            if curState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[pHtb.GetCurrentStep() - 1].sSkillResult.damageByReflectingCurse > 0.:
                                cPlayer.OnSkillAction(pTarget, curState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[pHtb.GetCurrentStep() - 1].sSkillResult.damageByReflectingCurse, 0, BATTLE_ATTACK_RESULT_REFLECTED_DAMAGE, False)

                            # Apply knockdown.
                            if curState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[pHtb.GetCurrentStep() - 1].sSkillResult.byAttackResult == BATTLE_ATTACK_RESULT_KNOCKDOWN and not pTarget.IsKnockedDown() and not pTarget.IsFainting():
                                CNtlVector vShift(pTarget.GetCurLoc() - cPlayer.GetCurLoc())
                                vShift.y = 0.0
                                vShift.SafeNormalize()
                                vShift *= +NTL_BATTLE_KNOCKDOWN_DISTANCE
                                vShift.CopyTo(curState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[pHtb.GetCurrentStep() - 1].sSkillResult.vShift)
                                pTarget.SendCharStateKnockdown(curState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[pHtb.GetCurrentStep() - 1].sSkillResult.vShift)

                            fDmg = curState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[pHtb.GetCurrentStep() - 1].sSkillResult.effectResult[0].DD_DOT_fDamage

                            # Apply damage.
                            if fDmg > 0.:
                                pTarget.OnSkillAction(cPlayer, fDmg, fDmg, curState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[pHtb.GetCurrentStep() - 1].sSkillResult.byAttackResult, True)

                        #end htb
                        if pHtb.GetCurrentStep() > pHtb.GetTbldat().bySetCount or (pHtb.GetAttackFailed() and pHtb.GetCurrentStep() == pHtb.GetTbldat().byStop_Point + 1):
                            pHtb.SetHitCount(0)
                            pHtb.SetTarget(INVALID_HOBJECT)
                            pTarget.SetHtbSkillCaster(cPlayer.GetID())
                            cPlayer.SetCurrentHtbSkill(INVALID_BYTE)

                            if not pTarget.IsFainting() and not pTarget.IsKnockedDown():
                                pTarget.SendCharStateStanding()

                            if not cPlayer.IsFainting():  #check if faint. Maybe player faint when receiving reflect dmg
                                cPlayer.SendCharStateStanding()
                        else:
                            if pTarget.IsFainting():
                                pHtb.SetHitCount(0)
                                pHtb.SetTarget(INVALID_HOBJECT)
                                pTarget.SetHtbSkillCaster(cPlayer.GetID())
                                cPlayer.SetCurrentHtbSkill(INVALID_BYTE)

                                CNtlPacket packet2(len(sGU_HTB_LAST_STEP_CHANGED_NFY))
                                res2 = packet2.GetPacketData()
                                res2.wOpCode = GU_HTB_LAST_STEP_CHANGED_NFY
                                res2.byLastStep = INVALID_BYTE
                                res2.hSubject = pHtb.GetTarget()
                                packet2.SetPacketLen(len(sGU_HTB_LAST_STEP_CHANGED_NFY))
                                cPlayer.Broadcast(packet2)

                                cPlayer.SendCharStateStanding()
                    else:
                        pHtb.SetHitCount(0)
                        pHtb.SetTarget(INVALID_HOBJECT)

                        if pTarget:
                            pTarget.SetHtbSkillCaster(cPlayer.GetID())

                        cPlayer.SetCurrentHtbSkill(INVALID_BYTE)

                        cPlayer.SendCharStateStanding()

                        CNtlPacket packet2(len(sGU_HTB_LAST_STEP_CHANGED_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_HTB_LAST_STEP_CHANGED_NFY
                        res2.byLastStep = 1
                        res2.hSubject = cPlayer.GetID()
                        packet2.SetPacketLen(len(sGU_HTB_LAST_STEP_CHANGED_NFY))
                        cPlayer.Broadcast(packet2)
            else:
                wResultcode = GAME_HTB_YOU_HAVE_NO_RELATION_WITH_HTB
        else:
            wResultcode = GAME_HTB_YOU_HAVE_NO_RELATION_WITH_HTB

    CNtlPacket packetEnd(len(sGU_HTB_FORWARD_RES))
    resEnd = packetEnd.GetPacketData()
    resEnd.wOpCode = GU_HTB_FORWARD_RES
    resEnd.wResultCode = wResultcode
    packetEnd.SetPacketLen(len(sGU_HTB_FORWARD_RES))
    g_pApp.Send(GetHandle(), packetEnd)

#-----------------------------------------------------------//
#	START/STOP CHARGING RP
#-----------------------------------------------------------//
def RecvRpCharge(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    if req.bCharge:  #Start charging
        # check charstate-id
        if cPlayer.GetStateManager().CanCharStateTransition(CHARSTATE_CHARGING) == False:
            ERR_LOG(LOG_USER, "Player %u tried charging in wrong state %u", cPlayer.GetCharID(), cPlayer.GetCharStateID())
            return  # return

        qwCondition = cPlayer.GetStateManager().GetConditionState()
        # check char condition
        if BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_TAUNT) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_DIRECT_PLAY) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_CONFUSED) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_TERROR) or BIT_FLAG_TEST(qwCondition, CHARCOND_CHARGING_BLOCKED) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_FAKE_DEATH) /* or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_RABIES)*/ or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_DRUNK):
            ERR_LOG(LOG_USER, "Player %u tried charging in wrong condition (flag)%u", cPlayer.GetCharID(), qwCondition)
            return

        byAspectState = cPlayer.GetAspectStateId()
        if byAspectState == ASPECTSTATE_SPINNING_ATTACK or byAspectState == ASPECTSTATE_VEHICLE or byAspectState == ASPECTSTATE_ROLLING_ATTACK:
            ERR_LOG(LOG_USER, "Player %u tried charging in wrong aspect state %u", cPlayer.GetCharID(), byAspectState)
            return

        if cPlayer.GetAirState() == AIR_STATE_ON:
            ERR_LOG(LOG_USER, "Player %u tried charging in air state", cPlayer.GetCharID())
            return

        #check if player has skill
        if cPlayer.GetSkillManager().FindSkillWithSystemEffectCode(PASSIVE_CHARGE) == None:
            ERR_LOG(LOG_USER, "Player %u try to use charge skill but dont have that skill !!!", cPlayer.GetCharID())
            return

        cPlayer.GetStateManager().ChangeCharState(CHARSTATE_CHARGING, None, True)
    else:  #Stop charging
        if cPlayer.IsCharging():  #Only change state if player is still charging
            cPlayer.SendCharStateStanding()
#-----------------------------------------------------------//
#	START/STOP BLOCKING
#-----------------------------------------------------------//
def RecvBlockMode(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    if req.bIsOn:
        # check charstate-id
        if cPlayer.GetStateManager().CanCharStateTransition(CHARSTATE_GUARD) == False:
            ERR_LOG(LOG_USER, "Player %u tried guard in wrong state %u", cPlayer.GetCharID(), cPlayer.GetCharStateID())
            return  # return

        qwCondition = cPlayer.GetStateManager().GetConditionState()
        # check char condition
        if BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_TAUNT) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_DIRECT_PLAY) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_CONFUSED) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_TERROR) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_FAKE_DEATH) /* or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_RABIES)*/ or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_DRUNK):
            ERR_LOG(LOG_USER, "Player %u tried guard in wrong condition (flag)%u", cPlayer.GetCharID(), qwCondition)
            return

        byAspectState = cPlayer.GetAspectStateId()
        if byAspectState == ASPECTSTATE_SPINNING_ATTACK or byAspectState == ASPECTSTATE_VEHICLE or byAspectState == ASPECTSTATE_ROLLING_ATTACK:
            ERR_LOG(LOG_USER, "Player %u tried guard in wrong aspect state %u", cPlayer.GetCharID(), byAspectState)
            return

        if cPlayer.GetAirState() == AIR_STATE_ON:
            ERR_LOG(LOG_USER, "Player %u tried guard in air state", cPlayer.GetCharID())
            return

        if cPlayer.StartGuard():
            cPlayer.ChangeAttackProgress(False)
            cPlayer.SetAttackTarget(INVALID_HOBJECT)
    else:
        if cPlayer.GetCharStateID() == CHARSTATE_GUARD:
            cPlayer.SendCharStateStanding()

#--------------------------------------------------------------------------------------//
#		RECEIVE SKILL TARGETS
#--------------------------------------------------------------------------------------//
def RecvSkillTargetList(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if not cPlayer or not cPlayer.IsInitialized():
        return

    if req.byAvatarType == DBO_AVATAR_TYPE_AVATAR:
        if cPlayer.IsCastingSkill() and cPlayer.GetSkillManager().IsCastingFinished():  #check if player is casting the skill && casting finished
            pSkill = cPlayer.GetSkillManager().FindSkill(cPlayer.GetSkillManager().GetCurSkillTblidx())
            if pSkill:
                cPlayer.GetSkillManager().SetCastingFinished(False)
                cPlayer.GetSkillManager().SetCurSkillTblidx(INVALID_TBLIDX)

                byTargetCount = req.byApplyTargetCount

                if byTargetCount > pSkill.GetOriginalTableData().byApply_Target_Max:
                    byTargetCount = pSkill.GetOriginalTableData().byApply_Target_Max

                pSkill.CastSkill(req.ahApplyTarget[0], byTargetCount, req.ahApplyTarget)
        else:
            ERR_LOG(LOG_USER, "HACK-ATTEMPT!! Player is still in casting. Should not receive this packet. Player %u", cPlayer.GetCharID())

#-----------------------------------------------------------//
# GMT UPDATES
#-----------------------------------------------------------//
def RecvGmtUpdateReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_GMT_UPDATE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_GMT_UPDATE_RES
    res.wResultCode = GAME_SUCCESS
    #	res->sNext = req->sNext;
    packet.SetPacketLen(len(sGU_GMT_UPDATE_RES))
    g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		ADD WAR FOG INFO (MAP)
#--------------------------------------------------------------------------------------//
def RecvWarFogUpdateReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp
    req = pPacket.GetPacketData()

    ResultCode = GAME_SUCCESS
    contentTblidx = INVALID_TBLIDX

    if cPlayer.GetCurWorld() == None:
        ResultCode = GAME_WORLD_NOT_FOUND
    else:
        obj = cPlayer.GetCurWorld().FindStaticObject(req.hObject)
        if obj == None:
            ResultCode = GAME_COMMON_CANT_FIND_OBJECT
        elif cPlayer.IsInRange(obj.GetCurLoc(), 30.0) == False:
            ResultCode = GAME_TARGET_TOO_FAR
        elif cPlayer.CheckWarFog(obj.GetContent()):
            ResultCode = GAME_WARFOG_ARLEADY_ADDED

        elif cPlayer.AddWarFogFlag(obj.GetContent()) == False:  #add warfog and check if success
            ResultCode = GAME_FAIL
        else:
            contentTblidx = obj.GetContent()

    if ResultCode == GAME_SUCCESS:
        CNtlPacket packetQry(len(sGQ_WAR_FOG_UPDATE_REQ))
        resQry = packetQry.GetPacketData()
        resQry.wOpCode = GQ_WAR_FOG_UPDATE_REQ
        resQry.charID = cPlayer.GetCharID()
        resQry.contentsTblidx = contentTblidx
        memcpy(resQry.sInfo.achWarFogFlag, cPlayer.GetWarFogFlag(), len(resQry.sInfo.achWarFogFlag))
        packetQry.SetPacketLen(len(sGQ_WAR_FOG_UPDATE_REQ))
        app.SendTo(app.GetQueryServerSession(), packetQry)

    CNtlPacket packet(len(sGU_WAR_FOG_UPDATE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_WAR_FOG_UPDATE_RES
    res.handle = req.hObject
    res.wResultCode = ResultCode
    packet.SetPacketLen(len(sGU_WAR_FOG_UPDATE_RES))
    app.Send(GetHandle(), packet)

def RecvCharDashKeyBoard(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    if cPlayer.GetCurEP() == 0:
        ERR_LOG(LOG_USER, "Player %u try to use dash skill but dont have any EP !!!", cPlayer.GetCharID())
        return

    if cPlayer.GetFacingHandle() != INVALID_HOBJECT:
        ERR_LOG(LOG_USER, "Player %u received dash packet while facing an NPC", cPlayer.GetCharID())
        return  # error handling

    vLoc: "CNtlVector" = None
    NtlLocationDecompress(req.vCurLoc, vLoc.x, vLoc.y, vLoc.z)

    # to do: speed hack check

    if cPlayer.GetMoveFlag() != NTL_MOVE_FLAG_WALK and cPlayer.GetMoveFlag() != NTL_MOVE_FLAG_RUN and cPlayer.GetMoveFlag() != NTL_MOVE_FLAG_JUMP and cPlayer.GetMoveFlag() != NTL_MOVE_FLAG_INVALID:
        ERR_LOG(LOG_USER, "Player %u unable to dash because move flag %u is wrong", cPlayer.GetCharID(), cPlayer.GetMoveFlag())
        return

    # check aspect-state
    byAspect = cPlayer.GetAspectStateId()
    if byAspect != ASPECTSTATE_SUPER_SAIYAN and byAspect != ASPECTSTATE_KAIOKEN and byAspect != ASPECTSTATE_INVALID:
        ERR_LOG(LOG_USER, "Player %u has invalid aspectstate ID", cPlayer.GetCharID(), byAspect)
        return

    # check char-state
    if cPlayer.GetStateManager().CanCharStateTransition(CHARSTATE_DASH_PASSIVE) == False:
        ERR_LOG(LOG_USER, "Player %u cant go CHARSTATE_DASH_PASSIVE with current state %u ", cPlayer.GetCharID(), cPlayer.GetCharStateID())
        return

    qwCondition = cPlayer.GetStateManager().GetConditionState()
    # check char condition
    if BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_TAUNT) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_DIRECT_PLAY) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_CONFUSED) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_TERROR) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_FAKE_DEATH) /* or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_RABIES)*/ or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_DRUNK):
        ERR_LOG(LOG_USER, "Player %u tried dash in wrong condition (flag)%u", cPlayer.GetCharID(), qwCondition)
        return

    # check air
    if cPlayer.GetAirState() == AIR_STATE_ON:
        ERR_LOG(LOG_USER, "Player %u tried dash in air state", cPlayer.GetCharID())
        return

    pSkill = cPlayer.GetSkillManager().FindSkillWithSystemEffectCode(PASSIVE_DASH)
    if pSkill == None:  #check if player has skill
        ERR_LOG(LOG_USER, "Player %u try to use dash skill but dont have that skill !!!", cPlayer.GetCharID())
        return

    if IsDashPossible(req.byMoveDirection) and cPlayer.SetCurLoc(vLoc, cPlayer.GetCurWorld()):
        # get required EP
        wRequiredEP = pSkill.GetOriginalTableData().wRequire_EP
        cPlayer.GetDashPassiveRequiredEP(pSkill, pSkill.GetOriginalTableData().dwCoolTimeInMilliSecs, wRequiredEP)

        cPlayer.UpdateCurEP(wRequiredEP, False, False)  #update ep

        sDir: "CNtlVector" = None
        NtlDirectionDecompress(req.vCurDir, sDir.x, sDir.y, sDir.z)
        if sDir.IsInvalid() == False:  # check if valid direction
            cPlayer.SetCurDir(sDir)

        CNtlVector destLoc(vLoc)
        fDashDist = 0.5

        if req.byMoveDirection == NTL_MOVE_F:
            fDashDist = Dbo_GetMaxDashDistanceForward(cPlayer.GetWalkingSpeed(), cPlayer.GetRunSpeed())
            destLoc += cPlayer.GetCurDir() * fDashDist
        elif req.byMoveDirection == NTL_MOVE_B:
            fDashDist = Dbo_GetMaxDashDistanceBackwardLeftRight(cPlayer.GetWalkingSpeed(), cPlayer.GetRunSpeed())
            destLoc += RotateVector180Degree(cPlayer.GetCurDir()) * fDashDist
        elif req.byMoveDirection == NTL_MOVE_L:
            fDashDist = Dbo_GetMaxDashDistanceBackwardLeftRight(cPlayer.GetWalkingSpeed(), cPlayer.GetRunSpeed())
            destLoc += RotateVector90DegreeToLeft(cPlayer.GetCurDir()) * fDashDist
        else:
            fDashDist = Dbo_GetMaxDashDistanceBackwardLeftRight(cPlayer.GetWalkingSpeed(), cPlayer.GetRunSpeed())
            destLoc += RotateVector90DegreeToRight(cPlayer.GetCurDir()) * fDashDist

        # check dest location
        if destLoc.IsInvalid() or cPlayer.IsLocInWorldBoundary(destLoc, cPlayer.GetCurWorld()) == False:
            ERR_LOG(LOG_USER, "Player %u dest loc %f %f %f is invalid", cPlayer.GetCharID(), destLoc.x, destLoc.y, destLoc.z)
            destLoc = cPlayer.GetCurLoc()

        #set dash state
        CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
        res = packet.GetPacketData()
        res.wOpCode = GU_UPDATE_CHAR_STATE
        res.handle = cPlayer.GetID()
        res.sCharState.sCharStateBase.byStateID = CHARSTATE_DASH_PASSIVE
        cPlayer.GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
        cPlayer.GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
        cPlayer.GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
        res.sCharState.sCharStateBase.eAirState = AIR_STATE_OFF
        res.sCharState.sCharStateBase.bFightMode = cPlayer.GetFightMode()
        res.sCharState.sCharStateBase.dwConditionFlag = cPlayer.GetConditionState()
        res.sCharState.sCharStateBase.dwStateTime = 0
        res.sCharState.sCharStateDetail.sCharStateDashPassive.byMoveDirection = req.byMoveDirection
        destLoc.CopyTo(res.sCharState.sCharStateDetail.sCharStateDashPassive.vDestLoc)
        cPlayer.GetStateManager().CopyFrom(res.sCharState)

        cPlayer.Broadcast(packet, cPlayer)  #send packet no matter what. Dont need to send to myself otherwise there will be issues when getting kd'ed while dashing
    else:
        ERR_LOG(LOG_HACK, "Player: %u seems to be location hacking. CurLoc: %f, %f, %f NewLoc: %f %f %f", cPlayer.GetCharID(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().y, cPlayer.GetCurLoc().z, vLoc.x, vLoc.y, vLoc.z)

def RecvCharDashMouse(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    if cPlayer.GetCurEP() == 0:
        ERR_LOG(LOG_USER, "Player %u try to use dash skill but dont have any EP !!!", cPlayer.GetCharID())
        return

    if cPlayer.GetFacingHandle() != INVALID_HOBJECT:
        ERR_LOG(LOG_USER, "Player %u received dash packet while facing an NPC", cPlayer.GetCharID())
        return  # error handling

    # to do: speed hack check

    if cPlayer.GetMoveFlag() != NTL_MOVE_FLAG_WALK and cPlayer.GetMoveFlag() != NTL_MOVE_FLAG_RUN and cPlayer.GetMoveFlag() != NTL_MOVE_FLAG_JUMP and cPlayer.GetMoveFlag() != NTL_MOVE_FLAG_INVALID:
        ERR_LOG(LOG_USER, "Player %u unable to dash because move flag %u is wrong", cPlayer.GetCharID(), cPlayer.GetMoveFlag())
        return

    # check aspect state
    byAspect = cPlayer.GetAspectStateId()
    if byAspect != ASPECTSTATE_SUPER_SAIYAN and byAspect != ASPECTSTATE_KAIOKEN and byAspect != ASPECTSTATE_INVALID:
        ERR_LOG(LOG_USER, "Player %u has invalid aspectstate ID", cPlayer.GetCharID(), byAspect)
        return

    # check state
    if cPlayer.GetStateManager().CanCharStateTransition(CHARSTATE_DASH_PASSIVE) == False:
        ERR_LOG(LOG_USER, "Player %u cant go CHARSTATE_DASH_PASSIVE with current state %u", cPlayer.GetCharID(), cPlayer.GetCharStateID())
        return

    qwCondition = cPlayer.GetStateManager().GetConditionState()
    # check char condition
    if BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_TAUNT) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_DIRECT_PLAY) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_CONFUSED) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_TERROR) or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_FAKE_DEATH) /* or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_RABIES)*/ or BIT_FLAG_TEST(qwCondition, CHARCOND_FLAG_DRUNK):
        ERR_LOG(LOG_USER, "Player %u tried dash in wrong condition (flag)%u", cPlayer.GetCharID(), qwCondition)
        return

    # check air
    if cPlayer.GetAirState() == AIR_STATE_ON:
        ERR_LOG(LOG_USER, "Player %u tried dash in air state", cPlayer.GetCharID())
        return

    # check if has skill
    pSkill = cPlayer.GetSkillManager().FindSkillWithSystemEffectCode(PASSIVE_DASH)
    if pSkill == None:  #check if player has skill
        ERR_LOG(LOG_USER, "Player %u try to use dash skill but dont have that skill !!!", cPlayer.GetCharID())
        self.Disconnect(False)
        return

    if IsDashPossible(NTL_MOVE_F):
        # check EP
        wRequiredEP = pSkill.GetOriginalTableData().wRequire_EP
        cPlayer.GetDashPassiveRequiredEP(pSkill, pSkill.GetOriginalTableData().dwCoolTimeInMilliSecs, wRequiredEP)

        cPlayer.UpdateCurEP(wRequiredEP, False, False)  #update ep


        vDestLoc: "CNtlVector" = None
        NtlLocationDecompress(req.vDestLoc, vDestLoc.x, vDestLoc.y, vDestLoc.z)

        # check dest location
        if vDestLoc.IsInvalid() or cPlayer.IsLocInWorldBoundary(vDestLoc, cPlayer.GetCurWorld()) == False:
            ERR_LOG(LOG_USER, "Player %u dest loc %f %f %f is invalid", cPlayer.GetCharID(), vDestLoc.x, vDestLoc.y, vDestLoc.z)
            vDestLoc = cPlayer.GetCurLoc()

        CNtlVector vPos(cPlayer.GetCurLoc())

        # set current direction
        vNewDir: "CNtlVector" = None
        vNewDir.x = vDestLoc.x - vPos.x
        vNewDir.y = vDestLoc.y - vPos.y
        vNewDir.z = vDestLoc.z - vPos.z

        if cPlayer.IsInRange(vDestLoc, NTL_DASH_DISTANCE_F + DBO_DISTANCE_CHECK_TOLERANCE) == False:  # 10 bonus
            ERR_LOG(LOG_USER, "Player %u tried to dash further than limit %f", cPlayer.GetCharID(), NTL_DASH_DISTANCE_F)

            vDestLoc.x = vPos.x + vNewDir.x * NTL_DASH_DISTANCE_F
            vDestLoc.y = vPos.y + vNewDir.y * NTL_DASH_DISTANCE_F
            vDestLoc.z = vPos.z + vNewDir.z * NTL_DASH_DISTANCE_F

        CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
        res = packet.GetPacketData()
        res.wOpCode = GU_UPDATE_CHAR_STATE
        res.handle = cPlayer.GetID()
        res.sCharState.sCharStateBase.byStateID = CHARSTATE_DASH_PASSIVE
        cPlayer.GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
        vPos.CopyTo(res.sCharState.sCharStateBase.vCurLoc)
        vNewDir.CopyTo(res.sCharState.sCharStateBase.vCurDir)
        res.sCharState.sCharStateBase.eAirState = AIR_STATE_OFF
        res.sCharState.sCharStateBase.bFightMode = cPlayer.GetFightMode()
        res.sCharState.sCharStateBase.dwConditionFlag = cPlayer.GetConditionState()
        res.sCharState.sCharStateBase.dwStateTime = 0
        res.sCharState.sCharStateDetail.sCharStateDashPassive.byMoveDirection = NTL_MOVE_F
        vDestLoc.CopyTo(res.sCharState.sCharStateDetail.sCharStateDashPassive.vDestLoc)
        packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))
        cPlayer.GetStateManager().CopyFrom(res.sCharState)

        cPlayer.Broadcast(packet, cPlayer)  #send packet no matter what. Dont need to send to myself otherwise there will be issues when getting kd'ed while dashing

def RecvCharDashAir(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    if req.byMoveDirection == NTL_MOVE_F or req.byMoveDirection == NTL_MOVE_F_TURN_L or req.byMoveDirection == NTL_MOVE_F_TURN_R:
        if cPlayer.GetAirState() == AIR_STATE_ON:
            vLoc: "CNtlVector" = None
            NtlLocationDecompress(req.vCurLoc, vLoc.x, vLoc.y, vLoc.z)

            if cPlayer.SetCurLoc(vLoc, cPlayer.GetCurWorld()):
                sDir: "sVECTOR3" = None
                NtlDirectionDecompress(req.vCurDir, sDir.x, sDir.y, sDir.z)
                cPlayer.SetCurDir(sDir)

                cPlayer.SetCanAirAccel(False)
                cPlayer.SetAirDashStartTime(app.GetCurTickCount())
                cPlayer.SendCharStateAirDashAccel(req.byMoveDirection, NTL_MOVE_FLAG_FLY_DASH)
            else:
                ERR_LOG(LOG_HACK, "Player: %u seems to be location hacking. CurLoc: %f, %f, %f NewLoc: %f %f %f", cPlayer.GetCharID(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().y, cPlayer.GetCurLoc().z, vLoc.x, vLoc.y, vLoc.z)
        else:
            ERR_LOG(LOG_HACK, "Player: %u is not air state", cPlayer.GetCharID())
    else:
        ERR_LOG(LOG_HACK, "Player: %u sent wrong move direction(%u)", cPlayer.GetCharID(), req.byMoveDirection)

def RecvCharAirAccel(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    if req.byMoveDirection == NTL_MOVE_F or req.byMoveDirection == NTL_MOVE_F_TURN_L or req.byMoveDirection == NTL_MOVE_F_TURN_R:
        if cPlayer.GetAirState() == AIR_STATE_ON:
            if cPlayer.GetMoveFlag() == NTL_MOVE_FLAG_FLY_ACCEL:  # Check if in accel state
                vLoc: "CNtlVector" = None
                NtlLocationDecompress(req.vCurLoc, vLoc.x, vLoc.y, vLoc.z)

                if cPlayer.SetCurLoc(vLoc, cPlayer.GetCurWorld()):
                    sDir: "sVECTOR3" = None
                    NtlDirectionDecompress(req.vCurDir, sDir.x, sDir.y, sDir.z)
                    cPlayer.SetCurDir(sDir)

                    cPlayer.SendCharStateAirDashAccel(req.byMoveDirection, NTL_MOVE_FLAG_FLY_ACCEL)
                else:
                    ERR_LOG(LOG_HACK, "Player: %u seems to be location hacking. CurLoc: %f, %f, %f NewLoc: %f %f %f", cPlayer.GetCharID(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().y, cPlayer.GetCurLoc().z, vLoc.x, vLoc.y, vLoc.z)
            else:
                ERR_LOG(LOG_HACK, "Player: %u is not accel state", cPlayer.GetCharID())
        else:
            ERR_LOG(LOG_HACK, "Player: %u is not air state", cPlayer.GetCharID())
    else:
        ERR_LOG(LOG_HACK, "Player: %u sent wrong move direction(%u)", cPlayer.GetCharID(), req.byMoveDirection)

#--------------------------------------------------------------------------------------//
#	NetPY Shop start
#--------------------------------------------------------------------------------------//
def RecvNetPyStartReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    CNtlPacket packet(len(sGU_SHOP_NETPYITEM_START_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_SHOP_NETPYITEM_START_RES
    res.wResultCode = GAME_SUCCESS
    res.byType = 1
    packet.SetPacketLen(len(sGU_SHOP_NETPYITEM_START_RES))
    g_pApp.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#	NetPY Shop end
#--------------------------------------------------------------------------------------//
def RecvNetPyEndReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    CNtlPacket packet(len(sGU_SHOP_NETPYITEM_END_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_SHOP_NETPYITEM_END_RES
    res.wResultCode = GAME_SUCCESS
    packet.SetPacketLen(len(sGU_SHOP_NETPYITEM_END_RES))
    g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#	NetPY Shop add points by time
#--------------------------------------------------------------------------------------//
def RecvNetPyPointsAddByTime(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    if cPlayer.GetNetPy() + NETPY_POINTS_REWARD > NETPY_MAX_SHOPPOINTS:
        return

    app = g_pApp

    if cPlayer.GetLastNetpyRewardTime() > 0:
        if (app.GetTime() - cPlayer.GetLastNetpyRewardTime()) < (NETPY_POINTS_TIME_REWARD - 1) * 60:
            print("FAIL TIME: %i GETTIME: %i , CURRENTTICK: %i", (app.GetTime() - cPlayer.GetLastNetpyRewardTime()), app.GetTime())
            return


    cPlayer.SetLastNetpyRewardTime(app.GetTime())

    cPlayer.UpdateNetPy(cPlayer.GetNetPy() + NETPY_POINTS_REWARD, NETPY_POINTS_REWARD, True)

#--------------------------------------------------------------------------------------//
#	World map status // packet received when open world map (m button)
#--------------------------------------------------------------------------------------//
def RecvWorldMapStatus(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    #printf("bIsWorldMapOpen %i, worldMapZoneId %u \n", req->bIsWorldMapOpen, req->worldMapZoneId);

    if req.bIsWorldMapOpen:
        g_pBusSystem.AddPlayerSync(cPlayer, req.worldMapZoneId)
    else:
        g_pBusSystem.RemovePlayerSync(cPlayer)
#--------------------------------------------------------------------------------------//
#	move cash item to inventory
#--------------------------------------------------------------------------------------//
def RecvCashItemMoveReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    brief = cPlayer.GetCashShopItem(req.qwProductId)
    if brief:
        hlsitem = g_pTableContainer.GetHLSItemTable().FindData(brief.HLSitemTblidx)
        if hlsitem:
            pItemTbldat = g_pTableContainer.GetItemTable().FindData(hlsitem.itemTblidx)
            if pItemTbldat:
                std.pair<BYTE, BYTE> pairInv = cPlayer.GetPlayerItemContainer().GetEmptyInventory()
                if pairInv.first != INVALID_BYTE and pairInv.second != INVALID_BYTE:
                    cPlayer.GetPlayerItemContainer().AddReservedInventory(pairInv.first, pairInv.second)  #mark that place and pos is reserved

                    CNtlPacket packetQry(len(sGQ_CASHITEM_MOVE_REQ))
                    resQry = packetQry.GetPacketData()
                    resQry.wOpCode = GQ_CASHITEM_MOVE_REQ
                    resQry.accountId = cPlayer.GetAccountID()
                    resQry.charId = cPlayer.GetCharID()
                    resQry.handle = cPlayer.GetID()
                    resQry.qwProductId = req.qwProductId

                    .ZeroMemory(resQry.sData.awchMaker, len(resQry.sData.awchMaker))
                    resQry.sData.byCurrentDurability = pItemTbldat.byDurability
                    resQry.sData.byDurationType = pItemTbldat.byDurationType
                    resQry.sData.nUseStartTime = 0
                    resQry.sData.nUseEndTime = 0
                    if resQry.sData.byDurationType == eDURATIONTYPE_FLATSUM:
                        resQry.sData.nUseStartTime = app.GetTime()
                        resQry.sData.nUseEndTime = resQry.sData.nUseStartTime + pItemTbldat.dwUseDurationMax
                    resQry.sData.byGrade = ITEM_GRADE_LEVEL_0
                    resQry.sData.byPlace = pairInv.first
                    resQry.sData.byPos = pairInv.second
                    resQry.sData.byRank = pItemTbldat.byRank

                    # If item has no duration, make it account bound.
                    if resQry.sData.nUseStartTime == 0:
                        resQry.sData.byRestrictState = ITEM_RESTRICT_STATE_TYPE_ACCOUNT_GET

                    resQry.sData.byStack = brief.byStackCount
                    resQry.sData.sOptionSet.Init()
                    resQry.sData.tblItem = pItemTbldat.tblidx

                    packetQry.SetPacketLen(len(sGQ_CASHITEM_MOVE_REQ))
                    app.SendTo(app.GetQueryServerSession(), packetQry)

                    return
                else:
                    resultcode = GAME_ITEM_INVEN_FULL
            else:
                resultcode = GAME_COMMON_CAN_NOT_FIND_TABLE_DATA
        else:
            resultcode = GAME_COMMON_CAN_NOT_FIND_TABLE_DATA
    else:
        resultcode = GAME_CASHITEM_NOT_FOUND

    CNtlPacket packet(len(sGU_CASHITEM_MOVE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_CASHITEM_MOVE_RES
    res.qwProductId = req.qwProductId
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_CASHITEM_MOVE_RES))
    app.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#	use cash item
#--------------------------------------------------------------------------------------//
def RecvCashItemUseReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    item = cPlayer.GetCashShopItem(req.qwProductId)
    if item:
        hlsitem = g_pTableContainer.GetHLSItemTable().FindData(item.HLSitemTblidx)
        if hlsitem:
            pItemTbldat = g_pTableContainer.GetItemTable().FindData(hlsitem.itemTblidx)
            if pItemTbldat:
                #	printf("pItemTbldat->tblidx %u, pItemTbldat->byItem_Type %u, pItemTbldat->byItemGroup %u, pItemTbldat->byCommonPointType %u \n", pItemTbldat->tblidx, pItemTbldat->byItem_Type, pItemTbldat->byItemGroup, pItemTbldat->byCommonPointType);
                if pItemTbldat.byCommonPointType == 2:  #update wagu coin for cash shop
                    if pItemTbldat.byItem_Type == ITEM_TYPE_WAREHOUSE:
                        if cPlayer.GetPlayerItemContainer().GetItem(CONTAINER_TYPE_BANKSLOT, BANK_TABLE_TYPE_PUBLIC) == None:
                            CNtlPacket packetQry(len(sGQ_CASHITEM_PUBLIC_BANK_ADD_REQ))
                            resQry = packetQry.GetPacketData()
                            resQry.wOpCode = GQ_CASHITEM_PUBLIC_BANK_ADD_REQ
                            resQry.accountID = cPlayer.GetAccountID()
                            resQry.charId = cPlayer.GetCharID()
                            resQry.handle = cPlayer.GetID()
                            resQry.dwProductId = req.qwProductId
                            resQry.hlsItemNo = item.HLSitemTblidx
                            resQry.itemNo = pItemTbldat.tblidx
                            resQry.byPlace = CONTAINER_TYPE_BANKSLOT
                            resQry.byPosition = BANK_TABLE_TYPE_PUBLIC
                            resQry.byRank = pItemTbldat.byRank
                            resQry.byDurationType = pItemTbldat.byDurationType
                            resQry.nUseStartTime = app.GetTime()
                            resQry.nUseEndTime = resQry.nUseStartTime + pItemTbldat.dwUseDurationMax
                            packetQry.SetPacketLen(len(sGQ_CASHITEM_PUBLIC_BANK_ADD_REQ))
                            app.SendTo(app.GetQueryServerSession(), packetQry)

                            cPlayer.GetPlayerItemContainer().AddReservedInventory(CONTAINER_TYPE_BANKSLOT, BANK_TABLE_TYPE_PUBLIC)

                            return
                        else:
                            resultcode = CASHITEM_FAIL_BANK_ALREADY_EXIST

                    else:
                        pUseItemTbldat = g_pTableContainer.GetUseItemTable().FindData(pItemTbldat.Use_Item_Tblidx)
                        if pUseItemTbldat:
                            if app.GetChatServerSession():
                                CNtlPacket packetQry(len(sGQ_WAGUWAGUMACHINE_COIN_INCREASE_REQ))
                                resQry = packetQry.GetPacketData()
                                resQry.wOpCode = GQ_WAGUWAGUMACHINE_COIN_INCREASE_REQ
                                resQry.handle = cPlayer.GetID()
                                resQry.accountId = cPlayer.GetAccountID()
                                resQry.characterId = cPlayer.GetCharID()
                                resQry.wWaguCoin = pUseItemTbldat.aSystem_Effect_Value[0]
                                resQry.qwProductId = req.qwProductId
                                packetQry.SetPacketLen(len(sGQ_WAGUWAGUMACHINE_COIN_INCREASE_REQ))
                                app.SendTo(app.GetQueryServerSession(), packetQry)

                                return
                            else:
                                resultcode = GAME_COMMON_CANT_DO_THAT_FOR_SOME_REASON
                        else:
                            resultcode = GAME_CASHITEM_NOT_FOUND
                else:
                    resultcode = GAME_FAIL
            else:
                resultcode = GAME_CASHITEM_NOT_FOUND
        else:
            resultcode = GAME_CASHITEM_NOT_FOUND
    else:
        resultcode = GAME_CASHITEM_NOT_FOUND

    CNtlPacket packet(len(sGU_CASHITEM_USE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_CASHITEM_USE_RES
    res.wResultCode = resultcode
    res.qwProductId = req.qwProductId
    packet.SetPacketLen(len(sGU_CASHITEM_USE_RES))
    app.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#	cashitem HLS Shop start
#--------------------------------------------------------------------------------------//
def RecvCashItemHlsStartReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    CNtlPacket packet(len(sGU_CASHITEM_HLSHOP_START_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_CASHITEM_HLSHOP_START_RES
    res.wResultCode = GAME_SUCCESS
    res.dwRemainAmount = cPlayer.GetItemShopCash()
    packet.SetPacketLen(len(sGU_CASHITEM_HLSHOP_START_RES))
    g_pApp.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#	cashitem HLS Shop end
#--------------------------------------------------------------------------------------//
def RecvCashItemHlsEndReq(self, pPacket) -> None:
    CNtlPacket packet(len(sGU_CASHITEM_HLSHOP_END_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_CASHITEM_HLSHOP_END_RES
    res.wResultCode = GAME_SUCCESS
    packet.SetPacketLen(len(sGU_CASHITEM_HLSHOP_END_RES))
    g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#	cashitem HLS Shop refresh
#--------------------------------------------------------------------------------------//
def RecvCashItemHlsRefreshReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    dwCurTick = app.GetCurTickCount()

    #check if can refresh again
    if cPlayer.GetCashShopRefresh() < dwCurTick:
        cPlayer.SetCashShopRefresh(dwCurTick + NTL_CASHITEM_RELOAD_TIME)  # set timer to not allow refresh within next minute

        CNtlPacket packet(len(sGQ_CASHITEM_HLSHOP_REFRESH_REQ))
        res = packet.GetPacketData()
        res.wOpCode = GQ_CASHITEM_HLSHOP_REFRESH_REQ
        res.accountId = cPlayer.GetAccountID()
        res.charId = cPlayer.GetCharID()
        res.handle = cPlayer.GetID()
        packet.SetPacketLen(len(sGQ_CASHITEM_HLSHOP_REFRESH_REQ))
        app.SendTo(app.GetQueryServerSession(), packet)
    else:
        CNtlPacket packet(len(sGU_CASHITEM_HLSHOP_REFRESH_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_CASHITEM_HLSHOP_REFRESH_RES
        res.wResultCode = GAME_SUCCESS
        res.dwRemainAmount = cPlayer.GetItemShopCash()
        packet.SetPacketLen(len(sGU_CASHITEM_HLSHOP_REFRESH_RES))
        g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#	cashitem buy
#--------------------------------------------------------------------------------------//
def RecvCashItemBuyReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    hlsitem = g_pTableContainer.GetHLSItemTable().FindData(req.dwIdxHlsTable)

    resultcode = GAME_SUCCESS

    if hlsitem and hlsitem.bOnSale == True:
        if hlsitem.dwCash <= cPlayer.GetItemShopCash():
            bycount = hlsitem.byStackCount

            cPlayer.SetCashShopRefresh(app.GetCurTickCount() + NTL_CASHITEM_RELOAD_TIME)  # set timer to not allow refresh cash shop within next minute

            CNtlPacket packetQry(len(sGQ_CASHITEM_BUY_REQ))
            resQry = packetQry.GetPacketData()
            resQry.wOpCode = GQ_CASHITEM_BUY_REQ
            resQry.accountId = cPlayer.GetAccountID()
            resQry.characterId = cPlayer.GetCharID()
            resQry.handle = cPlayer.GetID()
            resQry.byCount = bycount
            resQry.dwPrice = hlsitem.dwCash
            resQry.HLSitemTblidx = hlsitem.tblidx
            packetQry.SetPacketLen(len(sGQ_CASHITEM_BUY_REQ))
            app.SendTo(app.GetQueryServerSession(), packetQry)

            return
        else:
            resultcode = CASHITEM_FAIL_NEED_MORE_CASH
    else:
        resultcode = GAME_CASHITEM_NOT_FOUND

    CNtlPacket packet(len(sGU_CASHITEM_BUY_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_CASHITEM_BUY_RES
    res.dwRemainAmount = cPlayer.GetItemShopCash()
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_CASHITEM_BUY_RES))
    app.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#	cashitem SEND GIFT
#--------------------------------------------------------------------------------------//
def RecvCashItemSendGiftReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    hlsitem = g_pTableContainer.GetHLSItemTable().FindData(req.dwIdxHlsTable)

    resultcode = GAME_SUCCESS

    chname = Ntl_WC2MB(req.wchName)
    charname = chname

    if charname.length() < NTL_MIN_SIZE_CHAR_NAME:
        resultcode = CHARACTER_TOO_SHORT_NAME
    elif charname.length() > NTL_MAX_SIZE_CHAR_NAME:
        resultcode = CHARACTER_TOO_LONG_NAME
    elif charname.find_first_not_of("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ01234567890") != str.npos:
        resultcode = CHARACTER_BLOCK_STRING_INCLUDED

    elif _wcsicmp(cPlayer.GetCharName(), req.wchName) != 0:
        if hlsitem and hlsitem.bOnSale:
            if hlsitem.dwCash <= cPlayer.GetItemShopCash():
                bycount = hlsitem.byStackCount

                cPlayer.SetCashShopRefresh(app.GetCurTickCount() + NTL_CASHITEM_RELOAD_TIME)  # set timer to not allow refresh cash shop within next minute

                CNtlPacket packetQry(len(sGQ_CASHITEM_SEND_GIFT_REQ))
                resQry = packetQry.GetPacketData()
                resQry.wOpCode = GQ_CASHITEM_SEND_GIFT_REQ
                resQry.handle = cPlayer.GetID()
                resQry.SenderCharId = cPlayer.GetCharID()
                resQry.SenderAccountId = cPlayer.GetAccountID()
                resQry.SenderServerFarmId = app.GetGsServerId()
                NTL_SAFE_WCSCPY(resQry.wchSenderName, cPlayer.GetCharName())
                NTL_SAFE_WCSCPY(resQry.wchDestName, req.wchName)
                resQry.dwIdxHlsTable = hlsitem.tblidx
                resQry.byCount = bycount
                resQry.dwPrice = hlsitem.dwCash
                packetQry.SetPacketLen(len(sGQ_CASHITEM_SEND_GIFT_REQ))
                app.SendTo(app.GetQueryServerSession(), packetQry)

                return
            else:
                resultcode = CASHITEM_FAIL_NEED_MORE_CASH
        else:
            resultcode = GAME_CASHITEM_NOT_FOUND
    else:
        resultcode = CASHITEM_FAIL_CANT_GIFT_MYSELF

    Ntl_CleanUpHeapString(chname)

    CNtlPacket packet2(len(sGU_CASHITEM_SEND_GIFT_RES))
    res2 = packet2.GetPacketData()
    res2.wOpCode = GU_CASHITEM_SEND_GIFT_RES
    res2.dwRemainAmount = cPlayer.GetItemShopCash()
    res2.wResultCode = resultcode
    packet2.SetPacketLen(len(sGU_CASHITEM_SEND_GIFT_RES))
    app.Send(GetHandle(), packet2)

#--------------------------------------------------------------------------------------//
#		BANK START
#--------------------------------------------------------------------------------------//
def RecvBankStartReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_BANK_START_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_BANK_START_RES
    res.wResultCode = GAME_FAIL
    res.handle = req.handle

    if req.handle != INVALID_HOBJECT:
        pNpc = g_pObjectManager.GetNpc(req.handle)
        if pNpc == None:  #check if NPC exist
            res.wResultCode = GAME_TARGET_NOT_FOUND
        elif cPlayer.IsInRange(pNpc, DBO_DISTANCE_CHECK_TOLERANCE) == False:  #check if npc is in range
            res.wResultCode = GAME_TARGET_TOO_FAR
        elif pNpc.GetTbldat().byJob != NPC_JOB_BANKER:  #check if npc is a banke
            res.wResultCode = GAME_TARGET_HAS_DIFFERENT_JOB
    elif cPlayer.CanOpenRemoteBank() == False:
        res.wResultCode = GAME_FAIL

    if cPlayer.IsUsingBank() == True:  #check if has the bank open
        res.wResultCode = GAME_FAIL
    elif cPlayer.IsBankLoaded() == False:  #bank is loaded before this packet is received
        res.wResultCode = GAME_FAIL
    else:
        res.wResultCode = GAME_SUCCESS
        cPlayer.SetUsingBank(True)

    packet.SetPacketLen( len(sGU_BANK_START_RES) )
    g_pApp.Send(GetHandle(), packet )


#--------------------------------------------------------------------------------------//
#		BANK END
#--------------------------------------------------------------------------------------//
def RecvBankEndReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    CNtlPacket packet(len(sGU_BANK_END_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_BANK_END_RES
    res.wResultCode = GAME_FAIL

    if cPlayer.IsUsingBank():
        res.wResultCode = GAME_SUCCESS
        cPlayer.SetUsingBank(False)

    packet.SetPacketLen( len(sGU_BANK_END_RES) )
    g_pApp.Send(GetHandle(), packet )

#--------------------------------------------------------------------------------------//
#		BANK LOAD
#--------------------------------------------------------------------------------------//
def RecvBankLoadReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    wResultcode = GAME_SUCCESS

    if cPlayer.IsUsingBank() == True:  #check if user already use bank
        wResultcode = GAME_FAIL

    if cPlayer.IsBankLoaded() or wResultcode != GAME_SUCCESS:
        CNtlPacket packet2(len(sGU_BANK_LOAD_RES))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_BANK_LOAD_RES
        res2.handle = req.handle
        res2.wResultCode = wResultcode
        packet2.SetPacketLen(len(sGU_BANK_LOAD_RES))
        app.Send(GetHandle(), packet2)
    else:
        CNtlPacket packet(len(sGQ_LOAD_PC_BANK_DATA_REQ))
        res = packet.GetPacketData()
        res.wOpCode = GQ_LOAD_PC_BANK_DATA_REQ
        res.accountId = cPlayer.GetAccountID()
        res.charId = cPlayer.GetCharID()
        res.handle = cPlayer.GetID()
        res.npchandle = req.handle
        packet.SetPacketLen(len(sGQ_LOAD_PC_BANK_DATA_REQ))
        app.SendTo(app.GetQueryServerSession(), packet)

#--------------------------------------------------------------------------------------//
#		BANK BUY
#--------------------------------------------------------------------------------------//
def RecvBankBuyReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    app = g_pApp

    if req.byPos >= NTL_MAX_MERCHANT_COUNT or req.byMerchantTab >= NTL_MAX_MERCHANT_TAB_COUNT:
        return

    wResultcode = GAME_SUCCESS


    pNpc = g_pObjectManager.GetNpc(req.hNpchandle)
    pMerchantTbldat = None
    pItemTbldat = None


    if pNpc == None:  #check if NPC exist
        wResultcode = GAME_TARGET_NOT_FOUND

    elif cPlayer.IsInRange(pNpc, DBO_DISTANCE_CHECK_TOLERANCE) == False:  #check if npc is in range
        wResultcode = GAME_TARGET_TOO_FAR

    elif pNpc.GetTbldat().byJob != NPC_JOB_BANKER:  #check if npc is a banker
        wResultcode = GAME_TARGET_HAS_DIFFERENT_JOB

    elif cPlayer.IsBankLoaded() == False:  #check if has the bank loaded
        wResultcode = GAME_FAIL

    elif cPlayer.GetPlayerItemContainer().GetItem(CONTAINER_TYPE_BANKSLOT, req.byPos) != None:  #check if already has bank
        wResultcode = GAME_BANK_ALREADY_EXIST
    elif cPlayer.GetPlayerItemContainer().IsInventoryReserved(CONTAINER_TYPE_BANKSLOT, req.byPos):
        wResultcode = GAME_BANK_ALREADY_EXIST

    else:
        pMerchantTbldat = g_pTableContainer.GetMerchantTable().FindData(pNpc.GetMerchant(req.byMerchantTab))

        if pMerchantTbldat == None:
            wResultcode = GAME_COMMON_CAN_NOT_FIND_TABLE_DATA
        elif pMerchantTbldat.bySell_Type != MERCHANT_SELL_TYPE_BANK:
            wResultcode = GAME_FAIL
        else:
            pItemTbldat = g_pTableContainer.GetItemTable().FindData(pMerchantTbldat.aitem_Tblidx[req.byPos])
            if pItemTbldat == None:
                wResultcode = GAME_COMMON_CAN_NOT_FIND_TABLE_DATA

            elif cPlayer.GetZeni() < pItemTbldat.dwCost:  #check if has enough zeni
                wResultcode = GAME_ZENNY_NOT_ENOUGH

    if wResultcode == GAME_SUCCESS:
        #reseve dest place/pos to avoid item getting there while moving. Only need to do this when moving to a free slot
        cPlayer.GetPlayerItemContainer().AddReservedInventory(CONTAINER_TYPE_BANKSLOT, req.byPos)

        CNtlPacket packet2(len(sGQ_BANK_BUY_REQ))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GQ_BANK_BUY_REQ
        res2.handle = cPlayer.GetID()
        res2.npchandle = req.hNpchandle
        res2.accountID = cPlayer.GetAccountID()
        res2.byMerchantTab = req.byMerchantTab
        res2.byMerchantPos = req.byPos
        res2.dwZenny = pItemTbldat.dwCost
        res2.itemNo = pItemTbldat.tblidx
        res2.charId = cPlayer.GetCharID()
        res2.byPlace = CONTAINER_TYPE_BANKSLOT
        res2.byPosition = req.byPos
        res2.byRank = pItemTbldat.byRank
        res2.byDurationType = pItemTbldat.byDurationType

        if pItemTbldat.byDurationType == eDURATIONTYPE_FLATSUM:
            res2.nUseStartTime = app.GetTime()
            res2.nUseEndTime = res2.nUseStartTime + pItemTbldat.dwUseDurationMax

        packet2.SetPacketLen(len(sGQ_BANK_BUY_REQ))
        app.SendTo(app.GetQueryServerSession(), packet2)
    else:
        CNtlPacket packet(len(sGU_BANK_BUY_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_BANK_BUY_RES
        res.hNpchandle = req.hNpchandle
        res.wResultCode = wResultcode
        packet.SetPacketLen(len(sGU_BANK_BUY_RES))
        app.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		BANK MONEY
#--------------------------------------------------------------------------------------//
def RecvBankZeniReq(self, pPacket) -> None:
    result = GAME_FAIL
    req = pPacket.GetPacketData()


#--------------------------------------------------------------------------------------//
#		BANK MOVE ITEM
#--------------------------------------------------------------------------------------//
def RecvBankMoveReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()
    item_move_res = GAME_SUCCESS

    CNtlPacket pQry(len(sGQ_BANK_MOVE_REQ))
    rQry = pQry.GetPacketData()
    rQry.wOpCode = GQ_BANK_MOVE_REQ
    rQry.hNpcHandle = req.handle
    rQry.handle = cPlayer.GetID()
    rQry.charId = cPlayer.GetCharID()
    rQry.accountId = cPlayer.GetAccountID()
    rQry.bySrcPlace = req.bySrcPlace
    rQry.bySrcPos = req.bySrcPos
    rQry.byDstPlace = req.byDestPlace
    rQry.byDstPos = req.byDestPos
    rQry.dstItemId = INVALID_ITEMID


    if cPlayer.IsUsingBank() == False or cPlayer.IsBankLoaded() == False or cPlayer.GetPlayerItemContainer().IsUsingGuildBank():
        item_move_res = GAME_FAIL
        raise GotoError('END')  # python does not do goto. we are sorry.

    if cPlayer.GetPlayerItemContainer().IsInventoryReserved(req.bySrcPlace, req.bySrcPos) or cPlayer.GetPlayerItemContainer().IsInventoryReserved(req.byDestPlace, req.byDestPos):
        item_move_res = GAME_FAIL
        raise GotoError('END')  # python does not do goto. we are sorry.

    CItem* src_item; src_item = cPlayer.GetPlayerItemContainer().GetItem(req.bySrcPlace, req.bySrcPos)
    if src_item:
        #check if source item can be stored in bank
        if src_item.CanWarehouse(req.byDestPlace == CONTAINER_TYPE_BANK4) == False:
            item_move_res = GAME_ITEM_NOT_GO_THERE
            raise GotoError('END')  # python does not do goto. we are sorry.

        if src_item.IsLocked(False) or src_item.GetOwner() == None:
            item_move_res = GAME_ITEM_IS_LOCK
            raise GotoError('END')  # python does not do goto. we are sorry.

        dest_item = cPlayer.GetPlayerItemContainer().GetItem(req.byDestPlace, req.byDestPos)

        pItemDataSrc = src_item.GetTbldat()
        if pItemDataSrc:
            if src_item.GetCount() < 1 or src_item.GetCount() > pItemDataSrc.byMax_Stack:
                item_move_res = GAME_FAIL
                raise GotoError('END')  # python does not do goto. we are sorry.

        if dest_item:
            pItemDataDest = dest_item.GetTbldat()
            if dest_item.GetCount() < 1 or dest_item.GetCount() > pItemDataDest.byMax_Stack:
                item_move_res = GAME_FAIL
                raise GotoError('END')  # python does not do goto. we are sorry.

        if dest_item:  #check if dest item can be stored in bank
            if dest_item.CanWarehouse(req.bySrcPlace == CONTAINER_TYPE_BANK4) == False:
                item_move_res = GAME_ITEM_NOT_GO_THERE
                raise GotoError('END')  # python does not do goto. we are sorry.
            if dest_item.IsLocked(False) or dest_item.GetOwner() == None:
                item_move_res = GAME_ITEM_IS_LOCK
                raise GotoError('END')  # python does not do goto. we are sorry.

        if req.bySrcPlace == CONTAINER_TYPE_BAGSLOT:  #move bag into bank
            if req.bySrcPos == BAGSLOT_POSITION_BAGSLOT_POSITION_0:  #DONT ALLOW TO MOVE THE FIRST BAG SLOT.
                item_move_res = GAME_ITEM_IS_LOCK
                raise GotoError('END')  # python does not do goto. we are sorry.

            if not cPlayer.GetPlayerItemContainer().IsBagEmpty(req.bySrcPos):  #check if bag is empty
                item_move_res = GAME_ITEM_IS_LOCK
                raise GotoError('END')  # python does not do goto. we are sorry.

        if req.bySrcPlace == CONTAINER_TYPE_BANKSLOT or req.byDestPlace == CONTAINER_TYPE_BANKSLOT:  #dont allow moving anything from/to bankslot
            item_move_res = GAME_ITEM_IS_LOCK
            raise GotoError('END')  # python does not do goto. we are sorry.

        #check if can move into dest inventory
        if IsInvenContainer(req.byDestPlace):
            pBagItem = cPlayer.GetPlayerItemContainer().GetActiveBag(req.byDestPlace - 1)
            if pBagItem:
                if req.byDestPos >= pBagItem.GetBagSize():
                    item_move_res = GAME_ITEM_POSITION_FAIL
                    raise GotoError('END')  # python does not do goto. we are sorry.

                if pBagItem.IsExpired():
                    item_move_res = GAME_FAIL
                    raise GotoError('END')  # python does not do goto. we are sorry.
            else:
                item_move_res = GAME_ITEM_POSITION_FAIL
                raise GotoError('END')  # python does not do goto. we are sorry.

        #check if bank bag pos is valid
        if IsBankContainer(req.byDestPlace) and req.byDestPos >= NTL_MAX_BANK_ITEM_SLOT:
            item_move_res = GAME_ITEM_POSITION_FAIL
            raise GotoError('END')  # python does not do goto. we are sorry.

        if req.byDestPlace == CONTAINER_TYPE_BAGSLOT:  #move bag to bag slot
            if dest_item:  #if bag already on slot then dont allow to switch bags
                item_move_res = GAME_ITEM_IS_LOCK
                raise GotoError('END')  # python does not do goto. we are sorry.

            if not src_item.IsBag():  #check if item is bag
                item_move_res = GAME_ITEM_NOT_GO_THERE
                raise GotoError('END')  # python does not do goto. we are sorry.
            elif dest_item and dest_item.IsBag():  #check if dest item exist and if its a bag
                if not cPlayer.GetPlayerItemContainer().IsBagEmpty(req.byDestPos):  #check if dest bag is empty
                    item_move_res = GAME_FAIL
                    raise GotoError('END')  # python does not do goto. we are sorry.

        if req.bySrcPlace == CONTAINER_TYPE_EQUIP:  #unequip item
            if dest_item == None:
                if cPlayer.UnequipItem(src_item) == False:
                    item_move_res = GAME_FAIL
            else:
                item_move_res = GAME_ITEM_INVEN_FULL

        if req.byDestPlace == CONTAINER_TYPE_EQUIP:  #check if equip item
            if cPlayer.GetLevel() < pItemDataSrc.byNeed_Min_Level:  #check level
                item_move_res = GAME_ITEM_NEED_MORE_LEVEL
            elif cPlayer.GetLevel() > pItemDataSrc.byNeed_Max_Level:
                item_move_res = GAME_ITEM_TOO_HIGH_LEVEL_TO_USE_ITEM

            elif Dbo_CheckClass(cPlayer.GetClass(), pItemDataSrc.dwNeed_Class_Bit_Flag) == False:  #check class
                item_move_res = GAME_ITEM_CLASS_FAIL

            elif BIT_FLAG_TEST(MAKE_BIT_FLAG(cPlayer.GetGender()), pItemDataSrc.dwNeed_Gender_Bit_Flag) == False:  #check gender
                item_move_res = GAME_ITEM_GENDER_DOESNT_MATCH

            elif pItemDataSrc.byRace_Special != INVALID_BYTE and pItemDataSrc.byRace_Special != cPlayer.GetRace():  #check race
                item_move_res = GAME_CHAR_RACE_FAIL

            elif BIT_FLAG_TEST(MAKE_BIT_FLAG(req.byDestPos), pItemDataSrc.dwEquip_Slot_Type_Bit_Flag) == False:  #check if item can go to that position
                item_move_res = GAME_ITEM_POSITION_FAIL

            elif src_item.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_SEAL:
                item_move_res = GAME_FAIL

            elif dest_item and dest_item.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_SEAL:
                item_move_res = GAME_FAIL

            if item_move_res == GAME_SUCCESS:
                cPlayer.EquipItem(src_item, req.byDestPos)

                if src_item.GetRestrictState() == 0 and src_item.GetTbldat().byRestrictType > 0:  #check if must restrict item
                    rQry.bRestrictUpdate = True

                    if src_item.GetTbldat().byRestrictType == ITEM_RESTRICT_TYPE_EQUIP:
                        rQry.bySrcRestrictState = ITEM_RESTRICT_STATE_TYPE_LIMIT
                    else:
                        rQry.bySrcRestrictState = GetDefaultRestrictState(src_item.GetTbldat().byRestrictType, src_item.GetTbldat().byItem_Type, True)

                    src_item.SetRestrictState(rQry.bySrcRestrictState)

                    CNtlPacket packetItemUpdate(len(sGU_ITEM_UPDATE))
                    resIU = packetItemUpdate.GetPacketData()
                    resIU.wOpCode = GU_ITEM_UPDATE
                    resIU.handle = src_item.GetID()
                    resIU.sItemData = src_item.GetItemData()
                    packetItemUpdate.SetPacketLen(len(sGU_ITEM_UPDATE))
                    app.Send(GetHandle(), packetItemUpdate)

        # Update item in map and database if move success
        if item_move_res == GAME_SUCCESS:
            src_item.SetLocked(True)

            rQry.srcItemId = src_item.GetItemID()
            rQry.hSrcItem = src_item.GetID()

            if dest_item:
                dest_item.SetLocked(True)

                rQry.dstItemId = dest_item.GetItemID()
                rQry.hDstItem = dest_item.GetID()

                if req.byDestPlace == CONTAINER_TYPE_EQUIP:
                    dest_item.SetEquipped(False)
            else:
                rQry.hDstItem = INVALID_HOBJECT
                rQry.dstItemId = INVALID_ITEMID

                #reseve dest place/pos to avoid item getting there while moving. Only need to do this when moving to a free slot
                cPlayer.GetPlayerItemContainer().AddReservedInventory(req.byDestPlace, req.byDestPos)

            pQry.SetPacketLen(len(sGQ_BANK_MOVE_REQ))
            app.SendTo(app.GetQueryServerSession(), pQry)

            return

    else:
        item_move_res = GAME_ITEM_NOT_FOUND


    END:
        pass  # TODO(snake): port the rest of this
    CNtlPacket packet(len(sGU_BANK_MOVE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_BANK_MOVE_RES
    res.handle = req.handle
    res.bySrcPlace = req.bySrcPlace
    res.bySrcPos = req.bySrcPos
    res.byDestPlace = req.byDestPlace
    res.byDestPos = req.byDestPos
    res.wResultCode = item_move_res
    packet.SetPacketLen(len(sGU_BANK_MOVE_RES))
    app.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		BANK STACK ITEM
#--------------------------------------------------------------------------------------//
def RecvBankStackReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()
    resultcode = GAME_SUCCESS

    CNtlPacket packet(len(sGQ_BANK_MOVE_STACK_REQ))
    res = packet.GetPacketData()
    res.wOpCode = GQ_BANK_MOVE_STACK_REQ
    res.handle = cPlayer.GetID()
    res.hNpcHandle = req.handle
    res.charId = cPlayer.GetCharID()
    res.accountID = cPlayer.GetAccountID()
    res.bySrcPlace = req.bySrcPlace
    res.bySrcPos = req.bySrcPos
    res.byDstPlace = req.byDestPlace
    res.byDstPos = req.byDestPos

    if res.bySrcPlace == res.byDstPlace and res.bySrcPos == res.byDstPos:
        resultcode = GAME_FAIL
        raise GotoError('END')  # python does not do goto. we are sorry.

    if cPlayer.IsUsingBank() == False or cPlayer.IsBankLoaded() == False or cPlayer.GetPlayerItemContainer().IsUsingGuildBank():
        resultcode = GAME_FAIL
        raise GotoError('END')  # python does not do goto. we are sorry.

    if cPlayer.GetPlayerItemContainer().IsInventoryReserved(req.bySrcPlace, req.bySrcPos) or cPlayer.GetPlayerItemContainer().IsInventoryReserved(req.byDestPlace, req.byDestPos):
        resultcode = GAME_FAIL
        raise GotoError('END')  # python does not do goto. we are sorry.

    CItem* pSrcItem; pSrcItem = cPlayer.GetPlayerItemContainer().GetItem(req.bySrcPlace, req.bySrcPos)
    CItem* pDestItem; pDestItem = cPlayer.GetPlayerItemContainer().GetItem(req.byDestPlace, req.byDestPos)

    if pSrcItem == None or pSrcItem.GetCount() == 0:
        resultcode = GAME_ITEM_NOT_FOUND
        raise GotoError('END')  # python does not do goto. we are sorry.

    if pSrcItem.IsLocked() or pSrcItem.GetOwner() == None:
        resultcode = GAME_ITEM_IS_LOCK
        raise GotoError('END')  # python does not do goto. we are sorry.

    if (not IsInvenContainer(req.bySrcPlace) and not IsBankContainer(req.byDestPlace)) and (not IsBankContainer(req.bySrcPlace) and not IsInvenContainer(req.byDestPlace)):
        resultcode = GAME_ITEM_STACK_FAIL
        raise GotoError('END')  # python does not do goto. we are sorry.


    if pDestItem == None:  #UNSTACK ITEM
        if pSrcItem.GetTbldat().byMax_Stack == 1 or req.byStackCount == 0 or req.byStackCount < 0 or req.byStackCount > pSrcItem.GetTbldat().byMax_Stack:  #is the item even stack-able?
            resultcode = GAME_ITEM_STACK_FAIL
        elif pSrcItem.GetCount() <= req.byStackCount:  #check if has enough stack
            resultcode = GAME_ITEM_STACK_FAIL
        else:
            pSrcItem.SetLocked(True)

            #reseve dest place/pos to avoid item getting there while moving. Only need to do this when moving to a free slot
            cPlayer.GetPlayerItemContainer().AddReservedInventory(req.byDestPlace, req.byDestPos)

            res.srcItemID = pSrcItem.GetItemID()
            res.dstItemID = INVALID_ITEMID
            res.hSrcItem = pSrcItem.GetID()
            res.hDstItem = INVALID_HOBJECT
            res.byStackCount1 = UnsignedSafeDecrease<BYTE>(pSrcItem.GetCount(), req.byStackCount)
            res.byStackCount2 = req.byStackCount
    else:  # STACK ITEM
        if pDestItem.IsLocked():
            resultcode = GAME_ITEM_IS_LOCK
        elif pSrcItem.GetTblidx() != pDestItem.GetTblidx():  #is source and dest item even same?
            resultcode = GAME_ITEM_NOT_SAME
        elif pSrcItem.GetTbldat().byMax_Stack == 1 or pDestItem.GetTbldat().byMax_Stack == 1:  #is item stack-able
            resultcode = GAME_ITEM_STACK_FAIL
        elif pSrcItem.GetCount() < req.byStackCount or pSrcItem.GetTbldat().byMax_Stack == 1 or req.byStackCount == 0 or req.byStackCount < 0 or req.byStackCount > pSrcItem.GetTbldat().byMax_Stack:  #check: has less than required items? is item possible to stack? is the stack request == 0
            resultcode = GAME_ITEM_STACK_FAIL
        elif pDestItem.GetCount() == 0 or pDestItem.GetCount() == pDestItem.GetTbldat().byMax_Stack:  #check if dest item already max stack
            resultcode = GAME_ITEM_STACK_FULL
        elif pDestItem.GetRestrictState() != pSrcItem.GetRestrictState():
            resultcode = GAME_ITEM_STACK_FAIL
        else:
            stackCount1 = pSrcItem.GetCount() - req.byStackCount
            stackCount2 = req.byStackCount + pDestItem.GetCount()

            if stackCount2 > pSrcItem.GetTbldat().byMax_Stack:
                stackCount1 = stackCount2 - pSrcItem.GetTbldat().byMax_Stack
                stackCount2 = pSrcItem.GetTbldat().byMax_Stack

            pSrcItem.SetLocked(True)
            pDestItem.SetLocked(True)

            res.srcItemID = pSrcItem.GetItemID()
            res.dstItemID = pDestItem.GetItemID()
            res.hSrcItem = pSrcItem.GetID()
            res.hDstItem = pDestItem.GetID()
            res.byStackCount1 = stackCount1
            res.byStackCount2 = stackCount2

    if resultcode == GAME_SUCCESS:
        packet.SetPacketLen(len(sGQ_BANK_MOVE_STACK_REQ))
        g_pApp.SendTo(app.GetQueryServerSession(), packet)
    else:
        END:
            pass  # TODO(snake): port the rest of this
        CNtlPacket packetEnd(len(sGU_BANK_MOVE_STACK_RES))
        resEnd = packetEnd.GetPacketData()
        resEnd.wOpCode = GU_BANK_MOVE_STACK_RES
        resEnd.wResultCode = resultcode
        g_pApp.Send(GetHandle(), packetEnd)

#--------------------------------------------------------------------------------------//
#		BANK DELETE ITEM
#--------------------------------------------------------------------------------------//
def RecvBankDeleteReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    item = None
    if cPlayer.IsUsingBank() == False or cPlayer.IsBankLoaded() == False:
        resultcode = GAME_FAIL
    elif IsBankContainer(req.byPlace) == False:
        resultcode = GAME_FAIL
    else:
        item = cPlayer.GetPlayerItemContainer().GetItem(req.byPlace, req.byPos)
        if item == None:
            resultcode = GAME_ITEM_NOT_FOUND
            ERR_LOG(LOG_USER, "Player %d failed to delete bank item", cPlayer.GetCharID())
        elif not item.CanDelete():
            resultcode = GAME_ITEM_CANNOT_DELETE

    CNtlPacket packet(len(sGU_BANK_ITEM_DELETE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_BANK_ITEM_DELETE_RES
    res.wResultCode = resultcode
    packet.SetPacketLen( len(sGU_BANK_ITEM_DELETE_RES) )
    g_pApp.Send(GetHandle() , packet )

    if resultcode == GAME_SUCCESS:
        item.SetCount(0, False, True)


#--------------------------------------------------------------------------------------//
#		REPAIR ITEM
#--------------------------------------------------------------------------------------//
def RecvRepairItemReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_ITEM_REPAIR_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_ITEM_REPAIR_RES
    res.hNpchandle = req.handle
    res.wResultCode = GAME_FAIL

    if cPlayer.GetNpcShopHandle() != req.handle:  # check if viewing the same NPC
        res.wResultCode = GAME_FAIL
    elif cPlayer.IsTrading() or cPlayer.HasPrivateShop():  # check if trading or selling in private shop
        res.wResultCode = GAME_FAIL
    elif IsInvenContainer(req.byPlace) == False and IsEquipContainer(req.byPlace) == False:
        res.wResultCode = GAME_FAIL
    else:
        pNPC = g_pObjectManager.GetNpc(req.handle)
        if pNPC == None:
            res.wResultCode = GAME_TARGET_NOT_FOUND
        elif not cPlayer.IsInRange(pNPC, DBO_DISTANCE_CHECK_TOLERANCE):
            res.wResultCode = GAME_TARGET_TOO_FAR
        else:
            item = cPlayer.GetPlayerItemContainer().GetItem(req.byPlace, req.byPos)
            if item:
                if not item.IsLocked(False):
                    pItemData = item.GetTbldat()
                    if pItemData.byDurability != INVALID_BYTE and item.GetDurability() < pItemData.byDurability:
                        repairprice = Dbo_GetRepairPay(pItemData.dwCost, pItemData.byDurability, item.GetDurability())
                        if cPlayer.GetZeni() >= repairprice:
                            res.dwSpendedZenny = repairprice
                            res.wResultCode = GAME_SUCCESS
                            res.hItem = item.GetID()

                            app = g_pApp

                            cPlayer.UpdateZeni(ZENNY_CHANGE_TYPE_REPAIR, repairprice, False, False)


                            CNtlPacket packet2(len(sGQ_ITEM_REPAIR_REQ))
                            res2 = packet2.GetPacketData()
                            res2.wOpCode = GQ_ITEM_REPAIR_REQ
                            res2.handle = cPlayer.GetID()
                            res2.charId = cPlayer.GetCharID()
                            res2.npcHandle = req.handle
                            res2.sItemData.itemID = item.GetItemID()
                            res2.sItemData.byPlace = item.GetPlace()
                            res2.sItemData.byPosition = item.GetPos()
                            res2.sItemData.byDur = pItemData.byDurability
                            res2.dwZenny = repairprice
                            packet2.SetPacketLen(len(sGQ_ITEM_REPAIR_REQ))
                            app.SendTo(app.GetQueryServerSession(), packet2)


                            item.UpdateDurability(pItemData.byDurability)

                            if item.GetPlace() == CONTAINER_TYPE_EQUIP:
                                cPlayer.GetCharAtt().CalculateAll()
                        else:
                            res.wResultCode = GAME_ZENNY_NOT_ENOUGH
                    else:
                        res.wResultCode = GAME_REPAIR_VALUE_FAIL
                else:
                    res.wResultCode = GAME_ITEM_IS_LOCK
            else:
                res.wResultCode = GAME_REPAIR_NOT_FOUND

    packet.SetPacketLen( len(sGU_ITEM_REPAIR_RES) )
    g_pApp.Send( GetHandle() , packet )

#--------------------------------------------------------------------------------------//
#		REPAIR EQUIP
#--------------------------------------------------------------------------------------//
def RecvEquipRepairReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()
    repairprice = 0

    CNtlPacket packet(len(sGU_ITEM_EQUIP_REPAIR_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_ITEM_EQUIP_REPAIR_RES

    if cPlayer.GetNpcShopHandle() != req.handle:  # check if viewing the same NPC
        res.wResultCode = GAME_FAIL
    elif cPlayer.IsTrading() or cPlayer.HasPrivateShop():  # check if trading or selling in private shop
        res.wResultCode = GAME_FAIL
    else:
        NPC = g_pObjectManager.GetNpc(req.handle)
        if NPC == None:
            res.wResultCode = GAME_TARGET_NOT_FOUND
        elif not cPlayer.IsInRange(NPC, DBO_DISTANCE_CHECK_TOLERANCE):
            res.wResultCode = GAME_TARGET_TOO_FAR
        else:
            #Get repair price
            for slot in range(0, EQUIP_SLOT_TYPE_COUNT):
                itemdata = cPlayer.GetPlayerItemContainer().GetItem(CONTAINER_TYPE_EQUIP, slot)
                if itemdata:
                    pItemData = itemdata.GetTbldat()
                    if itemdata.GetDurability() < pItemData.byDurability:
                        repairprice += Dbo_GetRepairPay(pItemData.dwCost, pItemData.byDurability, itemdata.GetDurability())

            #Check gold and repair all equipments
            if repairprice > 0:
                if cPlayer.GetZeni() >= repairprice:
                    CNtlPacket packet2(len(sGQ_ITEM_EQUIP_REPAIR_REQ))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GQ_ITEM_EQUIP_REPAIR_REQ
                    res2.handle = cPlayer.GetID()
                    res2.charId = cPlayer.GetCharID()
                    res2.npcHandle = req.handle

                    for j in range(0, EQUIP_SLOT_TYPE_COUNT):
                        pItem = cPlayer.GetPlayerItemContainer().GetItem(CONTAINER_TYPE_EQUIP, j)
                        if pItem and not pItem.IsLocked(False):
                            pItemData = pItem.GetTbldat()
                            if pItem.GetDurability() < pItemData.byDurability:
                                pItem.UpdateDurability(pItemData.byDurability)

                                res.wResultCode = GAME_SUCCESS
                                res2.byCount += 1
                                res2.asItemData[j].itemID = pItem.GetItemID()
                                res2.asItemData[j].byPlace = pItem.GetPlace()
                                res2.asItemData[j].byPosition = pItem.GetPos()
                                res2.asItemData[j].byDur = pItemData.byDurability

                    res2.dwZenny = repairprice
                    packet2.SetPacketLen(len(sGQ_ITEM_EQUIP_REPAIR_REQ))
                    app.SendTo(app.GetQueryServerSession(), packet2)

                    cPlayer.UpdateZeni(ZENNY_CHANGE_TYPE_REPAIR, repairprice, False, False)

                else:
                    res.wResultCode = GAME_ZENNY_NOT_ENOUGH
            else:
                res.wResultCode = GAME_REPAIR_NOT_FOUND


    res.dwSpendedZenny = repairprice
    res.handle = req.handle
    packet.SetPacketLen( len(sGU_ITEM_EQUIP_REPAIR_RES) )
    app.Send( GetHandle() , packet )

    if res.wResultCode == GAME_SUCCESS:
        cPlayer.GetCharAtt().CalculateAll()

#--------------------------------------------------------------------------------------//
#		SHOP IDENTIFY ITEM
#--------------------------------------------------------------------------------------//
def RecvShopIdentifyItemReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_SHOP_ITEM_IDENTIFY_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_SHOP_ITEM_IDENTIFY_RES
    res.hNpchandle = req.hNpchandle
    res.byPlace = req.byPlace
    res.byPos = req.byPos
    res.wResultCode = GAME_SUCCESS

    if cPlayer.GetNpcShopHandle() != req.hNpchandle:  # check if viewing the same NPC
        res.wResultCode = GAME_FAIL
    elif cPlayer.IsTrading() or cPlayer.HasPrivateShop():  # check if trading or selling in private shop
        res.wResultCode = GAME_FAIL
    elif cPlayer.GetZeni() < NTL_SHOP_ITEM_IDENTIFY_ZENNY:
        res.wResultCode = GAME_ZENNY_NOT_ENOUGH
    elif IsInvenContainer(req.byPlace) == False:
        res.wResultCode = GAME_FAIL

    else:
        pNPC = g_pObjectManager.GetNpc(req.hNpchandle)
        if pNPC == None:
            res.wResultCode = GAME_TARGET_NOT_FOUND
        elif not cPlayer.IsInRange(pNPC, DBO_DISTANCE_CHECK_TOLERANCE):
            res.wResultCode = GAME_TARGET_TOO_FAR
        else:
            item = cPlayer.GetPlayerItemContainer().GetItem(req.byPlace, req.byPos)
            if item and item.GetCount() > 0:
                if item.IsLocked() == False:
                    item.IdentifiyItem(False)
                    memcpy(res.sItemData, item.GetItemData(), len(sITEM_DATA))

                    cPlayer.UpdateZeni(ZENNY_CHANGE_TYPE_ITEM_IDENTIFY, NTL_SHOP_ITEM_IDENTIFY_ZENNY, False, False)

                    CNtlPacket pQry(len(sGQ_ITEM_IDENTIFY_REQ))
                    rQry = pQry.GetPacketData()
                    rQry.wOpCode = GQ_ITEM_IDENTIFY_REQ
                    rQry.charId = cPlayer.GetCharID()
                    rQry.dwZeni = NTL_SHOP_ITEM_IDENTIFY_ZENNY
                    rQry.itemId = item.GetItemID()
                    pQry.SetPacketLen(len(sGQ_ITEM_IDENTIFY_REQ))
                    app.SendTo(app.GetQueryServerSession(), pQry)
                else:
                    res.wResultCode = GAME_ITEM_IS_LOCK
            else:
                res.wResultCode = GAME_ITEM_UNIDENTIFY_FAIL

    packet.SetPacketLen( len(sGU_SHOP_ITEM_IDENTIFY_RES) )
    app.Send(GetHandle(), packet )

#--------------------------------------------------------------------------------------//
#		IDENTIFY ITEM
#--------------------------------------------------------------------------------------//
def RecvIdentifyItemReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_ITEM_IDENTIFY_RES))
    res = packet.GetPacketData()

    res.wOpCode = GU_ITEM_IDENTIFY_RES

    if cPlayer.GetZeni() >= NTL_SHOP_ITEM_IDENTIFY_ZENNY:
        if IsInvenContainer(req.byPlace):
            item = cPlayer.GetPlayerItemContainer().GetItem(req.byPlace, req.byPos)
            if item and item.GetCount() > 0:
                if item.IsLocked() == False:
                    item.IdentifiyItem(False)
                    res.wResultCode = GAME_SUCCESS
                    res.hItemHandle = item.GetID()
                    memcpy(res.sItemData, item.GetItemData(), len(sITEM_DATA))

                    cPlayer.UpdateZeni(ZENNY_CHANGE_TYPE_ITEM_IDENTIFY, NTL_SHOP_ITEM_IDENTIFY_ZENNY, False, False)

                    CNtlPacket pQry(len(sGQ_ITEM_IDENTIFY_REQ))
                    rQry = pQry.GetPacketData()
                    rQry.wOpCode = GQ_ITEM_IDENTIFY_REQ
                    rQry.charId = cPlayer.GetCharID()
                    rQry.dwZeni = cPlayer.GetZeni()
                    rQry.itemId = item.GetItemID()
                    packet.SetPacketLen(len(sGQ_ITEM_IDENTIFY_REQ))
                    app.SendTo(app.GetQueryServerSession(), pQry)
                else:
                    res.wResultCode = GAME_ITEM_IS_LOCK
            else:
                res.wResultCode = GAME_ITEM_UNIDENTIFY_FAIL
        else:
            res.wResultCode = GAME_FAIL
    else:
        res.wResultCode = GAME_ZENNY_NOT_ENOUGH

    packet.SetPacketLen( len(sGU_ITEM_IDENTIFY_RES) )
    app.Send( GetHandle() , packet )

#--------------------------------------------------------------------------------------//
#		VEHICLE STUNT (JUMP)
#--------------------------------------------------------------------------------------//
def RecvVehicleStuntNfy(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    if cPlayer.GetAspectStateId() != ASPECTSTATE_VEHICLE:  # check if we on vehicle
        ERR_LOG(LOG_USER, "Received Vehicle Stunt Packet, but player %u is not riding a vehicle", cPlayer.GetCharID())
        return

    if cPlayer.GetCharStateID() != CHARSTATE_MOVING and cPlayer.GetCharStateID() != CHARSTATE_DESTMOVE and cPlayer.GetCharStateID() != CHARSTATE_FOLLOWING:
        #	No need to log
        #	ERR_LOG(LOG_USER, "Player %u Received vehicle jump while wrong state %u", cPlayer->GetCharID(), cPlayer->GetCharStateID());
        return

    CNtlPacket packet(len(sGU_VEHICLE_STUNT_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_VEHICLE_STUNT_NFY
    res.hDriverHandle = cPlayer.GetID()
    packet.SetPacketLen( len(sGU_VEHICLE_STUNT_NFY) )
    cPlayer.Broadcast(packet)


#--------------------------------------------------------------------------------------//
#	 VEHICLE DIRECT PLAY END (Received when finished throwing capsule)
#--------------------------------------------------------------------------------------//
def RecvCancelVehicleDirectPlayNfy(self, pPacket) -> None:
    if cPlayer.IsVehicleAniPlay():
        cPlayer.SetVehicleAniPlay(False)
        #	cPlayer->SendCharStateStanding();
    else:
        ERR_LOG(LOG_USER, "Player: %u cancel vehicle animation while not in vehicle animation")


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecvEndVehicleReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    if cPlayer.GetVehicleTblidx() != INVALID_TBLIDX:
        cPlayer.EndVehicle(GAME_SUCCESS)
    else:
        CNtlPacket packet(len(sGU_VEHICLE_END_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_VEHICLE_END_RES
        res.wResultCode = GAME_VEHICLE_NOT_ON_VEHICLE
        packet.SetPacketLen(len(sGU_VEHICLE_END_RES))
        SendPacket(packet)

def RecvVehicleEngineOn(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    CNtlPacket packet(len(sGU_VEHICLE_ENGINE_START_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_VEHICLE_ENGINE_START_RES
    res.wResultCode = GAME_SUCCESS
    packet.SetPacketLen(len(sGU_VEHICLE_ENGINE_START_RES))
    SendPacket(packet)

    CNtlPacket packet2(len(sGU_VEHICLE_ENGINE_START_NFY))
    res2 = packet2.GetPacketData()
    res2.wOpCode = GU_VEHICLE_ENGINE_START_NFY
    res2.hDriverHandle = cPlayer.GetID()
    packet2.SetPacketLen(len(sGU_VEHICLE_ENGINE_START_NFY))
    cPlayer.Broadcast(packet2)
    cPlayer.SetVehicleEngine(True)
    cPlayer.SetVehicleAniPlay(True)


def RecvVehicleEngineOff(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    CNtlPacket packet(len(sGU_VEHICLE_ENGINE_STOP_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_VEHICLE_ENGINE_STOP_RES
    res.wResultCode = GAME_SUCCESS
    packet.SetPacketLen(len(sGU_VEHICLE_ENGINE_STOP_RES))
    SendPacket(packet)

    CNtlPacket packet2(len(sGU_VEHICLE_ENGINE_STOP_NFY))
    res2 = packet2.GetPacketData()
    res2.wOpCode = GU_VEHICLE_ENGINE_STOP_NFY
    res2.hDriverHandle = cPlayer.GetID()
    packet2.SetPacketLen(len(sGU_VEHICLE_ENGINE_STOP_NFY))
    cPlayer.Broadcast(packet2)
    cPlayer.SetVehicleEngine(False)
    cPlayer.SetVehicleAniPlay(False)


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecvVehicleFuelRemoveNfy(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    cPlayer.UpdateVehicleFuel(False)

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecvVehicleFuelInsertReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    cPlayer.UpdateVehicleFuel(True, req.byPlace, req.byPos)


def RecvCharDirectPlayCancel(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    if cPlayer.GetParty():
        cPlayer.GetParty().CancelDirectPlay(cPlayer.GetID())

#-------------------------------------------------
#		RECEIVED WHEN DIRECT PLAY END
#-------------------------------------------------
def RecvCharDirectPlayAck(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    cPlayer.EndDirectPlay()

#-------------------------------------------------
#     UG_CHAR_LOC_AFTER_KNOCKDOWN_NFY
#-------------------------------------------------
def RecvCharLocAfterKnockdown(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    pState = cPlayer.GetStateManager().GetCharState()

    if pState and (pState.GetStateID() != CHARSTATE_KNOCKDOWN and pState.GetPrevStateID() != CHARSTATE_KNOCKDOWN):
        ERR_LOG(LOG_GENERAL, "KNOCKDOWN: Player %u current and last state is not CHARSTATE_KNOCKDOWN. Cur State %u, Previous State %u", cPlayer.GetCharID(), cPlayer.GetCharStateID(), pState.GetPrevStateID())

        return

    vLoc: "CNtlVector" = None
    NtlLocationDecompress(req.vCurLoc, vLoc.x, vLoc.y, vLoc.z)

    if cPlayer.SetCurLoc(vLoc, cPlayer.GetCurWorld()):
        sDir: "sVECTOR3" = None
        NtlDirectionDecompress(req.vCurDir, sDir.x, sDir.y, sDir.z)
        cPlayer.SetCurDir(sDir)
    else:
        ERR_LOG(LOG_HACK, "Player: %u seems to be location hacking. CurLoc: %f, %f, %f NewLoc: %f %f %f", cPlayer.GetCharID(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().y, cPlayer.GetCurLoc().z, vLoc.x, vLoc.y, vLoc.z)
#-------------------------------------------------
#     UG_CHAR_LOC_AFTER_SLIDING_NFY
#-------------------------------------------------
def RecvCharLocAfterSliding(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    vLoc: "CNtlVector" = None
    NtlLocationDecompress(req.vCurLoc, vLoc.x, vLoc.y, vLoc.z)

    if cPlayer.SetCurLoc(vLoc, cPlayer.GetCurWorld()):
        sDir: "sVECTOR3" = None
        NtlDirectionDecompress(req.vCurDir, sDir.x, sDir.y, sDir.z)
        cPlayer.SetCurDir(sDir)
    else:
        ERR_LOG(LOG_HACK, "Player: %u seems to be location hacking. CurLoc: %f, %f, %f NewLoc: %f %f %f", cPlayer.GetCharID(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().y, cPlayer.GetCurLoc().z, vLoc.x, vLoc.y, vLoc.z)

#-------------------------------------------------
#     UG_CHAR_LOC_AFTER_PUSH_NFY
#-------------------------------------------------
def RecvCharLocAfterPush(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    vLoc: "CNtlVector" = None
    NtlLocationDecompress(req.vCurLoc, vLoc.x, vLoc.y, vLoc.z)

    #float fMovedDistance = NtlGetDistance(cPlayer->GetCurLoc(), vLoc); // get distance from server and client
    #if (fMovedDistance > DBO_DISTANCE_CHECK_TOLERANCE * 2)
    #{
    #	ERR_LOG(LOG_HACK, "Player: %u seems to be speed hacking. Distance: %f CurLoc: %f, %f, %f NewLoc: %f %f %f", cPlayer->GetCharID(), fMovedDistance, cPlayer->GetCurLoc().x, cPlayer->GetCurLoc().y, cPlayer->GetCurLoc().z, vLoc.x, vLoc.y, vLoc.z);

    #	if (cPlayer->DisconnectForSpeedHack(app->GetCurTickCount()) || fMovedDistance > DBO_DISTANCE_CHECK_TOLERANCE * 2)
    #	{
    #		this->Disconnect(false);
    #		return;
    #	}
    #}

    if cPlayer.SetCurLoc(vLoc, cPlayer.GetCurWorld()):
        sDir: "sVECTOR3" = None
        NtlDirectionDecompress(req.vCurDir, sDir.x, sDir.y, sDir.z)
        cPlayer.SetCurDir(sDir)
    else:
        ERR_LOG(LOG_HACK, "Player: %u seems to be location hacking. CurLoc: %f, %f, %f NewLoc: %f %f %f", cPlayer.GetCharID(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().y, cPlayer.GetCurLoc().z, vLoc.x, vLoc.y, vLoc.z)


#-------------------------------------------------
#     UG_CROSSFIRE_REQ (Select next target)
#-------------------------------------------------
def RecvCrossfireReq(self, pPacket) -> None:
    if cPlayer == None or cPlayer.IsInitialized() == False or cPlayer.GetCurWorld() == None:
        return

    req = pPacket.GetPacketData()

    pTarget = g_pObjectManager.GetChar(req.hAnotherUser)
    if pTarget and pTarget.IsInitialized():
        if pTarget.GetStateManager().IsCharCondition(CHARCOND_CANT_BE_TARGETTED):
            return

        if cPlayer.ChangeTarget(req.hAnotherUser):
            CNtlPacket packet(len(sGU_CROSSFIRE_RES))
            res = packet.GetPacketData()
            res.wOpCode = GU_CROSSFIRE_RES
            res.hTarget = req.hAnotherUser
            packet.SetPacketLen(len(sGU_CROSSFIRE_RES))
            g_pApp.Send(GetHandle(), packet)

#-------------------------------------------------
#     SEND RESULTCODE TO PLAYER
#-------------------------------------------------
def SendResultcode(self, wResultcode) -> None:
    CNtlPacket packet(len(sGU_SYSTEM_DISPLAY_RESULTCODE))
    res = packet.GetPacketData()
    res.wOpCode = GU_SYSTEM_DISPLAY_RESULTCODE
    res.byDisplayType = 0
    res.wResultCode = wResultcode
    packet.SetPacketLen(len(sGU_SYSTEM_DISPLAY_RESULTCODE))
    g_pApp.Send(GetHandle(), packet)


#-------------------------------------------------
#     SEND ITEM UPGRADE WORK
#-------------------------------------------------
def RecvItemUpgradeReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    CNtlPacket packet(len(sGU_ITEM_UPGRADE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_ITEM_UPGRADE_RES
    res.byItemPlace = req.byItemPlace
    res.byItemPos = req.byItemPos
    res.byStonePlace = req.byStonePlace
    res.byStonePos = req.byStonePos
    res.byStoneStack = 0
    res.byCoreStack = 0
    res.byCorePlace = CONTAINER_TYPE_NONE

    res.wResultMessageCode = ITEM_UPGRADE_RESULT_FAIL

    pNpc = g_pObjectManager.GetNpc(cPlayer.GetFacingHandle())
    if pNpc == None:
        resultcode = GAME_FAIL
    elif cPlayer.IsInRange(pNpc, DBO_DISTANCE_CHECK_TOLERANCE) == False:
        resultcode = GAME_TARGET_TOO_FAR
    elif pNpc.GetTbldat().byJob != NPC_JOB_ITEM_UPGRADE:
        resultcode = GAME_TARGET_HAS_DIFFERENT_JOB
    elif BIT_FLAG_TEST(pNpc.GetTbldat().dwFunc_Bit_Flag, NPC_FUNC_FLAG_ITEM_UPGRADE) == False:
        resultcode = GAME_TARGET_HAS_NOT_FUNCTION
    elif IsInvenContainer(req.byItemPlace) and IsInvenContainer(req.byStonePlace):
        equipdata = cPlayer.GetPlayerItemContainer().GetItem(req.byItemPlace, req.byItemPos)
        hpstonedata = cPlayer.GetPlayerItemContainer().GetItem(req.byStonePlace, req.byStonePos)
        whiteStone = None

        if equipdata and hpstonedata and hpstonedata.GetCount() > 0:
            if equipdata.IsLocked() or hpstonedata.IsLocked():
                resultcode = GAME_ITEM_IS_LOCK
                raise GotoError('END')  # python does not do goto. we are sorry.

            pEquipData = equipdata.GetTbldat()
            pStoneData = hpstonedata.GetTbldat()

            if pEquipData and pStoneData:
                if equipdata.GetDurationtype() != eDURATIONTYPE_NORMAL:
                    resultcode = GAME_ITEM_UPGRADE_FAIL_FOR_DURATION_ITEM
                    raise GotoError('END')  # python does not do goto. we are sorry.

                res.byStoneStack = UnsignedSafeDecrease<BYTE>(hpstonedata.GetCount(), 1)

                if pStoneData.byItem_Type == ITEM_TYPE_DOWNGRADE_STONE_WEAPON or pStoneData.byItem_Type == ITEM_TYPE_DOWNGRADE_STONE_ARMOR:
                    if pEquipData.byNeed_Min_Level > pStoneData.byNeed_Max_Level:
                        resultcode = GAME_ITEM_UPGRADE_MUST_USE_PROPER_LEVEL_STONE
                        raise GotoError('END')  # python does not do goto. we are sorry.

                    if pEquipData.byItem_Type >= ITEM_TYPE_WEAPON_FIRST and pEquipData.byItem_Type <= ITEM_TYPE_WEAPON_LAST:
                        if pStoneData.byItem_Type != ITEM_TYPE_DOWNGRADE_STONE_WEAPON:
                            resultcode = GAME_ITEM_UPGRADE_MUST_USE_STONE_WEAPON
                            raise GotoError('END')  # python does not do goto. we are sorry.
                    elif pEquipData.byItem_Type >= ITEM_TYPE_ARMOR_FIRST and pEquipData.byItem_Type <= ITEM_TYPE_ARMOR_LAST:
                        if pStoneData.byItem_Type != ITEM_TYPE_DOWNGRADE_STONE_ARMOR:
                            resultcode = GAME_ITEM_UPGRADE_MUST_USE_STONE_ARMOR
                            raise GotoError('END')  # python does not do goto. we are sorry.
                    else:
                        resultcode = GAME_ITEM_UPGRADE_WRONG_ITEM_TYPE
                        raise GotoError('END')  # python does not do goto. we are sorry.

                    if equipdata.GetGrade() == 0:
                        resultcode = GAME_ITEM_UPGRADE_ITEM_IS_ZERO_GRADE
                    else:
                        res.wResultMessageCode = ITEM_UPGRADE_RESULT_SUCCESS
                        resultcode = GAME_SUCCESS
                        res.byItemGrade = equipdata.GetGrade() - 1
                elif pStoneData.byItem_Type == ITEM_TYPE_UPGRADE_STONE_WEAPON or pStoneData.byItem_Type == ITEM_TYPE_UPGRADE_STONE_ARMOR or pStoneData.byItem_Type == ITEM_TYPE_GREATER_UPGRADE_STONE_WEAPON or pStoneData.byItem_Type == ITEM_TYPE_GREATER_UPGRADE_STONE_ARMOR:
                    byItemTypeGroup = GetItemTypeGroup(pEquipData.byItem_Type)

                    if equipdata.GetGrade() == NTL_ITEM_MAX_GRADE:
                        resultcode = GAME_ITEM_UPGRADE_ALREADY_HIGHEST_GRADE
                        raise GotoError('END')  # python does not do goto. we are sorry.

                    #printf("pEquipData->byNeed_Min_Level %u, pStoneData->byNeed_Max_Level %u, byItemTypeGroup %u, pStoneData->byItem_Type %u \n", pEquipData->byNeed_Min_Level, pStoneData->byNeed_Max_Level, byItemTypeGroup, pStoneData->byItem_Type);
                    if pEquipData.byNeed_Min_Level > pStoneData.byNeed_Max_Level:
                        resultcode = GAME_ITEM_UPGRADE_MUST_USE_PROPER_LEVEL_STONE
                        raise GotoError('END')  # python does not do goto. we are sorry.

                    #check item type again
                    if byItemTypeGroup == ITEM_TYPE_GROUP_WEAPON:
                        if pStoneData.byItem_Type != ITEM_TYPE_UPGRADE_STONE_WEAPON and pStoneData.byItem_Type != ITEM_TYPE_GREATER_UPGRADE_STONE_WEAPON:
                            resultcode = GAME_ITEM_UPGRADE_MUST_USE_STONE_WEAPON
                            raise GotoError('END')  # python does not do goto. we are sorry.
                    elif byItemTypeGroup == ITEM_TYPE_GROUP_ARMOR:
                        if pStoneData.byItem_Type != ITEM_TYPE_UPGRADE_STONE_ARMOR and pStoneData.byItem_Type != ITEM_TYPE_GREATER_UPGRADE_STONE_ARMOR:
                            resultcode = GAME_ITEM_UPGRADE_MUST_USE_STONE_ARMOR
                            raise GotoError('END')  # python does not do goto. we are sorry.
                    else:
                        resultcode = GAME_ITEM_UPGRADE_WRONG_ITEM_TYPE
                        raise GotoError('END')  # python does not do goto. we are sorry.

                    pItemUpgrade = g_pTableContainer.GetItemUpgradeRateNewTable().GetUpgradeRateNewTbldat(byItemTypeGroup, equipdata.GetGrade())
                    if pItemUpgrade:
                        resultcode = GAME_SUCCESS

                        whiteStone = cPlayer.GetPlayerItemContainer().GetItem(req.byCorePlace, req.byCorePos)
                        if whiteStone and whiteStone.GetCount() > 0 and IsInvenContainer(whiteStone.GetPlace()):
                            if whiteStone.IsLocked():
                                resultcode = GAME_ITEM_IS_LOCK
                                raise GotoError('END')  # python does not do goto. we are sorry.

                            #check if its really a white stone
                            if whiteStone.GetTbldat().byItem_Type != ITEM_TYPE_STONE_CORE:
                                resultcode = GAME_ITEM_UPGRADE_CANT_USE_STONE_CORE_WITH_SAFE
                                raise GotoError('END')  # python does not do goto. we are sorry.
                            if pEquipData.byNeed_Min_Level > whiteStone.GetTbldat().byNeed_Max_Level:
                                resultcode = GAME_ITEM_UPGRADE_MUST_USE_PROPER_LEVEL_CORE_STONE
                                raise GotoError('END')  # python does not do goto. we are sorry.

                            res.byCorePlace = req.byCorePlace
                            res.byCorePos = req.byCorePos
                            res.byCoreStack = UnsignedSafeDecrease<BYTE>(whiteStone.GetCount(), 1)

                        byGradePlus = 1
                        if pStoneData.byItem_Type == ITEM_TYPE_GREATER_UPGRADE_STONE_WEAPON or pStoneData.byItem_Type == ITEM_TYPE_GREATER_UPGRADE_STONE_ARMOR:
                            byGradePlus = RandomRange(1, 3)


                        if Dbo_CheckProbabilityF(pItemUpgrade.fUpgrade_Success_Basic_Value):  #check if success
                            res.wResultMessageCode = ITEM_UPGRADE_RESULT_SUCCESS

                            cPlayer.PlayMascotEmotion(MASCOT_EMOTION_WONDER)

                            if equipdata.GetGrade() + byGradePlus > 15:
                                res.byItemGrade = NTL_ITEM_MAX_GRADE
                            else:
                                res.byItemGrade = equipdata.GetGrade() + byGradePlus
                        elif Dbo_CheckProbabilityF(pItemUpgrade.fUpgrade_Destroy_Rate):  #check if destroy
                            # like retail, the white stone saves the item from breaking, without it the item is lost
                            if whiteStone:
                                res.wResultMessageCode = ITEM_UPGRADE_RESULT_RESET
                                res.byItemGrade = UnsignedSafeDecrease<BYTE>(equipdata.GetGrade(), 2)
                            else:
                                res.wResultMessageCode = ITEM_UPGRADE_RESULT_DESTROY
                                res.byItemGrade = 0
                        else:  #item upgrade fail
                            res.wResultMessageCode = ITEM_UPGRADE_RESULT_FAIL

                            if whiteStone:
                                res.byItemGrade = equipdata.GetGrade()
                            else:
                                res.byItemGrade = equipdata.GetGrade() - 1
                    else:
                        resultcode = GAME_ITEM_UPGRADE_WRONG_ITEM_TYPE
                else:
                    ERR_LOG(LOG_HACK, "Player %u tried upgrading with invalid stone type %u", cPlayer.GetCharID(), pStoneData.byItem_Type)
                    resultcode = GAME_ITEM_UPGRADE_WRONG_ITEM_TYPE

                #update item grade
                if resultcode == GAME_SUCCESS:
                    if res.byItemGrade >= 12 and res.byItemGrade > equipdata.GetGrade():
                        if res.byItemGrade == NTL_ITEM_MAX_GRADE:
                            ERR_LOG(LOG_HACK, "Player %u upgraded %I64u (%u) to +15 from %u . stoneId %I64u (%u)", cPlayer.GetCharID(), equipdata.GetItemID(), equipdata.GetTblidx(), equipdata.GetGrade(), hpstonedata.GetItemID(), hpstonedata.GetTblidx())

                        CNtlPacket pChat(len(sGT_BROADCASTING_SYSTEM_NFY))
                        rChat = pChat.GetPacketData()
                        rChat.wOpCode = GT_BROADCASTING_SYSTEM_NFY
                        rChat.byMsgType = DBO_BROADCASTING_MSG_TYPE_ITEMUPGRADE
                        rChat.sData.sItemUpgrade.byGrade = res.byItemGrade
                        rChat.sData.sItemUpgrade.tblidx = equipdata.GetTblidx()
                        wcscpy_s(rChat.sData.sItemUpgrade.wszName, NTL_MAX_SIZE_CHAR_NAME + 1, cPlayer.GetCharName())
                        pChat.SetPacketLen(len(sGT_BROADCASTING_SYSTEM_NFY))
                        app.SendTo(app.GetChatServerSession(), pChat)

                    equipdata.SetGrade(res.byItemGrade)

                    CNtlPacket pQry(len(sGQ_ITEM_UPGRADE_WORK_REQ))
                    rQry = pQry.GetPacketData()
                    rQry.wOpCode = GQ_ITEM_UPGRADE_WORK_REQ
                    rQry.handle = cPlayer.GetID()
                    rQry.charId = cPlayer.GetCharID()
                    rQry.bIsSuccessful = True
                    rQry.bNeedToDestroyItem = (res.wResultMessageCode == ITEM_UPGRADE_RESULT_DESTROY)
                    rQry.bCoreItemUse = (whiteStone == None) ? False : True
                    rQry.itemId = equipdata.GetItemID()
                    rQry.byItemPlace = equipdata.GetPlace()
                    rQry.byItemPos = equipdata.GetPos()
                    rQry.byItemGrade = equipdata.GetGrade()

                    rQry.stoneId = hpstonedata.GetItemID()
                    rQry.byStonePlace = hpstonedata.GetPlace()
                    rQry.byStonePos = hpstonedata.GetPos()
                    rQry.byStoneStack = res.byStoneStack

                    if rQry.bCoreItemUse:
                        rQry.coreId = whiteStone.GetItemID()
                        rQry.byCorePlace = whiteStone.GetPlace()
                        rQry.byCorePos = whiteStone.GetPos()
                        rQry.byCoreStack = res.byCoreStack

                    pQry.SetPacketLen(len(sGQ_ITEM_UPGRADE_WORK_REQ))
                    app.SendTo(app.GetQueryServerSession(), pQry)

                    #delete/update core item
                    if whiteStone:
                        whiteStone.SetCount(res.byCoreStack, False, False, False)

                    #destroyed item: the query server deletes it, the client removes it when handling GU_ITEM_UPGRADE_RES
                    if rQry.bNeedToDestroyItem:
                        equipdata.SetCount(0, False, False, False)
                        equipdata = None

                #Delete/Update stone item
                hpstonedata.SetCount(res.byStoneStack, False, False, False)
            else:
                resultcode = GAME_ITEM_NOT_FOUND
        else:
            resultcode = GAME_ITEM_UPGRADE_NO_HOIPOI_STONE
            ERR_LOG(LOG_HACK, "ERROR: User %u dont have equip, hoi poi stone or stone count is 0 !!", cPlayer.GetCharID())
    else:
        resultcode = GAME_FAIL

    END:
        pass  # TODO(snake): port the rest of this

    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_ITEM_UPGRADE_RES))
    app.Send(GetHandle(), packet)

#-------------------------------------------------//-------------------------------------------------//-------------------------------------------------
#													   =====			PRIVATE SHOP			=====
#-------------------------------------------------//-------------------------------------------------//-------------------------------------------------
def RecvCreatePrivateShopReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    cPlayer.CreatePrivateShop()

def RecvExitPrivateShopReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    cPlayer.ClosePrivateShop()

def RecvItemInsertPrivateShopReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    if cPlayer.GetPrivateShop():
        cPlayer.GetPrivateShop().AddItem(req.byInventoryPlace, req.byInventoryPos, req.byPrivateShopInventorySlotPos)

def RecvItemUpdatePrivateShopReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    if cPlayer.GetPrivateShop():
        cPlayer.GetPrivateShop().UpdatePrice(req.byPrivateShopInventorySlotPos, req.dwZenny)

def RecvItemDeletePrivateShopReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    if cPlayer.GetPrivateShop():
        cPlayer.GetPrivateShop().DelItem(req.byPrivateShopInventorySlotPos)

def RecvOpenPrivateShopReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    wResultcode = GAME_FAIL

    if cPlayer.GetCharStateID() != CHARSTATE_PRIVATESHOP or cPlayer.GetCombatMode():
        wResultcode = GAME_CHAR_IS_WRONG_STATE
    elif cPlayer.GetCurWorld() == None or GetNaviEngine().IsBasicAttributeSet(cPlayer.GetCurWorld().GetNaviInstanceHandle(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().z, DBO_WORLD_ATTR_BASIC_FORBID_PC_SHOP):
        wResultcode = GAME_PRIVATESHOP_PRIVATESHOP_NOT_CREATE_PLACE
    elif cPlayer.GetPrivateShop():
        cPlayer.GetPrivateShop().OpenShop(req.bIsOwnerEmpty, req.byNoticeSize, req.wcNotice, req.wcPrivateShopName)
        return

    CNtlPacket packet(len(sGU_PRIVATESHOP_OPEN_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PRIVATESHOP_OPEN_RES
    res.wResultCode = wResultcode
    packet.SetPacketLen(len(sGU_PRIVATESHOP_OPEN_RES))
    cPlayer.SendPacket(packet)

def RecvEnterPrivateShopReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    shop = g_pPShopManager.GetPrivateShop(req.hOwner)
    if shop and req.hOwner != cPlayer.GetID():
        shop.EnterShop(cPlayer)
    else:
        CNtlPacket packet(len(sGU_PRIVATESHOP_ENTER_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_PRIVATESHOP_ENTER_RES
        res.wResultCode = GAME_PRIVATESHOP_PRIVATESHOP_NULL
        packet.SetPacketLen(len(sGU_PRIVATESHOP_ENTER_RES))
        g_pApp.Send(GetHandle(), packet)
def RecvLeavePrivateShopReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    shop = cPlayer.GetVisitPrivateShop()
    if shop and shop.GetOwner() and shop.GetOwner().GetID() == req.hOwner and cPlayer.GetID() != req.hOwner:
        shop.LeaveShop(cPlayer)
    else:
        CNtlPacket packet(len(sGU_PRIVATESHOP_LEAVE_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_PRIVATESHOP_LEAVE_RES
        res.wResultCode = GAME_PRIVATESHOP_PRIVATESHOP_NULL
        packet.SetPacketLen(len(sGU_PRIVATESHOP_LEAVE_RES))
        g_pApp.Send(GetHandle(), packet)

def RecvSelectItemPrivateShopReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    shop = cPlayer.GetVisitPrivateShop()
    if shop and shop.GetOwner() and shop.GetOwner().GetID() == req.hOwner and cPlayer.GetID() != req.hOwner:
        shop.SelectItem(req.byPrivateShopInventorySlotPos, req.byItemState, cPlayer)
    else:
        CNtlPacket packet(len(sGU_PRIVATESHOP_ITEM_SELECT_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_PRIVATESHOP_ITEM_SELECT_RES
        res.wResultCode = GAME_PRIVATESHOP_PRIVATESHOP_NULL
        packet.SetPacketLen(len(sGU_PRIVATESHOP_ITEM_SELECT_RES))
        g_pApp.Send(GetHandle(), packet)

def RecvBuyItemPrivateShopReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    shop = cPlayer.GetVisitPrivateShop()
    if shop and shop.GetOwner() and shop.GetOwner().GetID() == req.hOwner and cPlayer.GetID() != req.hOwner:
        shop.BuyItem(req.byPrivateShopInventorySlotPos, cPlayer)
    else:
        CNtlPacket packet(len(sGU_PRIVATESHOP_ITEM_BUYING_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_PRIVATESHOP_ITEM_BUYING_RES
        res.wResultCode = GAME_PRIVATESHOP_PRIVATESHOP_NULL
        packet.SetPacketLen(len(sGU_PRIVATESHOP_ITEM_BUYING_RES))
        g_pApp.Send(GetHandle(), packet)


def RecvClosePrivateShopReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    if cPlayer.GetPrivateShop():
        CNtlPacket packet(len(sGU_PRIVATESHOP_CLOSE_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_PRIVATESHOP_CLOSE_RES
        res.wResultCode = GAME_SUCCESS
        packet.SetPacketLen(len(sGU_PRIVATESHOP_CLOSE_RES))
        g_pApp.Send(GetHandle(), packet)

        CNtlPacket packet2(len(sGU_PRIVATESHOP_CLOSE_NFY))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_PRIVATESHOP_CLOSE_NFY
        res2.hOwner = cPlayer.GetID()
        packet2.SetPacketLen(len(sGU_PRIVATESHOP_CLOSE_NFY))
        cPlayer.Broadcast(packet2, cPlayer)

        cPlayer.SendCharStatePrivateShop(True, PRIVATESHOP_STATE_CLOSE, NTL_W(""))

        cPlayer.GetPrivateShop().CloseShop()
    else:
        ERR_LOG(LOG_USER, "player %u no private shop found.", cPlayer.GetCharID())

def RecvPickUpItemReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if not cPlayer or not cPlayer.IsInitialized():
        return

    wRes = GAME_FAIL

    if cPlayer.IsTrading():
        wRes = GAME_LOOTING_FAIL
    elif cPlayer.HasPrivateShop():
        wRes = GAME_LOOTING_FAIL
    elif cPlayer.GetCurWorld() == None:
        wRes = GAME_WORLD_NOT_FOUND
    elif cPlayer.IsFainting():
        wRes = GAME_CHAR_IS_WRONG_STATE
    elif cPlayer.GetAspectStateId() == ASPECTSTATE_SPINNING_ATTACK or cPlayer.GetAspectStateId() == ASPECTSTATE_ROLLING_ATTACK:
        wRes = GAME_CHAR_IS_WRONG_STATE
    else:
        item = g_pItemManager.FindDrop(req.handle)
        if item and item.IsInitialized():
            #check if still on ground
            if item.GetCurWorld() == None:
                wRes = GAME_LOOTING_FAIL

            elif item.GetLocked():
                wRes = GAME_ITEM_IS_LOCK

            #check distance
            elif cPlayer.IsInRange(item, NTL_MAX_LOOTING_DISTANCE) == False:
                wRes = GAME_LOOTING_FAIL

            #check ownership
            elif item.IsOwnership(cPlayer) == False:
                wRes = GAME_LOOTING_FAIL

            elif item.GetObjType() != OBJTYPE_DROPITEM:
                wRes = GAME_LOOTING_FAIL

            else:
                item.PickUpItem(cPlayer)
                return  #return because we send item_pick_res in PickUpItem function

    CNtlPacket packet(len(sGU_ITEM_PICK_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_ITEM_PICK_RES
    res.wResultCode = wRes
    packet.SetPacketLen(len(sGU_ITEM_PICK_RES))
    g_pApp.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#		RENEW ITEM DURATION
#--------------------------------------------------------------------------------------//
def RecvItemDurationRenewReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()
    resultcode = GAME_SUCCESS

    pItem = cPlayer.GetPlayerItemContainer().GetItem(req.hItemHandle)
    if pItem and pItem.GetCount() > 0 and IsInvenContainer(pItem.GetPlace()):
        if pItem.IsLocked() == False:
            pItemData = g_pTableContainer.GetItemTable().FindData(req.itemTblidx)
            if pItemData and pItemData.tblidx == pItem.GetTblidx():
                if pItemData.bIsCanRenewal:
                    dwPaymentAmount = 0
                    if pItemData.byCommonPointType == 1:  # 1 == NETPY TOKEN
                        if cPlayer.GetNetPy() >= pItemData.CommonPoint:
                            CNtlPacket packet2(len(sGU_ITEM_UPDATE))
                            res2 = packet2.GetPacketData()
                            res2.wOpCode = GU_ITEM_UPDATE
                            res2.handle = req.hItemHandle
                            memcpy(res2.sItemData, pItem.GetItemData(), len(sITEM_DATA))

                            if pItem.IsExpired() == False:
                                res2.sItemData.nUseEndTime = pItem.GetItemData().nUseEndTime + pItemData.dwUseDurationMax
                            else:
                                res2.sItemData.nUseEndTime = app.GetTime() + pItemData.dwUseDurationMax

                            packet2.SetPacketLen(len(sGU_ITEM_UPDATE))
                            app.Send(GetHandle(), packet2)

                            pItem.SetUseEndTime(res2.sItemData.nUseEndTime)

                            dwPaymentAmount = pItemData.CommonPoint

                            cPlayer.UpdateNetPy(cPlayer.GetNetPy() - pItemData.CommonPoint, 0, False)
                        else:
                            resultcode = GAME_NETP_POINT_NOT_ENOUGH
                    elif pItemData.byCommonPointType == 2:  # 2 == CASH POINTS
                        if cPlayer.GetItemShopCash() >= pItemData.CommonPoint:
                            CNtlPacket packet2(len(sGU_ITEM_UPDATE))
                            res2 = packet2.GetPacketData()
                            res2.wOpCode = GU_ITEM_UPDATE
                            res2.handle = req.hItemHandle
                            memcpy(res2.sItemData, pItem.GetItemData(), len(sITEM_DATA))

                            if pItem.IsExpired() == False:
                                res2.sItemData.nUseEndTime = pItem.GetItemData().nUseEndTime + pItemData.dwUseDurationMax
                            else:
                                res2.sItemData.nUseEndTime = app.GetTime() + pItemData.dwUseDurationMax

                            packet2.SetPacketLen(len(sGU_ITEM_UPDATE))
                            app.Send(GetHandle(), packet2)

                            pItem.SetUseEndTime(res2.sItemData.nUseEndTime)

                            dwPaymentAmount = pItemData.CommonPoint

                            cPlayer.SetItemShopCash(cPlayer.GetItemShopCash() - pItemData.CommonPoint)
                        else:
                            resultcode = GAME_NETP_POINT_NOT_ENOUGH
                    else:  #zeni
                        if cPlayer.GetZeni() >= pItemData.dwCost:
                            CNtlPacket packet2(len(sGU_ITEM_UPDATE))
                            res2 = packet2.GetPacketData()
                            res2.wOpCode = GU_ITEM_UPDATE
                            res2.handle = req.hItemHandle
                            memcpy(res2.sItemData, pItem.GetItemData(), len(sITEM_DATA))

                            if pItem.IsExpired() == False:
                                res2.sItemData.nUseEndTime = pItem.GetItemData().nUseEndTime + pItemData.dwUseDurationMax
                            else:
                                res2.sItemData.nUseEndTime = app.GetTime() + pItemData.dwUseDurationMax

                            packet2.SetPacketLen(len(sGU_ITEM_UPDATE))
                            app.Send(GetHandle(), packet2)

                            pItem.SetUseEndTime(res2.sItemData.nUseEndTime)

                            dwPaymentAmount = pItemData.dwCost

                            cPlayer.UpdateZeni(ZENNY_CHANGE_TYPE_SHOP_DURATION_RENEW, pItemData.dwCost, False, False)
                        else:
                            resultcode = GAME_ZENNY_NOT_ENOUGH

                    if resultcode == GAME_SUCCESS:
                        if cPlayer.GetPlayerItemContainer().HasItemInDuration(pItem.GetID()) == False:
                            cPlayer.GetPlayerItemContainer().AddItemDuration(pItem.GetID(), pItem)

                        CNtlPacket pQry(len(sGQ_DURATION_RENEW_REQ))
                        rQry = pQry.GetPacketData()
                        rQry.wOpCode = GQ_DURATION_RENEW_REQ
                        rQry.charId = cPlayer.GetCharID()
                        rQry.accountId = cPlayer.GetAccountID()
                        rQry.byPayType = pItemData.byCommonPointType
                        rQry.dwPayAmount = dwPaymentAmount
                        rQry.sData.itemID = pItem.GetItemID()
                        rQry.sData.nUseEndTime = pItem.GetUseEndTime()
                        pQry.SetPacketLen(len(sGQ_DURATION_RENEW_REQ))
                        app.SendTo(app.GetQueryServerSession(), pQry)
                else:
                    resultcode = GAME_ITEM_CANT_RENEWRAL
            else:
                resultcode = GAME_ITEM_NOT_FOUND
        else:
            resultcode = GAME_ITEM_IS_LOCK
    else:
        resultcode = GAME_ITEM_NOT_FOUND

    CNtlPacket packet(len(sGU_DURATION_RENEW_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_DURATION_RENEW_RES
    res.hItemHandle = req.hItemHandle
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_DURATION_RENEW_RES))
    app.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		UPDATE ITEM BATTLE ATTRIBUTE
#--------------------------------------------------------------------------------------//
def RecvItemChangeBattleAttributeReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()
    resultcode = GAME_SUCCESS
    byBattleattribute = BATTLE_ATTRIBUTE_NONE
    dwPrice = 0

    pNpc = g_pObjectManager.GetNpc(req.npcHandle)
    if pNpc:
        if pNpc.GetTbldat().byJob == NPC_JOB_ITEM_UPGRADE:
            if BIT_FLAG_TEST(pNpc.GetTbldat().dwFunc_Bit_Flag, NPC_FUNC_FLAG_ITEM_UPGRADE):
                if cPlayer.IsInRange(pNpc, DBO_DISTANCE_CHECK_TOLERANCE):
                    if IsInvenContainer(req.byItemPlace):
                        pItem = cPlayer.GetPlayerItemContainer().GetItem(req.byItemPlace, req.byItemPos)
                        if pItem and Dbo_CanChangeItemBattleAttribute(pItem.GetTbldat().byEquip_Type, pItem.GetTbldat().byItem_Type):
                            if pItem.IsLocked() == False:
                                dwPrice = Dbo_GetChargeItemBattleAttributeChange(pItem.GetRank(), pItem.GetTbldat().byNeed_Min_Level)

                                if cPlayer.GetZeni() >= dwPrice:
                                    additionalItem = cPlayer.GetPlayerItemContainer().GetItem(req.byAdditialItemPlace, req.byAdditialItemPos)
                                    if additionalItem and additionalItem.GetCount() > 0 and additionalItem.GetGrade() == 0 and req.byAdditionalAttribute < BATTLE_ATTRIBUTE_COUNT and additionalItem.IsLocked() == False and IsInvenContainer(additionalItem.GetPlace()) and additionalItem.GetTbldat().byNeed_Min_Level >= pItem.GetTbldat().byNeed_Min_Level and additionalItem.GetRank() >= pItem.GetRank():
                                        if Dbo_CheckProbability(70):
                                            byBattleattribute = req.byAdditionalAttribute
                                        else:
                                            byBattleattribute = pItem.GetBattleAttribute()

                                        additionalItem.SetCount(additionalItem.GetCount() - 1, False, True)
                                    else:
                                        if Dbo_CheckProbability(50):
                                            byBattleattribute = RandomRange(BATTLE_ATTRIBUTE_HONEST, BATTLE_ATTRIBUTE_FUNNY)
                                        else:
                                            byBattleattribute = pItem.GetBattleAttribute()


                                    pItem.SetBattleAttribute(byBattleattribute)
                                    cPlayer.UpdateZeni(ZENNY_CHANGE_TYPE_ITEM_ATTRIBUTE_CHANGE, dwPrice, False, False)

                                    CNtlPacket packetQry(len(sGQ_ITEM_CHANGE_ATTRIBUTE_REQ))
                                    resQry = packetQry.GetPacketData()
                                    resQry.wOpCode = GQ_ITEM_CHANGE_ATTRIBUTE_REQ
                                    resQry.charId = cPlayer.GetCharID()
                                    resQry.handle = cPlayer.GetID()
                                    resQry.byBattleAttribute = byBattleattribute
                                    resQry.itemId = pItem.GetItemID()
                                    resQry.dwZeni = dwPrice
                                    packetQry.SetPacketLen(len(sGQ_ITEM_CHANGE_ATTRIBUTE_REQ))
                                    app.SendTo(app.GetQueryServerSession(), packetQry)

                                else:
                                    resultcode = GAME_ZENNY_NOT_ENOUGH
                            else:
                                resultcode = GAME_ITEM_IS_LOCK
                        else:
                            resultcode = GAME_ITEM_CHANGE_BATTLE_ATTRIBUTE_NO_SUBJECT_ITEM
                    else:
                        resultcode = GAME_FAIL
                else:
                    resultcode = GAME_TARGET_TOO_FAR
            else:
                resultcode = GAME_TARGET_HAS_NOT_FUNCTION
        else:
            resultcode = GAME_TARGET_HAS_DIFFERENT_JOB
    else:
        resultcode = GAME_TARGET_NOT_FOUND

    CNtlPacket packet(len(sGU_ITEM_CHANGE_BATTLE_ATTRIBUTE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_ITEM_CHANGE_BATTLE_ATTRIBUTE_RES
    res.byItemPlace = req.byItemPlace
    res.byItemPos = req.byItemPos
    res.byBattleAttribute = byBattleattribute
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_ITEM_CHANGE_BATTLE_ATTRIBUTE_RES))
    app.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		UPGRADE ITEM BY COUPON
#--------------------------------------------------------------------------------------//
def RecvItemUpgradeByCouponReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    resultcode = GAME_FAIL

    if IsInvenContainer(req.byCouponPlace) and IsInvenContainer(req.byItemPlace):
        pItemEquipment = cPlayer.GetPlayerItemContainer().GetItem(req.byItemPlace, req.byItemPos)
        if pItemEquipment:
            if pItemEquipment.IsLocked():  #check if locked
                resultcode = GAME_ITEM_IS_LOCK
            elif pItemEquipment.GetGrade() > 0:  # only allow on items with grade 0
                resultcode = GAME_ITEM_UPGRADE_COUPON_GRADE_FAIL
            elif pItemEquipment.GetRestrictType() != ITEM_RESTRICT_TYPE_NONE or pItemEquipment.GetRestrictState() != ITEM_RESTRICT_STATE_TYPE_NONE:  # Only allow on items without restriction
                resultcode = GAME_ITEM_UPGRADE_FAIL_FOR_DURATION_ITEM
            elif pItemEquipment.GetDurationtype() != eDURATIONTYPE_NORMAL:  # check if item has duration
                resultcode = GAME_ITEM_UPGRADE_FAIL_FOR_DURATION_ITEM
            elif pItemEquipment.NeedToIdentify() == True:
                resultcode = GAME_ITEM_UPGRADE_FAIL_FOR_DURATION_ITEM
            else:
                pItemCoupon = cPlayer.GetPlayerItemContainer().GetItem(req.byCouponPlace, req.byCouponPos)
                if pItemCoupon:
                    byCouponItemType = pItemCoupon.GetTbldat().byItem_Type
                    byItemTypeGroup = GetItemTypeGroup(pItemEquipment.GetTbldat().byItem_Type)

                    if byItemTypeGroup != ITEM_TYPE_GROUP_WEAPON and byItemTypeGroup != ITEM_TYPE_GROUP_ARMOR:
                        resultcode = GAME_ITEM_UPGRADE_WRONG_ITEM_TYPE
                    elif byItemTypeGroup == ITEM_TYPE_GROUP_WEAPON and byCouponItemType != ITEM_TYPE_UPGRADE_COUPON_WEAPON and byCouponItemType != ITEM_TYPE_UPGRADE_COUPON_FULL:
                        resultcode = GAME_ITEM_UPGRADE_MUST_USE_STONE_WEAPON
                    elif byItemTypeGroup == ITEM_TYPE_GROUP_ARMOR and byCouponItemType != ITEM_TYPE_UPGRADE_COUPON_ARMOR and byCouponItemType != ITEM_TYPE_UPGRADE_COUPON_FULL:
                        resultcode = GAME_ITEM_UPGRADE_MUST_USE_STONE_ARMOR
                    elif pItemCoupon.IsLocked():  #check if locked
                        resultcode = GAME_ITEM_IS_LOCK
                    elif pItemCoupon.GetCount() == 0 or pItemCoupon.GetCount() > pItemCoupon.GetTbldat().byMax_Stack:  #check stack count
                        resultcode = GAME_ITEM_STACK_FAIL
                    elif pItemEquipment.GetTbldat().byNeed_Min_Level > pItemCoupon.GetTbldat().byNeed_Max_Level:  #check if item level is higher than max coupon level
                        resultcode = GAME_ITEM_NOT_INSERT_BEAD_INVALID_LEVEL
                    elif pItemEquipment.GetTbldat().byNeed_Min_Level < pItemCoupon.GetTbldat().byNeed_Min_Level:  #check if item level is lower than min. coupon level
                        resultcode = GAME_ITEM_NOT_INSERT_BEAD_INVALID_LEVEL
                    else:
                        resultcode = GAME_SUCCESS

                        CNtlPacket pQry(len(sGQ_ITEM_UPGRADE_BY_COUPON_REQ))
                        rQry = pQry.GetPacketData()
                        rQry.wOpCode = GQ_ITEM_UPGRADE_BY_COUPON_REQ
                        rQry.handle = cPlayer.GetID()
                        rQry.charId = cPlayer.GetCharID()
                        rQry.byCouponPlace = req.byCouponPlace
                        rQry.byCouponPos = req.byCouponPos
                        rQry.byGrade = pItemCoupon.GetTbldat().Charm_Tblidx
                        rQry.byItemPlace = req.byItemPlace
                        rQry.byItemPos = req.byItemPos
                        rQry.byRestrictState = ITEM_RESTRICT_STATE_TYPE_CHARACTER_GET
                        rQry.byDurationType = eDURATIONTYPE_FLATSUM
                        rQry.couponId = pItemCoupon.GetItemID()
                        rQry.itemId = pItemEquipment.GetItemID()
                        rQry.nUseStartTime = app.GetTime()
                        rQry.nUseEndTime = rQry.nUseStartTime + pItemCoupon.GetTbldat().contentsTblidx
                        pQry.SetPacketLen(len(sGQ_ITEM_UPGRADE_BY_COUPON_REQ))
                        app.SendTo(app.GetQueryServerSession(), pQry)

                        # lock equipment and coupon
                        pItemEquipment.SetLocked(True)
                        pItemCoupon.SetLocked(True)
                else:
                    resultcode = GAME_ITEM_UPGRADE_COUPON_NOT_FOUND
        else:
            resultcode = GAME_ITEM_NOT_FOUND
    else:
        resultcode = GAME_FAIL

    if resultcode != GAME_SUCCESS:
        CNtlPacket packet(len(sGU_ITEM_UPGRADE_BY_COUPON_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_ITEM_UPGRADE_BY_COUPON_RES
        res.byItemPlace = req.byItemPlace
        res.byItemPos = req.byItemPos
        res.byCouponPlace = req.byCouponPlace
        res.byCouponPos = req.byCouponPos
        res.wResultCode = resultcode
        packet.SetPacketLen(len(sGU_ITEM_UPGRADE_BY_COUPON_RES))
        app.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		UPDATE SHORTCUT KEY
#--------------------------------------------------------------------------------------//
def RecvShortcutKeyUpdateReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()
    if req.byCount > 0 and req.byCount < NTL_SHORTCUT_MAX_COUNT:
        CNtlPacket packet(len(sGU_CHAR_KEY_UPDATE_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_CHAR_KEY_UPDATE_RES
        res.wResultCode = GAME_SUCCESS
        packet.SetPacketLen(len(sGU_CHAR_KEY_UPDATE_RES))
        app.Send(GetHandle(), packet)

        CNtlPacket pQry(len(sGQ_CHAR_KEY_UPDATE_REQ))
        rQry = pQry.GetPacketData()
        rQry.wOpCode = GQ_CHAR_KEY_UPDATE_REQ
        rQry.charID = cPlayer.GetCharID()
        rQry.accountID = cPlayer.GetAccountID()
        rQry.byCount = req.byCount
        memcpy(rQry.asData, req.asData, len(req.asData))
        pQry.SetPacketLen(len(sGQ_CHAR_KEY_UPDATE_REQ))
        app.SendTo(app.GetQueryServerSession(), pQry)

def RecvAttackTargetNfy(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    #printf("%u %u %u %u\n", req->byAvatarType, req->Unknown, req->Unknown2, req->Unknown3);

    if CSummonPet* pPet = cPlayer.GetSummonPet():
        if pPet.GetAttackTarget() == cPlayer.GetTargetHandle() or cPlayer.GetTargetHandle() == INVALID_HOBJECT:
            pPet.SetAttackTarget(INVALID_HOBJECT)
        elif cPlayer.GetTargetHandle() != INVALID_HOBJECT and cPlayer.GetTargetHandle() != cPlayer.GetID():
            pPet.SetAttackTarget(cPlayer.GetTargetHandle())

#--------------------------------------------------------------------------------------//
#		SELECT CHARACTER TITLE
#--------------------------------------------------------------------------------------//
def RecvSelectCharTitleReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp
    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    # Note:
    # - When unset char title, then req->tblIndex is INVALID_TBLIDX.

    if cPlayer.GetCharTitleID() != req.tblIndex:
        if req.tblIndex != INVALID_TBLIDX:
            charTitleTbldat = g_pTableContainer.GetCharTitleTable().FindData(req.tblIndex)
            if charTitleTbldat == None:
                resultcode = CHARTITLE_NO_HAVE
            else:
                if (req.tblIndex - 1) / NTL_MAX_CHAR_TITLE_FLAG_COUNT >= NTL_MAX_CHAR_TITLE_COUNT_IN_FLAG:
                    resultcode = CHARTITLE_NO_HAVE
                elif cPlayer.CheckCharTitle(req.tblIndex - 1) == False:  #check if player has title
                    resultcode = CHARTITLE_NO_HAVE
    else:
        resultcode = GAME_FAIL

    CNtlPacket packet(len(sGU_CHARTITLE_SELECT_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHARTITLE_SELECT_RES
    res.tblIndex = req.tblIndex
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_CHARTITLE_SELECT_RES))
    app.Send(GetHandle(), packet)


    if resultcode == GAME_SUCCESS:
        #send to database
        CNtlPacket packet(len(sGQ_CHARTITLE_SELECT_REQ))
        res = packet.GetPacketData()
        res.wOpCode = GQ_CHARTITLE_SELECT_REQ
        res.charId = cPlayer.GetCharID()
        res.charTitle = req.tblIndex
        packet.SetPacketLen(len(sGQ_CHARTITLE_SELECT_REQ))
        app.SendTo(app.GetQueryServerSession(), packet)

        #send nfy to other players that my title updated
        CNtlPacket packet2(len(sGU_CHARTITLE_SELECT_NFY))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_CHARTITLE_SELECT_NFY
        res2.charTitle = req.tblIndex
        res2.handle = cPlayer.GetID()
        packet2.SetPacketLen(len(sGU_CHARTITLE_SELECT_NFY))
        cPlayer.BroadcastToNeighbor(packet2)

        #update char id
        cPlayer.SetCharTitleID(req.tblIndex)

        #update attributes
        cPlayer.GetCharAtt().CalculateAll()


def RecvPartySelectStateReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    wResultcode = GAME_SUCCESS

    if req.bySelectState == NTL_PARTY_SELECT_TYPE_FIRST or req.bySelectState > NTL_PARTY_SELECT_TYPE_LAST:
        wResultcode = GAME_FAIL
    elif cPlayer.GetParty() == None or cPlayer.GetPartyID() == INVALID_PARTYID:
        wResultcode = GAME_PARTY_YOU_ARE_NOT_IN_PARTY
    elif cPlayer.GetCCBD() == None:
        wResultcode = GAME_FAIL
    else:
        cPlayer.GetParty().PartyMemberSelect(cPlayer.GetID(), req.bySelectState)

    CNtlPacket packet(len(sGU_PARTY_SELECT_STATE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_SELECT_STATE_RES
    res.bySelectState = req.bySelectState
    res.wResultCode = wResultcode
    packet.SetPacketLen(len(sGU_PARTY_SELECT_STATE_RES))
    cPlayer.SendPacket(packet)


#--------------------------------------------------------------------------------------//
#		(CCBD) BATTLE DUNGEON ENTER REQUEST
#--------------------------------------------------------------------------------------//
def RecvBattleDungeonEnterReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    wResultcode = GAME_SUCCESS

    #if (cPlayer->IsGameMaster()) //only allow for gm until its done
    #{
    pNpc = g_pObjectManager.GetNpc(req.hNpc)
    if pNpc and cPlayer.IsInRange(pNpc, DBO_DISTANCE_CHECK_TOLERANCE):
        if pNpc.GetTbldat().byJob != NPC_JOB_BATTLE_DUNGEON_MANAGER:
            wResultcode = GAME_TARGET_HAS_DIFFERENT_JOB
        elif BIT_FLAG_TEST(pNpc.GetTbldat().dwFunc_Bit_Flag, NPC_FUNC_FLAG_BATTLE_DUNGEON_MANAGER) == False:
            wResultcode = GAME_TARGET_HAS_NOT_FUNCTION
        else:
            if cPlayer.GetParty() and cPlayer.GetPartyID() != INVALID_PARTYID:
                if cPlayer.GetParty().GetPartyLeaderID() == cPlayer.GetID():
                    if cPlayer.GetParty().IsEveryoneInLeaderRange(cPlayer, NTL_MAX_RADIUS_OF_VISIBLE_AREA):
                        byBeginStage = 1
                        pItem = None

                        if req.hItem != INVALID_HOBJECT:
                            pItem = cPlayer.GetPlayerItemContainer().GetItem(req.hItem)
                            if pItem and pItem.GetCount() > 0 and pItem.IsLocked() == False and IsInvenContainer(pItem.GetPlace()):
                                if pItem.GetTbldat().byItem_Type == ITEM_TYPE_BATTLE_DUNGEON_TICKET:
                                    byBeginStage = pItem.GetTbldat().contentsTblidx

                        pDungeon = g_pDungeonManager.CreateBattleDungeon(cPlayer, wResultcode, byBeginStage)
                        if pDungeon == None:
                            wResultcode = GAME_PARTY_DUNGEON_IS_NOT_CREATED
                        else:
                            if pItem and byBeginStage > 1:
                                pItem.SetCount(pItem.GetCount() - 1, False, True)
                    else:
                        wResultcode = GAME_PARTY_MEMBER_IS_TOO_FAR
                else:
                    wResultcode = GAME_COMMON_YOU_ARE_NOT_A_PARTY_LEADER
            else:
                wResultcode = GAME_COMMON_YOU_ARE_NOT_IN_A_PARTY
    else:
        wResultcode = GAME_FAIL
    #}
    #else wResultcode = GAME_FAIL;

    CNtlPacket packet(len(sGU_BATTLE_DUNGEON_ENTER_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_BATTLE_DUNGEON_ENTER_RES
    res.wResultCode = wResultcode
    packet.SetPacketLen(len(sGU_BATTLE_DUNGEON_ENTER_RES))
    g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		(CCBD) BATTLE DUNGEON LEAVE REQUEST
#--------------------------------------------------------------------------------------//
def RecvBattleDungeonLeaveReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    wResultcode = GAME_SUCCESS

    if cPlayer.GetCCBD():
        pWorld = cPlayer.GetCCBD().GetWorld()
        if pWorld:
            if cPlayer.GetParty() and cPlayer.GetParty().IsLastStageRewardOpen():
                cPlayer.GetParty().ClaimLastStageReward(cPlayer)  #last stage cleared: only this player takes the reward and leaves
            elif cPlayer.GetParty():
                cPlayer.LeaveParty()  #here we leave party and get teleported out
            else:
                cPlayer.StartTeleport(pWorld.GetTbldat().outWorldLoc, cPlayer.GetCurDir(), pWorld.GetTbldat().outWorldTblidx, TELEPORT_TYPE_WORLD_MOVE)
        else:
            wResultcode = GAME_WORLD_NOT_FOUND
    else:
        wResultcode = GAME_FAIL

    CNtlPacket packet(len(sGU_BATTLE_DUNGEON_LEAVE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_BATTLE_DUNGEON_LEAVE_RES
    res.wResultCode = wResultcode
    g_pApp.Send(GetHandle(), packet)

def RecvItemSealReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    wResultcode = GAME_SUCCESS

    if IsInvenContainer(req.byItemPlace) and IsInvenContainer(req.bySealPlace):
        pNpc = g_pObjectManager.GetNpc(cPlayer.GetFacingHandle())
        if pNpc == None:
            wResultcode = GAME_FAIL
        elif cPlayer.IsInRange(pNpc, DBO_DISTANCE_CHECK_TOLERANCE) == False:
            wResultcode = GAME_TARGET_TOO_FAR
        elif pNpc.GetTbldat().byJob != NPC_JOB_VENDING_MACHINE:
            wResultcode = GAME_TARGET_HAS_DIFFERENT_JOB
        elif BIT_FLAG_TEST(pNpc.GetTbldat().dwFunc_Bit_Flag, NPC_FUNC_FLAG_SUMMON_PET) == False:
            wResultcode = GAME_TARGET_HAS_NOT_FUNCTION
        else:
            pItem = cPlayer.GetPlayerItemContainer().GetItem(req.byItemPlace, req.byItemPos)
            if pItem == None:
                wResultcode = GAME_NEEDITEM_NOT_FOUND
            elif pItem.IsLocked():
                wResultcode = GAME_ITEM_IS_LOCK
            elif IsSealing(pItem.GetRestrictType(), pItem.GetRestrictState(), pItem.GetTbldat().byEquip_Type) == False:
                wResultcode = GAME_FAIL
            else:
                pSealItem = cPlayer.GetPlayerItemContainer().GetItem(req.bySealPlace, req.bySealPos)
                if pSealItem == None or pSealItem.GetCount() == 0:
                    wResultcode = GAME_NEEDITEM_NOT_FOUND
                elif pSealItem.IsLocked():
                    wResultcode = GAME_ITEM_IS_LOCK
                elif pSealItem.GetTbldat().byItem_Type != ITEM_TYPE_SEAL:
                    wResultcode = GAME_ITEM_TYPE_NOT_MISMATCHED
                else:
                    byRequiredStack = GetRequiredSealItemNum(pItem.GetRank(), pItem.GetGrade())
                    #	printf("byRequiredStack %u \n", byRequiredStack);
                    if pSealItem.GetCount() >= byRequiredStack:
                        pSealItem.SetLocked(True)
                        pItem.SetLocked(True)

                        CNtlPacket pQry(len(sGQ_ITEM_SEAL_REQ))
                        rQry = pQry.GetPacketData()
                        rQry.wOpCode = GQ_ITEM_SEAL_REQ
                        rQry.handle = cPlayer.GetID()
                        rQry.charId = cPlayer.GetCharID()
                        rQry.byItemPlace = req.byItemPlace
                        rQry.byItemPos = req.byItemPos
                        rQry.itemId = pItem.GetItemID()
                        rQry.byRestrictState = ITEM_RESTRICT_STATE_TYPE_SEAL
                        rQry.bySealPlace = req.bySealPlace
                        rQry.bySealPos = req.bySealPos
                        rQry.SealitemId = pSealItem.GetItemID()
                        rQry.bySealStack = byRequiredStack
                        pQry.SetPacketLen(len(sGQ_ITEM_SEAL_REQ))
                        app.SendTo(app.GetQueryServerSession(), pQry)

                        return
                    else:
                        wResultcode = GAME_ITEM_NOT_ENOUGH
    else:
        wResultcode = GAME_FAIL


    CNtlPacket packet(len(sGU_ITEM_SEAL_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_ITEM_SEAL_RES
    res.wResultCode = wResultcode
    res.byItemPlace = req.byItemPlace
    res.byItemPos = req.byItemPos
    res.bySealPlace = req.bySealPlace
    res.bySealPos = req.bySealPos
    res.byRestrictState = ITEM_RESTRICT_STATE_TYPE_SEAL
    g_pApp.Send(GetHandle(), packet)

def RecvItemSealExtractReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    wResultcode = GAME_SUCCESS

    if IsInvenContainer(req.byItemPlace):
        pItem = cPlayer.GetPlayerItemContainer().GetItem(req.byItemPlace, req.byItemPos)
        if pItem == None:
            wResultcode = GAME_NEEDITEM_NOT_FOUND
        elif pItem.IsLocked():
            wResultcode = GAME_ITEM_IS_LOCK
        elif IsSealItem(pItem.GetRestrictState()) == False:
            wResultcode = GAME_FAIL
        else:
            pItem.SetLocked(True)

            CNtlPacket pQry(len(sGQ_ITEM_SEAL_EXTRACT_REQ))
            rQry = pQry.GetPacketData()
            rQry.wOpCode = GQ_ITEM_SEAL_EXTRACT_REQ
            rQry.handle = cPlayer.GetID()
            rQry.charId = cPlayer.GetCharID()
            rQry.byItemPlace = req.byItemPlace
            rQry.byItemPos = req.byItemPos
            rQry.itemId = pItem.GetItemID()
            rQry.byRestrictState = GetDefaultRestrictState(pItem.GetTbldat().byRestrictType, pItem.GetTbldat().byItem_Type, True)
            pQry.SetPacketLen(len(sGQ_ITEM_SEAL_EXTRACT_REQ))
            app.SendTo(app.GetQueryServerSession(), pQry)

            return
    else:
        wResultcode = GAME_FAIL


    CNtlPacket packet(len(sGU_ITEM_SEAL_EXTRACT_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_ITEM_SEAL_EXTRACT_RES
    res.wResultCode = wResultcode
    res.byItemPlace = req.byItemPlace
    res.byItemPos = req.byItemPos
    g_pApp.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		LOAD AUCTION HOUSE ITEMS
#--------------------------------------------------------------------------------------//
def RecvLoadAuctionHouseReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    #ERR_LOG(LOG_USER, "Account %u request auction house", cPlayer->GetAccountID());
    #printf("byPage: %i, byTabType: %u, uiPage: %u, bySortType: %u, byClassType:%u, byItemType:%u, byRank:%u, byMinLevel:%u,byMaxLevel:%u \n",
    #	req->byPage, req->byTabType, req->uiPage, req->bySortType, req->byClassType, req->byItemType, req->byRank, req->byMinLevel, req->byMaxLevel);

    CNtlPacket packet(len(sGT_TENKAICHIDAISIJYOU_LIST_REQ))
    res = packet.GetPacketData()
    res.wOpCode = GT_TENKAICHIDAISIJYOU_LIST_REQ
    res.accountId = cPlayer.GetAccountID()
    NTL_SAFE_WCSCPY(res.awchItemName, req.awchItemName)
    res.byPage = req.byPage
    res.byClass = req.byClassType
    res.byItemType = req.byItemType
    res.byMaxLevel = req.byMaxLevel
    res.byMinLevel = req.byMinLevel
    res.byRank = req.byRank
    res.bySortType = req.bySortType
    res.byTabType = req.byTabType
    res.charId = cPlayer.GetCharID()
    res.uiPage = req.uiPage
    packet.SetPacketLen(len(sGT_TENKAICHIDAISIJYOU_LIST_REQ))
    app.SendTo(app.GetChatServerSession(), packet)
#--------------------------------------------------------------------------------------//
#		SELL ITEM AT AUCTON HOUSE
#--------------------------------------------------------------------------------------//
def RecvSellAuctionHouseReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    dwSellFee = Dbo_GetAuctionHouseSellFee(req.dwPrice)

    wResult: "WORD" = None

    #check if enough zeni
    if cPlayer.GetLevel() >= NTL_AUCTIONHOUSE_REQUIRED_LV:
        if cPlayer.GetZeni() >= dwSellFee:
            if req.dwPrice <= NTL_MAX_USE_ZENI and req.dwPrice > 0:
                if IsInvenContainer(req.byPlace):
                    pItem = cPlayer.GetPlayerItemContainer().GetItem(req.byPlace, req.byPosition)
                    if pItem and pItem.CanAuctionhouse():
                        #check if enough item
                        if (req.byCount <= pItem.GetCount() and pItem.GetCount() > 0 and req.byCount > 0) and (pItem.GetTbldat().byMax_Stack >= req.byCount):
                            if app.GetChatServerSession():
                                pItemData = pItem.GetTbldat()

                                cPlayer.UpdateZeni(ZENNY_CHANGE_TYPE_TMP_SELL_FEE, dwSellFee, False, False)

                                CNtlPacket packet(len(sGT_TENKAICHIDAISIJYOU_SELL_REQ))
                                res = packet.GetPacketData()
                                res.wOpCode = GT_TENKAICHIDAISIJYOU_SELL_REQ


                                pTextTable = g_pTableContainer.GetTextAllTable().GetItemTbl()
                                if pTextTable:
                                    pTextTbldat = pTextTable.FindData(pItemData.Name)
                                    if pTextTbldat:
                                        NTL_SAFE_WCSCPY(res.awchItemName, pTextTbldat.wstrText.c_str())
                                    else:
                                        NTL_SAFE_WCSCPY(res.awchItemName, pItemData.wszNameText)
                                else:
                                    NTL_SAFE_WCSCPY(res.awchItemName, pItemData.wszNameText)

                                NTL_SAFE_WCSCPY(res.awchSeller, cPlayer.GetCharName())
                                res.byCount = req.byCount
                                res.byItemLevel = pItemData.byNeed_Min_Level
                                res.byItemType = pItemData.byItem_Type
                                res.byPlace = req.byPlace
                                res.byPosition = req.byPosition
                                res.byTabType = pItemData.byTmpTabType
                                res.charId = cPlayer.GetCharID()
                                res.dwClassBitFlag = pItemData.dwNeed_Class_Bit_Flag
                                res.dwFee = dwSellFee
                                res.dwPrice = req.dwPrice
                                res.itemId = pItem.GetItemID()
                                res.dwTime = 86400
                                packet.SetPacketLen(len(sGT_TENKAICHIDAISIJYOU_SELL_REQ))
                                app.SendTo(app.GetChatServerSession(), packet)

                                pItem.SetCount(pItem.GetCount() - req.byCount, False, False, False)

                                return
                            else:
                                wResult = GAME_FAIL
                        else:
                            wResult = TENKAICHIDAISIJYOU_CANNOT_LACK_OF_ITEM_STACK
                    else:
                        wResult = TENKAICHIDAISIJYOU_CANNOT_INVALID_ITEM
                else:
                    wResult = GAME_FAIL
            else:
                wResult = GAME_FAIL
        else:
            wResult = TENKAICHIDAISIJYOU_CANNOT_SELL_NO_MONEY
    else:
        wResult = GAME_ITEM_NEED_MORE_LEVEL


    CNtlPacket packet2(len(sGU_TENKAICHIDAISIJYOU_SELL_RES))
    res2 = packet2.GetPacketData()
    res2.wOpCode = GU_TENKAICHIDAISIJYOU_SELL_RES
    res2.byCount = req.byCount
    res2.byPlace = req.byPlace
    res2.byPosition = req.byPosition
    res2.wResultCode = wResult
    packet2.SetPacketLen(len(sGU_TENKAICHIDAISIJYOU_SELL_RES))
    app.Send(GetHandle(), packet2)

#--------------------------------------------------------------------------------------//
#		CANCEL SELL ITEM AT AUCTON HOUSE
#--------------------------------------------------------------------------------------//
def RecvSellCancelAuctionHouseReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGT_TENKAICHIDAISIJYOU_SELL_CANCEL_REQ))
    res = packet.GetPacketData()
    res.wOpCode = GT_TENKAICHIDAISIJYOU_SELL_CANCEL_REQ
    wcscpy_s(res.awchText, 128 + 1, NTL_W("Cancel Auction Item"))
    res.charId = cPlayer.GetCharID()
    res.nItem = req.nItem
    packet.SetPacketLen(len(sGT_TENKAICHIDAISIJYOU_SELL_CANCEL_REQ))
    app.SendTo(app.GetChatServerSession(), packet)

#--------------------------------------------------------------------------------------//
#		BUY ITEM AT AUCTON HOUSE
#--------------------------------------------------------------------------------------//
def RecvBuyAuctionHouseReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    if cPlayer.GetLevel() >= NTL_AUCTIONHOUSE_REQUIRED_LV:
        CNtlPacket packet(len(sGT_TENKAICHIDAISIJYOU_PRICE_INFO_REQ))
        res = packet.GetPacketData()
        res.wOpCode = GT_TENKAICHIDAISIJYOU_PRICE_INFO_REQ
        res.charId = cPlayer.GetCharID()
        res.nItem = req.nItem
        packet.SetPacketLen(len(sGT_TENKAICHIDAISIJYOU_PRICE_INFO_REQ))
        app.SendTo(app.GetChatServerSession(), packet)
    else:
        CNtlPacket packet2(len(sGU_TENKAICHIDAISIJYOU_BUY_RES))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_TENKAICHIDAISIJYOU_BUY_RES
        res2.wResultCode = GAME_ITEM_NEED_MORE_LEVEL
        packet2.SetPacketLen(len(sGU_TENKAICHIDAISIJYOU_BUY_RES))
        app.Send(GetHandle(), packet2)

def RecvPetAttackToggleNfy(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()
    #printf("%u %u %u\n", req->unknown, req->unknown2, req->unknown3);
    if CSummonPet* pPet = cPlayer.GetSummonPet():
        if pPet.GetToggleAttack() == False:
            pPet.SetToggleAttack(True)
        else:
            pPet.SetToggleAttack(False)

def RecvPetSkillToggleNfy(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()
    #printf("%u %u %i\n", req->byAvatarType, req->skillTblidx, req->bActivate);

    if req.byAvatarType == DBO_AVATAR_TYPE_SUMMON_PET_1:
        if CSummonPet* pPet = cPlayer.GetSummonPet():
            pPet.GetSkillManager().SetCanUseSkill(req.skillTblidx, req.bActivate)

            # if (GetBot()->HasNearbyPlayer(false))
            # {
            # if (!GetBot()->GetStateManager()->IsCharCondition(CHARCOND_CONFUSED))
            # {
            # CBotAiState* pCurState = GetBot()->GetBotController()->GetCurrentState();
            # if (pCurState)
            # {
            # CComplexState* pCurAction = pCurState->GetCurrentAction();
            # if (pCurAction && pCurAction->GetControlStateID() == BOTCONTROL_ACTION_LOOK)
            # return m_status;
            # else
            # {
            # CSkillManagerBot* pBotSkillManager = (CSkillManagerBot*)GetBot()->GetSkillManager();
            # if (!pBotSkillManager->IsSkillUseLock())
            # {
            # CSkillCondition* pSkillCondition = pBotSkillManager->GetSkill(req->skillTblidx);
            #
            # if (pSkillCondition)
            # {
            # CBotAiAction_SkillUse* pSkillUse = new CBotAiAction_SkillUse(GetBot(), pSkillCondition->GetSkillConditionIdx());
            # if (!pCurState->AddSubControlQueue(pSkillUse, true))
            # {
            # m_status = FAILED;
            # }
            # }
            # }
            # }
            # }
            # }
            # }

#--------------------------------------------------------------------------------------//
#		START GIFT SHOP (BROWN WP BOX AT CLIENT INTERFACE)
#--------------------------------------------------------------------------------------//
def RecvGiftShopStartReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    CNtlPacket packet(len(sGU_GIFT_SHOP_START_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_GIFT_SHOP_START_RES
    res.wResultCode = GAME_SUCCESS
    res.dwGiftPoint = cPlayer.GetWaguPoints()
    res.nShopVersion = NTL_GIFT_SHOP_VERSION
    packet.SetPacketLen(len(sGU_GIFT_SHOP_START_RES))
    g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		BUY GIFT SHOP ITEM
#--------------------------------------------------------------------------------------//
def RecvGiftShopBuyReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    pMerchantItemTable = g_pTableContainer.GetMerchantTable()
    itemTbl = g_pTableContainer.GetItemTable()
    amerchant_Tblidx = [ 2001, 2002, 2003, 2004, INVALID_TBLIDX, INVALID_TBLIDX ]
    buy_item_result = GAME_SUCCESS

    if req.byBuyCount == 0 or req.byBuyCount > NTL_MAX_BUY_SHOPPING_CART:
        buy_item_result = GAME_FAIL
    elif cPlayer.GetPlayerItemContainer().CountEmptyInventory() < req.byBuyCount:
        buy_item_result = GAME_ITEM_INVEN_FULL
    elif req.nShopVersion != NTL_GIFT_SHOP_VERSION:
        buy_item_result = GAME_FAIL
    else:
        price = 0
        byBuyCount = 0

        for ii in range(0, req.byBuyCount):
            if req.sBuyData[ii].byMerchantTab >= (len(amerchant_Tblidx) / len(amerchant_Tblidx[0])):
                buy_item_result = GAME_FAIL
                break

            pMerchantData = pMerchantItemTable.FindData(amerchant_Tblidx[req.sBuyData[ii].byMerchantTab])
            if pMerchantData:
                if req.sBuyData[ii].byItemPos >= NTL_MAX_MERCHANT_COUNT:
                    buy_item_result = GAME_FAIL
                    break

                if pMerchantData.bySell_Type == MERCHANT_SELL_TYPE_WP:
                    pItemData = itemTbl.FindData(pMerchantData.aitem_Tblidx[req.sBuyData[ii].byItemPos])
                    if pItemData:
                        if req.sBuyData[ii].byStack > 0:
                            byBuyCount += 1
                            price += pMerchantData.adwNeedZenny[req.sBuyData[ii].byItemPos] * req.sBuyData[ii].byStack
                        else:
                            buy_item_result = GAME_ITEM_STACK_FAIL
                            break
                    else:
                        buy_item_result = GAME_FAIL
                        break
                else:
                    buy_item_result = GAME_FAIL
                    break
            else:
                buy_item_result = GAME_FAIL
                break

        if buy_item_result == GAME_SUCCESS:
            if cPlayer.GetWaguPoints() < price:
                buy_item_result = GIFTSHOP_WP_NOT_ENOUGH

            if cPlayer.GetPlayerItemContainer().CountEmptyInventory() < byBuyCount:
                buy_item_result = GAME_ITEM_INVEN_FULL

        if buy_item_result == GAME_SUCCESS:
            for ii in range(0, req.byBuyCount):
                pMerchantData = pMerchantItemTable.FindData(amerchant_Tblidx[req.sBuyData[ii].byMerchantTab])
                if pMerchantData:
                    if pMerchantData.bySell_Type == MERCHANT_SELL_TYPE_WP:
                        pItemTbldat = itemTbl.FindData(pMerchantData.aitem_Tblidx[req.sBuyData[ii].byItemPos])
                        if pItemTbldat:
                            if pItemTbldat.bValidity_Able == True:
                                g_pItemManager.CreateItem(cPlayer, pItemTbldat.tblidx, req.sBuyData[ii].byStack, INVALID_BYTE, INVALID_BYTE, pItemTbldat.Item_Option_Tblidx == INVALID_TBLIDX)
                            else:
                                buy_item_result = GAME_FAIL
                        else:
                            buy_item_result = GAME_FAIL
                    else:
                        buy_item_result = GAME_FAIL
                else:
                    buy_item_result = GAME_FAIL

            cPlayer.UpdateWaguPoints(cPlayer.GetWaguPoints() - price, True)

    CNtlPacket packet(len(sGU_GIFT_SHOP_BUY_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_GIFT_SHOP_BUY_RES
    res.dwGiftPoint = cPlayer.GetWaguPoints()
    res.wResultCode = buy_item_result
    packet.SetPacketLen(len(sGU_GIFT_SHOP_BUY_RES))
    g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		SKILL INIT (RESET SKILLS) Reset skills by NPC. Cost Money
#--------------------------------------------------------------------------------------//
def RecvSkillInitReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    result = GAME_FAIL
    reqzeni = Dbo_GetRequiredZennyForNpcSkillInit(cPlayer.GetLevel())

    if cPlayer.GetAspectStateId() == ASPECTSTATE_INVALID:
        pNpc = g_pObjectManager.GetNpc(req.hNpc)
        if pNpc and pNpc.IsInitialized():
            if pNpc.IsInRange(cPlayer, DBO_DISTANCE_CHECK_TOLERANCE) == False:
                result = GAME_TARGET_TOO_FAR
            elif pNpc.GetTbldat().byJob != NPC_JOB_SKILL_TRAINER_HFI and pNpc.GetTbldat().byJob != NPC_JOB_SKILL_TRAINER_HMY and pNpc.GetTbldat().byJob != NPC_JOB_SKILL_TRAINER_HEN and pNpc.GetTbldat().byJob != NPC_JOB_SKILL_TRAINER_NFI and pNpc.GetTbldat().byJob != NPC_JOB_SKILL_TRAINER_NMY and pNpc.GetTbldat().byJob != NPC_JOB_SKILL_TRAINER_MMI and pNpc.GetTbldat().byJob != NPC_JOB_SKILL_TRAINER_MWO and pNpc.GetTbldat().byJob != NPC_JOB_GRAND_SKILL_TRAINER_HFI and pNpc.GetTbldat().byJob != NPC_JOB_GRAND_SKILL_TRAINER_HMY and pNpc.GetTbldat().byJob != NPC_JOB_GRAND_SKILL_TRAINER_HEN and pNpc.GetTbldat().byJob != NPC_JOB_GRAND_SKILL_TRAINER_NFI and pNpc.GetTbldat().byJob != NPC_JOB_GRAND_SKILL_TRAINER_NMY and pNpc.GetTbldat().byJob != NPC_JOB_GRAND_SKILL_TRAINER_MMI and pNpc.GetTbldat().byJob != NPC_JOB_GRAND_SKILL_TRAINER_MWO:
                result = GAME_TARGET_HAS_DIFFERENT_JOB
            else:
                if UnsignedSafeDecrease<BYTE>(cPlayer.GetLevel() - 1, cPlayer.GetSkillPoints()) > 0:
                    #	if (cPlayer->GetLevel() <= 100)
                    #	{
                    #		if (cPlayer->GetClass() <= PC_CLASS_WONDER_MAJIN) //only first class can reset skills
                    #		{
                    if cPlayer.GetZeni() >= reqzeni:
                        result = GAME_SUCCESS

                        CNtlPacket pQry(len(sGQ_SKILL_INIT_REQ))
                        rQry = pQry.GetPacketData()
                        rQry.wOpCode = GQ_SKILL_INIT_REQ
                        rQry.handle = cPlayer.GetID()
                        rQry.charId = cPlayer.GetCharID()
                        rQry.dwSP = cPlayer.GetLevel() - 1
                        rQry.dwZenny = reqzeni
                        rQry.bySkillResetMethod = 0
                        pQry.SetPacketLen(len(sGQ_SKILL_INIT_REQ))
                        app.SendTo(app.GetQueryServerSession(), pQry)

                        return
                    else:
                        result = GAME_ZENNY_NOT_ENOUGH
                    #		}
                    #		else result = GAME_SKILL_TOO_HIGH_LEVEL_FOR_SKILL_INIT;
                    #	}
                    #	else result = GAME_SKILL_TOO_HIGH_LEVEL_FOR_SKILL_INIT;
                else:
                    result = GAME_SKILL_NO_SKILL_TO_INIT
    else:
        result = GAME_SKILL_CANT_USE_WHEN_TRANSFORMED

    CNtlPacket packet(len(sGU_SKILL_INIT_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_SKILL_INIT_RES
    res.wResultCode = result
    packet.SetPacketLen(len(sGU_SKILL_INIT_RES))
    app.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		SKILL INIT (RESET SKILLS) Reset all skill by Item.
#--------------------------------------------------------------------------------------//
def RecvSkillResetPlusReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    result = GAME_SUCCESS

    if cPlayer.GetAspectStateId() == ASPECTSTATE_INVALID:
        if IsInvenContainer(req.byPlace):
            item = cPlayer.GetPlayerItemContainer().GetItem(req.byPlace, req.byPos)
            if item and item.GetCount() > 0 and item.GetTbldat().byItem_Type == ITEM_TYPE_SKILL_POINT_RESET_PLUS and item.IsLocked() == False:
                if cPlayer.GetSkillManager().HasSkillsInCoolDown() == False:
                    if UnsignedSafeDecrease<BYTE>(cPlayer.GetLevel() - 1, cPlayer.GetSkillPoints()) > 0:
                        item.SetLocked(True)

                        CNtlPacket pQry(len(sGQ_SKILL_INIT_REQ))
                        rQry = pQry.GetPacketData()
                        rQry.wOpCode = GQ_SKILL_INIT_REQ
                        rQry.handle = cPlayer.GetID()
                        rQry.charId = cPlayer.GetCharID()
                        rQry.dwSP = cPlayer.GetLevel() - 1
                        rQry.dwZenny = 0
                        rQry.bySkillResetMethod = 1
                        rQry.itemId = item.GetItemID()
                        pQry.SetPacketLen(len(sGQ_SKILL_INIT_REQ))
                        app.SendTo(app.GetQueryServerSession(), pQry)
                    else:
                        result = GAME_SKILL_NO_SKILL_TO_INIT
                else:
                    result = GAME_SKILL_NOT_READY_TO_BE_CAST

            else:
                result = GAME_NEEDITEM_NOT_FOUND_INVANTORY
        else:
            result = GAME_FAIL
    else:
        result = GAME_SKILL_CANT_USE_WHEN_TRANSFORMED

    CNtlPacket packet(len(sGU_SKILL_RESET_PLUS_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_SKILL_RESET_PLUS_RES
    res.wResultCode = result
    packet.SetPacketLen(len(sGU_SKILL_RESET_PLUS_RES))
    app.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		TELEPORT CONFIRMATION
#--------------------------------------------------------------------------------------//
def RecvTeleportConfirmationReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    wResultcode = GAME_FAIL
    pRequestor = None

    if req.bTeleport:
        if not cPlayer.HasEventType(EVENT_TELEPORT_PROPOSAL):  #only allow players to teleport if they have the event
            wResultcode = GAME_CAN_NOT_TELEPORT

        elif cPlayer.GetDragonballScrambleBallFlag() > 0:
            wResultcode = GAME_CAN_NOT_TELEPORT

        elif cPlayer.IsStunned() or cPlayer.IsTrading() or cPlayer.IsPrivateShop() or cPlayer.IsSleeping() or cPlayer.IsSkillAffecting() or cPlayer.IsKeepingEffect() or cPlayer.IsKnockedDown() or cPlayer.IsUsingHtb() or cPlayer.IsSandbag():
            wResultcode = GAME_CAN_NOT_TELEPORT_THIS_STATE

        elif req.byTeleportIndex == TELEPORT_TYPE_RANKBATTLE and g_pRankbattleManager.DoesBattleStillExist(cPlayer.GetRankBattleRoomTblidx(), cPlayer.GetRankBattleRoomId()) == False:
            wResultcode = GAME_RANKBATTLE_CANNOT_FIND_OPPONENT
            cPlayer.LeaveRankBattleQueue()

        elif cPlayer.GetCurWorld() and (cPlayer.GetCurWorld().GetRuleType() != GAMERULE_NORMAL and cPlayer.GetCurWorld().GetRuleType() != GAMERULE_TEINKAICHIBUDOKAI):
            wResultcode = GAME_CAN_NOT_TELEPORT

        elif cPlayer.GetTeleportProposalRequestor() != INVALID_HOBJECT:  #check if teleport proposal comes from a player
            pRequestor = g_pObjectManager.GetPC(cPlayer.GetTeleportProposalRequestor())
            if pRequestor and pRequestor.IsInitialized() and pRequestor.IsPC():
                if pRequestor.GetCurWorld() and pRequestor.GetCurWorld().GetTbldat().bDynamic == False:  # ONLY ALLOW TO TELEPORT TO TARGETS WHICH ARE NOT IN DYNAMIC MAPS
                    wResultcode = GAME_SUCCESS
                    cPlayer.SetTeleportType(TELEPORT_TYPE_PARTY_POPO)
                else:
                    wResultcode = GAME_CAN_NOT_TELEPORT
            else:
                wResultcode = GAME_TARGET_NOT_FOUND
        else:  #check if proposal comes from system
            if cPlayer.GetTeleportProposalType() == TELEPORT_TYPE_DOJO:
                pDojo = g_pDojoWarManager.GetDojo(cPlayer.GetGuildID())
                if pDojo:
                    if pDojo.CanEnterDojo(cPlayer.GetGuildID()):
                        wResultcode = GAME_SUCCESS
                    else:
                        wResultcode = GAME_GUILD_DOJO_SCRAMBLE_MAX_COUNT_OVER
                elif CDojo* pDojo = g_pDojoManager.GetDojo(cPlayer.GetGuildID()):
                    wResultcode = GAME_SUCCESS
                else:
                    wResultcode = GAME_TARGET_NOT_FOUND
            elif cPlayer.GetTeleportProposalType() == TELEPORT_TYPE_MINORMATCH:
                if g_pBudokaiManager.CanTeleportPrelim(cPlayer) == False:
                    wResultcode = GAME_CAN_NOT_TELEPORT
                else:
                    wResultcode = GAME_SUCCESS
            elif cPlayer.GetTeleportProposalType() == TELEPORT_TYPE_MAJORMATCH:
                if g_pBudokaiManager.CanTeleportMajorMatch(cPlayer) == False:
                    wResultcode = GAME_CAN_NOT_TELEPORT
                else:
                    wResultcode = GAME_SUCCESS
            elif cPlayer.GetTeleportProposalWorldID() == INVALID_WORLDID:
                wResultcode = GAME_CAN_NOT_TELEPORT
            else:
                wResultcode = GAME_SUCCESS
    else:
        wResultcode = GAME_SUCCESS

    CNtlPacket packet(len(sGU_TELEPORT_CONFIRM_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_TELEPORT_CONFIRM_RES
    res.wResultCode = wResultcode  #use GAME_SUCCESS directly when bTeleport is false
    res.bClearInterface = True
    res.bTeleport = req.bTeleport
    res.byTeleportIndex = req.byTeleportIndex
    packet.SetPacketLen(len(sGU_TELEPORT_CONFIRM_RES))
    g_pApp.Send(GetHandle(), packet)

    g_pEventMgr.RemoveEvents(cPlayer, EVENT_TELEPORT_PROPOSAL)

    if wResultcode == GAME_SUCCESS:
        if req.bTeleport:  #check if agree to teleport
            cPlayer.StartTeleport(cPlayer.GetTeleportProposalLoc(), cPlayer.GetTeleportProposalDir(), cPlayer.GetTeleportProposalWorldID(), cPlayer.GetTeleportProposalType(), INVALID_TBLIDX, False, cPlayer.GetTeleportAnotherServer())
        else:
            if req.byTeleportIndex == TELEPORT_TYPE_PARTY_POPO and pRequestor:  #send to requestor that player declined the teleport request
                CNtlPacket packetDecline(len(sGU_CHAR_PARTY_POPO_REJECT_NFY))
                res2 = packetDecline.GetPacketData()
                res2.wOpCode = GU_CHAR_PARTY_POPO_REJECT_NFY
                res2.handle = cPlayer.GetID()
                packetDecline.SetPacketLen(len(sGU_CHAR_PARTY_POPO_REJECT_NFY))
                pRequestor.SendPacket(packetDecline)
            elif req.byTeleportIndex == TELEPORT_TYPE_RANKBATTLE:
                g_pRankbattleManager.CancelTeleport(cPlayer)
    else:
        #reset teleport data
        cPlayer.ResetDirectPlay()
        #reset teleport shit
        cPlayer.event_TeleportProposal()

#--------------------------------------------------------------------------------------//
#		RESET SINGLE SKILL ( decrease level by 1 )
#--------------------------------------------------------------------------------------//
def RecvResetOneSkillReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_SKILL_ONE_RESET_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_SKILL_ONE_RESET_RES
    res.skillIndex = req.skillIndex
    res.wResultCode = GAME_FAIL

    if cPlayer.GetJoinID() != INVALID_JOINID:
        res.wResultCode = GAME_SKILL_RESET_BUDOKAI_REGISTERED
    elif cPlayer.GetAspectStateId() == ASPECTSTATE_INVALID:
        if IsInvenContainer(req.byPlace):
            item = cPlayer.GetPlayerItemContainer().GetItem(req.byPlace, req.byPos)
            if item and item.GetCount() > 0 and item.GetTbldat().byItem_Type == ITEM_TYPE_SKILL_ONE_POINT_RESET:
                if item.IsLocked() == False:
                    pSkill = cPlayer.GetSkillManager().GetSkillWithSkillIndex(req.skillIndex)
                    if pSkill:
                        pSkillTbldat = pSkill.GetOriginalTableData()

                        if not cPlayer.GetSkillManager().CanResetSkill(pSkill):  #check if has any skills which require this skill
                            res.wResultCode = GAME_SKILL_ONE_RESET_FAIL
                        else:
                            res.wResultCode = GAME_SUCCESS
                            res.resetSkillTblidx = pSkillTbldat.tblidx

                            CNtlPacket pQry(len(sGQ_SKILL_ONE_RESET_REQ))
                            rQry = pQry.GetPacketData()
                            rQry.wOpCode = GQ_SKILL_ONE_RESET_REQ
                            rQry.charId = cPlayer.GetCharID()
                            rQry.skillIndex = pSkill.GetSkillIndex()
                            rQry.dwAddSP = 1
                            rQry.itemId = item.GetItemID()

                            pNewSkillTbldat = g_pTableContainer.GetSkillTable().FindData(pSkillTbldat.tblidx - 1)
                            if pNewSkillTbldat:
                                res.preSkillTblidx = pNewSkillTbldat.tblidx
                                rQry.newSkillTblidx = pNewSkillTbldat.tblidx

                                pSkill.ChangeOriginalTableData(pNewSkillTbldat)

                                bCanHaveRp = False
                                for i in range(0, DBO_MAX_RP_BONUS_COUNT_PER_SKILL):
                                    if pSkill.GetOriginalTableData().abyRpEffect[i] == pSkill.GetRpBonusType():
                                        bCanHaveRp = True
                                        break

                                if bCanHaveRp == False:
                                    rQry.byRpBonusType = DBO_RP_BONUS_TYPE_INVALID
                                    rQry.bRpBonusAuto = False

                                    wTemp: "WORD" = None
                                    pSkill.UpdateRpSetting(DBO_RP_BONUS_TYPE_INVALID, False, wTemp)
                                else:
                                    rQry.byRpBonusType = pSkill.GetRpBonusType()
                                    rQry.bRpBonusAuto = pSkill.IsRpBonusAuto()
                            else:
                                res.preSkillTblidx = INVALID_TBLIDX

                                cPlayer.GetSkillManager().RemoveSkill(pSkill.GetSkillId())


                            pQry.SetPacketLen(len(sGQ_SKILL_ONE_RESET_REQ))
                            app.SendTo(app.GetQueryServerSession(), pQry)

                            cPlayer.UpdateCharSP(cPlayer.GetSkillPoints() + rQry.dwAddSP)
                            item.SetCount(item.GetCount() - 1, False, False)

                            cPlayer.GetCharAtt().CalculateAll()
                    else:
                        res.wResultCode = GAME_SKILL_YOU_DONT_HAVE_THE_SKILL
                else:
                    res.wResultCode = GAME_ITEM_IS_LOCK
            else:
                res.wResultCode = GAME_NEEDITEM_NOT_FOUND_INVANTORY
        else:
            res.wResultCode = GAME_FAIL
    else:
        res.wResultCode = GAME_SKILL_CANT_USE_WHEN_TRANSFORMED

    packet.SetPacketLen(len(sGU_SKILL_ONE_RESET_RES))
    app.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		CREATE AND ENTER ULTIMATE DUNGEON
#--------------------------------------------------------------------------------------//
def RecvUltimateDungeonEnterReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    wResultcode = GAME_SUCCESS

    #if (cPlayer->IsGameMaster()) //only allow for gm until its done
    if True:  # scoped block (python does not have those, so here is an if)
        pNpc = g_pObjectManager.GetNpc(req.hRequestNpc)
        if pNpc and cPlayer.IsInRange(pNpc, DBO_DISTANCE_CHECK_TOLERANCE):
            if BIT_FLAG_TEST(pNpc.GetTbldat().dwFunc_Bit_Flag, NPC_FUNC_FLAG_GUARD) == False:
                wResultcode = GAME_TARGET_HAS_NOT_FUNCTION
            elif cPlayer.GetParty() and cPlayer.GetPartyID() != INVALID_PARTYID:
                if cPlayer.GetParty().GetPartyLeaderID() == cPlayer.GetID():
                    if cPlayer.GetParty().IsSomeoneInDynamic(INVALID_WORLDID) == False:
                        if cPlayer.GetRankBattleRoomTblidx() == INVALID_TBLIDX:
                            pDungeon = g_pDungeonManager.CreateUltimateDungeon(cPlayer, pNpc.GetTbldat().amerchant_Tblidx[0], req.byDifficulty)
                            if pDungeon == None:
                                wResultcode = GAME_PARTY_DUNGEON_IS_NOT_CREATED
                        else:
                            wResultcode = GAME_RANKBATTLE_MEMBER_ALREADY_JOINED_RANKBATTLE
                    else:
                        wResultcode = GAME_PARTYMATCHING_ANY_MEMBER_IN_DYNAMIC_WORLD
                else:
                    wResultcode = GAME_COMMON_YOU_ARE_NOT_A_PARTY_LEADER
            else:
                wResultcode = GAME_COMMON_YOU_ARE_NOT_IN_A_PARTY
        else:
            wResultcode = GAME_FAIL

    CNtlPacket packet(len(sGU_ULTIMATE_DUNGEON_ENTER_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_ULTIMATE_DUNGEON_ENTER_RES
    res.byDifficulty = req.byDifficulty
    res.wResultCode = wResultcode
    packet.SetPacketLen(len(sGU_ULTIMATE_DUNGEON_ENTER_RES))
    g_pApp.Send(GetHandle(), packet)

def RecvDragonballScrambleJoinReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    g_pDragonballScramble.RequestJoin(cPlayer)

def RecvDragonballScrambleBallLocReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    g_pDragonballScramble.RequestBallLoc(cPlayer, req.bEnable)


#--------------------------------------------------------------------------------------//
#		DISASSEMBLE ITEMS
#--------------------------------------------------------------------------------------//
def RecvItemDisassembleReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    reward = 0
    resultcode = GAME_SUCCESS

    # tw: disassembling is done at the item upgrade npc
    pNpc = g_pObjectManager.GetNpc(req.hNpcHandle)
    if pNpc == None:
        resultcode = GAME_FAIL
    elif cPlayer.IsInRange(pNpc, DBO_DISTANCE_CHECK_TOLERANCE) == False:
        resultcode = GAME_TARGET_TOO_FAR
    elif pNpc.GetTbldat().byJob != NPC_JOB_ITEM_UPGRADE:
        resultcode = GAME_TARGET_HAS_DIFFERENT_JOB
    elif BIT_FLAG_TEST(pNpc.GetTbldat().dwFunc_Bit_Flag, NPC_FUNC_FLAG_ITEM_UPGRADE) == False:
        resultcode = GAME_TARGET_HAS_NOT_FUNCTION
    elif cPlayer.GetPlayerItemContainer().CountEmptyInventory() > 0:
        if IsInvenContainer(req.byPlace):
            itemdata = cPlayer.GetPlayerItemContainer().GetItem(req.byPlace, req.byPos)
            if itemdata and itemdata.NeedToIdentify() == False and IsSealItem(itemdata.GetRestrictState()) == False:
                # tw: upgraded items can be disassembled too, the client asks for confirmation
                if itemdata.IsLocked() == False:
                    pItemDisTblData = g_pTableContainer.GetItemDisassembleTable().FindData(itemdata.GetTblidx())
                    if pItemDisTblData:
                        CNtlPacket packetQry(len(sGQ_MATERIAL_DISASSEMBLE_REQ))
                        resQry = packetQry.GetPacketData()
                        resQry.wOpCode = GQ_MATERIAL_DISASSEMBLE_REQ
                        resQry.handle = cPlayer.GetID()
                        resQry.charId = cPlayer.GetCharID()
                        resQry.byCount = 0

                        for i in range(0, ITEM_DISASSEMBLE_MAX_RESULT):
                            if i == 0 or Dbo_CheckProbability(50) == True:
                                quantity = RandomRange(1, pItemDisTblData.ByMat3Rate)
                                pItemTbldat = g_pTableContainer.GetItemTable().FindData(pItemDisTblData.ItemTblidxResult[i])
                                if pItemTbldat == None:
                                    continue

                                itemcheck = cPlayer.GetPlayerItemContainer().CheckStackItem(pItemTbldat.tblidx, quantity, pItemTbldat.byMax_Stack, GetDefaultRestrictState(pItemTbldat.byRestrictType, pItemTbldat.byItem_Type, True))
                                if itemcheck:
                                    itemcheck.SetCount(itemcheck.GetCount() + quantity, True, False)

                                    memcpy(resQry.asCreateItem[resQry.byCount], itemcheck.GetItemData(), len(sITEM_DATA))
                                else:
                                    std.pair<BYTE, BYTE> pairInv = cPlayer.GetPlayerItemContainer().GetEmptyInventory()
                                    if pairInv.first != INVALID_BYTE and pairInv.second != INVALID_BYTE:
                                        cPlayer.GetPlayerItemContainer().AddReservedInventory(pairInv.first, pairInv.second)

                                        resQry.asCreateItem[resQry.byCount].Init()
                                        resQry.asCreateItem[resQry.byCount].itemNo = pItemTbldat.tblidx
                                        resQry.asCreateItem[resQry.byCount].charId = cPlayer.GetCharID()
                                        resQry.asCreateItem[resQry.byCount].byPlace = pairInv.first
                                        resQry.asCreateItem[resQry.byCount].byPosition = pairInv.second
                                        resQry.asCreateItem[resQry.byCount].byStackcount = quantity
                                        resQry.asCreateItem[resQry.byCount].byRank = pItemTbldat.byRank
                                        resQry.asCreateItem[resQry.byCount].byCurrentDurability = pItemTbldat.byDurability
                                        resQry.asCreateItem[resQry.byCount].bNeedToIdentify = False
                                        resQry.asCreateItem[resQry.byCount].byGrade = ITEM_GRADE_LEVEL_0
                                        resQry.asCreateItem[resQry.byCount].byBattleAttribute = pItemTbldat.byBattle_Attribute
                                        resQry.asCreateItem[resQry.byCount].byRestrictState = GetDefaultRestrictState(pItemTbldat.byRestrictType, pItemTbldat.byItem_Type, True)
                                        resQry.asCreateItem[resQry.byCount].byDurationType = pItemTbldat.byDurationType
                                        resQry.asCreateItem[resQry.byCount].sOptionSet.Init()
                                    else:  # no free slot left for this material
                                        continue

                                resQry.byCount += 1

                        if resQry.byCount > 0:
                            resQry.sDeleteItem.byPlace = req.byPlace
                            resQry.sDeleteItem.byPos = req.byPos
                            resQry.sDeleteItem.hItem = itemdata.GetID()
                            resQry.sDeleteItem.itemId = itemdata.GetItemID()
                            resQry.sDeleteItem.tblidx = pItemDisTblData.tblidx

                            itemdata.SetCount(0, False, False, False)

                            packetQry.SetPacketLen(len(sGQ_MATERIAL_DISASSEMBLE_REQ))
                            app.SendTo(app.GetQueryServerSession(), packetQry)

                            return
                        else:
                            resultcode = GAME_FAIL
                    else:
                        resultcode = GAME_FAIL
                else:
                    resultcode = GAME_ITEM_IS_LOCK
            else:
                resultcode = GAME_FAIL
        else:
            resultcode = GAME_FAIL
    else:
        resultcode = GAME_ITEM_INVEN_FULL

    CNtlPacket packet(len(sGU_ITEM_DISASSEMBLE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_ITEM_DISASSEMBLE_RES
    res.wResultCode = resultcode
    for i in range(0, ITEM_DISASSEMBLE_MAX_RESULT):
        res.ahResultItem[i] = INVALID_HOBJECT
    packet.SetPacketLen(len(sGU_ITEM_DISASSEMBLE_RES))
    app.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		DWC: check the teleport npc the player talks to
#--------------------------------------------------------------------------------------//
def CheckDwcNpc(pPlayer, hNpc) -> "WORD":
    pNpc = g_pObjectManager.GetNpc(hNpc)
    if pNpc == None:
        return GAME_TARGET_NOT_FOUND
    if pPlayer.IsInRange(pNpc, DBO_DISTANCE_CHECK_TOLERANCE) == False:
        return GAME_TARGET_TOO_FAR
    if pNpc.GetTbldat().byJob != NPC_JOB_DWC_TELEPORT:
        return GAME_TARGET_HAS_DIFFERENT_JOB
    if BIT_FLAG_TEST(pNpc.GetTbldat().dwFunc_Bit_Flag, NPC_FUNC_FLAG_DWC_TELEPORT) == False:
        return GAME_TARGET_HAS_NOT_FUNCTION

    return GAME_SUCCESS

#--------------------------------------------------------------------------------------//
#		DWC: check if a member is allowed to enter
#--------------------------------------------------------------------------------------//
def CanEnterDwc(pPlayer, pDwcTbldat) -> "WORD":
    if pPlayer.GetDWC() or pPlayer.GetTMQ() or pPlayer.GetTLQ() or pPlayer.GetUD() or pPlayer.GetCCBD():
        return GAME_CHAR_IS_WRONG_STATE
    if pPlayer.GetCurWorld() == None or pPlayer.GetCurWorld().GetRuleType() != GAMERULE_NORMAL:
        return GAME_COMMON_CAN_NOT_DO_HERE
    if pPlayer.GetRankBattleRoomTblidx() != INVALID_TBLIDX or pPlayer.GetDragonballScramble() or pPlayer.GetPcIsFreeBattle():
        return GAME_CHAR_IS_WRONG_STATE
    if pPlayer.IsTrading() or pPlayer.HasPrivateShop() or pPlayer.IsFainting():
        return GAME_CHAR_IS_WRONG_STATE
    if pPlayer.GetLevel() < pDwcTbldat.byLevel_Min:
        return GAME_TOO_LOW_MEMBER_LEVEL
    if pPlayer.GetLevel() > pDwcTbldat.byLevel_Max:
        return GAME_TOO_HIGHT_MEMBER_LEVEL
    if pPlayer.GetDwcRemainCount() == 0:
        return GAME_COMMON_EXIST_USER_WHO_OVER_LIMIT_COUNT
    if pPlayer.HasDwcConditions(pDwcTbldat) == False:
        return GAME_COMMON_HAVE_NOT_THE_REQUIRED_ACHIEVEMENT

    return GAME_SUCCESS

#--------------------------------------------------------------------------------------//
#		DWC WORLDCOUNT INFO
#--------------------------------------------------------------------------------------//
def RecvDwcWorldCountInfoReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_DWC_WORLDCOUNT_INFO_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_DWC_WORLDCOUNT_INFO_RES
    res.wResultCode = CheckDwcNpc(cPlayer, req.hNpc)
    res.hNpc = req.hNpc
    res.byLimitCount = cPlayer.GetDwcRemainCount()
    res.byWorldCount = 0

    if res.wResultCode == GAME_SUCCESS:
        pDwcTable = g_pTableContainer.GetDwcTable()
        for e in :TABLEIT it = pDwcTable.Begin(); it != pDwcTable.End(); it += 1:
            pDwcTbldat = it.second

            if g_pDungeonManager.IsDwcPlayable(pDwcTbldat) == False:  # only list dwcs which have a world and script
                continue

            res.asWorldCountInfo[res.byWorldCount].tblidx = pDwcTbldat.tblidx
            res.asWorldCountInfo[res.byWorldCount].wUseCount = g_pDungeonManager.GetDwcUseCount(pDwcTbldat.tblidx)

            if res += 1.byWorldCount == MAX_DWC_COUNT:
                break

    packet.SetPacketLen(len(sGU_DWC_WORLDCOUNT_INFO_RES))
    g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		DWC WORLD ENTER
#--------------------------------------------------------------------------------------//
def RecvDwcWorldEnterReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    wResultCode = CheckDwcNpc(cPlayer, req.hNpc)

    pDwcTbldat = g_pTableContainer.GetDwcTable().FindData(req.dwcTblidx)
    list vecMembers

    if wResultCode == GAME_SUCCESS and (pDwcTbldat == None or g_pDungeonManager.IsDwcPlayable(pDwcTbldat) == False):
        wResultCode = DWC_FAIL

    if wResultCode == GAME_SUCCESS:
        pParty = cPlayer.GetParty()
        if pParty == None:
            vecMembers.push_back(cPlayer)
        elif pParty.GetPartyLeaderID() != cPlayer.GetID():
            wResultCode = GAME_COMMON_YOU_ARE_NOT_A_PARTY_LEADER
        else:
            for i in range(0, pParty.GetPartyMemberCount()):
                pMember = g_pObjectManager.GetPC(pParty.GetMemberInfo(i).hHandle)
                if pMember == None or pMember.IsInitialized() == False or cPlayer.IsInRange(pMember, NTL_MAX_RADIUS_OF_VISIBLE_AREA) == False:
                    wResultCode = GAME_PARTY_MEMBER_IS_TOO_FAR
                    break

                vecMembers.push_back(pMember)

    if wResultCode == GAME_SUCCESS:
        if vecMembers.size() < pDwcTbldat.byAdmission_Num_Min:
            wResultCode = GAME_COMMON_TOO_FEW_PLAYER
        elif vecMembers.size() > pDwcTbldat.byAdmission_Num_Max:
            wResultCode = GAME_COMMON_TOO_MANY_PLAYER
        else:
            for d in :vector<CPlayer*>.iterator it = vecMembers.begin(); it != vecMembers.end(); it += 1:
                wResultCode = CanEnterDwc(*it, pDwcTbldat)
                if wResultCode != GAME_SUCCESS:
                    break

    if wResultCode == GAME_SUCCESS and g_pDungeonManager.CreateDwcDungeon(vecMembers, pDwcTbldat, req.hNpc) == None:
        wResultCode = DWC_FAIL

    CNtlPacket packet(len(sGU_DWC_ENTER_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_DWC_ENTER_RES
    res.wResultCode = wResultCode
    res.hNpc = req.hNpc
    res.dwcTblidx = req.dwcTblidx
    packet.SetPacketLen(len(sGU_DWC_ENTER_RES))
    g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		DWC WORLD ENTER CONFIRM
#--------------------------------------------------------------------------------------//
def RecvDwcWorldEnterConfirmReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    if CDwcDungeon* pDwc = cPlayer.GetDWC():
        pDwc.Confirm(cPlayer, req.bEnter)
        return

    CNtlPacket packet(len(sGU_DWC_ENTER_CONFIRM_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_DWC_ENTER_CONFIRM_RES
    res.wResultCode = DWC_FAIL
    res.bEnter = req.bEnter
    packet.SetPacketLen(len(sGU_DWC_ENTER_CONFIRM_RES))
    g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		DWC SCENARIO INFO //load finished dwcs
#--------------------------------------------------------------------------------------//
def RecvDwcScenarioInfoReq(self, pPacket) -> None:
    UNREFERENCED_PARAMETER(pPacket)

    if not cPlayer or not cPlayer.IsInitialized():
        return

    cPlayer.SendDwcScenarioInfo()

#--------------------------------------------------------------------------------------//
#		DWC REWARD
#--------------------------------------------------------------------------------------//
def RecvDwcGetRewardReq(self, pPacket) -> None:
    UNREFERENCED_PARAMETER(pPacket)

    if not cPlayer or not cPlayer.IsInitialized():
        return

    # rewards are given when a mission is cleared, there is nothing to collect
    CNtlPacket packet(len(sGU_DWC_GET_REWARD_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_DWC_GET_REWARD_RES
    res.wResultCode = DWC_FAIL
    packet.SetPacketLen(len(sGU_DWC_GET_REWARD_RES))
    g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		START EVENT ITEM SHOP
#--------------------------------------------------------------------------------------//
def RecvEventItemShopReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    wResultCode = GAME_FAIL

    if cPlayer.GetNpcShopHandle() != INVALID_HOBJECT:  # check if already viewing npc shop
        wResultCode = GAME_FAIL
    elif cPlayer.IsTrading() or cPlayer.HasPrivateShop():
        wResultCode = GAME_FAIL
    else:
        pNPC = g_pObjectManager.GetNpc(req.handle)
        if pNPC:
            if not cPlayer.IsInRange(pNPC, DBO_DISTANCE_CHECK_TOLERANCE):
                wResultCode = GAME_TARGET_TOO_FAR
            else:
                pTableData = pNPC.GetTbldat()

                if pTableData.dwFunc_Bit_Flag & NPC_FUNC_FLAG_BUDOHSI_MERCHANT:
                    if pTableData.byJob == NPC_JOB_BUDOHSI_MERCHANT or pTableData.byJob == NPC_JOB_BUDOHSI_MERCHANT2 or pTableData.byJob == NPC_JOB_BUDOHSI_MERCHANT3:
                        wResultCode = GAME_SUCCESS

                        cPlayer.SetNpcShopData(req.handle, NPC_SHOP_TYPE_TENKAICHI)
                    else:
                        wResultCode = GAME_TARGET_HAS_DIFFERENT_JOB
                else:
                    wResultCode = GAME_TARGET_HAS_NOT_FUNCTION
        else:
            wResultCode = GAME_TARGET_NOT_FOUND

    CNtlPacket packet(len(sGU_SHOP_EVENTITEM_START_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_SHOP_EVENTITEM_START_RES
    res.handle = req.handle
    res.wResultCode = wResultCode
    packet.SetPacketLen( len(sGU_SHOP_EVENTITEM_START_RES) )
    g_pApp.Send(GetHandle(), packet )
#--------------------------------------------------------------------------------------//
#		END EVENT ITEM SHOP
#--------------------------------------------------------------------------------------//
def RecvEndEventItemShopReq(self, pPacket) -> None:
    wResultCode = GAME_FAIL

    if cPlayer.GetNpcShopHandle() == INVALID_HOBJECT:
        wResultCode = GAME_FAIL
    elif cPlayer.GetNpcShopType() != NPC_SHOP_TYPE_TENKAICHI:  # check if same type
        wResultCode = GAME_FAIL
    else:
        wResultCode = GAME_SUCCESS

        cPlayer.InitNpcShopData()

    CNtlPacket packet(len(sGU_SHOP_EVENTITEM_END_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_SHOP_EVENTITEM_END_RES
    res.wResultCode = wResultCode
    g_pApp.Send(GetHandle(), packet )
#--------------------------------------------------------------------------------------//
#		BUY EVENT ITEM SHOP
#--------------------------------------------------------------------------------------//
def RecvBuyEventItemShopReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    pMerchantItemTable = g_pTableContainer.GetMerchantTable()
    itemTbl = g_pTableContainer.GetItemTable()

    buy_item_result = GAME_SUCCESS

    if req.byBuyCount == 0 or req.byBuyCount > NTL_MAX_BUY_SHOPPING_CART:
        buy_item_result = GAME_FAIL
    elif cPlayer.GetNpcShopHandle() != req.handle:  # check if viewing the same NPC
        buy_item_result = GAME_FAIL
    elif cPlayer.GetNpcShopType() != NPC_SHOP_TYPE_TENKAICHI:  # check if same type
        buy_item_result = GAME_FAIL
    elif cPlayer.IsTrading() or cPlayer.HasPrivateShop():  # check if trading or selling in private shop
        buy_item_result = GAME_FAIL
    elif cPlayer.GetPlayerItemContainer().CountEmptyInventory() < req.byBuyCount:
        buy_item_result = GAME_ITEM_INVEN_FULL
    else:
        NPC = g_pObjectManager.GetNpc(req.handle)
        if NPC == None:
            buy_item_result = GAME_TARGET_NOT_FOUND
        elif not cPlayer.IsInRange(NPC, DBO_DISTANCE_CHECK_TOLERANCE):
            buy_item_result = GAME_TARGET_TOO_FAR
        else:
            price = 0
            needItem = INVALID_TBLIDX
            byNeedItemStack = 0
            byBuyCount = 0

            for ii in range(0, req.byBuyCount):
                pMerchantData = pMerchantItemTable.FindData(NPC.GetMerchant(req.sBuyData[ii].byMerchantTab))
                if pMerchantData:
                    if req.sBuyData[ii].byItemPos >= NTL_MAX_MERCHANT_COUNT:
                        return

                    if pMerchantData.bySell_Type == MERCHANT_SELL_TYPE_BUDOKAI:
                        pItemData = itemTbl.FindData(pMerchantData.aitem_Tblidx[req.sBuyData[ii].byItemPos])
                        if pItemData:
                            if req.sBuyData[ii].byStack > 0:
                                byBuyCount += 1

                                price += pItemData.CommonPoint * req.sBuyData[ii].byStack

                                if needItem == INVALID_TBLIDX:
                                    needItem = pItemData.NeedItemTblidx
                                elif needItem != pItemData.NeedItemTblidx:
                                    buy_item_result = GAME_FAIL
                                    break

                                if needItem != INVALID_TBLIDX:
                                    byNeedItemStack += 1
                            else:
                                buy_item_result = GAME_ITEM_STACK_FAIL
                                break
                        else:
                            buy_item_result = GAME_FAIL
                            break
                    else:
                        buy_item_result = GAME_FAIL
                        break
                else:
                    buy_item_result = GAME_FAIL
                    break

            if buy_item_result == GAME_SUCCESS:
                if needItem != INVALID_TBLIDX:
                    if cPlayer.GetPlayerItemContainer().HasRequiredItem(needItem, byNeedItemStack, NTL_MAX_BUY_SHOPPING_CART) == False:
                        buy_item_result = GAME_ITEM_NOT_ENOUGH

                if cPlayer.GetMudosaPoints() < price:
                    buy_item_result = GAME_MUDOSA_POINT_NOT_ENOUGH

                elif cPlayer.GetPlayerItemContainer().CountEmptyInventory() < byBuyCount:
                    buy_item_result = GAME_ITEM_INVEN_FULL

            if price > 0 and buy_item_result == GAME_SUCCESS:
                app = g_pApp

                CNtlPacket pQry(len(sGQ_SHOP_EVENTITEM_BUY_REQ))
                rQry = pQry.GetPacketData()
                rQry.wOpCode = GQ_SHOP_EVENTITEM_BUY_REQ
                rQry.handle = cPlayer.GetID()
                rQry.charId = cPlayer.GetCharID()
                rQry.dwMudosaPoint = price
                rQry.byBuyCount = 0
                rQry.byDeleteItemCount = 0
                rQry.byUpdateCount = 0
                rQry.hNpchandle = req.handle

                for ii in range(0, req.byBuyCount):
                    pMerchantData = pMerchantItemTable.FindData(NPC.GetMerchant(req.sBuyData[ii].byMerchantTab))
                    if pMerchantData:
                        if pMerchantData.bySell_Type == MERCHANT_SELL_TYPE_BUDOKAI:
                            pItemTbldat = itemTbl.FindData(pMerchantData.aitem_Tblidx[req.sBuyData[ii].byItemPos])
                            if pItemTbldat:
                                std.pair<BYTE, BYTE> pairInv = cPlayer.GetPlayerItemContainer().GetEmptyInventory()

                                cPlayer.GetPlayerItemContainer().AddReservedInventory(pairInv.first, pairInv.second)  #mark that place and pos is reserved

                                .ZeroMemory(rQry.sInven[rQry.byBuyCount].awchMaker, len(rQry.sInven[rQry.byBuyCount].awchMaker))
                                rQry.sInven[rQry.byBuyCount].byCurrentDurability = pItemTbldat.byDurability
                                rQry.sInven[rQry.byBuyCount].byDurationType = pItemTbldat.byDurationType
                                if rQry.sInven[rQry.byBuyCount].byDurationType == eDURATIONTYPE_FLATSUM:
                                    rQry.sInven[rQry.byBuyCount].nUseStartTime = app.GetTime()
                                    rQry.sInven[rQry.byBuyCount].nUseEndTime = rQry.sInven[rQry.byBuyCount].nUseStartTime + pItemTbldat.dwUseDurationMax
                                rQry.sInven[rQry.byBuyCount].byGrade = ITEM_GRADE_LEVEL_0
                                rQry.sInven[rQry.byBuyCount].byPlace = pairInv.first
                                rQry.sInven[rQry.byBuyCount].byPos = pairInv.second
                                rQry.sInven[rQry.byBuyCount].byRank = pItemTbldat.byRank
                                rQry.sInven[rQry.byBuyCount].byRestrictState = GetDefaultRestrictState(pItemTbldat.byRestrictType, pItemTbldat.byItem_Type, True)
                                rQry.sInven[rQry.byBuyCount].byStack = req.sBuyData[ii].byStack
                                rQry.sInven[rQry.byBuyCount].sOptionSet.Init()
                                rQry.sInven[rQry.byBuyCount].tblItem = pItemTbldat.tblidx
                                rQry.sInven[rQry.byBuyCount].sOptionSet.aOptionTblidx[0] = pItemTbldat.Item_Option_Tblidx

                                rQry.byBuyCount += 1

                if rQry.byBuyCount > 0:
                    cPlayer.GetPlayerItemContainer().RemoveRequiredItem(needItem, byNeedItemStack, rQry.byUpdateCount, rQry.byDeleteItemCount, rQry.aUpdateItem, rQry.asDeleteItem)

                    cPlayer.UpdateMudosaPoints(cPlayer.GetMudosaPoints() - price, False)

                    pQry.SetPacketLen(len(sGQ_SHOP_EVENTITEM_BUY_REQ))
                    app.SendTo(app.GetQueryServerSession(), pQry)

                    return
                else:
                    buy_item_result = GAME_FAIL


    CNtlPacket packet(len(sGU_SHOP_EVENTITEM_BUY_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_SHOP_EVENTITEM_BUY_RES
    res.wResultCode = buy_item_result
    res.handle = req.handle
    packet.SetPacketLen( len(sGU_SHOP_EVENTITEM_BUY_RES) )
    g_pApp.Send(GetHandle(), packet )

#--------------------------------------------------------------------------------------//
#		BUY ITEM BY EXCHANGING ITEM
#--------------------------------------------------------------------------------------//
def RecvItemExchangeReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    app = g_pApp
    pMerchantItemTable = g_pTableContainer.GetMerchantTable()

    buy_item_result = GAME_SUCCESS

    if cPlayer.GetNpcShopHandle() != req.handle:  # check if viewing the same NPC
        buy_item_result = GAME_FAIL
    elif cPlayer.GetNpcShopType() != NPC_SHOP_TYPE_EXCHANGE:  # check if same type
        buy_item_result = GAME_FAIL
    elif cPlayer.IsTrading() or cPlayer.HasPrivateShop():  # check if trading or selling in private shop
        buy_item_result = GAME_FAIL
    elif req.sBuyData.byMerchantTab >= NTL_MAX_MERCHANT_TAB_COUNT:
        buy_item_result = GAME_FAIL
    elif req.sBuyData.byItemPos >= NTL_MAX_MERCHANT_COUNT:
        buy_item_result = GAME_FAIL
    else:
        pNPC = g_pObjectManager.GetNpc(req.handle)
        if pNPC == None:
            buy_item_result = GAME_TARGET_NOT_FOUND
        elif not cPlayer.IsInRange(pNPC, DBO_DISTANCE_CHECK_TOLERANCE):
            buy_item_result = GAME_TARGET_TOO_FAR
        elif BIT_FLAG_TEST(pNPC.GetTbldat().dwFunc_Bit_Flag, NPC_FUNC_FLAG_ITEM_EXCHANGE) == False:
            buy_item_result = GAME_TARGET_HAS_NOT_FUNCTION
        else:
            needItem = INVALID_TBLIDX
            byNeedItemStack = INVALID_BYTE
            dwNeedZenny = INVALID_DWORD
            pMerchantData = None

            #check if enough items
            pMerchantData = pMerchantItemTable.FindData(pNPC.GetMerchant(req.sBuyData.byMerchantTab))
            if pMerchantData:
                if pMerchantData.bySell_Type == MERCHANT_SELL_TYPE_ITEM_EXCHANGE:
                    dwNeedZenny = pMerchantData.adwNeedZenny[req.sBuyData.byItemPos]

                    if dwNeedZenny > 0:
                        if cPlayer.GetZeni() < dwNeedZenny:
                            buy_item_result = GAME_ZENNY_NOT_ENOUGH

                    if buy_item_result != GAME_ZENNY_NOT_ENOUGH:
                        needItem = pMerchantData.aNeedItemTblidx[req.sBuyData.byItemPos]

                        if dwNeedZenny != 0 or (needItem != INVALID_TBLIDX and needItem != 0):
                            byNeedItemStack = pMerchantData.abyNeedItemStack[req.sBuyData.byItemPos]
                            if byNeedItemStack == 0:
                                byNeedItemStack = 1

                            if needItem != INVALID_TBLIDX and needItem != 0:
                                if cPlayer.GetPlayerItemContainer().HasRequiredItem(needItem, byNeedItemStack) == False:
                                    buy_item_result = GAME_ITEM_NOT_ENOUGH
                        else:
                            buy_item_result = GAME_FAIL
                else:
                    buy_item_result = GAME_FAIL
            else:
                buy_item_result = GAME_FAIL

            if buy_item_result == GAME_SUCCESS:

                pItemData = g_pTableContainer.GetItemTable().FindData(pMerchantData.aitem_Tblidx[req.sBuyData.byItemPos])
                if pItemData:
                    CNtlPacket packet(len(sGQ_ITEM_EXCHANGE_REQ))
                    res = packet.GetPacketData()
                    res.wOpCode = GQ_ITEM_EXCHANGE_REQ
                    res.handle = cPlayer.GetID()
                    res.charId = cPlayer.GetCharID()
                    res.dwZenny = dwNeedZenny
                    res.dwMudosapoint = INVALID_DWORD
                    res.byReplaceCount = 0
                    res.byDeleteCount = 0
                    res.byUpdateCount = 0
                    res.byCreateCount = 0

                    if pItemData.byMax_Stack > 1:
                        itemcheck = cPlayer.GetPlayerItemContainer().CheckStackItem(pItemData.tblidx, 1, pItemData.byMax_Stack, GetDefaultRestrictState(pItemData.byRestrictType, pItemData.byItem_Type, True))
                        if itemcheck:
                            itemcheck.SetCount(itemcheck.GetCount() + 1, True, False)

                            res.byUpdateCount = 1
                            res.aUpdateItem[0].nItemID = itemcheck.GetItemID()
                            res.aUpdateItem[0].byPlace = itemcheck.GetPlace()
                            res.aUpdateItem[0].byPos = itemcheck.GetPos()
                            res.aUpdateItem[0].byStack = itemcheck.GetCount()

                    if res.byUpdateCount == 0:  #did we already update item ? if not then create a new one.
                        std.pair<BYTE, BYTE> pairInv = cPlayer.GetPlayerItemContainer().GetEmptyInventory()
                        if pairInv.first != INVALID_BYTE and pairInv.second != INVALID_BYTE:
                            cPlayer.GetPlayerItemContainer().AddReservedInventory(pairInv.first, pairInv.second)

                            res.byCreateCount = 1

                            res.aCreateItem[0].Init()

                            res.aCreateItem[0].charId = cPlayer.GetCharID()
                            res.aCreateItem[0].itemNo = pItemData.tblidx
                            res.aCreateItem[0].byStackcount = 1
                            res.aCreateItem[0].byPlace = pairInv.first
                            res.aCreateItem[0].byPosition = pairInv.second
                            res.aCreateItem[0].byCurrentDurability = pItemData.byDurability
                            res.aCreateItem[0].byRank = pItemData.byRank
                            res.aCreateItem[0].byRestrictState = GetDefaultRestrictState(pItemData.byRestrictType, pItemData.byItem_Type, True)

                            if pItemData.bIsCanHaveOption and pItemData.Item_Option_Tblidx != INVALID_TBLIDX:
                                res.aCreateItem[0].sOptionSet.aOptionTblidx[0] = pItemData.Item_Option_Tblidx
                        else:
                            buy_item_result = GAME_ITEM_INVEN_FULL


                    if buy_item_result == GAME_SUCCESS:
                        #if need zeni then remove zeni
                        if dwNeedZenny > 0:
                            cPlayer.UpdateZeni(ZENNY_CHANGE_TYPE_ITEM_EXCHANGE, dwNeedZenny, False, False)

                        #if items required then remove required items
                        if needItem != INVALID_TBLIDX and needItem != 0:
                            if not cPlayer.GetPlayerItemContainer().RemoveRequiredItem(needItem, byNeedItemStack, res.byUpdateCount, res.byDeleteCount, res.aUpdateItem, res.aDeleteItem):
                                ERR_LOG(LOG_SYSTEM, "ERROR COULD NOT REMOVE ALL REQUIRED ITEMS !!! Player %u \n", cPlayer.GetCharID())

                        packet.SetPacketLen(len(sGQ_ITEM_EXCHANGE_REQ))
                        app.SendTo(app.GetQueryServerSession(), packet)

                        return
                else:
                    buy_item_result = GAME_FAIL
                    ERR_LOG(LOG_SYSTEM, "ERROR COULD NOT FIND ITEM TBLIDX %u \n", pMerchantData.aitem_Tblidx[req.sBuyData.byItemPos])


    CNtlPacket packet(len(sGU_ITEM_EXCHANGE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_ITEM_EXCHANGE_RES
    res.wResultCode = buy_item_result
    packet.SetPacketLen(len(sGU_ITEM_EXCHANGE_RES))
    g_pApp.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		BUY DURATION ITEM
#--------------------------------------------------------------------------------------//
def RecvDurationItemBuyReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    pMerchantData = g_pTableContainer.GetMerchantTable().FindData(req.merchantTblidx)
    if pMerchantData == None:
        resultcode = GAME_FAIL
    elif cPlayer.GetPlayerItemContainer().CountEmptyInventory() == 0:
        resultcode = GAME_ITEM_INVEN_FULL
    elif req.byPos >= NTL_MAX_MERCHANT_COUNT:
        resultcode = GAME_FAIL
    else:
        if pMerchantData.bySell_Type == MERCHANT_SELL_TYPE_NETPY:
            pItemData = g_pTableContainer.GetItemTable().FindData(pMerchantData.aitem_Tblidx[req.byPos])
            if pItemData:
                if cPlayer.GetNetPy() >= pItemData.CommonPoint:
                    cPlayer.UpdateNetPy(cPlayer.GetNetPy() - pItemData.CommonPoint, 0, False)

                    app = g_pApp

                    CNtlPacket pQry(len(sGQ_DURATION_ITEM_BUY_REQ))
                    rQry = pQry.GetPacketData()
                    rQry.wOpCode = GQ_DURATION_ITEM_BUY_REQ
                    rQry.handle = cPlayer.GetID()
                    rQry.charId = cPlayer.GetCharID()
                    rQry.byPayType = 0
                    rQry.dwPayAmount = pItemData.CommonPoint
                    rQry.merchantTblidx = req.merchantTblidx
                    rQry.byPos = req.byPos

                    itemcheck = None
                    if pItemData.byMax_Stack > 1:
                        itemcheck = cPlayer.GetPlayerItemContainer().CheckStackItem(pItemData.tblidx, 1, pItemData.byMax_Stack, ITEM_RESTRICT_STATE_TYPE_LIMIT)

                    if itemcheck:
                        itemcheck.SetCount(itemcheck.GetCount() + 1, True, False)

                        memcpy(rQry.sItem, itemcheck.GetItemData(), len(sITEM_DATA))
                    else:
                        std.pair<BYTE, BYTE> inv = cPlayer.GetPlayerItemContainer().GetEmptyInventory()

                        cPlayer.GetPlayerItemContainer().AddReservedInventory(inv.first, inv.second)

                        rQry.sItem.Init()
                        rQry.sItem.charId = cPlayer.GetCharID()
                        rQry.sItem.itemNo = pItemData.tblidx
                        rQry.sItem.byStackcount = 1
                        rQry.sItem.byPlace = inv.first
                        rQry.sItem.byPosition = inv.second
                        rQry.sItem.byCurrentDurability = pItemData.byDurability
                        rQry.sItem.byRank = pItemData.byRank
                        rQry.sItem.bNeedToIdentify = False
                        rQry.sItem.byRestrictState = ITEM_RESTRICT_STATE_TYPE_LIMIT
                        rQry.sItem.sOptionSet.Init()
                        rQry.sItem.byDurationType = pItemData.byDurationType

                        if pItemData.bIsCanHaveOption and pItemData.Item_Option_Tblidx != INVALID_TBLIDX:
                            rQry.sItem.sOptionSet.aOptionTblidx[0] = pItemData.Item_Option_Tblidx

                        if pItemData.byDurationType == eDURATIONTYPE_FLATSUM:
                            rQry.sItem.nUseStartTime = app.GetTime()
                            rQry.sItem.nUseEndTime = rQry.sItem.nUseStartTime + pItemData.dwUseDurationMax

                    pQry.SetPacketLen(len(sGQ_DURATION_ITEM_BUY_REQ))
                    app.SendTo(app.GetQueryServerSession(), pQry)

                    return
                else:
                    resultcode = GAME_NETP_POINT_NOT_ENOUGH
            else:
                resultcode = GAME_FAIL
        else:
            resultcode = GAME_FAIL

    CNtlPacket packet(len(sGU_DURATION_ITEM_BUY_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_DURATION_ITEM_BUY_RES
    res.wResultCode = resultcode
    res.byPos = req.byPos
    res.merchantTblidx = req.merchantTblidx
    packet.SetPacketLen(len(sGU_DURATION_ITEM_BUY_RES))
    g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		BUY ITEM FROM NETPY STORE
#--------------------------------------------------------------------------------------//
def RecvNetPyBuyReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    pMerchantItemTable = g_pTableContainer.GetMerchantTable()
    itemTbl = g_pTableContainer.GetItemTable()
    amerchant_Tblidx = [ 1001, 1002, 1003, 1004, INVALID_TBLIDX, INVALID_TBLIDX ]
    buy_item_result = GAME_SUCCESS

    if req.byBuyCount == 0 or req.byBuyCount > NTL_MAX_BUY_SHOPPING_CART:
        buy_item_result = GAME_FAIL
    elif cPlayer.GetPlayerItemContainer().CountEmptyInventory() < req.byBuyCount:
        buy_item_result = GAME_ITEM_INVEN_FULL
    else:
        price = 0
        byBuyCount = 0

        for ii in range(0, req.byBuyCount):
            pMerchantData = pMerchantItemTable.FindData(amerchant_Tblidx[req.sBuyData[ii].byMerchantTab])
            if pMerchantData:
                if req.sBuyData[ii].byItemPos >= NTL_MAX_MERCHANT_COUNT:
                    return

                if pMerchantData.bySell_Type == MERCHANT_SELL_TYPE_NETPY:
                    pItemData = itemTbl.FindData(pMerchantData.aitem_Tblidx[req.sBuyData[ii].byItemPos])
                    if pItemData:
                        if req.sBuyData[ii].byStack > 0:
                            byBuyCount += 1
                            price += pItemData.CommonPoint * req.sBuyData[ii].byStack
                        else:
                            buy_item_result = GAME_ITEM_STACK_FAIL
                            break
                    else:
                        buy_item_result = GAME_FAIL
                        break
                else:
                    buy_item_result = GAME_FAIL
                    break
            else:
                buy_item_result = GAME_FAIL
                break

        if buy_item_result == GAME_SUCCESS:
            #printf("price %d \n", price);
            if cPlayer.GetNetPy() < price:
                buy_item_result = eRESULTCODE.GAME_NETPY_NOT_ENOUGH

            if cPlayer.GetPlayerItemContainer().CountEmptyInventory() < byBuyCount:
                buy_item_result = GAME_ITEM_INVEN_FULL

        if buy_item_result == GAME_SUCCESS:
            for ii in range(0, req.byBuyCount):
                pMerchantData = pMerchantItemTable.FindData(amerchant_Tblidx[req.sBuyData[ii].byMerchantTab])
                if pMerchantData:
                    if pMerchantData.bySell_Type == MERCHANT_SELL_TYPE_NETPY:
                        pItemTbldat = itemTbl.FindData(pMerchantData.aitem_Tblidx[req.sBuyData[ii].byItemPos])
                        if pItemTbldat:
                            g_pItemManager.CreateItem(cPlayer, pItemTbldat.tblidx, req.sBuyData[ii].byStack, INVALID_BYTE, INVALID_BYTE, pItemTbldat.Item_Option_Tblidx == INVALID_TBLIDX)

            cPlayer.UpdateNetPy(cPlayer.GetNetPy() - price, 0, True)  # we add token reward increment


    CNtlPacket packet(len(sGU_SHOP_NETPYITEM_BUY_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_SHOP_NETPYITEM_BUY_RES
    res.wResultCode = buy_item_result
    packet.SetPacketLen(len(sGU_SHOP_NETPYITEM_BUY_RES))
    g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecvMascotRingActionReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecvMascotRingRemoveAllReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecvMascotSummonReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    CNtlPacket packet(len(sGU_MASCOT_SUMMON_EX_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_MASCOT_SUMMON_EX_RES
    res.byIndex = req.byIndex

    if cPlayer.GetMascotTblidx() == INVALID_TBLIDX:
        if CItemPet* mascot = cPlayer.GetMascot(req.byIndex):
            cPlayer.SetMascotTblidx(mascot.GetMascotData().tblidx)
            cPlayer.SetCurrentMascot(mascot)
            mascot.Summon()
        else:
            resultcode = MASCOT_NOT_EXIST
    else:
        resultcode = MASCOT_ALREADY_EXIST

    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_MASCOT_SUMMON_EX_RES))
    g_pApp.Send(GetHandle(), packet)


    if resultcode == GAME_SUCCESS:
        CNtlPacket packet2(len(sGU_UPDATE_MASCOT_SUMMON))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_UPDATE_MASCOT_SUMMON
        res2.handle = cPlayer.GetID()
        res2.tblidx = cPlayer.GetMascotTblidx()
        packet2.SetPacketLen(len(sGU_UPDATE_MASCOT_SUMMON))

        # Send to the summoning player first (this was missing!)
        g_pApp.Send(GetHandle(), packet2)

        # Then broadcast to other players
        cPlayer.Broadcast(packet2, cPlayer)
#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecvMascotUnsummonReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    CNtlPacket packet(len(sGU_MASCOT_UNSUMMON_EX_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_MASCOT_UNSUMMON_EX_RES

    if cPlayer.GetMascotTblidx() != INVALID_TBLIDX:
        if CItemPet* mascot = cPlayer.GetCurrentMascot():
            res.byIndex = req.byIndex

            cPlayer.SetMascotTblidx(INVALID_TBLIDX)
            cPlayer.SetCurrentMascot(None)
            mascot.UnSummon()
        else:
            resultcode = MASCOT_WAS_NOT_SUMMONED
    else:
        resultcode = MASCOT_WAS_NOT_SUMMONED

    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_MASCOT_UNSUMMON_EX_RES))
    g_pApp.Send(GetHandle(), packet)

    if resultcode == GAME_SUCCESS:
        CNtlPacket packet2(len(sGU_UPDATE_MASCOT_SUMMON))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_UPDATE_MASCOT_SUMMON
        res2.handle = cPlayer.GetID()
        res2.tblidx = cPlayer.GetMascotTblidx()
        packet2.SetPacketLen(len(sGU_UPDATE_MASCOT_SUMMON))

        # Send to the summoning player first (for consistency)
        g_pApp.Send(GetHandle(), packet2)

        # Then broadcast to other players
        cPlayer.Broadcast(packet2, cPlayer)
#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecvMascotDelReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    cPlayer.DeleteMascot(req.byIndex)
#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecvMascotRingMaterialDisassembleReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecvMascotRingActionEndReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    #printf("sUG_MASCOT_RING_ACTION_END_REQ: byRingPartsType=%u\n", req->byRingPartsType);

    # CNtlPacket packet(sizeof(sGU_MASCOT_RING_ACTION_END_RES));
    # sGU_MASCOT_RING_ACTION_END_RES * res = (sGU_MASCOT_RING_ACTION_END_RES*)packet.GetPacketData();
    # res->wOpCode = GU_MASCOT_RING_ACTION_END_RES;
    # res->byRingPartsType = req->byRingPartsType;
    # packet.SetPacketLen(sizeof(sGU_MASCOT_RING_ACTION_END_RES));
    # g_pApp->Send(GetHandle(), &packet);
#--------------------------------------------------------------------------------------//
#		fusion(level up) pet
#--------------------------------------------------------------------------------------//
def RecvMascotFusionReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    cPlayer.FusionMascot(req.byItemPlace, req.byItemPos, req.byMascotLevelUpSlot, req.byMascotOfferingSlot)
#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecvMascotSkillAddReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    if cPlayer.GetCurrentMascot():
        cPlayer.GetCurrentMascot().LearnRandomSkill(req.bySkillSlot)
#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecvMascotSkillUpdateReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    if cPlayer.GetCurrentMascot():
        cPlayer.GetCurrentMascot().UpdateSkill(req.bySkillSlot, req.byItemPlace, req.byItemPos)
#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecvMascotSkillUpgradeReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    if cPlayer.GetCurrentMascot():
        cPlayer.GetCurrentMascot().UpgradeSkill(req.bySkillSlot, req.byItemPlace, req.byItemPos)
#--------------------------------------------------------------------------------------//
#		MASCOT USE SKILL
#--------------------------------------------------------------------------------------//
def RecvMascotSkillReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    wResultcode = GAME_FAIL
    dwNewVP = 0

    pData = None

    if not cPlayer.GetCurrentMascot():
        wResultcode = MASCOT_WAS_NOT_SUMMONED
    elif req.bySkillSlot >= DBO_MASCOT_MAX_SKILL_COUNT:
        wResultcode = GAME_SKILL_NOT_FOUND

    if wResultcode == GAME_FAIL:
        pData = cPlayer.GetCurrentMascot().GetMascotData()

        if not cPlayer.GetCurrentMascot().IsSkillOnCooldown(req.bySkillSlot):
            pSkill = g_pTableContainer.GetSkillTable().FindData(pData.skillTblidx[req.bySkillSlot])
            if pSkill:
                if pData.dwCurVP >= pSkill.dwRequire_VP:
                    #	printf("mascot skill tblidx %u dwRequire_VP %u byUse_Type %u dwFunction_Bit_Flag %u skill_Effect %u bySkill_Effect_Type %u\n", pSkill->tblidx, pSkill->dwRequire_VP, pSkill->byUse_Type, pSkill->dwFunction_Bit_Flag, pSkill->skill_Effect[0], pSkill->bySkill_Effect_Type[0]);
                    pEffect = g_pTableContainer.GetSystemEffectTable().FindData(pSkill.skill_Effect[0])
                    if pEffect:
                        match pEffect.effectCode:
                            case ACTIVE_AUTO_LOOTING:
                                wResultcode = GAME_SUCCESS

                                cPlayer.GetCurrentMascot().SetCanLoot(True)
                            break
                            case ACTIVE_NPC_TELEPORT:
                                if cPlayer.GetCurWorld() and cPlayer.GetCurWorld().GetTbldat().bDynamic == False and cPlayer.GetCombatMode() == False and cPlayer.GetDragonballScrambleBallFlag() == 0:
                                    app = g_pApp

                                    pWorld = app.GetGameMain().GetWorldManager().FindWorld(req.worldTblidx)
                                    if pWorld and pWorld.GetTbldat().bDynamic == False:
                                        obj = pWorld.FindStaticObjectByIdx(req.targetTblidx)
                                        if obj:
                                            wResultcode = GAME_SUCCESS

                                            CNtlVector vDestLoc(obj.GetCurLoc())
                                            vDestLoc.x += 2.0

                                            cPlayer.StartTeleport(vDestLoc, cPlayer.GetCurDir(), req.worldTblidx, TELEPORT_TYPE_SKILL)

                                            break
                                        else:
                                            pNpc = pWorld.FindNpc(req.targetTblidx)
                                            if pNpc:
                                                wResultcode = GAME_SUCCESS

                                                CNtlVector vDestLoc(pNpc.GetCurLoc())
                                                vDestLoc.x += 2.0

                                                cPlayer.StartTeleport(vDestLoc, cPlayer.GetCurDir(), req.worldTblidx, TELEPORT_TYPE_SKILL)

                                                break
                                    else:
                                        wResultcode = GAME_WORLD_NOT_EXIST
                                else:
                                    wResultcode = GAME_CAN_NOT_TELEPORT
                            break
                            case ACTIVE_PARTY_SUMMON:
                                if cPlayer.GetParty():
                                    if cPlayer.GetCurWorld() and cPlayer.GetCurWorld().GetTbldat().bDynamic == False:
                                        wResultcode = GAME_SUCCESS
                                        cPlayer.GetParty().StartPartyTeleport(cPlayer)
                                    else:
                                        wResultcode = GAME_FAIL
                                else:
                                    wResultcode = GAME_COMMON_YOU_ARE_NOT_IN_A_PARTY
                            break
                            case ACTIVE_GUILD_SUMMON:
                                if cPlayer.GetGuildID() != 0:
                                    if cPlayer.GetCurWorld() and cPlayer.GetCurWorld().GetTbldat().bDynamic == False:
                                        wResultcode = GAME_SUCCESS
                                        g_pGuildManager.GuildTeleportProposal(cPlayer, cPlayer.GetGuildID())
                                    else:
                                        wResultcode = GAME_FAIL
                                else:
                                    wResultcode = GAME_GUILD_NO_GUILD_FOUND
                            break
                            case PASSIVE_SELF_RESCUE:
                                if cPlayer.IsFainting():
                                    if cPlayer.GetCurWorld():
                                        if cPlayer.GetCurWorld().GetRuleType() == GAMERULE_RANKBATTLE or cPlayer.GetCurWorld().GetRuleType() == GAMERULE_MINORMATCH or cPlayer.GetCurWorld().GetRuleType() == GAMERULE_MAJORMATCH or cPlayer.GetCurWorld().GetRuleType() == GAMERULE_FINALMATCH or cPlayer.GetCurWorld().GetRuleType() == GAMERULE_CCBATTLEDUNGEON:
                                            wResultcode = GAME_FAIL
                                        else:
                                            wResultcode = GAME_SUCCESS
                                            cPlayer.Revival(cPlayer.GetCurLoc(), cPlayer.GetWorldID(), REVIVAL_TYPE_CURRENT_POSITION, TELEPORT_TYPE_SKILL)
                                            cPlayer.UpdateCurLpEp(cPlayer.GetMaxLP() * pSkill.aSkill_Effect_Value[0] / 100, cPlayer.GetMaxEP() * pSkill.aSkill_Effect_Value[1] / 100, True, False)
                                    else:
                                        wResultcode = GAME_FAIL
                                else:
                                    wResultcode = GAME_FAIL
                            break
                            case ACTIVE_REMOTE_SELL:
                                wResultcode = GAME_SUCCESS

                                cPlayer.GetCurrentMascot().SetCanRemoteSell(True)
                            break
                            case ACTIVE_REMOTE_WAREHOUSE:
                                if cPlayer.IsUsingBank() == True:  #check if has the bank open
                                    wResultcode = GAME_FAIL
                                else:
                                    wResultcode = GAME_SUCCESS

                                    cPlayer.SetRemoteBankSkillUsed(True)

                                    if cPlayer.IsBankLoaded():
                                        CNtlPacket packet2(len(sGU_BANK_LOAD_RES))
                                        res2 = packet2.GetPacketData()
                                        res2.wOpCode = GU_BANK_LOAD_RES
                                        res2.handle = cPlayer.GetID()
                                        res2.wResultCode = wResultcode
                                        packet2.SetPacketLen(len(sGU_BANK_LOAD_RES))
                                        g_pApp.Send(GetHandle(), packet2)
                                    else:
                                        app = g_pApp

                                        CNtlPacket packet2(len(sGQ_LOAD_PC_BANK_DATA_REQ))
                                        res2 = packet2.GetPacketData()
                                        res2.wOpCode = GQ_LOAD_PC_BANK_DATA_REQ
                                        res2.accountId = cPlayer.GetAccountID()
                                        res2.charId = cPlayer.GetCharID()
                                        res2.handle = cPlayer.GetID()
                                        res2.npchandle = INVALID_HOBJECT
                                        packet2.SetPacketLen(len(sGQ_LOAD_PC_BANK_DATA_REQ))
                                        app.SendTo(app.GetQueryServerSession(), packet2)
                            break
                            case _:
                                ERR_LOG(LOG_USER, "ERROR mascot skill effectcode %u not set. Skill tblidx %u", pEffect.effectCode, pSkill.tblidx)
                            break

                        if wResultcode == GAME_SUCCESS:
                            pData.dwCurVP = dwNewVP = pData.dwCurVP - pSkill.dwRequire_VP

                            cPlayer.GetCurrentMascot().SetSkillCooldown(req.bySkillSlot, pSkill.dwCoolTimeInMilliSecs)

                            # everyone around sees the mascot cast the skill
                            CNtlPacket packetEmotion(len(sGU_MASCOT_EX_EMOTION_NFY))
                            resEmotion = packetEmotion.GetPacketData()
                            resEmotion.wOpCode = GU_MASCOT_EX_EMOTION_NFY
                            resEmotion.handle = cPlayer.GetID()
                            resEmotion.tblidx = pSkill.tblidx
                            resEmotion.byEmotionType = MASCOT_EMOTION_SKILL
                            packetEmotion.SetPacketLen(len(sGU_MASCOT_EX_EMOTION_NFY))
                            cPlayer.Broadcast(packetEmotion)

                    else:
                        wResultcode = GAME_SKILL_NOT_FOUND
                        ERR_LOG(LOG_GENERAL, "ERROR effect tbldat not found. Tblidx %u Skill tblidx %u", pSkill.skill_Effect[0], pSkill.tblidx)
                else:
                    wResultcode = MASCOT_NOT_ENOUGH_SP
            else:
                wResultcode = GAME_SKILL_NOT_FOUND
                ERR_LOG(LOG_GENERAL, "ERROR skill tbldat not found. Skill tblidx %u", pData.skillTblidx[req.bySkillSlot])
        else:
            wResultcode = GAME_SKILL_NOT_READY_TO_BE_CAST

    CNtlPacket packet(len(sGU_MASCOT_SKILL_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_MASCOT_SKILL_RES
    res.wResultCode = wResultcode
    res.bySkillSlot = req.bySkillSlot
    res.dwNewCurVP = dwNewVP
    packet.SetPacketLen(len(sGU_MASCOT_SKILL_RES))
    g_pApp.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
class Anonymous:  # namespace (namespaces are just classes if you squint)
    # a sealed mascot item keeps the mascot in its random options (tw layout, eMASCOT_SEAL_OPTION)
    def SetMascotSealOptions(rOptionSet, rMascot) -> None:
        rOptionSet.SetItemOption(MASCOT_SEAL_OPTION_TBLIDX, INVALID_WORD, rMascot.tblidx)
        rOptionSet.SetItemOption(MASCOT_SEAL_OPTION_VP, INVALID_WORD, rMascot.dwMaxVP)
        rOptionSet.SetItemOption(MASCOT_SEAL_OPTION_RANK, INVALID_WORD, rMascot.byItemRank)
        rOptionSet.SetItemOption(MASCOT_SEAL_OPTION_EXP, INVALID_WORD, rMascot.dwCurExp)

        for i in range(0, DBO_MASCOT_MAX_SKILL_COUNT):
            rOptionSet.SetItemOption(MASCOT_SEAL_OPTION_SKILL_FIRST + i, INVALID_WORD, rMascot.skillTblidx[i])

    def GetMascotSealData(rOptionSet, rMascot) -> "bool":
        memset(rMascot, 0, len(rMascot))

        rMascot.tblidx = rOptionSet.GetRandomOptionValue(MASCOT_SEAL_OPTION_TBLIDX)

        pMascotTbldat = g_pTableContainer.GetMascotStatusTable().FindData(rMascot.tblidx)
        if pMascotTbldat == None:
            return False

        dwMaxVP = rOptionSet.GetRandomOptionValue(MASCOT_SEAL_OPTION_VP)
        if dwMaxVP == 0 or dwMaxVP > DBO_MASCOT_MAX_SP:
            return False

        rMascot.itemTblidx = rMascot.tblidx
        rMascot.dwMaxVP = dwMaxVP
        rMascot.dwCurVP = dwMaxVP  # only the max vp is kept
        rMascot.byItemRank = pMascotTbldat.byRank

        pGradeTbldat = g_pTableContainer.GetMascotGradeTable().FindData(pMascotTbldat.byRank)
        dwExp = rOptionSet.GetRandomOptionValue(MASCOT_SEAL_OPTION_EXP)
        rMascot.dwCurExp = (dwExp == INVALID_DWORD) ? 0 : (pGradeTbldat ? min(dwExp, pGradeTbldat.dwNeedExp) : dwExp)

        for i in range(0, DBO_MASCOT_MAX_SKILL_COUNT):
            rMascot.skillTblidx[i] = rOptionSet.GetRandomOptionValue(MASCOT_SEAL_OPTION_SKILL_FIRST + i)
            if rMascot.skillTblidx[i] != INVALID_TBLIDX and g_pTableContainer.GetSkillTable().FindData(rMascot.skillTblidx[i]) == None:
                rMascot.skillTblidx[i] = INVALID_TBLIDX

        return True

def RecvMascotSealSetReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    wResultCode = GAME_FAIL

    if IsInvenContainer(req.bySealPlace):
        pSealItem = cPlayer.GetPlayerItemContainer().GetItem(req.bySealPlace, req.bySealPos)
        pMascot = cPlayer.GetMascot(req.byMascotPos)

        if pSealItem == None or pSealItem.GetCount() == 0:
            wResultCode = GAME_ITEM_NOT_FOUND
        elif pSealItem.IsLocked():
            wResultCode = GAME_ITEM_IS_LOCK
        elif pSealItem.GetTbldat().byItem_Type != ITEM_TYPE_EVENT_SEAL:
            wResultCode = GAME_ITEM_CANNOT_EXTRACT_SEAL_INVALID_ITEM
        elif pMascot == None:
            wResultCode = MASCOT_NOT_EXIST
        elif pMascot == cPlayer.GetCurrentMascot():
            wResultCode = GAME_FAIL
        elif pMascot.GetTbldat().byRank > pSealItem.GetCount():
            wResultCode = GAME_ITEM_CANNOT_SEAL_MORE_SEALITEM
        elif pMascot.GetTbldat().tblidx == 6000013 or pMascot.GetTbldat().tblidx == 6000014 or pMascot.GetTbldat().tblidx == 6000015 or pMascot.GetTbldat().tblidx == 6000016 or pMascot.GetTbldat().tblidx == 6000047 or pMascot.GetTbldat().tblidx == 6000048 or pMascot.GetTbldat().tblidx == 6000049 or pMascot.GetTbldat().tblidx == 6000050:
            wResultCode = GAME_FAIL
        else:
            std.pair<BYTE, BYTE> inventorySlot = cPlayer.GetPlayerItemContainer().GetEmptyInventory()
            if inventorySlot.first != INVALID_BYTE:
                # tw: the mascot becomes the seal item of its table row and keeps its data in the item
                pItemTbldat = g_pTableContainer.GetItemTable().FindData(pMascot.GetTbldat().sealItemIndex)
                if pItemTbldat and pItemTbldat.byItem_Type == ITEM_TYPE_MASCOT_SEAL:
                    bySealStack = pSealItem.GetCount() - pMascot.GetTbldat().byRank
                    sMascotData = *pMascot.GetMascotData()

                    if cPlayer.OnlyDeleteMascot(req.byMascotPos) == True:  #pMascot gets deleted here
                        cPlayer.GetPlayerItemContainer().AddReservedInventory(inventorySlot.first, inventorySlot.second)  # reserve inventory slot

                        if bySealStack > 0:
                            pSealItem.SetLocked(True)

                        #send packet to query server

                        app = g_pApp

                        CNtlPacket packet2(len(sGQ_MASCOT_SEAL_SET_REQ))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GQ_MASCOT_SEAL_SET_REQ
                        res2.handle = cPlayer.GetID()
                        res2.charId = cPlayer.GetCharID()
                        res2.byMascotPos = req.byMascotPos
                        res2.bySealPlace = req.bySealPlace
                        res2.bySealPos = req.bySealPos
                        res2.SealitemId = pSealItem.GetItemID()
                        res2.bySealStack = pMascot.GetTbldat().byRank

                        res2.sNewItemData.Init()
                        res2.sNewItemData.itemNo = pItemTbldat.tblidx
                        res2.sNewItemData.charId = cPlayer.GetCharID()
                        res2.sNewItemData.byPlace = inventorySlot.first
                        res2.sNewItemData.byPosition = inventorySlot.second
                        res2.sNewItemData.byStackcount = 1
                        res2.sNewItemData.byRank = pItemTbldat.byRank
                        res2.sNewItemData.byCurrentDurability = pItemTbldat.byDurability
                        res2.sNewItemData.bNeedToIdentify = False
                        res2.sNewItemData.byGrade = ITEM_GRADE_LEVEL_0
                        res2.sNewItemData.byBattleAttribute = pItemTbldat.byBattle_Attribute
                        res2.sNewItemData.byRestrictState = GetDefaultRestrictState(pItemTbldat.byRestrictType, pItemTbldat.byItem_Type, True)
                        res2.sNewItemData.byDurationType = pItemTbldat.byDurationType
                        SetMascotSealOptions(res2.sNewItemData.sOptionSet, sMascotData)

                        packet2.SetPacketLen(len(sGQ_MASCOT_SEAL_SET_REQ))
                        app.SendTo(app.GetQueryServerSession(), packet2)


                        pSealItem.SetCount(bySealStack, False, False)  # might delete pSealItem here, the client is told like any stack change

                        return
                else:
                    wResultCode = GAME_COMMON_CAN_NOT_FIND_TABLE_DATA
            else:
                wResultCode = GAME_ITEM_INVEN_FULL

    CNtlPacket packet(len(sGU_MASCOT_SEAL_SET_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_MASCOT_SEAL_SET_RES
    res.wResultCode = wResultCode
    packet.SetPacketLen(len(sGU_MASCOT_SEAL_SET_RES))
    g_pApp.Send(GetHandle(), packet)

def RecvMascotSealClearReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_MASCOT_SEAL_CLEAR_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_MASCOT_SEAL_CLEAR_RES
    res.wResultCode = GAME_FAIL
    res.itemId = INVALID_ITEMID
    res.byItemPlace = req.byItemPlace
    res.byItemPos = req.byItemPos
    memset(res.sMascotData, 0, len(res.sMascotData))
    packet.SetPacketLen(len(sGU_MASCOT_SEAL_CLEAR_RES))

    if not IsInvenContainer(req.byItemPlace):
        res.wResultCode = GAME_ITEM_NOT_FOUND
        g_pApp.Send(GetHandle(), packet)
        return

    pItem = cPlayer.GetPlayerItemContainer().GetItem(req.byItemPlace, req.byItemPos)
    sMascotData: "sMASCOT_DATA_EX" = None

    if pItem == None or pItem.GetCount() == 0:
        res.wResultCode = GAME_ITEM_NOT_FOUND
    elif pItem.IsLocked():
        res.wResultCode = GAME_ITEM_IS_LOCK
    elif pItem.GetTbldat().byItem_Type != ITEM_TYPE_MASCOT_SEAL:
        res.wResultCode = MASCOT_ITEM_INVALID
    elif not GetMascotSealData(pItem.GetOptionSet(), sMascotData):
        res.wResultCode = MASCOT_ITEM_INVALID
    elif not cPlayer.RestoreSealedMascot(sMascotData):
        res.wResultCode = MASCOT_EXCEED_HAVE_COUNT
    else:
        app = g_pApp

        res.wResultCode = GAME_SUCCESS
        res.itemId = pItem.GetItemID()
        memcpy(res.sMascotData, sMascotData, len(sMASCOT_DATA_EX))

        # query server deletes the item and saves the mascot
        CNtlPacket packetQry(len(sGQ_MASCOT_SEAL_CLEAR_REQ))
        resQry = packetQry.GetPacketData()
        resQry.wOpCode = GQ_MASCOT_SEAL_CLEAR_REQ
        resQry.handle = cPlayer.GetID()
        resQry.charId = cPlayer.GetCharID()
        resQry.itemId = pItem.GetItemID()
        memcpy(resQry.sMascotData, sMascotData, len(sMASCOT_DATA_EX))
        packetQry.SetPacketLen(len(sGQ_MASCOT_SEAL_CLEAR_REQ))
        app.SendTo(app.GetQueryServerSession(), packetQry)

        pItem.SetCount(0, False, False)  # deletes pItem, the client gets GU_ITEM_DELETE

    g_pApp.Send(GetHandle(), packet)



def RecvMascotAutoLootingReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    wRes = GAME_SUCCESS
    nCount = 0

    if cPlayer.IsTrading():
        wRes = GAME_LOOTING_FAIL
    elif cPlayer.HasPrivateShop():
        wRes = GAME_LOOTING_FAIL
    elif req.byItemCount == 0 or req.byItemCount > DBO_MASCOT_MAX_LOOT:
        wRes = GAME_LOOTING_FAIL
    elif cPlayer.GetCurrentMascot() == None or cPlayer.GetCurrentMascot().CanLoot() == False:
        wRes = MASCOT_WAS_NOT_SUMMONED
    elif cPlayer.IsFainting():
        wRes = GAME_CHAR_IS_WRONG_STATE
    else:
        cPlayer.GetCurrentMascot().SetCanLoot(False)

        for i in range(0, req.byItemCount):
            item = g_pItemManager.FindDrop(req.ahHandle[i])
            if item and item.IsInitialized():
                #check if still on ground
                if item.GetCurWorld() == None:
                    continue

                #check distance
                if cPlayer.IsInRange(item, NTL_MAX_LOOTING_DISTANCE * 2.) == False:
                    continue

                #check ownership
                if item.IsOwnership(cPlayer) == False:
                    continue

                match item.GetObjType():
                    case OBJTYPE_DROPMONEY:
                        item.PickUpZeni(cPlayer)
                        nCount += 1
                        break
                    case OBJTYPE_DROPITEM:
                        item.PickUpItem(cPlayer)
                        nCount += 1
                        break

                    case _:
                        break

    if nCount == 0:
        wRes = GAME_LOOTING_FAIL

    CNtlPacket packet(len(sGU_MASCOT_AUTO_LOOTING_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_MASCOT_AUTO_LOOTING_RES
    res.wResultCode = wRes
    packet.SetPacketLen(len(sGU_MASCOT_AUTO_LOOTING_RES))
    g_pApp.Send(GetHandle(), packet)

def RecvMascotRemoteShopSellReq(self, pPacket) -> None:
    app = g_pApp

    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS
    dwZeni = 0
    itemidx = 0

    #dont allow sell item while trading or while having private shop
    if cPlayer.IsTrading() or cPlayer.HasPrivateShop():
        resultcode = GAME_FAIL
    elif req.bySellCount == 0 or req.bySellCount > NTL_MAX_SELL_SHOPPING_CART:
        resultcode = GAME_FAIL
    elif cPlayer.GetCurrentMascot() == None or cPlayer.GetCurrentMascot().CanRemoteSell() == False:
        resultcode = MASCOT_WAS_NOT_SUMMONED
    else:
        cPlayer.GetCurrentMascot().SetCanRemoteSell(False)

        # the remote sell skill keeps a share of every item, the grade of the skill sets it (tw)
        nTaxRate = DBO_MASCOT_REMOTE_SELL_TAX_RATE
        pMascotData = cPlayer.GetCurrentMascot().GetMascotData()
        while True:  # was: for(int i = 0; pMascotData && i < DBO_MASCOT_MAX_SKILL_COUNT; i++)  TODO(snake): figure out what this loop does
            pSkill = g_pTableContainer.GetSkillTable().FindData(pMascotData.skillTblidx[i])
            if pSkill and g_pTableContainer.GetSystemEffectTable().GetEffectCodeWithTblidx(pSkill.skill_Effect[0]) == ACTIVE_REMOTE_SELL:
                nTaxRate = int(pSkill.aSkill_Effect_Value[0])
                break

        CNtlPacket pQry(len(sGQ_SHOP_SELL_REQ))
        rQry = pQry.GetPacketData()
        rQry.wOpCode = GQ_SHOP_SELL_REQ
        rQry.charId = cPlayer.GetCharID()
        rQry.handle = cPlayer.GetID()
        rQry.hNpchandle = INVALID_HOBJECT

        for i in range(0, req.bySellCount):
            if IsInvenContainer(req.sSellData[i].byPlace):
                pItem = cPlayer.GetPlayerItemContainer().GetItem(req.sSellData[i].byPlace, req.sSellData[i].byPos)
                if pItem and pItem.GetCount() > 0:
                    if pItem.CanSell():
                        if req.sSellData[i].byStack > 0 and pItem.GetCount() >= req.sSellData[i].byStack:
                            itemidx = pItem.GetTblidx()

                            rQry.sInven[rQry.bySellCount].byPlace = pItem.GetPlace()
                            rQry.sInven[rQry.bySellCount].byPos = pItem.GetPos()
                            rQry.sInven[rQry.bySellCount].byStack = req.sSellData[i].byStack
                            rQry.sInven[rQry.bySellCount += 1].itemID = pItem.GetItemID()

                            dwPrice = pItem.GetTbldat().dwSell_Price * req.sSellData[i].byStack
                            pItem.SetCount(pItem.GetCount() - req.sSellData[i].byStack, False, False)  # might delete pItem

                            dwZeni += Dbo_GetMascotRemoteSellPrice(dwPrice, nTaxRate)

        if cPlayer.CanReceiveZeni(dwZeni):
            cPlayer.UpdateZeni(ZENNY_CHANGE_TYPE_ITEM_SELL, dwZeni, True, False)

            ERR_LOG(LOG_USER, "Player %u sell items for zeni: %u. Last itemidx: %u", cPlayer.GetCharID(), dwZeni, itemidx)

        rQry.dwMoney = dwZeni
        pQry.SetPacketLen(len(sGQ_SHOP_SELL_REQ))
        app.SendTo(app.GetQueryServerSession(), pQry)

    CNtlPacket packet(len(sGU_MASCOT_REMOTE_SHOP_SELL_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_MASCOT_REMOTE_SHOP_SELL_RES
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_MASCOT_REMOTE_SHOP_SELL_RES))
    app.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		ENTER LAVA FIELD
#--------------------------------------------------------------------------------------//
def RecvLavaEnteredNfy(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    cPlayer.EnterLava()

#--------------------------------------------------------------------------------------//
#		LEAVE LAVA FIELD
#--------------------------------------------------------------------------------------//
def RecvLavaLeftNfy(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    cPlayer.LeaveLava()

def RecvClientInfoNfy(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    pNfy = pPacket.GetPacketData()

    cPlayer.SetCameraMoveCount(pNfy.dwCameraMoveCount)
    cPlayer.SpeedHackCheck(pNfy.fAppTime, pNfy.bSpeedHack)

#--------------------------------------------------------------------------------------//
#		ENTER TIME QUEST DUNGEON REQUEST
#--------------------------------------------------------------------------------------//
def RecvTimeQuestEnterReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_TIMEQUEST_ENTER_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_TIMEQUEST_ENTER_RES
    res.wResultCode = GAME_SUCCESS
    res.byDifficult = req.byDifficult
    res.hTimeQuestNpc = req.hTimeQuestNpc


    pNpc = g_pObjectManager.GetNpc(req.hTimeQuestNpc)
    if pNpc == None:
        res.wResultCode = GAME_TARGET_NOT_FOUND
    elif pNpc.IsInRange(cPlayer, DBO_DISTANCE_CHECK_TOLERANCE) == False:
        res.wResultCode = GAME_TARGET_TOO_FAR
    elif req.byDifficult >= MAX_TIMEQUEST_DIFFICULTY:
        res.wResultCode = GAME_FAIL
    elif pNpc.GetTbldat().byJob != NPC_JOB_TIMEMACHINE_MERCHANT:
        res.wResultCode = GAME_TARGET_HAS_DIFFERENT_JOB
    elif cPlayer.GetPartyID() == INVALID_PARTYID:
        res.wResultCode = GAME_PARTY_YOU_ARE_NOT_IN_PARTY
    elif cPlayer.GetParty().GetPartyLeaderID() != cPlayer.GetID():
        res.wResultCode = GAME_PARTY_ONLY_ALLOWED_TO_PARTY_LEADER
    elif cPlayer.GetParty().IsSomeoneInDynamic(INVALID_WORLDID):
        res.wResultCode = GAME_PARTYMATCHING_ANY_MEMBER_IN_DYNAMIC_WORLD
    elif app.IsDojoChannel() == True:
        res.wResultCode = GAME_FAIL
    else:
        res.wResultCode = g_pDungeonManager.CreateTimeQuest(cPlayer, pNpc.GetTbldat().amerchant_Tblidx[0], req.byDifficult, TIMEQUEST_MODE_PARTY)

    packet.SetPacketLen(len(sGU_TIMEQUEST_ENTER_RES))
    g_pApp.Send(GetHandle(), packet)



#--------------------------------------------------------------------------------------//
#		SORT INVENTORY REQUEST
#--------------------------------------------------------------------------------------//
def RecvInventorySortReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    # req->byInventoryType
    # - 0 = INVENTORY
    # - 1 = INVENTORY
    # - 2 = PRIVAE BANK
    # - 3 = Guild Bank

    cPlayer.GetPlayerItemContainer().SortInventory(req.byInventoryType, req.hNpcHandle)


#--------------------------------------------------------------------------------------//
#		GM Command
#--------------------------------------------------------------------------------------//
def RecvServerCommand(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    pServerCmd = pPacket.GetPacketData()

    gm_read_command(pServerCmd, cPlayer)

#--------------------------------------------------------------------------------------//
#		show/hide costume
#--------------------------------------------------------------------------------------//
def RecvInvisibleCostumeUpdateReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    if cPlayer.GetCostumeInvisible() != req.bInvisibleCostume:
        cPlayer.SetCostumeInvisible(req.bInvisibleCostume)

        CNtlPacket packet(len(sGU_INVISIBLE_COSTUME_UPDATE_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_INVISIBLE_COSTUME_UPDATE_RES
        res.bInvisibleCostume = req.bInvisibleCostume
        res.wResultCode = GAME_SUCCESS
        packet.SetPacketLen(len(sGU_INVISIBLE_COSTUME_UPDATE_RES))
        app.Send(GetHandle(), packet)

        # broadcast to others
        CNtlPacket packet2(len(sGU_INVISIBLE_COSTUME_UPDATE_NFY))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_INVISIBLE_COSTUME_UPDATE_NFY
        res2.bInvisibleCostume = req.bInvisibleCostume
        res2.hHandle = cPlayer.GetID()
        packet2.SetPacketLen(len(sGU_INVISIBLE_COSTUME_UPDATE_NFY))
        cPlayer.Broadcast(packet2, cPlayer)


        CNtlPacket pQry(len(sGQ_INVISIBLE_COSTUME_UPDATE_REQ))
        qRes = pQry.GetPacketData()
        qRes.wOpCode = GQ_INVISIBLE_COSTUME_UPDATE_REQ
        qRes.charId = cPlayer.GetCharID()
        qRes.bInvisibleCostume = req.bInvisibleCostume
        pQry.SetPacketLen(len(sGQ_INVISIBLE_COSTUME_UPDATE_REQ))
        app.SendTo(app.GetQueryServerSession(), pQry)


def RecvBudokaiJoinInfoReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()



def RecvBudokaiJoinStateReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    g_pBudokaiManager.JoinStateReq(cPlayer)

def RecvBudokaiMudosaInfoReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_BUDOKAI_MUDOSA_INFO_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_BUDOKAI_MUDOSA_INFO_RES
    res.aMudosaInfo[0].wCurrentUserCount = 0
    NTL_SAFE_WCSCPY(res.aMudosaInfo[0].wszMudosaName, NTL_W("Mudosa"))
    res.byMudosaCount = 1
    res.wResultCode = GAME_SUCCESS
    g_pApp.Send(GetHandle(), packet)

def RecvBudokaiMudosaTeleportReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()
    UNREFERENCED_PARAMETER(req)

    CNtlPacket packet(len(sGU_BUDOKAI_MUDOSA_TELEPORT_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_BUDOKAI_MUDOSA_TELEPORT_RES
    res.wResultCode = GAME_SUCCESS

    pWorld = g_pTableContainer.GetWorldTable().FindData(200)
    if pWorld == None:
        res.wResultCode = GAME_WORLD_NOT_FOUND
    elif cPlayer.GetZeni() < 200000:  #200k fee
        res.wResultCode = GAME_ZENNY_NOT_ENOUGH

    g_pApp.Send(GetHandle(), packet)

    if res.wResultCode == GAME_SUCCESS:
        cPlayer.UpdateZeni(ZENNY_CHANGE_TYPE_PORTAL_ADD, 200000, False, True)
        cPlayer.StartTeleport(pWorld.vDefaultLoc, cPlayer.GetCurDir(), 200, TELEPORT_TYPE_BUDOKAI)

def RecvBudokaiPartyMakerReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()



#-------------------------------------------------
#     SEND BUDOKAI SOCIAL ACTION SKILL
#-------------------------------------------------
def RecvBudokaiSocialAction(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    if cPlayer.GetCharStateID() != CHARSTATE_STANDING:
        ERR_LOG(LOG_USER, "Player %u unable to use social action skill. Player state %u", cPlayer.GetCharID(), cPlayer.GetCharStateID())
        return

    if app.GetCurTickCount() < m_dwLastActionUse + 3000:  # only allow every 3 seconds
        return

    byAspectState = cPlayer.GetAspectStateId()
    if byAspectState == ASPECTSTATE_SPINNING_ATTACK or byAspectState == ASPECTSTATE_ROLLING_ATTACK or byAspectState == ASPECTSTATE_VEHICLE:
        ERR_LOG(LOG_USER, "Player %u unable to use social action skill. Player aspect state %u", cPlayer.GetCharID(), byAspectState)
        return

    m_dwLastActionUse = app.GetCurTickCount()

    pActionTbldat = g_pTableContainer.GetActionTable().FindData(req.socialAction)
    if pActionTbldat == None:
        ERR_LOG(LOG_HACK, "Player: %u could not play social-action: %u", cPlayer.GetCharID(), req.socialAction)
        return

    if pActionTbldat.byAction_Type != ACTION_TYPE_SOCIAL_ACTION:
        return

    CNtlPacket packet(len(sGU_BUDOKAI_SOCIAL_ACTION_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_BUDOKAI_SOCIAL_ACTION_NFY
    res.hSubject = cPlayer.GetID()
    res.socialAction = req.socialAction
    packet.SetPacketLen(len(sGU_BUDOKAI_SOCIAL_ACTION_NFY))
    cPlayer.Broadcast(packet, cPlayer)

def RecvBudokaiPrizeWinnerNameReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()
    UNREFERENCED_PARAMETER(req)


def RecvBudokaiJoinIndividualReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()
    UNREFERENCED_PARAMETER(req)

    g_pBudokaiManager.JoinIndividualReq(cPlayer)

def RecvBudokaiLeaveIndividualReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()
    UNREFERENCED_PARAMETER(req)

    g_pBudokaiManager.LeaveIndividualReq(cPlayer)

def RecvBudokaiJoinTeamInfoReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_BUDOKAI_JOIN_TEAM_INFO_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_BUDOKAI_JOIN_TEAM_INFO_RES
    res.wResultCode = GAME_SUCCESS
    res.byMemberCount = 0

    pParty = cPlayer.GetParty()
    if pParty:
        for i in range(0, pParty.GetPartyMemberCount()):
            pMember = g_pObjectManager.GetPC(pParty.GetMemberInfo(i).hHandle)
            if pMember:
                res.asPointInfo[res.byMemberCount].byClass = pMember.GetClass()
                NTL_SAFE_WCSCPY(res.asPointInfo[res.byMemberCount].wszName, pMember.GetCharName())
                res.asPointInfo[res.byMemberCount].byLevel = pMember.GetLevel()
                res.asPointInfo[res.byMemberCount].fPoint = pMember.GetRankBattleScoreInfo().fPoint

                res += 1.byMemberCount
    else:
        res.wResultCode = GAME_PARTY_YOU_ARE_NOT_IN_PARTY

    packet.SetPacketLen(len(sGU_BUDOKAI_JOIN_TEAM_INFO_RES))
    g_pApp.Send(GetHandle(), packet)

def RecvBudokaiJoinTeamReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    g_pBudokaiManager.JoinTeamReq(cPlayer, req.wszTeamName)

def RecvBudokaiLeaveTeamReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()
    UNREFERENCED_PARAMETER(req)

    g_pBudokaiManager.LeaveTeamReq(cPlayer)

def RecvBudokaiLeaveTeamMemberReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    # SEND GAME FAIL BECAUSE WE DO ONLY ALLOW TEAMS WITH FULL PARTY TO JOIN BUDOKAI

    CNtlPacket packet(len(sGU_BUDOKAI_LEAVE_TEAM_MEMBER_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_BUDOKAI_LEAVE_TEAM_MEMBER_RES
    res.wResultCode = GAME_FAIL
    packet.SetPacketLen(len(sGU_BUDOKAI_LEAVE_TEAM_MEMBER_RES))
    g_pApp.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		SCS SYSTEM. SEND Q CODE TO CLIENT
#--------------------------------------------------------------------------------------//
def RecvScsCheckStartRes(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()
    print("RecvScsCheckStartRes: %i\n", req.bRet)

    if req.bRet == True:
        pass  # TODO(snake): port the rest of this


    else:
        ERR_LOG(LOG_SYSTEM, "RecvScsCheckStartRes RETURN IS FALSE !!!")
        print("RecvScsCheckStartRes RETURN IS FALSE !!! \n")

def RecvScsCheckRes(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()
    print("RecvScsCheckRes: %i %i\n", req.bRet, req.byCount)

    #if we send 15 count in sGU_SCS_CHECK_REQ then we will receive 16 here (+1)

    if req.bRet == True:
        pass  # TODO(snake): port the rest of this



def RecvScsReplyReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    #
    # INFO: data contains numbers from 1-15.
    # 1 = I_CDE_IMG_01
    # 15 = I_CDE_IMG_15

    for i in range(0, NTL_SCS_IMAGE_REPLY_LENGTH):
        byte = req.achData[i]

def RecvScsRemakeReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()





#--------------------------------------------------------------------------------------//
#		DOJO CREATE, DELETE & ADD FUNCTION
#--------------------------------------------------------------------------------------//
def RecvDojoCreateReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    app = g_pApp

    resultcode = GAME_SUCCESS

    npc = g_pObjectManager.GetNpc(req.hObject)
    if npc:
        if npc.GetTbldat().byJob == NPC_JOB_DOJO_MANAGER:
            if cPlayer.IsInRange(npc, DBO_DISTANCE_CHECK_TOLERANCE):
                dojo = g_pTableContainer.GetDojoTable().FindData(npc.GetTbldat().contentsTblidx)
                if dojo:
                    if app.GetChatServerSession():
                        CNtlPacket packet(len(sGT_DOJO_CREATE_REQ))
                        res = packet.GetPacketData()
                        res.wOpCode = GT_DOJO_CREATE_REQ
                        res.charId = cPlayer.GetCharID()
                        res.dojoTblidx = dojo.tblidx
                        packet.SetPacketLen(len(sGT_DOJO_CREATE_REQ))
                        app.SendTo(app.GetChatServerSession(), packet)

                        return
                    else:
                        resultcode = GAME_FAIL
                else:
                    resultcode = GAME_GUILD_DOJO_NOT_FOUND_TABLE
            else:
                resultcode = GAME_GUILD_DOJO_MANAGER_IS_TOO_FAR
        else:
            resultcode = GAME_TARGET_HAS_DIFFERENT_JOB
    else:
        resultcode = GAME_GUILD_NO_DOJO_MANAGER_NPC_FOUND

    CNtlPacket packet(len(sGU_DOJO_CREATE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_DOJO_CREATE_RES
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_DOJO_CREATE_RES))
    app.Send(GetHandle(), packet)

def RecvDojoDeleteReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    npc = g_pObjectManager.GetNpc(req.hObject)
    if npc:
        if npc.GetTbldat().byJob == NPC_JOB_DOJO_MANAGER:
            if cPlayer.IsInRange(npc, DBO_DISTANCE_CHECK_TOLERANCE):
                dojo = g_pTableContainer.GetDojoTable().FindData(npc.GetTbldat().contentsTblidx)
                if dojo:
                    CNtlPacket packet(len(sGT_DOJO_DELETE_REQ))
                    res = packet.GetPacketData()
                    res.wOpCode = GT_DOJO_DELETE_REQ
                    res.charId = cPlayer.GetCharID()
                    res.dojoTblidx = dojo.tblidx
                    packet.SetPacketLen(len(sGT_DOJO_DELETE_REQ))
                    app.SendTo(app.GetChatServerSession(), packet)

                    return
                else:
                    resultcode = GAME_GUILD_DOJO_NOT_FOUND_TABLE
            else:
                resultcode = GAME_GUILD_DOJO_MANAGER_IS_TOO_FAR
        else:
            resultcode = GAME_TARGET_HAS_DIFFERENT_JOB
    else:
        resultcode = GAME_GUILD_NO_DOJO_MANAGER_NPC_FOUND

    CNtlPacket packet(len(sGU_DOJO_DELETE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_DOJO_DELETE_RES
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_DOJO_DELETE_RES))
    app.Send(GetHandle(), packet)

def RecvDojoFunctionAddReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS
    dwNeedZeni = 0

    npc = g_pObjectManager.GetNpc(req.hGuildManagerNpc)
    if npc:
        if NtlGetDistance(cPlayer.GetCurLoc(), npc.GetCurLoc()) < 20.0:
            eGuildFunction = eDBO_GUILD_FUNCTION(req.byFunction)

            pDojoTbldat = g_pTableContainer.GetDojoTable().FindData(npc.GetTbldat().contentsTblidx)

            if pDojoTbldat == None:
                resultcode = GAME_GUILD_DOJO_NOT_FOUND_TABLE
            elif cPlayer.GetGuildID() == 0:
                resultcode = GAME_GUILD_NO_GUILD_FOUND
            elif not IsDojoFunction(eGuildFunction):
                resultcode = GAME_GUILD_NON_EXISTING_GUILD_FUNCTION

            if resultcode == GAME_SUCCESS:
                dwNeedZeni = Dbo_GetGuildFunctionInfo(eGuildFunction).dwRequiredZenny

                if cPlayer.GetZeni() < dwNeedZeni:  #check zeni
                    resultcode = GAME_GUILD_NEED_MORE_ZENNY
        else:
            resultcode = GAME_GUILD_DOJO_MANAGER_IS_TOO_FAR
    else:
        resultcode = GAME_GUILD_NO_DOJO_MANAGER_NPC_FOUND

    if resultcode == GAME_SUCCESS:
        CNtlPacket cPacket(len(sGT_DOJO_FUNCTION_ADD_REQ))
        cRes = cPacket.GetPacketData()
        cRes.wOpCode = GT_DOJO_FUNCTION_ADD_REQ
        cRes.masterCharId = cPlayer.GetCharID()
        cRes.byFunction = req.byFunction
        cRes.dwZenny = dwNeedZeni
        cPacket.SetPacketLen(len(sGT_DOJO_FUNCTION_ADD_REQ))
        app.SendTo(app.GetChatServerSession(), cPacket)  #Send to chat server
    else:
        CNtlPacket packet(len(sGU_DOJO_FUNCTION_ADD_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_DOJO_FUNCTION_ADD_RES
        res.wResultCode = resultcode
        res.byFunction = req.byFunction
        packet.SetPacketLen(len(sGU_DOJO_FUNCTION_ADD_RES))
        app.Send(GetHandle(), packet)


def RecvDojoScrambleReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    resultcode = GAME_SUCCESS
    app = g_pApp

    req = pPacket.GetPacketData()

    pNpc = g_pObjectManager.GetNpc(req.hNpcHandle)

    if pNpc == None:
        resultcode = GAME_GUILD_NO_DOJO_MANAGER_NPC_FOUND

    #else if (cPlayer->IsGameMaster() == false)
    #	resultcode = GAME_FAIL;

    elif cPlayer.IsInRange(pNpc, DBO_DISTANCE_CHECK_TOLERANCE) == False:
        resultcode = GAME_GUILD_DOJO_MANAGER_IS_TOO_FAR
    elif pNpc.GetTbldat().byJob != NPC_JOB_DOJO_MANAGER:
        resultcode = GAME_GUILD_NOT_GUILD_MANAGER_NPC
    elif cPlayer.GetZeni() < DBO_DOJO_SCRAMBLE_REQUEST_FARE:
        resultcode = GAME_GUILD_DOJO_YOU_ARE_NOT_ENOUGH_ZENNY
    elif cPlayer.GetGuildID() == INVALID_GUILDID:
        resultcode = GAME_GUILD_NO_GUILD_FOUND
    else:
        pDojoTbldat = g_pTableContainer.GetDojoTable().FindData(pNpc.GetTbldat().contentsTblidx)
        if pDojoTbldat:
            pDojo = g_pDojoManager.GetDojoWithTblidx(pDojoTbldat.tblidx)
            if pDojo:
                CNtlPacket packet(len(sGT_DOJO_SCRAMBLE_REQ))
                res = packet.GetPacketData()
                res.wOpCode = GT_DOJO_SCRAMBLE_REQ
                res.charId = cPlayer.GetCharID()
                res.dojoTblidx = pDojoTbldat.tblidx
                res.dwReqZenny = DBO_DOJO_SCRAMBLE_REQUEST_FARE
                packet.SetPacketLen(len(sGT_DOJO_SCRAMBLE_REQ))
                app.SendTo(app.GetChatServerSession(), packet)

                return
            else:
                resultcode = GAME_GUILD_DOJO_NOT_FOUND
        else:
            resultcode = GAME_GUILD_DOJO_NOT_FOUND_TABLE

    CNtlPacket packet(len(sGU_DOJO_SCRAMBLE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_DOJO_SCRAMBLE_RES
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_DOJO_SCRAMBLE_RES))
    app.Send(GetHandle(), packet)


def RecvDojoScrambleResponseReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    resultcode = GAME_SUCCESS
    app = g_pApp

    req = pPacket.GetPacketData()

    if cPlayer.GetGuildID() == INVALID_GUILDID:
        resultcode = GAME_GUILD_NO_GUILD_FOUND
    elif req.bIsAccept == False and cPlayer.GetZeni() < DBO_DOJO_SCRAMBLE_REJECT_FARE:  #check if reject & has enough zeni
        resultcode = GAME_GUILD_DOJO_YOU_ARE_NOT_ENOUGH_ZENNY
    else:
        CNtlPacket packet(len(sGT_DOJO_SCRAMBLE_RESPONSE))
        res = packet.GetPacketData()
        res.wOpCode = GT_DOJO_SCRAMBLE_RESPONSE
        res.charId = cPlayer.GetCharID()
        res.bIsAccept = req.bIsAccept
        packet.SetPacketLen(len(sGT_DOJO_SCRAMBLE_RESPONSE))
        app.SendTo(app.GetChatServerSession(), packet)

        return

    CNtlPacket packet(len(sGU_DOJO_SCRAMBLE_RESPONSE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_DOJO_SCRAMBLE_RESPONSE_RES
    res.wResultCode = resultcode
    res.bIsRetry = True
    #	res->wszGuildName
    packet.SetPacketLen(len(sGU_DOJO_SCRAMBLE_RESPONSE_RES))
    app.Send(GetHandle(), packet)


def RecvDojoNpcInfoReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    npc = g_pObjectManager.GetNpc(req.hNpcHandle)
    if npc:
        if npc.GetTbldat().byJob == NPC_JOB_DOJO_MANAGER:
            if NtlGetDistance(cPlayer.GetCurLoc(), npc.GetCurLoc()) < 20.0:
                dojo = g_pTableContainer.GetDojoTable().FindData(npc.GetTbldat().contentsTblidx)
                if dojo:
                    CNtlPacket packet(len(sGT_DOJO_NPC_INFO_REQ))
                    res = packet.GetPacketData()
                    res.wOpCode = GT_DOJO_NPC_INFO_REQ
                    res.charId = cPlayer.GetCharID()
                    res.dojoTblidx = dojo.tblidx
                    packet.SetPacketLen(len(sGT_DOJO_NPC_INFO_REQ))
                    app.SendTo(app.GetChatServerSession(), packet)

                    return
                else:
                    resultcode = GAME_GUILD_DOJO_NOT_FOUND_TABLE
            else:
                resultcode = GAME_GUILD_DOJO_MANAGER_IS_TOO_FAR
        else:
            resultcode = GAME_GUILD_NOT_GUILD_MANAGER_NPC
    else:
        resultcode = GAME_GUILD_NO_DOJO_MANAGER_NPC_FOUND

    CNtlPacket packet(len(sGU_DOJO_NPC_INFO_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_DOJO_NPC_INFO_RES
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_DOJO_NPC_INFO_RES))
    app.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#	CREATE ITEM (NEW)
#--------------------------------------------------------------------------------------//
def RecvHoiPoiItemCreateReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS
    addexp = 0
    byMartialNeed = 0

    CNtlPacket packetQry(len(sGQ_HOIPOIMIX_ITEM_MAKE_REQ))
    resQry = packetQry.GetPacketData()
    resQry.wOpCode = GQ_HOIPOIMIX_ITEM_MAKE_REQ
    resQry.handle = cPlayer.GetID()
    resQry.charId = cPlayer.GetCharID()
    resQry.objHandle = req.objHandle
    resQry.recipeTblidx = req.recipeTblidx
    resQry.bIsNew = False

    pRecipeTbldat = g_pTableContainer.GetItemRecipeTable().FindData(req.recipeTblidx)
    if pRecipeTbldat and pRecipeTbldat.bValidityAble:
        if cPlayer.GetHoiPoiMixLv() >= pRecipeTbldat.byNeedMixLevel:  #check required recipe lv
            if cPlayer.GetZeni() >= pRecipeTbldat.dwNeedMixZenny:  #check zeni
                if cPlayer.GetPlayerItemContainer().CountEmptyInventory() >= 1:
                    #Get martial count
                    for b in range(0, DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM):
                        if pRecipeTbldat.asMaterial[b].materialTblidx != INVALID_TBLIDX:
                            byMartialNeed += 1
                    if req.byMaterialCount != byMartialNeed:
                        resultcode = GAME_FAIL
                        ERR_LOG(LOG_SYSTEM, "CRAFTING ERROR. PLAYER %u MISSMATCH MARTIAL COUNT. %u != %u", cPlayer.GetCharID(), req.byMaterialCount, byMartialNeed)
                        raise GotoError('GOTO_END')  # python does not do goto. we are sorry.
                    #check required martial
                    for a in range(0, DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM):
                        if pRecipeTbldat.asMaterial[a].materialTblidx != INVALID_TBLIDX:
                            if IsInvenContainer(req.aMaterialSlot[a].byPlace):
                                pItem = cPlayer.GetPlayerItemContainer().GetItem(req.aMaterialSlot[a].byPlace, req.aMaterialSlot[a].byPos)
                                if pItem == None or pItem.GetTblidx() != pRecipeTbldat.asMaterial[a].materialTblidx or pItem.GetCount() < pRecipeTbldat.asMaterial[a].byMaterialCount:
                                    resultcode = GAME_NEEDITEM_NOT_FOUND
                                    raise GotoError('GOTO_END')  # python does not do goto. we are sorry.
                                elif pItem.IsLocked():
                                    resultcode = GAME_ITEM_IS_LOCK
                                    raise GotoError('GOTO_END')  # python does not do goto. we are sorry.
                            else:
                                resultcode = GAME_FAIL
                                raise GotoError('GOTO_END')  # python does not do goto. we are sorry.

                    vecRandSlot: "list" = None

                    #get random reward
                    for a in range(0, DBO_MAX_COUNT_RECIPE_CREATE_ITEM):
                        if pRecipeTbldat.asCreateItemTblidx[a].itemTblidx == INVALID_TBLIDX:
                            continue
                        if Dbo_CheckProbability(pRecipeTbldat.asCreateItemTblidx[a].itemRate):
                            vecRandSlot.push_back(a)

                    nRandReward = 0
                    if vecRandSlot.size() > 1:
                        nRandReward = vecRandSlot[RandomRange(0, (vecRandSlot.size() - 1))]

                    pRewardItem = g_pTableContainer.GetItemTable().FindData(pRecipeTbldat.asCreateItemTblidx[nRandReward].itemTblidx)
                    if pRewardItem:
                        if cPlayer.GetLevel() >= pRewardItem.byNeed_Min_Level:
                            #check if same tblidx already exist && can stack
                            if pRewardItem.byMax_Stack > 1:
                                itemcheck = cPlayer.GetPlayerItemContainer().CheckStackItem(pRewardItem.tblidx, 1, pRewardItem.byMax_Stack, GetDefaultRestrictState(pRewardItem.byRestrictType, pRewardItem.byItem_Type, True))
                                if itemcheck:
                                    itemcheck.SetCount(itemcheck.GetCount() + 1, True, False)
                                    memcpy(resQry.sCreateData, itemcheck.GetItemData(), len(sITEM_DATA))

                                    raise GotoError('CREATEITEM_SUCCESS')  # python does not do goto. we are sorry.

                            std.pair<BYTE, BYTE> inv = cPlayer.GetPlayerItemContainer().GetEmptyInventory()

                            cPlayer.GetPlayerItemContainer().AddReservedInventory(inv.first, inv.second)

                            resQry.sCreateData.Init()
                            resQry.sCreateData.itemNo = pRewardItem.tblidx
                            resQry.sCreateData.charId = cPlayer.GetCharID()
                            resQry.sCreateData.byPlace = inv.first
                            resQry.sCreateData.byPosition = inv.second
                            resQry.sCreateData.byStackcount = 1
                            resQry.sCreateData.byRank = pRewardItem.byRank
                            resQry.sCreateData.byCurrentDurability = pRewardItem.byDurability
                            resQry.sCreateData.bNeedToIdentify = False
                            resQry.sCreateData.byGrade = ITEM_GRADE_LEVEL_0
                            resQry.sCreateData.byBattleAttribute = pRewardItem.byBattle_Attribute
                            resQry.sCreateData.byRestrictState = GetDefaultRestrictState(pRewardItem.byRestrictType, pRewardItem.byItem_Type, True)
                            resQry.sCreateData.byDurationType = pRewardItem.byDurationType

                            if pRewardItem.bIsCanHaveOption and pRewardItem.Item_Option_Tblidx != INVALID_TBLIDX:
                                resQry.sCreateData.sOptionSet.aOptionTblidx[0] = pRewardItem.Item_Option_Tblidx

                            if pRewardItem.Item_Option_Tblidx == INVALID_TBLIDX:
                                CItem.ChangeOption(INVALID_WORD, pRewardItem, pRewardItem.byRank, resQry.sCreateData.sOptionSet)

                            resQry.bIsNew = True
                        else:
                            resultcode = GAME_ITEM_NEED_MORE_LEVEL
                            raise GotoError('GOTO_END')  # python does not do goto. we are sorry.
                    else:
                        ERR_LOG(LOG_GENERAL, "ERROR HOIPOI ITEM REWARD %u DOES NOT EXIST \n")
                        resultcode = GAME_ITEM_NOT_FOUND
                        raise GotoError('GOTO_END')  # python does not do goto. we are sorry.

                    CREATEITEM_SUCCESS:
                        pass  # TODO(snake): port the rest of this

                    for c in range(0, byMartialNeed):
                        neededitem = cPlayer.GetPlayerItemContainer().GetItem(req.aMaterialSlot[c].byPlace, req.aMaterialSlot[c].byPos)  #get item
                        if neededitem:
                            resQry.asData[c].byPlace = neededitem.GetPlace()
                            resQry.asData[c].byPos = neededitem.GetPos()
                            resQry.asData[c].byStack = UnsignedSafeDecrease<BYTE>(neededitem.GetCount(), pRecipeTbldat.asMaterial[c].byMaterialCount)
                            resQry.asData[c].nItemID = neededitem.GetItemID()

                            if neededitem.GetTblidx() == pRecipeTbldat.asMaterial[c].materialTblidx and neededitem.GetCount() >= pRecipeTbldat.asMaterial[c].byMaterialCount:  #check tblidx and count
                                neededitem.SetCount(neededitem.GetCount() - pRecipeTbldat.asMaterial[c].byMaterialCount, False, False)  #remove count
                        else:
                            ERR_LOG(LOG_USER, "Error: Player %u dont have all martial item. Hacker", cPlayer.GetCharID())
                            resultcode = GAME_FAIL
                            raise GotoError('GOTO_END')  # python does not do goto. we are sorry.

                    if cPlayer.GetLevel() >= cPlayer.GetHoiPoiMixLv():
                        resQry.dwExpGained = Dbo_GetHoipoiMixEXP(True, cPlayer.GetHoiPoiMixLv(), pRecipeTbldat.byNeedMixLevel)

                        cPlayer.SetHoiPoiMixExpAndLevel(resQry.dwExpGained)
                    else:
                        resQry.dwExpGained = 0

                    cPlayer.UpdateZeni(ZENNY_CHANGE_TYPE_ITEM_MIX_MAKE, pRecipeTbldat.dwNeedMixZenny, False, False)

                    resQry.byCount = byMartialNeed
                    resQry.dwMixExp = cPlayer.GetHoiPoiMixExp()
                    resQry.byMixLevel = cPlayer.GetHoiPoiMixLv()
                    resQry.dwSpendZenny = pRecipeTbldat.dwNeedMixZenny
                else:
                    resultcode = GAME_ITEM_HOIPOI_CANNOT_MAKE_INVEN_FULL
            else:
                resultcode = GAME_ITEM_RECIPE_CANNOT_SET_YOU_NEED_MORE_ZENNY
        else:
            resultcode = GAME_ITEM_RECIPE_LEVEL_MISMATCHED
    else:
        resultcode = GAME_FAIL

    GOTO_END:
        pass  # TODO(snake): port the rest of this

    if resultcode == GAME_SUCCESS:
        packetQry.SetPacketLen(len(sGQ_HOIPOIMIX_ITEM_MAKE_REQ))
        app.SendTo(app.GetQueryServerSession(), packetQry)
    else:
        CNtlPacket packet(len(sGU_HOIPOIMIX_ITEM_CREATE_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_HOIPOIMIX_ITEM_CREATE_RES
        res.objHandle = req.objHandle
        res.recipeTblidx = req.recipeTblidx
        res.wResultCode = resultcode
        packet.SetPacketLen(len(sGU_HOIPOIMIX_ITEM_CREATE_RES))
        app.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		START TRADE REQUEST
#--------------------------------------------------------------------------------------//
def RecvTradeStartReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    app = g_pApp
    resultcode = GAME_SUCCESS

    #start if target found
    target = g_pObjectManager.GetPC(req.hTarget)
    if target and target.GetCharID() != cPlayer.GetCharID():
        if app.GetGsChannel() == DOJO_CHANNEL_INDEX:
            resultcode = GAME_FAIL
        elif not target.IsPC() or target.GetCharStateID() != CHARSTATE_STANDING or cPlayer.GetCharStateID() != CHARSTATE_STANDING:  #Check if target is pc
            resultcode = GAME_TRADE_TARGET_WRONG_STATE
        elif cPlayer.IsInRange(target, DBO_TRADE_REQUEST_RANGE) == False:
            resultcode = GAME_TARGET_TOO_FAR
        elif cPlayer.GetTrade() or target.GetTrade():  #check if already trading
            resultcode = GAME_TRADE_ALREADY_USE
        elif cPlayer.GetPlayerItemContainer().CountBags() == 0 or target.GetPlayerItemContainer().CountBags() == 0:  #check if has bagslot
            resultcode = GAME_CANNOT_TRADE_NO_BAGSLOT
        elif cPlayer.GetID() == target.GetID():  #dont allow trading himself
            resultcode = GAME_FAIL
        elif cPlayer.IsPvpZone() or target.IsPvpZone():  #dont allow trading while someone in pvp platform
            resultcode = GAME_FAIL
        elif cPlayer.GetFreeBattleTarget() != INVALID_CHARACTERID or target.GetFreeBattleTarget() != INVALID_CHARACTERID:
            resultcode = GAME_FAIL
        elif cPlayer.GetFacingHandle() != INVALID_HOBJECT or target.GetFacingHandle() != INVALID_HOBJECT:
            resultcode = GAME_FAIL

    else:
        resultcode = GAME_TARGET_NOT_FOUND


    if resultcode == GAME_SUCCESS:
        g_pTradeManager.StartTrade(cPlayer, target)
    else:
        CNtlPacket packet(len(sGU_TRADE_START_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_TRADE_START_RES
        res.handle = cPlayer.GetID()
        res.wResultCode = resultcode
        packet.SetPacketLen(len(sGU_TRADE_START_RES))
        g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		CANCEL OR ACCEPT TRADE REQUEST
#--------------------------------------------------------------------------------------//
def RecvTradeOkRes(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    trade = cPlayer.GetTrade()
    requestor = g_pObjectManager.GetPC(req.handle)

    if requestor and trade and trade.GetTradeState() == eTRADE_STATE_WAIT_FOR_ACCEPT:
        if trade.GetCompany() == requestor.GetTrade() and requestor.GetCharID() != cPlayer.GetCharID():
            if req.byOK == 1:  # else req->byOK == 1 == accepted
                ERR_LOG(LOG_GENERAL, "Player %u accepted the trade request from Player %u", cPlayer.GetCharID(), requestor.GetCharID())
                trade.SetState(eTRADE_STATE_TRADING)
                trade.GetCompany().SetState(eTRADE_STATE_TRADING)

                byEmpty = cPlayer.GetPlayerItemContainer().CountEmptyInventory()
                byReqEmpty = requestor.GetPlayerItemContainer().CountEmptyInventory()

                trade.SetOtherFreeSlotCount(byEmpty)

                trade.GetCompany().SetOtherFreeSlotCount(byReqEmpty)

                ### SEND TO PLAYER
                CNtlPacket packet(len(sGU_TRADE_START_RES))
                res = packet.GetPacketData()
                res.wOpCode = GU_TRADE_START_RES
                res.wResultCode = GAME_SUCCESS
                res.byEmptyInven = byReqEmpty
                res.hTarget = requestor.GetID()
                res.handle = cPlayer.GetID()
                packet.SetPacketLen(len(sGU_TRADE_START_RES))
                app.Send(GetHandle(), packet)
                ### SEND TO PLAYER END

                ### SEND TO REQUESTOR
                CNtlPacket packet4(len(sGU_TRADE_START_RES))
                res4 = packet4.GetPacketData()
                res4.wOpCode = GU_TRADE_START_RES
                res4.wResultCode = GAME_SUCCESS
                res4.byEmptyInven = byEmpty
                res4.hTarget = cPlayer.GetID()
                res4.handle = requestor.GetID()
                packet4.SetPacketLen(len(sGU_TRADE_START_RES))
                app.Send(requestor.GetClientSessionID(), packet4)
                ### SEND TO REQUESTOR END
            else:
                CNtlPacket packet(len(sGU_TRADE_DENY_RES))
                res = packet.GetPacketData()
                res.wOpCode = GU_TRADE_DENY_RES
                res.wResultCode = GAME_TRADE_DENY_USE
                res.bIsDeny = True
                packet.SetPacketLen(len(sGU_TRADE_DENY_RES))
                app.Send(requestor.GetClientSessionID(), packet)

                #delete trade
                if trade.GetTradeState() == eTRADE_STATE_WAIT_FOR_ACCEPT:
                    g_pTradeManager.DestroyTrade(cPlayer.GetTrade())
                    g_pTradeManager.DestroyTrade(requestor.GetTrade())
    else:  #requestor not anymore online so send error
        CNtlPacket packet(len(sGU_TRADE_START_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_TRADE_START_RES
        res.wResultCode = GAME_TRADE_TARGET_WRONG_STATE
        res.handle = cPlayer.GetID()
        res.hTarget = req.handle
        packet.SetPacketLen(len(sGU_TRADE_START_RES))
        app.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		ADD ITEM INTO EXCHANGE WINDOW
#--------------------------------------------------------------------------------------//
def RecvTradeAddReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    CNtlPacket packet(len(sGU_TRADE_ADD_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_TRADE_ADD_RES
    res.byCount = req.byCount
    res.hItem = req.hItem

    trade = cPlayer.GetTrade()
    if trade:
        partner = g_pObjectManager.GetPC(req.hTarget)
        if partner and partner.GetCharID() != cPlayer.GetCharID():  #check if requestor/target still online
            if trade.GetCompany() == partner.GetTrade():
                if trade.IsReady() == False and partner.GetTrade().IsReady() == False and trade.GetTradeState() == eTRADE_STATE_TRADING and partner.GetTrade().GetTradeState() == eTRADE_STATE_TRADING:
                    pItem = cPlayer.GetPlayerItemContainer().GetItem(req.hItem)
                    if pItem and pItem.CanTrade() and IsInvenContainer(pItem.GetPlace()):
                        if (pItem.GetCount() >= req.byCount and pItem.GetCount() > 0 and req.byCount > 0) and (pItem.GetTbldat().byMax_Stack >= req.byCount):
                            if trade.GetItemCount() < partner.GetTrade().GetOtherFreeSlotCount():
                                trade.AddItem(pItem, req.byCount)
                                pItem.SetTrading(True)
                                #send to partner
                                CNtlPacket packet2(len(sGU_TRADE_ADD_NFY))
                                res2 = packet2.GetPacketData()
                                res2.wOpCode = GU_TRADE_ADD_NFY
                                res2.byCount = req.byCount
                                res2.hItem = req.hItem
                                memcpy(res2.sItem, pItem.GetItemData(), len(sITEM_DATA))
                                packet2.SetPacketLen(len(sGU_TRADE_ADD_NFY))
                                app.Send(partner.GetClientSessionID(), packet2)
                            else:
                                resultcode = GAME_FAIL
                        else:
                            resultcode = GAME_ITEM_STACK_FAIL
                    else:
                        resultcode = GAME_TRADE_ITEM_INVALID
                else:
                    resultcode = GAME_FAIL
            else:
                resultcode = GAME_FAIL
        else:
            resultcode = GAME_TARGET_NOT_FOUND
    else:
        resultcode = GAME_TRADE_ALREADY_CLOSE

    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_TRADE_ADD_RES))
    app.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		DELETE ITEM FROM EXCHANGE WINDOW
#--------------------------------------------------------------------------------------//
def RecvTradeDelReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    CNtlPacket packet(len(sGU_TRADE_DEL_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_TRADE_DEL_RES
    res.hItem = req.hItem

    trade = cPlayer.GetTrade()
    if trade:
        partner = g_pObjectManager.GetPC(req.hTarget)
        if partner and partner.GetCharID() != cPlayer.GetCharID():  #check if requestor/target still online
            if trade.GetCompany() == partner.GetTrade():
                if trade.IsReady() == False and partner.GetTrade().IsReady() == False and trade.GetTradeState() == eTRADE_STATE_TRADING and partner.GetTrade().GetTradeState() == eTRADE_STATE_TRADING:
                    if trade.FindItem(req.hItem):
                        trade.DelItem(req.hItem)  #here we set item trading false and delete the trade item

                        #send to partner
                        CNtlPacket packet2(len(sGU_TRADE_DEL_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_TRADE_DEL_NFY
                        res2.hItem = req.hItem
                        packet2.SetPacketLen(len(sGU_TRADE_DEL_NFY))
                        app.Send(partner.GetClientSessionID(), packet2)
                    else:
                        resultcode = GAME_TRADE_ITEM_INVALID
                else:
                    resultcode = GAME_FAIL
            else:
                resultcode = GAME_FAIL
    else:
        resultcode = GAME_TRADE_ALREADY_CLOSE

    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_TRADE_DEL_RES))
    app.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		UPDATE ITEM
#--------------------------------------------------------------------------------------//
def RecvTradeModifyReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    CNtlPacket packet(len(sGU_TRADE_MODIFY_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_TRADE_MODIFY_RES
    res.hItem = req.hItem
    res.byCount = req.byCount
    res.hTarget = req.hTarget

    trade = cPlayer.GetTrade()
    if trade:
        partner = g_pObjectManager.GetPC(req.hTarget)
        if partner and partner.GetCharID() != cPlayer.GetCharID():  #check if requestor/target still online
            if trade.GetCompany() == partner.GetTrade():
                if trade.IsReady() == False and partner.GetTrade().IsReady() == False and trade.GetTradeState() == eTRADE_STATE_TRADING and partner.GetTrade().GetTradeState() == eTRADE_STATE_TRADING:
                    if trade.FindItem(req.hItem):
                        realitem = cPlayer.GetPlayerItemContainer().GetItem(req.hItem)
                        if realitem and IsInvenContainer(realitem.GetPlace()):
                            if (realitem.GetCount() >= req.byCount and realitem.GetCount() > 0 and req.byCount > 0) and (realitem.GetTbldat().byMax_Stack >= req.byCount):
                                trade.ModifyItem(req.hItem, req.byCount)

                                #send to partner
                                CNtlPacket packet2(len(sGU_TRADE_MODIFY_NFY))
                                res2 = packet2.GetPacketData()
                                res2.wOpCode = GU_TRADE_MODIFY_NFY
                                res2.hItem = req.hItem
                                res2.byCount = req.byCount
                                res2.hTarget = cPlayer.GetID()
                                packet2.SetPacketLen(len(sGU_TRADE_MODIFY_NFY))
                                app.Send(partner.GetClientSessionID(), packet2)
                            else:
                                resultcode = GAME_ITEM_STACK_FAIL
                        else:
                            resultcode = GAME_TRADE_ITEM_INVALID
                    else:
                        resultcode = GAME_TRADE_ITEM_INVALID
                else:
                    resultcode = GAME_FAIL
            else:
                resultcode = GAME_FAIL
    else:
        resultcode = GAME_TRADE_ALREADY_CLOSE

    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_TRADE_MODIFY_RES))
    app.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		UPDATE ZENNY
#--------------------------------------------------------------------------------------//
def RecvTradeZeniUpdateReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    CNtlPacket packet(len(sGU_TRADE_ZENNY_UPDATE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_TRADE_ZENNY_UPDATE_RES
    res.dwZenny = req.dwZenny
    res.hTarget = req.hTarget

    trade = cPlayer.GetTrade()
    if trade:
        partner = g_pObjectManager.GetPC(req.hTarget)
        if partner and partner.GetCharID() != cPlayer.GetCharID():  #check if requestor/target still online
            if trade.GetCompany() == partner.GetTrade():
                if trade.IsReady() == False and partner.GetTrade().IsReady() == False and trade.GetTradeState() == eTRADE_STATE_TRADING and partner.GetTrade().GetTradeState() == eTRADE_STATE_TRADING:
                    if cPlayer.GetZeni() >= req.dwZenny:
                        if partner.CanReceiveZeni(req.dwZenny):  # check if partner can receive that much zeni
                            dwZeniCache = trade.GetZeni()
                            trade.UpdateZeni(req.dwZenny)

                            if trade.GetZeni() <= cPlayer.GetZeni() and trade.GetZeni() <= NTL_MAX_USE_ZENI:  #hack check
                                #send to partner
                                CNtlPacket packet2(len(sGU_TRADE_ZENNY_UPDATE_NFY))
                                res2 = packet2.GetPacketData()
                                res2.wOpCode = GU_TRADE_ZENNY_UPDATE_NFY
                                res2.dwZenny = req.dwZenny
                                res2.hTarget = cPlayer.GetID()
                                packet2.SetPacketLen(len(sGU_TRADE_ZENNY_UPDATE_NFY))
                                app.Send(partner.GetClientSessionID(), packet2)
                            else:
                                trade.UpdateZeni(dwZeniCache)
                                resultcode = GAME_ZENNY_NOT_ENOUGH
                        else:
                            resultcode = GAME_ZENNY_OVER
                    else:
                        resultcode = GAME_ZENNY_NOT_ENOUGH
                else:
                    resultcode = GAME_FAIL
            else:
                resultcode = GAME_FAIL
    else:
        resultcode = GAME_TRADE_ALREADY_CLOSE

    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_TRADE_ZENNY_UPDATE_RES))
    app.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		CANCEL TRADE
#--------------------------------------------------------------------------------------//
def RecvTradeCancelReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    if cPlayer.GetTrade() and cPlayer.GetTrade().GetTradeState() == eTRADE_STATE_TRADING:
        CNtlPacket packet(len(sGU_TRADE_CANCEL_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_TRADE_CANCEL_RES
        res.wResultCode = GAME_SUCCESS
        res.hTarget = req.hTarget
        packet.SetPacketLen(len(sGU_TRADE_CANCEL_RES))
        app.Send(GetHandle(), packet)

        partner = cPlayer.GetTrade().GetCompany().GetOwner()
        if partner and partner.GetCharID() != cPlayer.GetCharID():
            CNtlPacket packet2(len(sGU_TRADE_CANCEL_NFY))
            res2 = packet2.GetPacketData()
            res2.wOpCode = GU_TRADE_CANCEL_NFY
            res2.wResultCode = GAME_SUCCESS
            res2.hTarget = cPlayer.GetID()
            packet2.SetPacketLen(len(sGU_TRADE_CANCEL_NFY))
            app.Send(partner.GetClientSessionID(), packet2)

            g_pTradeManager.DestroyTrade(partner.GetTrade())

        g_pTradeManager.DestroyTrade(cPlayer.GetTrade())

#--------------------------------------------------------------------------------------//
#		END TRADE
#--------------------------------------------------------------------------------------//
def RecvTradeEndReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    if cPlayer.GetID() == req.hTarget:  #hacker check
        CNtlPacket packet(len(sGU_TRADE_END_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_TRADE_END_RES
        res.wResultCode = GAME_FAIL
        res.hTarget = req.hTarget
        res.bIsSet = req.bIsSet
        packet.SetPacketLen(len(sGU_TRADE_END_RES))
        g_pApp.Send(GetHandle(), packet)
    elif cPlayer.GetTrade() and cPlayer.GetTrade().GetTradeState() == eTRADE_STATE_TRADING:
        company = cPlayer.GetTrade().GetCompany()

        if cPlayer.GetTrade().IsBlocked() or company.IsBlocked():
            CNtlPacket packet(len(sGU_TRADE_END_RES))
            res = packet.GetPacketData()
            res.wOpCode = GU_TRADE_END_RES
            res.wResultCode = GAME_TRADE_WRONG_STATE
            res.hTarget = req.hTarget
            res.bIsSet = cPlayer.GetTrade().IsReady()
            packet.SetPacketLen(len(sGU_TRADE_END_RES))
            g_pApp.Send(GetHandle(), packet)

            return

        cPlayer.GetTrade().SetReady(req.bIsSet)

        if company == None:
            pass  # TODO(snake): port the rest of this

        elif company.GetOwner().GetID() == cPlayer.GetID():  #hack check
            CNtlPacket packet(len(sGU_TRADE_END_RES))
            res = packet.GetPacketData()
            res.wOpCode = GU_TRADE_END_RES
            res.wResultCode = GAME_FAIL
            res.hTarget = req.hTarget
            res.bIsSet = req.bIsSet
            packet.SetPacketLen(len(sGU_TRADE_END_RES))
            g_pApp.Send(GetHandle(), packet)
        elif cPlayer.GetTrade().IsReady() and company.IsReady():
            if company.GetTradeState() == eTRADE_STATE_TRADING:
                CNtlPacket packet(len(sGU_TRADE_END_RES))
                res = packet.GetPacketData()
                res.wOpCode = GU_TRADE_END_RES
                res.wResultCode = GAME_SUCCESS
                res.hTarget = req.hTarget
                res.bIsSet = req.bIsSet
                packet.SetPacketLen(len(sGU_TRADE_END_RES))
                g_pApp.Send(GetHandle(), packet)

                if not g_pTradeManager.FinishTrade(cPlayer.GetTrade()):
                    cPlayer.GetTrade().SetReady(False)
            else:
                ERR_LOG(LOG_USER, "<TRADE>Player: %u trade state is not trading", company.GetOwner().GetCharID())

                CNtlPacket packet(len(sGU_TRADE_END_RES))
                res = packet.GetPacketData()
                res.wOpCode = GU_TRADE_END_RES
                res.wResultCode = GAME_FAIL
                res.hTarget = req.hTarget
                res.bIsSet = req.bIsSet
                packet.SetPacketLen(len(sGU_TRADE_END_RES))
                g_pApp.Send(GetHandle(), packet)
        else:
            pPartner = company.GetOwner()

            CNtlPacket packet(len(sGU_TRADE_END_RES))
            res = packet.GetPacketData()
            res.wOpCode = GU_TRADE_END_RES
            res.wResultCode = GAME_SUCCESS
            res.hTarget = req.hTarget
            res.bIsSet = req.bIsSet
            packet.SetPacketLen(len(sGU_TRADE_END_RES))
            g_pApp.Send(GetHandle(), packet)

            if pPartner and pPartner.IsInitialized():
                CNtlPacket packet2(len(sGU_TRADE_END_NFY))
                res2 = packet2.GetPacketData()
                res2.wOpCode = GU_TRADE_END_NFY
                res2.wResultCode = GAME_SUCCESS
                res2.hTarget = cPlayer.GetID()
                res2.bIsSet = req.bIsSet
                packet2.SetPacketLen(len(sGU_TRADE_END_NFY))
                g_pApp.Send(pPartner.GetClientSessionID(), packet2)
    else:
        CNtlPacket packet(len(sGU_TRADE_END_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_TRADE_END_RES
        res.wResultCode = GAME_TRADE_ALREADY_CLOSE
        res.hTarget = req.hTarget
        res.bIsSet = req.bIsSet
        packet.SetPacketLen(len(sGU_TRADE_END_RES))
        g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		DENY TRADE
#--------------------------------------------------------------------------------------//
def RecvTradeDenyReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()






#--------------------------------------------------------------------------------------//
#		WHOLE QUEST FUNCTIONS
#--------------------------------------------------------------------------------------//
def RecvTsConfirmReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    resultcode = RESULT_SUCCESS
    req = pPacket.GetPacketData()

    if cPlayer.IsGameMaster():
        NTL_PRINT(PRINT_APP, "Player %u process quest %u req->tcCurId %u, req->tcNextId %u, byTsType %u", cPlayer.GetCharID(), req.tId, req.tcCurId, req.tcNextId, req.byTsType)
        print("req->byEventType %d, req->byTsType %d, req->dwEventData %d, req->dwParam %d %d %d %d, \n", req.byEventType, req.byTsType, req.dwEventData, req.adwParam[0], req.adwParam[1], req.adwParam[2], req.adwParam[3])

    nextId = req.tcNextId

    match req.byTsType:
        case TS_TYPE_QUEST_CS:
            pTrig = g_pTriggerManager.FindQuestFromTS(req.tId)
            if pTrig:
                pCurCont = None

                pQuest = None
                qinfo = None

                pQuest = cPlayer.GetQuests().GetQuestProgress(req.tId)
                if pQuest:
                    qinfo = pQuest.GetProgressInfo()
                    pCurCont = pTrig.GetGroup(qinfo.uData.sQInfoV0.tgExcCGroup).GetChildCont(qinfo.uData.sQInfoV0.sMainTSP.tcCurId)
                else:
                    pCurCont = pTrig.GetGroup(NTL_TS_MAIN_GROUP_ID).GetChildCont(START_CONTAINER_ID)

                if pCurCont:
                    #printf("pCurCont->GetEntityType(): %s \n", pCurCont->GetClassName());
                    match pCurCont.GetEntityType():
                        case DBO_CONT_TYPE_ID_CONT_GCOND:
                            pCond = pCurCont
                            if qinfo:
                                if qinfo.uData.sQInfoV0.sMainTSP.tcCurId == pCond.GetID():
                                    qinfo.uData.sQInfoV0.sMainTSP.tcPreId = pCond.GetID()
                                    qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pCond.GetYesLinkID()

                                    if req.tcNextId == pCond.GetYesLinkID():
                                        for i in range(0, pCurCont.GetNumOfChildEntity()):
                                            resultcode = cPlayer.GetQuests().ProgressTsEntity(pCond.GetChildEntity(i), req.tId, pQuest)
                                            if resultcode != RESULT_SUCCESS:
                                                nextId = pCond.GetNoLinkID()
                                                qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pCond.GetNoLinkID()
                                                break
                                    elif req.tcNextId == pCond.GetNoLinkID():
                                        qinfo.uData.sQInfoV0.sMainTSP.tcCurId = req.tcNextId
                                    else:
                                        nextId = pCond.GetNoLinkID()
                                        qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pCond.GetNoLinkID()
                                        resultcode = GAME_TS_ERROR_SYSTEM
                                else:
                                    nextId = pCond.GetNoLinkID()
                                    qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pCond.GetNoLinkID()
                                    resultcode = GAME_TS_ERROR_SYSTEM
                            else:
                                nextId = pCond.GetNoLinkID()
                                resultcode = GAME_TS_ERROR_SYSTEM
                        break
                        case DBO_CONT_TYPE_ID_CONT_START:
                            pStartCont = pCurCont
                            if qinfo == None:
                                if cPlayer.GetQuests().HasBeenClearQuest(req.tId) == False or pTrig.IsRepeatQuest():
                                    if cPlayer.GetQuests().CheckQuestCounter(req.tId):
                                        if req.tcNextId == pStartCont.GetYesLinkID():
                                            nextId = pStartCont.GetYesLinkID()

                                            for i in range(0, pStartCont.GetNumOfChildEntity()):
                                                resultcode = cPlayer.GetQuests().ProgressTsEntity(pStartCont.GetChildEntity(i), req.tId, pQuest)
                                                if resultcode != RESULT_SUCCESS:
                                                    nextId = pStartCont.GetNoLinkID()
                                                    break
                                        elif req.tcNextId == pStartCont.GetNoLinkID():
                                            nextId = pStartCont.GetNoLinkID()
                                        else:
                                            nextId = pStartCont.GetNoLinkID()
                                            resultcode = GAME_TS_ERROR_SYSTEM
                                    else:
                                        nextId = pStartCont.GetNoLinkID()
                                        resultcode = GAME_QUEST_COUNT_OVER
                                else:
                                    nextId = pStartCont.GetNoLinkID()
                                    resultcode = GAME_QUEST_ALREADY_EXIST

                                qinfo = cPlayer.GetQuests().StartQuest(req.tId, nextId).GetProgressInfo()  #Start quest even when condition fail
                            else:
                                nextId = pStartCont.GetNoLinkID()
                                resultcode = GAME_TS_ERROR_SYSTEM
                        break
                        case DBO_CONT_TYPE_ID_CONT_GACT:
                            pAct = pCurCont
                            if qinfo:
                                if qinfo.uData.sQInfoV0.sMainTSP.tcCurId == pAct.GetID():
                                    qinfo.uData.sQInfoV0.sMainTSP.tcPreId = pAct.GetID()
                                    qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pAct.GetNextLinkID()

                                    if req.tcNextId == pAct.GetNextLinkID():
                                        for i in range(0, pCurCont.GetNumOfChildEntity()):
                                            resultcode = cPlayer.GetQuests().ProgressTsEntity(pAct.GetChildEntity(i), req.tId, pQuest)
                                            if resultcode != RESULT_SUCCESS:
                                                qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pAct.GetID()
                                                nextId = pAct.GetID()
                                                break
                                    elif req.tcNextId == pAct.GetErrorLinkID():
                                        qinfo.uData.sQInfoV0.sMainTSP.tcCurId = req.tcNextId
                                    else:
                                        nextId = pAct.GetErrorLinkID()
                                        qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pAct.GetErrorLinkID()
                                        resultcode = GAME_TS_ERROR_SYSTEM
                                else:
                                    nextId = pAct.GetErrorLinkID()
                                    qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pAct.GetErrorLinkID()
                                    resultcode = GAME_TS_ERROR_SYSTEM
                            else:
                                nextId = pAct.GetErrorLinkID()
                                resultcode = GAME_TS_ERROR_SYSTEM
                        break
                        case DBO_CONT_TYPE_ID_CONT_REWARD:
                            pReward = pCurCont
                            if qinfo:
                                if qinfo.uData.sQInfoV0.sMainTSP.tcCurId == pReward.GetID():
                                    qinfo.uData.sQInfoV0.sMainTSP.tcPreId = pReward.GetID()
                                    qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pReward.GetNextLinkID()

                                    if req.tcNextId == pReward.GetNextLinkID():
                                        for i in range(0, pCurCont.GetNumOfChildEntity()):
                                            resultcode = cPlayer.GetQuests().ProgressTsEntity(pReward.GetChildEntity(i), req.tId, pQuest)
                                            if resultcode != RESULT_SUCCESS:
                                                qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pReward.GetID()  #dont set error id.. Set current id so we can try and repeat
                                                nextId = pReward.GetID()
                                                break

                                        if resultcode == RESULT_SUCCESS:
                                            if pReward.GetRewardContType() == eREWARD_CONTAINER_TYPE_QUEST:
                                                if pReward.IsUseTable():
                                                    basereward = g_pTableContainer.GetQuestRewardTable().FindData(pReward.GetRewardTableIndex())
                                                    if basereward:
                                                        rewardcount = 0
                                                        selrwdtbl = g_pTableContainer.GetQuestRewardSelectTable()

                                                        #Count reward items
                                                        for cnt in range(0, QUEST_REWARD_DEF_MAX_CNT):
                                                            if basereward.arsDefRwd[cnt].dwRewardIdx != INVALID_TBLIDX and basereward.arsDefRwd[cnt].byRewardType == eREWARD_TYPE_NORMAL_ITEM:
                                                                rewardcount += 1
                                                        for cnt in range(0, QUEST_REWARD_SEL_MAX_CNT):
                                                            if basereward.arsSelRwd[cnt].dwRewardIdx != INVALID_TBLIDX and basereward.arsSelRwd[cnt].byRewardType == eREWARD_TYPE_NORMAL_ITEM:
                                                                rewardcount += 1
                                                                break  #break because only add 1 sel reward to count

                                                        if cPlayer.GetPlayerItemContainer().CountEmptyInventory() >= rewardcount:
                                                            #DEFINED REWARD
                                                            for rew in range(0, QUEST_REWARD_DEF_MAX_CNT):
                                                                match basereward.arsDefRwd[rew].byRewardType:
                                                                    case eREWARD_TYPE_NORMAL_ITEM:
                                                                        if not g_pItemManager.CreateQuestRewardItem(cPlayer, basereward.arsDefRwd[rew].dwRewardIdx, basereward.arsDefRwd[rew].dwRewardVal):
                                                                            resultcode = GAME_TS_WARNING_REWARD_FAIL
                                                                            qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pReward.GetID()
                                                                            nextId = pReward.GetID()
                                                                            break
                                                                    break
                                                                    case eREWARD_TYPE_EXP:
                                                                        if cPlayer.IsReceiveExpDisabled() == False:
                                                                            dwExp = basereward.arsDefRwd[rew].dwRewardVal + (basereward.arsDefRwd[rew].dwRewardVal * app.GetQuestExpRate() / 100)
                                                                            cPlayer.UpdateExp(dwExp, False)
                                                                    break
                                                                    case eREWARD_TYPE_SKILL:
                                                                        wTemp: "WORD" = None
                                                                        pSkillTbldat = g_pTableContainer.GetSkillTable().FindData(basereward.arsDefRwd[rew].dwRewardIdx)
                                                                        if pSkillTbldat:
                                                                            if pSkillTbldat.bySkill_Class == NTL_SKILL_CLASS_HTB:
                                                                                cPlayer.GetHtbSkillManager().LearnHtbSkill(pSkillTbldat.tblidx, wTemp)
                                                                            else:
                                                                                cPlayer.GetSkillManager().LearnSkill(pSkillTbldat.tblidx, wTemp, False)

                                                                                if pSkillTbldat.byPC_Class_Change != INVALID_BYTE and cPlayer.GetClass() >= PC_CLASS_1_FIRST and cPlayer.GetClass() <= PC_CLASS_1_LAST:
                                                                                    if cPlayer.GetClass() != pSkillTbldat.byPC_Class_Change:
                                                                                        cPlayer.UpdateClass(pSkillTbldat.byPC_Class_Change)
                                                                    break
                                                                    case eREWARD_TYPE_ZENY:
                                                                        dwZeni = basereward.arsDefRwd[rew].dwRewardVal + (basereward.arsDefRwd[rew].dwRewardVal * app.GetQuestMoneyRate() / 100)
                                                                        if cPlayer.CanReceiveZeni(dwZeni):
                                                                            cPlayer.UpdateZeni(ZENNY_CHANGE_TYPE_REWARD, dwZeni, True, True)

                                                                            ERR_LOG(LOG_USER, "Player: %u receive %u zeni from quest %u", cPlayer.GetCharID(), dwZeni, req.tId)
                                                                        else:
                                                                            ERR_LOG(LOG_USER, "Player %u could not receive zeni %u. Player Zeni %u", cPlayer.GetCharID(), basereward.arsDefRwd[rew].dwRewardVal, cPlayer.GetZeni())
                                                                    break

                                                                    case eREWARD_TYPE_USE_SELECT_REWARD_TABLE:
                                                                        selrwdtblData = selrwdtbl.FindData(basereward.arsDefRwd[rew].dwRewardIdx)
                                                                        if selrwdtblData:
                                                                            for rewsel in range(0, DBO_MAX_COUNT_OF_QUEST_REWARD_SELECT):
                                                                                if selrwdtblData.aRewardSet[rewsel].byRewardType == eREWARD_TYPE_NORMAL_ITEM:
                                                                                    pItemRewardSlTbldat = g_pTableContainer.GetItemTable().FindData(selrwdtblData.aRewardSet[rewsel].dwRewardIdx)
                                                                                    if pItemRewardSlTbldat:

                                                                                        if Dbo_CheckClass(cPlayer.GetClass(), pItemRewardSlTbldat.dwNeed_Class_Bit_Flag) == True:  #check class
                                                                                            if cPlayer.GetPlayerItemContainer().CountEmptyInventory() >= 1:
                                                                                                if not g_pItemManager.CreateQuestRewardItem(cPlayer, selrwdtblData.aRewardSet[rewsel].dwRewardIdx, selrwdtblData.aRewardSet[rewsel].dwRewardVal):
                                                                                                    resultcode = GAME_TS_WARNING_REWARD_FAIL
                                                                                                    qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pReward.GetID()
                                                                                                    nextId = pReward.GetID()
                                                                                                    break
                                                                                                break
                                                                                            else:
                                                                                                resultcode = GAME_TS_WARNING_INVENTORY_IS_FULL
                                                                                                qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pReward.GetID()
                                                                                                nextId = pReward.GetID()
                                                                                                break
                                                                                    else:
                                                                                        resultcode = GAME_TS_WARNING_REWARD_FAIL
                                                                                        qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pReward.GetID()
                                                                                        nextId = pReward.GetID()
                                                                                        break
                                                                                elif selrwdtblData.aRewardSet[rewsel].byRewardType == eREWARD_TYPE_SKILL:
                                                                                    pSkillTbldat = g_pTableContainer.GetSkillTable().FindData(selrwdtblData.aRewardSet[rewsel].dwRewardIdx)
                                                                                    if pSkillTbldat:
                                                                                        if Dbo_CheckClass(cPlayer.GetClass(), pSkillTbldat.dwPC_Class_Bit_Flag) == True:  #check class
                                                                                            wTemp: "WORD" = None
                                                                                            cPlayer.GetSkillManager().LearnSkill(pSkillTbldat.tblidx, wTemp, False)
                                                                                            break
                                                                                    else:
                                                                                        resultcode = GAME_TS_WARNING_REWARD_FAIL
                                                                                        qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pReward.GetID()
                                                                                        nextId = pReward.GetID()
                                                                                        break
                                                                        else:
                                                                            ERR_LOG(LOG_USER, "sQUEST_REWARD_SELECT_TBLDAT is null. Tblidx %u", basereward.arsDefRwd[rew].dwRewardIdx)
                                                                            resultcode = GAME_TS_WARNING_REWARD_FAIL
                                                                            qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pReward.GetID()
                                                                            nextId = pReward.GetID()
                                                                            break
                                                                    break

                                                                    case _:
                                                                        if basereward.arsDefRwd[rew].byRewardType != INVALID_BYTE:
                                                                            ERR_LOG(LOG_USER, "Fail to give defined reward. RewardType %u not set.", basereward.arsDefRwd[rew].byRewardType)

                                                                            resultcode = GAME_TS_WARNING_REWARD_FAIL
                                                                            qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pReward.GetID()
                                                                            nextId = pReward.GetID()
                                                                            break
                                                                    break

                                                            #SELECTED REWARD
                                                            for rew in range(0, QUEST_REWARD_SEL_MAX_CNT):
                                                                if basereward.arsSelRwd[rew].dwRewardIdx != INVALID_TBLIDX:
                                                                    #REWARD FROM REWARD_SELECT_TBLDAT (only contain reward for class as example armor)
                                                                    if basereward.arsSelRwd[rew].byRewardType == eREWARD_TYPE_USE_SELECT_REWARD_TABLE:
                                                                        selrwdtblData = selrwdtbl.FindData(basereward.arsSelRwd[rew].dwRewardIdx)
                                                                        if selrwdtblData:
                                                                            for rewsel in range(0, DBO_MAX_COUNT_OF_QUEST_REWARD_SELECT):
                                                                                if rewsel == req.adwParam[rew]:
                                                                                    if selrwdtblData.aRewardSet[rewsel].byRewardType == eREWARD_TYPE_NORMAL_ITEM:
                                                                                        pItemData = g_pTableContainer.GetItemTable().FindData(selrwdtblData.aRewardSet[rewsel].dwRewardIdx)
                                                                                        if pItemData:
                                                                                            if Dbo_CheckClass(cPlayer.GetClass(), pItemData.dwNeed_Class_Bit_Flag) == True:  #check class
                                                                                                if not g_pItemManager.CreateQuestRewardItem(cPlayer, selrwdtblData.aRewardSet[rewsel].dwRewardIdx, selrwdtblData.aRewardSet[rewsel].dwRewardVal):
                                                                                                    resultcode = GAME_TS_WARNING_REWARD_FAIL
                                                                                                    qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pReward.GetID()
                                                                                                    nextId = pReward.GetID()
                                                                                                    break

                                                                                    break
                                                                        break

                                                            if resultcode == RESULT_SUCCESS:
                                                                if basereward.dwDef_Reward_Zeny > 0:
                                                                    dwZeni = basereward.dwDef_Reward_Zeny + (basereward.dwDef_Reward_Zeny * app.GetQuestMoneyRate() / 100)
                                                                    if cPlayer.CanReceiveZeni(dwZeni):
                                                                        cPlayer.UpdateZeni(ZENNY_CHANGE_TYPE_REWARD, dwZeni, True, True)

                                                                        ERR_LOG(LOG_USER, "Player: %u receive %u zeni from quest %u", cPlayer.GetCharID(), dwZeni, req.tId)
                                                                    else:
                                                                        ERR_LOG(LOG_USER, "Player %u could not receive zeni %u. Player Zeni %u", cPlayer.GetCharID(), dwZeni, cPlayer.GetZeni())

                                                                if basereward.dwDef_Reward_EXP > 0:
                                                                    if cPlayer.IsReceiveExpDisabled() == False:
                                                                        dwExp = basereward.dwDef_Reward_EXP + (basereward.dwDef_Reward_EXP * app.GetQuestExpRate() / 100)
                                                                        cPlayer.UpdateExp(dwExp, False)
                                                        else:
                                                            resultcode = GAME_TS_WARNING_INVENTORY_IS_FULL
                                                            qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pReward.GetID()
                                                            nextId = pReward.GetID()
                                                    else:
                                                        ERR_LOG(LOG_USER, "QUEST %u NO REWARD TBLIDX %d found", req.tId, pReward.GetRewardTableIndex())
                                                        resultcode = GAME_TS_WARNING_INVENTORY_IS_FULL
                                                        qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pReward.GetID()
                                                        nextId = pReward.GetID()
                                                else:
                                                    rewardcount = 0
                                                    bselreward = False

                                                    #Count reward items
                                                    for cnt in range(0, QUEST_REWARD_DEF_MAX_CNT):
                                                        info = pReward.GetDefRewardInfo(cnt)
                                                        if info.m_uiIdx != INVALID_TBLIDX and info.m_uiIdx != 0:
                                                            rewardcount += 1

                                                    if rewardcount == 0:  #if 0 then SelReward used
                                                        bselreward = True
                                                        rewardcount = 1

                                                    if cPlayer.GetPlayerItemContainer().CountEmptyInventory() >= rewardcount or bselreward == True:
                                                        if bselreward == False:
                                                            for rew in range(0, QUEST_REWARD_DEF_MAX_CNT):
                                                                info = pReward.GetDefRewardInfo(rew)
                                                                match info.m_eType:
                                                                    case eREWARD_TYPE_NORMAL_ITEM:
                                                                        if not g_pItemManager.CreateQuestRewardItem(cPlayer, info.m_uiIdx, info.m_nValue):
                                                                            resultcode = GAME_TS_WARNING_REWARD_FAIL
                                                                            qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pReward.GetID()
                                                                            nextId = pReward.GetID()
                                                                            break
                                                                    break
                                                                    case eREWARD_TYPE_EXP:
                                                                        if cPlayer.IsReceiveExpDisabled() == False:
                                                                            cPlayer.UpdateExp(info.m_nValue, False)
                                                                    break
                                                                    case eREWARD_TYPE_SKILL:
                                                                        wTemp: "WORD" = None
                                                                        pSkillTbldat = g_pTableContainer.GetSkillTable().FindData(info.m_uiIdx)
                                                                        if pSkillTbldat:
                                                                            if pSkillTbldat.bySkill_Class == NTL_SKILL_CLASS_HTB:
                                                                                cPlayer.GetHtbSkillManager().LearnHtbSkill(pSkillTbldat.tblidx, wTemp)
                                                                            else:
                                                                                cPlayer.GetSkillManager().LearnSkill(pSkillTbldat.tblidx, wTemp, False)

                                                                                if pSkillTbldat.byPC_Class_Change != INVALID_BYTE and cPlayer.GetClass() >= PC_CLASS_1_FIRST and cPlayer.GetClass() <= PC_CLASS_1_LAST:
                                                                                    if cPlayer.GetClass() != pSkillTbldat.byPC_Class_Change:
                                                                                        cPlayer.UpdateClass(pSkillTbldat.byPC_Class_Change)
                                                                    case eREWARD_TYPE_ZENY:
                                                                        if cPlayer.CanReceiveZeni(info.m_nValue):
                                                                            cPlayer.UpdateZeni(ZENNY_CHANGE_TYPE_REWARD, info.m_nValue, True, True)

                                                                            ERR_LOG(LOG_USER, "Player: %u receive %u zeni from quest %u", cPlayer.GetCharID(), info.m_nValue, req.tId)
                                                                        else:
                                                                            ERR_LOG(LOG_USER, "Player %u could not receive zeni %u. Player Zeni %u", cPlayer.GetCharID(), info.m_nValue, cPlayer.GetZeni())
                                                                    break
                                                                    case eREWARD_TYPE_CHANGE_ADULT:
                                                                        if not cPlayer.IsAdult():
                                                                            cPlayer.UpdateAdult(True)
                                                                    break
                                                                    case eREWARD_TYPE_GET_CONVERT_CLASS_RIGHT:  #check if can change class
                                                                        CNtlPacket packetChangeClass(len(sGU_CHANGE_CLASS_AUTHORITY_CHANGED_NFY))
                                                                        res = packetChangeClass.GetPacketData()
                                                                        res.wOpCode = GU_CHANGE_CLASS_AUTHORITY_CHANGED_NFY

                                                                        if cPlayer.GetClass() >= PC_CLASS_1_FIRST and cPlayer.GetClass() <= PC_CLASS_1_LAST:
                                                                            res.bCanChangeClass = True
                                                                        else:
                                                                            res.bCanChangeClass = False

                                                                        packetChangeClass.SetPacketLen(len(sGU_CHANGE_CLASS_AUTHORITY_CHANGED_NFY))
                                                                        cPlayer.SendPacket(packetChangeClass)

                                                                    break

                                                                    case _:
                                                                        if info.m_eType != eREWARD_TYPE_INVALID:
                                                                            ERR_LOG(LOG_USER, "Fail to give defined reward. RewardType %u not set.", info.m_eType)
                                                                    break
                                                        else:
                                                            for rewsel in range(0, NTL_QUEST_MAX_SELECT_REWARD):
                                                                if rewsel == req.adwParam[0]:
                                                                    info = pReward.GetSelRewardInfo(rewsel)
                                                                    match info.m_eType:
                                                                        case eREWARD_TYPE_NORMAL_ITEM:
                                                                            if not g_pItemManager.CreateQuestRewardItem(cPlayer, info.m_uiIdx, info.m_nValue):
                                                                                resultcode = GAME_TS_WARNING_REWARD_FAIL
                                                                                qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pReward.GetID()
                                                                                nextId = pReward.GetID()
                                                                                break
                                                                        break

                                                                        case _:
                                                                            if info.m_eType != eREWARD_TYPE_INVALID:
                                                                                ERR_LOG(LOG_USER, "Fail to give defined reward. RewardType %u not set.", info.m_eType)
                                                                        break

                                                                    break
                                                    else:
                                                        resultcode = GAME_TS_WARNING_INVENTORY_IS_FULL
                                                        qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pReward.GetID()
                                                        nextId = pReward.GetID()
                                            else:  # TMQ EXP REWARD ( ALWAYS EXP !! ) TODO: Calculation to gain exp
                                                if cPlayer.IsReceiveExpDisabled() == False:
                                                    pass  # TODO(snake): port the rest of this
                                                    # TO DO

                                                    # if (pReward->GetSelRewardInfo(0).m_nValue > 0)
                                                    # cPlayer->UpdateExp((DWORD)pReward->GetSelRewardInfo(0).m_nValue, false);
                                                    # else if (pReward->GetDefRewardInfo(0).m_nValue > 0)
                                                    # cPlayer->UpdateExp((DWORD)pReward->GetDefRewardInfo(0).m_nValue, false);
                                    elif req.tcNextId == pReward.GetCancelLinkID():
                                        qinfo.uData.sQInfoV0.sMainTSP.tcCurId = req.tcNextId
                                    else:
                                        nextId = pReward.GetCancelLinkID()
                                        qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pReward.GetCancelLinkID()
                                        resultcode = GAME_TS_ERROR_SYSTEM
                                else:
                                    nextId = pReward.GetCancelLinkID()
                                    qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pReward.GetCancelLinkID()
                                    resultcode = GAME_TS_ERROR_SYSTEM
                            else:
                                nextId = pReward.GetCancelLinkID()
                                resultcode = GAME_TS_ERROR_SYSTEM
                        break
                        case DBO_CONT_TYPE_ID_CONT_END:
                            pEnd = pCurCont
                            if qinfo:
                                if qinfo.uData.sQInfoV0.sMainTSP.tcCurId == pEnd.GetID():
                                    if pEnd.GetID() == NTL_TS_EXCEPT_GIVEUP_ID:
                                        pQuest.RunGroup(NTL_TS_EXCEPT_GIVEUP_ID)

                                    #When enable this, then some items will get removed after finish quest. Example when finish master class quest, then the item to start other master class quest gets removed.
                                    #if (pEnd->GetID() == 253)
                                    #	pQuest->RunGroup(NTL_TS_EXCEPT_GIVEUP_ID);

                                    if pEnd.GetEndType() == eEND_TYPE_NOT_PROGRESS:  #if end quest but it didnt success finish
                                        if cPlayer.GetQuests().CanStoreQuestInDatabase(qinfo.tId):  #only normal quests can be stored in database
                                            CNtlPacket pQry(len(sGQ_QUEST_PROGRESS_DATA_DELETE_REQ))
                                            rQry = pQry.GetPacketData()
                                            rQry.wOpCode = GQ_QUEST_PROGRESS_DATA_DELETE_REQ
                                            rQry.charId = cPlayer.GetCharID()
                                            rQry.handle = cPlayer.GetID()
                                            rQry.questID = req.tId
                                            pQry.SetPacketLen(len(sGQ_QUEST_PROGRESS_DATA_DELETE_REQ))
                                            app.SendTo(app.GetQueryServerSession(), pQry)
                                    elif pEnd.GetEndType() == eEND_TYPE_COMPLETE:  #if quest successfuly finished
                                        qinfo.uData.sQInfoV0.wQState = INVALID_WORD
                                        qinfo.uData.sQInfoV0.taQuestInfo = NTL_TS_TA_ID_INVALID
                                        qinfo.uData.sQInfoV0.tcQuestInfo = pEnd.GetID()
                                        qinfo.uData.sQInfoV0.sMainTSP.tcPreId = pEnd.GetID()
                                        qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pEnd.GetNextLinkID()

                                        if cPlayer.GetQuests().CanStoreQuestInDatabase(qinfo.tId):  #only normal quests can be stored in database
                                            CNtlPacket pQry(len(sGQ_QUEST_PROGRESS_DATA_CREATE_REQ))
                                            rQry = pQry.GetPacketData()
                                            rQry.wOpCode = GQ_QUEST_PROGRESS_DATA_CREATE_REQ
                                            rQry.charId = cPlayer.GetCharID()
                                            rQry.handle = cPlayer.GetID()
                                            memcpy(rQry.progressInfo, qinfo, len(sPROGRESS_QUEST_INFO))
                                            rQry.bIsComplete = True
                                            pQry.SetPacketLen(len(sGQ_QUEST_PROGRESS_DATA_CREATE_REQ))
                                            app.SendTo(app.GetQueryServerSession(), pQry)

                                        cPlayer.GetQuests().SetClearQuest(qinfo.tId)  #all quests which finish except repeat-able ones should be marked as cleared else TLQ/dungeons wont work correct
                                else:
                                    resultcode = GAME_TS_ERROR_SYSTEM

                                cPlayer.GetQuests().EraseQuest(qinfo.tId)
                            else:
                                resultcode = GAME_TS_ERROR_TRIGGER_SYSTEM
                        break
                        case DBO_CONT_TYPE_ID_CONT_USERSEL:
                            pSel = pCurCont
                            if qinfo:
                                if qinfo.uData.sQInfoV0.sMainTSP.tcCurId == pSel.GetID():
                                    qinfo.uData.sQInfoV0.sMainTSP.tcPreId = pSel.GetID()

                                    if pSel.IsNextLink(req.tcNextId) == True:
                                        qinfo.uData.sQInfoV0.sMainTSP.tcCurId = req.tcNextId
                                    elif req.tcNextId == pSel.GetCancelLink():
                                        qinfo.uData.sQInfoV0.sMainTSP.tcCurId = req.tcNextId
                                    else:
                                        nextId = pSel.GetCancelLink()
                                        qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pSel.GetCancelLink()
                                        resultcode = GAME_TS_ERROR_SYSTEM
                                else:
                                    nextId = pSel.GetCancelLink()
                                    qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pSel.GetCancelLink()
                                    resultcode = GAME_TS_ERROR_SYSTEM
                            else:
                                nextId = pSel.GetCancelLink()
                                resultcode = GAME_TS_ERROR_SYSTEM
                        break
                        case DBO_CONT_TYPE_ID_CONT_NARRATION:
                            pCont = pCurCont
                            if qinfo:
                                if qinfo.uData.sQInfoV0.sMainTSP.tcCurId == pCont.GetID():
                                    qinfo.uData.sQInfoV0.sMainTSP.tcPreId = pCont.GetID()

                                    if req.tcNextId == pCont.GetOkLink():
                                        qinfo.uData.sQInfoV0.sMainTSP.tcCurId = req.tcNextId
                                    elif req.tcNextId == pCont.GetCancelLink():
                                        qinfo.uData.sQInfoV0.sMainTSP.tcCurId = req.tcNextId
                                    else:
                                        nextId = pCont.GetCancelLink()
                                        qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pCont.GetCancelLink()
                                        resultcode = GAME_TS_ERROR_SYSTEM
                                else:
                                    nextId = pCont.GetCancelLink()
                                    qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pCont.GetCancelLink()
                                    resultcode = GAME_TS_ERROR_SYSTEM
                            else:
                                nextId = pCont.GetCancelLink()
                                resultcode = GAME_TS_ERROR_SYSTEM
                        break
                        case DBO_CONT_TYPE_ID_CONT_PROPOSAL:
                            pContProposal = pCurCont
                            if qinfo:
                                if qinfo.uData.sQInfoV0.sMainTSP.tcCurId == pContProposal.GetID():
                                    qinfo.uData.sQInfoV0.sMainTSP.tcPreId = pContProposal.GetID()

                                    if req.tcNextId == pContProposal.GetOkLink():
                                        qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pContProposal.GetOkLink()
                                    elif req.tcNextId == pContProposal.GetCancelLink():
                                        qinfo.uData.sQInfoV0.sMainTSP.tcCurId = req.tcNextId
                                    else:
                                        nextId = pContProposal.GetCancelLink()
                                        qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pContProposal.GetCancelLink()
                                        resultcode = GAME_TS_ERROR_SYSTEM
                                else:
                                    nextId = pContProposal.GetCancelLink()
                                    qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pContProposal.GetCancelLink()
                                    resultcode = GAME_TS_ERROR_SYSTEM
                            else:
                                nextId = pContProposal.GetCancelLink()
                                resultcode = GAME_TS_ERROR_SYSTEM
                        break
                        case DBO_CONT_TYPE_ID_CONT_SWITCH:
                            ERR_LOG(LOG_USER,"QUEST-PROCESS: DBO_CONT_TYPE_ID_CONT_SWITCH - NEED TO DO -")
                        break
                        case DBO_CONT_TYPE_ID_CONT_UNIFIED_NARRATION:  #just normal npc talk I think
                            #ERR_LOG(LOG_USER,"QUEST-PROCESS: DBO_CONT_TYPE_ID_CONT_UNIFIED_NARRATION");
                            pUnifiedNar = pCurCont
                            if qinfo:
                                #TO-DO: find out about pUnifiedNar->GetLogInLink(); (Maybe used for quest in progres... call it when player login)
                                #	NTL_PRINT(PRINT_APP,"pUnifiedNar: GetID %d OkLink %d GetLogInLink %u tcCurId %d tcNextId %d\n", pUnifiedNar->GetID(), pUnifiedNar->GetOkLink(), pUnifiedNar->GetLogInLink(), req->tcCurId, req->tcNextId);

                                if qinfo.uData.sQInfoV0.sMainTSP.tcCurId == pUnifiedNar.GetID():
                                    qinfo.uData.sQInfoV0.sMainTSP.tcPreId = pUnifiedNar.GetID()

                                    if req.tcNextId == pUnifiedNar.GetOkLink():
                                        qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pUnifiedNar.GetOkLink()
                                    elif req.tcNextId == pUnifiedNar.GetCancelLink():
                                        qinfo.uData.sQInfoV0.sMainTSP.tcCurId = req.tcNextId
                                    else:
                                        nextId = pUnifiedNar.GetCancelLink()
                                        qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pUnifiedNar.GetCancelLink()
                                        resultcode = GAME_TS_ERROR_SYSTEM
                                else:
                                    nextId = pUnifiedNar.GetCancelLink()
                                    qinfo.uData.sQInfoV0.sMainTSP.tcCurId = pUnifiedNar.GetCancelLink()
                                    resultcode = GAME_TS_ERROR_SYSTEM
                            else:
                                nextId = pUnifiedNar.GetCancelLink()
                                resultcode = GAME_TS_ERROR_SYSTEM
                        break
                else:
                    if qinfo:
                        ERR_LOG(LOG_USER, "PLAYER %d PROCESS QUEST %u TC (req->tcCurId %u (qinfo curid %u) req->tcNextId %u) GroupID %u FAILED. Cant find pCurCont", cPlayer.GetCharID(), req.tId, req.tcCurId, qinfo.uData.sQInfoV0.sMainTSP.tcCurId, req.tcNextId, qinfo.uData.sQInfoV0.tgExcCGroup)
                    else:
                        ERR_LOG(LOG_USER, "PLAYER %d PROCESS QUEST %u TC (tcCurId %u tcNextId %u) FAILED. Cant find pCurCont", cPlayer.GetCharID(), req.tId, req.tcCurId, req.tcNextId)

                    resultcode = GAME_TS_ERROR_RUN_ERROR
                    nextId = 255
            else:
                resultcode = GAME_QUEST_NOT_EXIST
                nextId = 255
                ERR_LOG(LOG_USER, "QUEST %d DOESNT EXIST OR NOT LOADED. Player %d", req.tId, cPlayer.GetCharID())
        break

        case TS_TYPE_PC_TRIGGER_CS:
            pTrig = g_pTriggerManager.FindPcFromTS(req.tId)
            if pTrig:
                pCurCont = pTrig.GetGroup(NTL_TS_MAIN_GROUP_ID).GetChildCont(req.tcCurId)
                if pCurCont:
                    match pCurCont.GetEntityType():
                        case DBO_CONT_TYPE_ID_CONT_GCOND:
                            pCond = pCurCont
                            if pCond:
                                for i in range(0, pCurCont.GetNumOfChildEntity()):
                                    resultcode = cPlayer.GetQuests().ProgressTsEntity(pCond.GetChildEntity(i), req.tId, None, None)
                                    if resultcode != RESULT_SUCCESS:
                                        break
                        break
                        case DBO_CONT_TYPE_ID_CONT_START:
                            pStartCont = pTrig.GetGroup(NTL_TS_MAIN_GROUP_ID).GetChildCont(START_CONTAINER_ID)
                            if pStartCont:
                                for i in range(0, pStartCont.GetNumOfChildEntity()):
                                    resultcode = cPlayer.GetQuests().ProgressTsEntity(pStartCont.GetChildEntity(i), req.tId, None, None)
                                    if resultcode != RESULT_SUCCESS:
                                        break

                                if resultcode == RESULT_SUCCESS:
                                    pass  # TODO(snake): port the rest of this

                            else:
                                resultcode = GAME_TS_ERROR_TRIGGER_SYSTEM
                        break
                        case DBO_CONT_TYPE_ID_CONT_GACT:
                            pAct = pCurCont
                            if pAct:
                                for i in range(0, pCurCont.GetNumOfChildEntity()):
                                    resultcode = cPlayer.GetQuests().ProgressTsEntity(pAct.GetChildEntity(i), req.tId, None, None)
                                    if resultcode != RESULT_SUCCESS:
                                        break
                        break
                        case DBO_CONT_TYPE_ID_CONT_REWARD:
                            break
                        case DBO_CONT_TYPE_ID_CONT_END:
                            pEnd = pCurCont
                            if pEnd:
                                pass  # TODO(snake): port the rest of this

                        break
                        case DBO_CONT_TYPE_ID_CONT_USERSEL:
                            pSel = pCurCont
                            if pSel:
                                pass  # TODO(snake): port the rest of this
                            else:
                                resultcode = GAME_TS_ERROR_TRIGGER_SYSTEM
                        break
                        case DBO_CONT_TYPE_ID_CONT_NARRATION:
                            pass  # TODO(snake): port the rest of this
                        case DBO_CONT_TYPE_ID_CONT_PROPOSAL:
                            pass  # TODO(snake): port the rest of this
                        case DBO_CONT_TYPE_ID_CONT_SWITCH:
                            pass  # TODO(snake): port the rest of this
                        case DBO_CONT_TYPE_ID_CONT_UNIFIED_NARRATION:
                            pass  # TODO(snake): port the rest of this

                        case _:
                            ERR_LOG(LOG_USER, "PLAYER %d PROCESS PC-TRIGGER %d TC (%d %d) FAILED. Cant find pCurCont->GetClassNameA() %s", cPlayer.GetCharID(), req.tId, req.tcCurId, req.tcNextId, pCurCont.GetClassName())
                            resultcode = GAME_TS_ERROR_NO_IMP_CONT_TYPE
                else:
                    ERR_LOG(LOG_USER, "PLAYER %d PROCESS PC-TRIGGER %d TC %d FAILED. Cant find pCurCont", cPlayer.GetCharID(), req.tId, req.tcCurId)
                    resultcode = GAME_TS_ERROR_NO_IMP_CONT_TYPE
                    nextId = 255
            else:
                resultcode = GAME_TS_ERROR_CANNOT_FIND_TID
                nextId = 255
                ERR_LOG(LOG_USER, "PC TRIGGER %d DOESNT EXIST OR NOT LOADED", req.tId)
        break


        case _:
            ERR_LOG(LOG_USER, "UG_TS_CONFIRM_STEP_REQ: Couldnt find TS Type. Player ID %d hacker?", cPlayer.GetCharID())
            resultcode = GAME_TS_ERROR_NO_IMP_CONT_TYPE
            nextId = 255

    #ERR_LOG(LOG_USER,"req->byEventType %d, req->byTsType %d, req->dwEventData %d, req->dwParam %d %d %d %d, req->tcCurId %d, req->tcNextId %d, req->tId %d", req->byEventType, req->byTsType, req->dwEventData, req->adwParam[0], req->adwParam[1], req->adwParam[2], req->adwParam[3], req->tcCurId, req->tcNextId, req->tId);


    CNtlPacket packet(len(sGU_TS_CONFIRM_STEP_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_TS_CONFIRM_STEP_RES
    res.byTsType = req.byTsType
    res.tcCurId = req.tcCurId
    res.tcNextId = nextId
    res.tId = req.tId
    res.wResultCode = resultcode
    #res->dwParam
    packet.SetPacketLen(len(sGU_TS_CONFIRM_STEP_RES))
    app.Send(GetHandle(), packet)



#--------------------------------------------------------------------------------------//
#		WHOLE QUEST FUNCTIONS (WHEN START QUEST WITH ITEM)
#--------------------------------------------------------------------------------------//
def RecvTsConfirmForUseItemReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    app = g_pApp

    nextId = req.tcNextId
    resultcode = RESULT_SUCCESS

    pItem = cPlayer.GetPlayerItemContainer().GetItem(req.hExcuteItem)
    if pItem == None or pItem.GetCount() == 0 or IsInvenContainer(pItem.GetPlace()) == False:
        resultcode = GAME_NEEDITEM_NOT_FOUND
    else:
        pUseItemTbldat = g_pTableContainer.GetUseItemTable().FindData(pItem.GetTbldat().Use_Item_Tblidx)
        if pUseItemTbldat:
            if pUseItemTbldat.aSystem_Effect_Value[0] != req.tId and pUseItemTbldat.aSystem_Effect_Value[1] != req.tId:
                resultcode = RESULT_FAIL
        else:
            resultcode = GAME_NEEDITEM_NOT_FOUND

    if resultcode != RESULT_SUCCESS:
        CNtlPacket packet(len(sGU_TS_CONFIRM_STEP_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_TS_CONFIRM_STEP_RES
        res.byTsType = req.byTsType
        res.tId = req.tId
        res.wResultCode = resultcode
        packet.SetPacketLen(len(sGU_TS_CONFIRM_STEP_RES))
        app.Send(GetHandle(), packet)

        return

    match req.byTsType:
        case TS_TYPE_QUEST_CS:
            pTrig = g_pTriggerManager.FindQuestFromTS(req.tId)
            if pTrig != None:
                if req.tcCurId == START_CONTAINER_ID:  #START QUEST DIALOG
                    pStartCont = pTrig.GetGroup(NTL_TS_MAIN_GROUP_ID).GetChildCont(START_CONTAINER_ID)
                    if pStartCont:
                        if cPlayer.GetQuests().GetQuestProgress(req.tId) == None:
                            if cPlayer.GetQuests().HasBeenClearQuest(req.tId) == False or pTrig.IsRepeatQuest():
                                if cPlayer.GetQuests().CheckQuestCounter(req.tId):
                                    if req.tcNextId == pStartCont.GetYesLinkID():
                                        nextId = pStartCont.GetYesLinkID()

                                        for i in range(0, pStartCont.GetNumOfChildEntity()):
                                            resultcode = cPlayer.GetQuests().ProgressTsEntity(pStartCont.GetChildEntity(i), req.tId, None)
                                            if resultcode != RESULT_SUCCESS:
                                                nextId = pStartCont.GetNoLinkID()
                                                break
                                    elif req.tcNextId == pStartCont.GetNoLinkID():
                                        nextId = pStartCont.GetNoLinkID()
                                    else:
                                        nextId = pStartCont.GetNoLinkID()
                                        resultcode = GAME_TS_ERROR_SYSTEM
                                else:
                                    nextId = pStartCont.GetNoLinkID()
                                    resultcode = GAME_QUEST_COUNT_OVER
                            else:
                                nextId = pStartCont.GetNoLinkID()
                                resultcode = GAME_QUEST_ALREADY_EXIST

                            cPlayer.GetQuests().StartQuest(req.tId, nextId).GetProgressInfo()  #Start quest even when condition fail
                        else:
                            nextId = pStartCont.GetNoLinkID()
                            resultcode = GAME_TS_ERROR_SYSTEM
                    else:
                        nextId = 255
                        resultcode = GAME_TS_ERROR_SYSTEM
                else:
                    nextId = 255
                    resultcode = GAME_TS_ERROR_SYSTEM
            else:
                resultcode = RESULT_FAIL
                nextId = 255
                ERR_LOG(LOG_USER, "QUEST %d DOESNT EXIST OR NOT LOADED", req.tId)
        break

        case TS_TYPE_PC_TRIGGER_CS:
            pTrig = g_pTriggerManager.FindPcFromTS(req.tId)
            if pTrig:
                if req.tcCurId == 0:
                    pStartCont = pTrig.GetGroup(NTL_TS_MAIN_GROUP_ID).GetChildCont(START_CONTAINER_ID)
                    if pStartCont:
                        if cPlayer.GetQuests().GetQuestProgress(req.tId) == None:
                            if cPlayer.GetQuests().HasBeenClearQuest(req.tId) == False or pTrig.IsRepeatQuest():
                                if cPlayer.GetQuests().CheckQuestCounter(req.tId):
                                    if req.tcNextId == pStartCont.GetYesLinkID():
                                        nextId = pStartCont.GetYesLinkID()

                                        for i in range(0, pStartCont.GetNumOfChildEntity()):
                                            resultcode = cPlayer.GetQuests().ProgressTsEntity(pStartCont.GetChildEntity(i), req.tId, None)
                                            if resultcode != RESULT_SUCCESS:
                                                nextId = pStartCont.GetNoLinkID()
                                                break
                                    elif req.tcNextId == pStartCont.GetNoLinkID():
                                        nextId = pStartCont.GetNoLinkID()
                                    else:
                                        nextId = pStartCont.GetNoLinkID()
                                        resultcode = GAME_TS_ERROR_SYSTEM
                                else:
                                    nextId = pStartCont.GetNoLinkID()
                                    resultcode = GAME_QUEST_COUNT_OVER
                            else:
                                nextId = pStartCont.GetNoLinkID()
                                resultcode = GAME_QUEST_ALREADY_EXIST

                            cPlayer.GetQuests().StartQuest(req.tId, nextId).GetProgressInfo()  #Start quest even when condition fail
                        else:
                            nextId = pStartCont.GetNoLinkID()
                            resultcode = GAME_TS_ERROR_SYSTEM
                    else:
                        nextId = 255
                        resultcode = GAME_TS_ERROR_TRIGGER_SYSTEM
                else:
                    nextId = 255
                    resultcode = GAME_TS_ERROR_TRIGGER_SYSTEM
            else:
                resultcode = GAME_FAIL
                nextId = 255
                ERR_LOG(LOG_USER, "PC trigger %d not found", req.tId)
        break

        case TS_TYPE_OBJECT_TRIGGER_S:
            ERR_LOG(LOG_SYSTEM, "sUG_TS_CONFIRM_STEP_FOR_USE_ITEM_REQ: TS_TYPE_OBJECT_TRIGGER_S")
            nextId = 255
            resultcode = GAME_FAIL
        break

        case _:
            ERR_LOG(LOG_USER, "sUG_TS_CONFIRM_STEP_FOR_USE_ITEM_REQ: Couldnt find TS Type. Player ID %d hacker?", cPlayer.GetCharID())
            nextId = 255
            resultcode = GAME_FAIL
        break

    CNtlPacket packet(len(sGU_TS_CONFIRM_STEP_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_TS_CONFIRM_STEP_RES
    res.byTsType = req.byTsType
    res.tcCurId = req.tcCurId
    res.tcNextId = nextId
    res.tId = req.tId
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_TS_CONFIRM_STEP_RES))
    app.Send(GetHandle(), packet)



#--------------------------------------------------------------------------------------//
#		QUEST GIVE UP REQUEST
#--------------------------------------------------------------------------------------//
def RecvQuestGiveUpReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()
    wRes = GAME_QUEST_NOT_EXIST

    pQuest = cPlayer.GetQuests().GetQuestProgress(req.tId)
    if pQuest:
        if pQuest.GetProgressInfo().uData.sQInfoV0.sMainTSP.tcCurId <= 101 and pQuest.GetProgressInfo().uData.sQInfoV0.sMainTSP.tcPreId < 100:  #check if reward has not been received yet
            wRes = RESULT_SUCCESS

            pQuest.RunGroup(NTL_TS_EXCEPT_GIVEUP_ID)  #run give up group

            cPlayer.GetQuests().EraseQuest(req.tId)

            if cPlayer.GetQuests().CanStoreQuestInDatabase(req.tId):  #only normal quests can be stored in database !
                CNtlPacket pQry(len(sGQ_QUEST_PROGRESS_DATA_DELETE_REQ))
                rQry = pQry.GetPacketData()
                rQry.wOpCode = GQ_QUEST_PROGRESS_DATA_DELETE_REQ
                rQry.charId = cPlayer.GetCharID()
                rQry.handle = cPlayer.GetID()
                rQry.questID = req.tId
                pQry.SetPacketLen(len(sGQ_QUEST_PROGRESS_DATA_DELETE_REQ))
                app.SendTo(app.GetQueryServerSession(), pQry)


    CNtlPacket packet(len(sGU_QUEST_GIVEUP_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_QUEST_GIVEUP_RES
    res.wResultCode = wRes
    res.tId = req.tId
    packet.SetPacketLen(len(sGU_QUEST_GIVEUP_RES))
    app.Send(GetHandle(), packet)

def RecvQuestShare(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    if cPlayer.GetParty():
        if cPlayer.GetQuests().GetQuestProgress(req.tId):
            if CNtlTSTrigger* pTrigger = g_pTriggerManager.FindQuestFromTS(req.tId):
                if pTrigger.IsShareQuest():
                    cPlayer.GetParty().ShareQuest(cPlayer.GetID(), req.tId)

#--------------------------------------------------------------------------------------//
#		EXECUTE TRIGGER
#--------------------------------------------------------------------------------------//
def RecvTSExcuteTriggerObject(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    if app.GetGsChannel() == DOJO_CHANNEL_INDEX:
        return

    req = pPacket.GetPacketData()
    #printf("sUG_TS_EXCUTE_TRIGGER_OBJECT: byEvtGenType:%u hSource:%u hTarget:%u uiParam:%u\n", req->byEvtGenType, req->hSource, req->hTarget, req->uiParam);
    if cPlayer.GetCurWorld():
        obj = cPlayer.GetCurWorld().FindStaticObject(req.hTarget)
        if obj and BIT_FLAG_TEST(obj.GetSubState(), TOBJECT_SUBSTATE_FLAG_SHOW):
            if cPlayer.GetAspectStateId() != ASPECTSTATE_SPINNING_ATTACK and cPlayer.GetAspectStateId() != ASPECTSTATE_ROLLING_ATTACK:
                if obj.IsBeingExecuted() == False and cPlayer.IsInRange(obj.GetCurLoc(), 10.):
                    if cPlayer.GetAspectStateId() == ASPECTSTATE_VEHICLE:
                        cPlayer.EndVehicle(GAME_VEHICLE_END_BY_FORCED)

                    #	printf("excute objtrigger GetTblidx %u, GetMainState %u, GetSubState %u \n", obj->GetTblidx(), obj->GetMainState(), obj->GetSubState());

                    CNtlPacket packet(len(sGU_TS_EXCUTE_TRIGGER_OBJECT_RES))
                    res = packet.GetPacketData()
                    res.wOpCode = GU_TS_EXCUTE_TRIGGER_OBJECT_RES
                    res.wResultCode = RESULT_SUCCESS
                    res.hTriggerObject = req.hTarget
                    packet.SetPacketLen(len(sGU_TS_EXCUTE_TRIGGER_OBJECT_RES))
                    app.Send(GetHandle(), packet)

                    obj.StartExecuting(cPlayer, False)
                    return

        CNtlPacket packet(len(sGU_TS_EXCUTE_TRIGGER_OBJECT_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_TS_EXCUTE_TRIGGER_OBJECT_RES
        res.wResultCode = RESULT_FAIL
        res.hTriggerObject = req.hTarget
        packet.SetPacketLen(len(sGU_TS_EXCUTE_TRIGGER_OBJECT_RES))
        app.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecvQuestItemMoveReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    cPlayer.GetQuests().MoveQuestItem(req.bySrcPos, req.byDestPos)

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecvQuestItemDeleteReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    cPlayer.GetQuests().DeleteQuestItem(req.byDeletePos)

#--------------------------------------------------------------------------------------//
#		QUEST OBJECT VISIT
#--------------------------------------------------------------------------------------//
def RecvQuestObjectVisitReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    resultcode = GAME_FAIL
    pTrig = g_pTriggerManager.FindQuestFromTS(req.qId)  #get quest data
    qinfo = cPlayer.GetQuests().GetQuestProgressInfo(req.qId)  #get quest info
    if pTrig and qinfo:
        pAct = pTrig.GetGroup(qinfo.uData.sQInfoV0.tgExcCGroup).GetChildCont(qinfo.uData.sQInfoV0.sSToCEvtData.tcId)
        if pAct:
            pEntity = pAct.FindChildEntity(qinfo.uData.sQInfoV0.sSToCEvtData.taId)
            if pEntity:
                pEvt = pEntity

                for i in range(0, uSTOC_EVT_DATA.MAX_VISIT_EVT):
                    if cPlayer.GetWorldTblidx() == pEvt.GetEvtData().sVisitEvt[i].uiWorldTblIdx:
                        if qinfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] == 0:
                            if pEvt.GetEvtData().sVisitEvt[i].byObjType == OBJTYPE_NPC or pEvt.GetEvtData().sVisitEvt[i].byObjType == OBJTYPE_TOBJECT:
                                if pEvt.GetEvtData().sVisitEvt[i].uiObjTblIdx == req.objectTblidx:
                                    #		ERR_LOG(LOG_USER,"RecvQuestObjectVisitReq byObjType %d", pEvt->GetEvtData().sVisitEvt[i].byObjType);

                                    resultcode = GAME_SUCCESS
                                    qinfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] = req.objectTblidx

                                    CNtlPacket packet(len(sGU_QUEST_SVREVT_UPDATE_NFY))
                                    res = packet.GetPacketData()
                                    res.wOpCode = GU_QUEST_SVREVT_UPDATE_NFY
                                    res.taId = qinfo.uData.sQInfoV0.sSToCEvtData.taId
                                    res.tcId = qinfo.uData.sQInfoV0.sSToCEvtData.tcId
                                    res.tId = req.qId
                                    res.bySlot = i
                                    res.bySvrEvtType = eSTOC_EVT_DATA_TYPE_VISIT
                                    res.uEvtData.sVisitEvt.bCompleted = True
                                    packet.SetPacketLen(len(sGU_QUEST_SVREVT_UPDATE_NFY))
                                    app.Send(GetHandle(), packet)

                                    break
                            else:
                                ERR_LOG(LOG_USER, "RecvQuestObjectVisitReq: OBJ TYPE %d NOT SET", pEvt.GetEvtData().sVisitEvt[i].byObjType)

    #	ERR_LOG(LOG_USER,"sGU_QUEST_OBJECT_VISIT_RES RESULT CODE %d", resultcode);
    CNtlPacket packet(len(sGU_QUEST_OBJECT_VISIT_RES))
    res = packet.GetPacketData()
    res.byObjType = req.byObjType
    res.objectTblidx = req.objectTblidx
    res.qId = req.qId
    res.worldId = req.worldId
    res.wOpCode = GU_QUEST_OBJECT_VISIT_RES
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_QUEST_OBJECT_VISIT_RES))
    app.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		UPDATE TRIGGER SYSTEM STATE
#--------------------------------------------------------------------------------------//
def RecvTSUpdateState(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    #printf("RecvTSUpdateState byTsType:%u byType:%u dwParam:%u tId:%u wTSState:%u", req->byTsType, req->byType, req->dwParam, req->tId, req->wTSState);

    qinfo = cPlayer.GetQuests().GetQuestProgressInfo(req.tId)  #get quest info
    if qinfo:
        qinfo.uData.sQInfoV0.wQState = req.wTSState
        #printf("req->wTSState %u req->tId %u\n", req->wTSState, req->tId);
        #did quest fail when start quest? If quest fails at start then we remove here. If quest fails while quest active then it has failed icon and player must manually remove it.
        if req.wTSState == eTS_SVR_STATE_ERROR:
            #printf("qinfo->uData.sQInfoV0.sMainTSP.tcPreId %u \n", qinfo->uData.sQInfoV0.sMainTSP.tcPreId);
            if qinfo.uData.sQInfoV0.sMainTSP.tcPreId == START_CONTAINER_ID or qinfo.uData.sQInfoV0.sMainTSP.tcPreId >= 253:
                cPlayer.GetQuests().EraseQuest(req.tId)

    CNtlPacket packet(len(sGU_TS_UPDATE_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_TS_UPDATE_STATE
    res.byTsType = req.byTsType
    res.byType = req.byType
    res.wTSState = req.wTSState
    res.tId = req.tId
    res.dwParam = req.dwParam
    g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
def SendPcTsDialogNfy(self, dialogTblidx) -> None:
    CNtlPacket packet(len(sGU_TS_PC_DIALOG_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_TS_PC_DIALOG_NFY
    res.textTblidx = dialogTblidx
    packet.SetPacketLen(len(sGU_TS_PC_DIALOG_NFY))
    g_pApp.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		USE ITEM
#--------------------------------------------------------------------------------------//
def RecvItemUseReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()
    resultcode = GAME_SUCCESS
    itemTblidx = INVALID_TBLIDX

    vLoc: "CNtlVector" = None
    NtlLocationDecompress(req.vCurLoc, vLoc.x, vLoc.y, vLoc.z)

    #float fMovedDistance = NtlGetDistance(cPlayer->GetCurLoc(), vLoc); // get distance from server and client
    #if (fMovedDistance > DBO_DISTANCE_CHECK_TOLERANCE * 2)
    #{
    #	ERR_LOG(LOG_HACK, "Player: %u seems to be speed hacking. Distance: %f CurLoc: %f, %f, %f NewLoc: %f %f %f", cPlayer->GetCharID(), fMovedDistance, cPlayer->GetCurLoc().x, cPlayer->GetCurLoc().y, cPlayer->GetCurLoc().z, vLoc.x, vLoc.y, vLoc.z);

    #	if (cPlayer->DisconnectForSpeedHack(app->GetCurTickCount()) || fMovedDistance > DBO_DISTANCE_CHECK_TOLERANCE * 2)
    #	{
    #		this->Disconnect(false);
    #		return;
    #	}
    #}

    if cPlayer.SetCurLoc(vLoc, cPlayer.GetCurWorld()):
        if IsInvenContainer(req.byPlace):
            sDir: "sVECTOR3" = None
            NtlDirectionDecompress(req.vCurDir, sDir.x, sDir.y, sDir.z)
            cPlayer.SetCurDir(sDir)

            pItem = cPlayer.GetPlayerItemContainer().GetItem(req.byPlace, req.byPos)

            if pItem and pItem.GetCount() > 0:
                pItemTbldat = pItem.GetTbldat()

                itemTblidx = pItemTbldat.tblidx

                pUseItemTbldat = g_pTableContainer.GetUseItemTable().FindData(pItemTbldat.Use_Item_Tblidx)
                if pUseItemTbldat:
                    #printf("useWorldTblidx %u, dwUse_Allow_Rule_Bit_Flag %u \n", pUseItemTbldat->useWorldTblidx, pUseItemTbldat->dwUse_Allow_Rule_Bit_Flag);
                    #CHECK IF VALID WORLD
                    if cPlayer.GetCurWorld() == None:
                        resultcode = GAME_WORLD_NOT_FOUND
                    elif pItem.IsExpired():
                        resultcode = GAME_ITEM_DURATIONTIME_ZERO
                    elif pUseItemTbldat.useWorldTblidx != INVALID_TBLIDX and cPlayer.GetWorldTblidx() != pUseItemTbldat.useWorldTblidx:
                        resultcode = GAME_ITEM_CANT_USE_INVALID_WORLD
                    elif cPlayer.GetCurWorld().GetRuleType() == GAMERULE_CCBATTLEDUNGEON and BIT_FLAG_TEST(MAKE_BIT_FLAG(GAMERULE_NORMAL), pUseItemTbldat.dwUse_Restriction_Rule_Bit_Flag) == False:  #items which are allowed inside ccbd are not allowed in normal world
                        resultcode = GAME_ITEM_CANT_USE_INVALID_WORLD
                    #CHECK ITEM COOL TIME
                    elif cPlayer.IsItemCooldown(pUseItemTbldat.dwCool_Time_Bit_Flag) == True:
                        resultcode = GAME_ITEM_NOT_READY_TO_BE_USED
                    #CHECK MIN LEVEL
                    elif cPlayer.GetLevel() < pItemTbldat.byNeed_Min_Level:
                        resultcode = GAME_ITEM_TOO_LOW_LEVEL_TO_USE_ITEM
                    #CHECK MAX LEVEL
                    elif cPlayer.GetLevel() > pItemTbldat.byNeed_Max_Level:
                        resultcode = GAME_ITEM_TOO_HIGH_LEVEL_TO_USE_ITEM
                    #CHECK CLASS
                    elif Dbo_CheckClass(cPlayer.GetClass(), pItemTbldat.dwNeed_Class_Bit_Flag) == False:
                        resultcode = GAME_ITEM_CLASS_FAIL
                    #CHECK GENDER
                    elif BIT_FLAG_TEST(pItemTbldat.dwNeed_Gender_Bit_Flag, MAKE_BIT_FLAG(cPlayer.GetGender())) == False:
                        resultcode = GAME_ITEM_GENDER_DOESNT_MATCH
                    #CHECK RACE
                    elif pItemTbldat.byRace_Special != cPlayer.GetRace() and pItemTbldat.byRace_Special != INVALID_BYTE:
                        resultcode = GAME_CHAR_RACE_FAIL
                    #CHECK IF CURRENT WORLD RULE TYPE IS INSIDE USE-RESTRICTION BITFLAG
                    elif pUseItemTbldat.dwUse_Restriction_Rule_Bit_Flag > 0 and BIT_FLAG_TEST(MAKE_BIT_FLAG(cPlayer.GetCurWorld().GetRuleType()), pUseItemTbldat.dwUse_Restriction_Rule_Bit_Flag):
                        resultcode = GAME_ITEM_CANT_USE_INVALID_WORLD
                    #check if require quest
                    elif pUseItemTbldat.RequiredQuestID != INVALID_QUESTID and cPlayer.GetQuests().GetQuestProgress(pUseItemTbldat.RequiredQuestID) == None:
                        resultcode = GAME_ITEM_YOU_HAVE_NO_RELATED_QUEST_TO_USE
                    #check if has required state
                    elif IsValidStateToUseItem(pItemTbldat.tblidx, pUseItemTbldat.wNeed_State_Bit_Flag, cPlayer.GetCharStateID(), cPlayer.GetAspectStateId(), cPlayer.GetConditionState(), cPlayer.GetMoveFlag() == NTL_MOVE_FLAG_SWIM, cPlayer.GetMoveFlag() == NTL_MOVE_FLAG_JUMP, cPlayer.GetAirState()) == False:
                        resultcode = GAME_CHAR_IS_WRONG_STATE

                    #CHECK IF TRADING OR PRIVATE SHOP
                    elif pItem.IsLocked():
                        resultcode = GAME_ITEM_IS_LOCK
                    elif cPlayer.GetCharStateID() == CHARSTATE_CASTING or cPlayer.GetCharStateID() == CHARSTATE_CASTING_ITEM:
                        resultcode = GAME_COMMON_CANT_DO_THAT_IN_CASTING_STATE
                    elif req.byKeyPlace != INVALID_BYTE and req.byKeyPos != INVALID_BYTE:
                        if IsInvenContainer(req.byKeyPlace):
                            pKeyItem = cPlayer.GetPlayerItemContainer().GetItem(req.byKeyPlace, req.byKeyPos)
                            if pKeyItem == None or pKeyItem.GetCount() == 0:
                                resultcode = GAME_CLOSED_BOX_KEY_NOT_FOUND
                            elif pKeyItem.IsLocked():
                                resultcode = GAME_ITEM_IS_LOCK
                            else:
                                #if (pItemTbldat->NeedItemTblidx != pKeyItem->GetTblidx()) //dont work
                                #
                                resultcode = GAME_CLOSED_BOX_KEY_MISMATCH
                        else:
                            resultcode = GAME_FAIL
                    elif pUseItemTbldat.useWorldTblidx != INVALID_TBLIDX:
                        CNtlVector vec(pUseItemTbldat.fUseLoc_X, 0, pUseItemTbldat.fUseLoc_Z)
                        if cPlayer.GetWorldTblidx() != pUseItemTbldat.useWorldTblidx or not cPlayer.IsInRange(vec, pUseItemTbldat.fUseLoc_Radius):
                            resultcode = GAME_ITEM_NOT_PROPER_PLACE_TO_USE
                    elif pItem.GetTblidx() == 19451:
                        if CTriggerObject* pTrigObj = cPlayer.GetCurWorld().FindStaticObject(req.hTarget):
                            if NtlGetDistance(cPlayer.GetCurLoc(), pTrigObj.GetCurLoc()) > 15.:
                                resultcode = GAME_TARGET_TOO_FAR
                            elif CDojo* pDojo = g_pDojoWarManager.GetDojo(cPlayer.GetGuildID()):
                                # a seal our side already holds cannot be taken again
                                byOurSealState = (pDojo.GetGuildID() == cPlayer.GetGuildID()) ? TOBJECT_STATE_TYPE_C_DEFENCE_TEAM : TOBJECT_STATE_TYPE_C_ATTACK_TEAM
                                if pTrigObj.GetMainState() == byOurSealState:
                                    resultcode = GAME_GUILD_DOJO_YOU_CANT_ATTACK_YOUR_TEAM_SEAL
                        else:
                            resultcode = GAME_TARGET_NOT_FOUND
                    #printf("pUseItemTbldat->dwUse_Restriction_Rule_Bit_Flag %u, dwUse_Allow_Rule_Bit_Flag %u \n", pUseItemTbldat->dwUse_Restriction_Rule_Bit_Flag, pUseItemTbldat->dwUse_Allow_Rule_Bit_Flag);
                    if resultcode == GAME_SUCCESS:
                        #	NTL_PRINT(PRINT_APP, "USE-ITEM: hRefObject %u pItem->GetID() %u item-tblidx %u ItemID %I64u. Player %u", req->hRefObject, pItem->GetID(), pItem->GetTblidx(), pItem->GetItemID(), cPlayer->GetCharID());
                        #	printf("%u %u %u %u \n", req->byApplyTargetCount, req->ahApplyTarget[0], req->ahApplyTarget[1], req->hTarget);

                        byTargetCount = req.byApplyTargetCount

                        if byTargetCount > pUseItemTbldat.byApply_Target_Max:
                            byTargetCount = pUseItemTbldat.byApply_Target_Max

                        cPlayer.SetItemCast(pItem.GetID())
                        pItem.UseItem(req.byKeyPlace, req.byKeyPos, byTargetCount, req.ahApplyTarget, pUseItemTbldat, req.hTarget)
                else:
                    resultcode = GAME_COMMON_CAN_NOT_FIND_TABLE_DATA
            else:
                resultcode = GAME_ITEM_NOT_FOUND
        else:
            resultcode = GAME_FAIL

        #printf("result: %u \n", resultcode);

        CNtlPacket packet(len(sGU_ITEM_USE_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_ITEM_USE_RES
        res.wResultCode = resultcode
        res.byPlace = req.byPlace
        res.byPos = req.byPos
        res.byKeyPlace = req.byKeyPlace
        res.byKeyPos = req.byKeyPos
        res.tblidxItem = itemTblidx
        packet.SetPacketLen(len(sGU_ITEM_USE_RES))
        g_pApp.Send(GetHandle(), packet)
    else:
        ERR_LOG(LOG_HACK, "Player: %u seems to be location hacking. CurLoc: %f, %f, %f NewLoc: %f %f %f", cPlayer.GetCharID(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().y, cPlayer.GetCurLoc().z, vLoc.x, vLoc.y, vLoc.z)



#--------------------------------------------------------------------------------------//
#		LOAD QUICK TELEPORT
#--------------------------------------------------------------------------------------//
def RecvLoadQuickTeleportReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    pItem = cPlayer.GetPlayerItemContainer().GetItem(req.byPlace, req.byPos)

    if pItem == None or pItem.GetCount() == 0 or pItem.GetTbldat().byItem_Type != ITEM_TYPE_QUICK_TELEPORT or pItem.IsLocked() or IsInvenContainer(pItem.GetPlace()) == False:
        CNtlPacket packet(len(sGU_QUICK_TELEPORT_LOAD_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_QUICK_TELEPORT_LOAD_RES
        res.wResultCode = GAME_QUICK_TELEPORT_ITEM_NOT_FOUND
        packet.SetPacketLen(len(sGU_QUICK_TELEPORT_LOAD_RES))
        g_pApp.Send(GetHandle(), packet)
    else:
        #check if teleport data already loaded. If not we load them.
        if cPlayer.IsQuickTeleportLoaded() == False:
            cPlayer.LoadQuickTeleportFromDB()
        else:
            cPlayer.LoadQuickTeleport()

#--------------------------------------------------------------------------------------//
#		UPDATE QUICK TELEPORT
#--------------------------------------------------------------------------------------//
def RecvUpdateQuickTeleportReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_QUICK_TELEPORT_UPDATE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_QUICK_TELEPORT_UPDATE_RES

    pItem = cPlayer.GetPlayerItemContainer().GetItem(req.hHandle)

    if pItem == None or pItem.GetCount() == 0 or req.bySlot >= NTL_QUICK_PORTAL_MAX_COUNT:
        res.wResultCode = GAME_QUICK_TELEPORT_ITEM_NOT_FOUND
    elif IsInvenContainer(pItem.GetPlace()) == False:
        res.wResultCode = GAME_FAIL
    elif pItem.IsLocked():
        res.wResultCode = GAME_ITEM_IS_LOCK
    elif pItem.GetTbldat().byItem_Type != ITEM_TYPE_QUICK_TELEPORT:
        res.wResultCode = GAME_QUICK_TELEPORT_ITEM_NOT_FOUND
    elif cPlayer.IsQuickTeleportLoaded() == False:
        res.wResultCode = GAME_FAIL
    elif cPlayer.GetCurWorld() == None:
        res.wResultCode = GAME_WORLD_NOT_FOUND
    elif cPlayer.GetCurWorld().GetTbldat().bDynamic == True:
        res.wResultCode = GAME_FAIL
    else:
        res.wResultCode = GAME_SUCCESS
        res.aData.bySlotNum = req.bySlot
        res.aData.worldTblidx = cPlayer.GetWorldTblidx()
        res.aData.mapNameTblidx = GetNaviEngine().GetTextAllIndex(cPlayer.GetCurWorld().GetNaviInstanceHandle(), cPlayer.GetCurLoc().x, cPlayer.GetCurLoc().z)

        cPlayer.GetCurLoc().CopyTo(res.aData.vLoc)

        ti: "SYSTEMTIME" = None
        GetLocalTime(ti)
        res.aData.tSaveTime.day = ti.wDay
        res.aData.tSaveTime.hour = ti.wHour
        res.aData.tSaveTime.minute = ti.wMinute
        res.aData.tSaveTime.month = ti.wMonth
        res.aData.tSaveTime.second = ti.wSecond
        res.aData.tSaveTime.year = ti.wYear

        cPlayer.AddQuickTeleport(res.aData, req.bySlot)

    packet.SetPacketLen(len(sGU_QUICK_TELEPORT_UPDATE_RES))
    app.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#		DELETE QUICK TELEPORT
#--------------------------------------------------------------------------------------//
def RecvDelQuickTeleportReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_QUICK_TELEPORT_DEL_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_QUICK_TELEPORT_DEL_RES
    res.bySlot = req.bySlot

    pItem = cPlayer.GetPlayerItemContainer().GetItem(req.hHandle)
    if pItem and pItem.GetCount() > 0 and req.bySlot < NTL_QUICK_PORTAL_MAX_COUNT:
        if pItem.IsLocked():
            res.wResultCode = GAME_ITEM_IS_LOCK
        elif IsInvenContainer(pItem.GetPlace()) == False:
            res.wResultCode = GAME_FAIL
        elif pItem.GetTbldat().byItem_Type != ITEM_TYPE_QUICK_TELEPORT:
            res.wResultCode = GAME_QUICK_TELEPORT_ITEM_NOT_FOUND
        elif cPlayer.IsQuickTeleportLoaded() and cPlayer.DelQuickTeleportData(req.bySlot):
            res.wResultCode = GAME_SUCCESS

            CNtlPacket pQry(len(sGQ_QUICK_TELEPORT_DEL_REQ))
            qRes = pQry.GetPacketData()
            qRes.wOpCode = GQ_QUICK_TELEPORT_DEL_REQ
            qRes.charId = cPlayer.GetCharID()
            qRes.bySlot = req.bySlot
            pQry.SetPacketLen(len(sGQ_QUICK_TELEPORT_DEL_REQ))
            app.SendTo(app.GetQueryServerSession(), pQry)
        else:
            res.wResultCode = GAME_FAIL
    else:
        res.wResultCode = GAME_FAIL

    packet.SetPacketLen(len(sGU_QUICK_TELEPORT_DEL_RES))
    app.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#		USE QUICK TELEPORT (TELEPORT)
#--------------------------------------------------------------------------------------//
def RecvUseQuickTeleportReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    rescode = GAME_SUCCESS

    pItem = cPlayer.GetPlayerItemContainer().GetItem(req.hHandle)
    if pItem and pItem.GetCount() > 0 and req.bySlot < NTL_QUICK_PORTAL_MAX_COUNT:
        destLoc: "CNtlVector" = None
        destWorldID = INVALID_WORLDID

        if pItem.IsLocked():
            rescode = GAME_ITEM_IS_LOCK
        elif IsInvenContainer(pItem.GetPlace()) == False:
            rescode = GAME_FAIL
        elif pItem.GetTbldat().byItem_Type != ITEM_TYPE_QUICK_TELEPORT:
            rescode = GAME_QUICK_TELEPORT_ITEM_NOT_FOUND
        elif cPlayer.GetPcIsFreeBattle():
            rescode = GAME_ITEM_CANT_USE_NOW
        elif cPlayer.IsQuickTeleportLoaded() == False:
            rescode = GAME_ITEM_CANT_USE_NOW
        elif cPlayer.GetCurWorld() == None or cPlayer.GetCurWorld().GetRuleType() != GAMERULE_NORMAL:
            rescode = GAME_ITEM_CANT_USE_NOW
        elif cPlayer.GetDragonballScrambleBallFlag() != 0:
            rescode = GAME_CAN_NOT_TELEPORT
        elif cPlayer.GetCombatMode():
            rescode = GAME_CAN_NOT_TELEPORT
        else:
            telinfo = cPlayer.GetQuickTeleportData(req.bySlot)

            if telinfo == None:
                rescode = GAME_QUICK_TELEPORT_INFO_NOT_FOUND
            else:
                destLoc.operator=(telinfo.vLoc)
                destWorldID = telinfo.worldTblidx

        if rescode == GAME_SUCCESS:  #Teleport if everything ok
            pItem.SetCount(pItem.GetCount() - 1, False, True)
            cPlayer.StartTeleport(destLoc, cPlayer.GetCurDir(), destWorldID, TELEPORT_TYPE_QUICK_TELEPORT)
    else:
        rescode = GAME_QUICK_TELEPORT_ITEM_NOT_FOUND


    CNtlPacket packet(len(sGU_QUICK_TELEPORT_USE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_QUICK_TELEPORT_USE_RES
    res.wResultCode = rescode
    res.bySlot = req.bySlot
    packet.SetPacketLen(len(sGU_QUICK_TELEPORT_USE_RES))
    g_pApp.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		REVIVE CHARACTER WITH ITEM
#--------------------------------------------------------------------------------------//
def RecvCrescentPopoRevivalReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()
    resultcode = GAME_SUCCESS

    pTableData = None
    item = None

    if IsInvenContainer(req.byPlace) == False:
        resultcode = GAME_FAIL
    elif not cPlayer.IsFainting():
        resultcode = GAME_FAIL
        ERR_LOG(LOG_GENERAL, "ERROR: USER IS NOT IN FAINT. CHAR ID %u STATE ID %u", cPlayer.GetCharID(), cPlayer.GetCharStateID())
    elif cPlayer.GetCurWorld() and cPlayer.GetCurWorld().GetTbldat().bDynamic:
        resultcode = GAME_FAIL
    else:
        item = cPlayer.GetPlayerItemContainer().GetItem(req.byPlace, req.byPos)
        if item == None or item.GetCount() == 0 or item.GetTbldat().byItem_Type != ITEM_TYPE_CRESCENT_POPO:
            resultcode = GAME_ITEM_NOT_FOUND
        elif item.IsLocked():
            resultcode = GAME_ITEM_IS_LOCK
        else:
            pTableData = g_pTableContainer.GetUseItemTable().FindData(item.GetTbldat().Use_Item_Tblidx)
            if pTableData == None:
                resultcode = GAME_ITEM_NOT_FOUND
                ERR_LOG(LOG_USER, "Cant find USE_ITEM_TBLDAT. Player %u", cPlayer.GetCharID())

    CNtlPacket packet(len(sGU_CHAR_CRESCENT_POPO_REVIVAL_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHAR_CRESCENT_POPO_REVIVAL_RES
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_CHAR_CRESCENT_POPO_REVIVAL_RES))
    g_pApp.Send(GetHandle(), packet)

    if resultcode == GAME_SUCCESS:
        item.SetCount(item.GetCount() - 1, False, True)

        cPlayer.Revival(cPlayer.GetCurLoc(), cPlayer.GetWorldID(), REVIVAL_TYPE_CURRENT_POSITION)

        cPlayer.UpdateCurLP(cPlayer.GetMaxLP() * pTableData.aSystem_Effect_Value[0] / 100, True, False)

        if pTableData.aSystem_Effect_Value[1] != 0:
            cPlayer.UpdateCurEP((cPlayer.GetMaxEP() * pTableData.aSystem_Effect_Value[1] / 100), True, False)

#--------------------------------------------------------------------------------------//
#		RENAME CHARACTER BY ITEM
#--------------------------------------------------------------------------------------//
def RecvCharRenameReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()
    resultcode = GAME_SUCCESS

    if IsInvenContainer(req.byPlace):
        chname = Ntl_WC2MB(req.awchCharName)
        charname = chname

        item = cPlayer.GetPlayerItemContainer().GetItem(req.byPlace, req.byPos)
        if item == None or item.GetCount() == 0 or item.GetTbldat().byItem_Type != ITEM_TYPE_CHARACTER_NAME_CHANGE:
            resultcode = GAME_ITEM_NOT_FOUND
        elif item.IsLocked():
            resultcode = GAME_ITEM_IS_LOCK
        elif charname.length() < NTL_MIN_SIZE_CHAR_NAME:
            resultcode = GAME_CHARACTER_TOO_SHORT_NAME
        elif charname.length() > NTL_MAX_SIZE_CHAR_NAME:
            resultcode = GAME_CHARACTER_TOO_LONG_NAME
        elif charname.find_first_not_of("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ01234567890") != str.npos:
            resultcode = GAME_CHARACTER_NAME_HAS_INVALID_CHARACTER
        else:
            item.SetLocked(True)

            CNtlPacket pQry(len(sGQ_CHARACTER_RENAME_REQ))
            qRes = pQry.GetPacketData()
            qRes.wOpCode = GQ_CHARACTER_RENAME_REQ
            qRes.charId = cPlayer.GetCharID()
            qRes.accountId = cPlayer.GetAccountID()
            qRes.byPlace = req.byPlace
            qRes.byPos = req.byPos
            qRes.handle = cPlayer.GetID()
            qRes.itemId = item.GetItemID()
            NTL_SAFE_WCSCPY(qRes.wszCharName, req.awchCharName)
            pQry.SetPacketLen(len(sGQ_CHARACTER_RENAME_REQ))
            app.SendTo(app.GetQueryServerSession(), pQry)

            Ntl_CleanUpHeapString(chname)

            return

        Ntl_CleanUpHeapString(chname)
    else:
        resultcode = GAME_FAIL

    CNtlPacket packet(len(sGU_CHARACTER_RENAME_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHARACTER_RENAME_RES
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_CHARACTER_RENAME_RES))
    app.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		CHANGE ITEM OPTION
#--------------------------------------------------------------------------------------//
def RecvItemChangeOptionReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()
    resultcode = GAME_SUCCESS

    if IsInvenContainer(req.byItemPlace) and IsInvenContainer(req.byKitPlace):
        item = cPlayer.GetPlayerItemContainer().GetItem(req.byItemPlace, req.byItemPos)
        kit = cPlayer.GetPlayerItemContainer().GetItem(req.byKitPlace, req.byKitPos)
        if item == None or item.GetCount() == 0 or kit == None or kit.GetCount() == 0:
            resultcode = GAME_ITEM_NOT_FOUND
        elif item.IsLocked() or kit.IsLocked():
            resultcode = GAME_ITEM_IS_LOCK
        elif CanChangeOption(item.GetTbldat().byEquip_Type, item.GetRank(), item.GetRestrictState(), item.GetTbldat().byNeed_Min_Level) == False:
            resultcode = GAME_FAIL
        elif item.NeedToIdentify():
            resultcode = GAME_FAIL
        elif kit.NeedToIdentify():
            resultcode = GAME_FAIL
        elif kit.GetTbldat().byItem_Type != ITEM_TYPE_CHANGE_OPTION_KIT:
            resultcode = GAME_ITEM_NOT_FOUND
            ERR_LOG(LOG_USER, "Player %u hacker. Item is not option kit. Item tblidx %u byItem_Type %u", cPlayer.GetCharID(), kit.GetTblidx(), kit.GetTbldat().byItem_Type)
        else:
            app = g_pApp

            CNtlPacket packet(len(sGQ_ITEM_CHANGE_OPTION_REQ))
            res = packet.GetPacketData()
            res.wOpCode = GQ_ITEM_CHANGE_OPTION_REQ

            if kit.GetTblidx() == 11120093:  #11120093 = silver box id. Generate random value for selected option
                if req.wOptionIndex == INVALID_WORD:  #silver box requires a selected option
                    resultcode = GAME_FAIL
                elif CItem.ChangeOption(req.wOptionIndex, item.GetTbldat(), item.GetRank(), res.sItemOptionSet) == False:
                    resultcode = GAME_FAIL
            else:  #brown box. Generate random value for all options
                if CItem.ChangeOption(INVALID_WORD, item.GetTbldat(), item.GetRank(), res.sItemOptionSet) == False:
                    resultcode = GAME_FAIL


            if resultcode == GAME_SUCCESS:
                res.byItemPlace = req.byItemPlace
                res.byItemPos = req.byItemPos
                res.byKitPlace = req.byKitPlace
                res.byKitPos = req.byKitPos
                res.byKitStack = kit.GetCount()
                res.charId = cPlayer.GetCharID()
                res.handle = cPlayer.GetID()
                res.ItemId = item.GetItemID()
                res.KitItemId = kit.GetItemID()
                packet.SetPacketLen(len(sGQ_ITEM_CHANGE_OPTION_REQ))
                app.SendTo(app.GetQueryServerSession(), packet)

                kit.SetLocked(True)
                item.SetLocked(True)

                kit.SetCount(kit.GetCount() - 1, False, False, False)

                return
    else:
        resultcode = GAME_FAIL

    CNtlPacket packet2(len(sGU_ITEM_CHANGE_OPTION_RES))
    res2 = packet2.GetPacketData()
    res2.wOpCode = GU_ITEM_CHANGE_OPTION_RES
    res2.byItemPlace = req.byItemPlace
    res2.byItemPos = req.byItemPos
    res2.byKitPlace = req.byKitPlace
    res2.byKitPos = req.byKitPos
    res2.wResultCode = resultcode
    packet2.SetPacketLen(len(sGU_ITEM_CHANGE_OPTION_RES))
    g_pApp.Send(GetHandle(), packet2)

#--------------------------------------------------------------------------------------//
#		ADD BALL TO DOGI
#--------------------------------------------------------------------------------------//
def RecvItemSocketInsertBeadReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()
    resultcode = GAME_SUCCESS

    item = None
    bead = None

    if IsInvenContainer(req.byBeadPlace) and (IsInvenContainer(req.byItemPlace) or IsEquipContainer(req.byItemPlace)):
        item = cPlayer.GetPlayerItemContainer().GetItem(req.byItemPlace, req.byItemPos)
        bead = cPlayer.GetPlayerItemContainer().GetItem(req.byBeadPlace, req.byBeadPos)
        if item == None or item.GetCount() == 0 or bead == None or bead.GetCount() == 0:
            resultcode = GAME_ITEM_NOT_FOUND
        elif item.IsLocked(False) or bead.IsLocked(False):
            resultcode = GAME_ITEM_IS_LOCK
        else:
            if bead.GetTbldat().byItem_Type != ITEM_TYPE_BEAD:  #check if its not a dogi ball
                resultcode = GAME_ITEM_NOT_BEAD
            elif item.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_INSERT_BEAD:  #check if socket already in use
                resultcode = GAME_ITEM_NOT_SOCKET
            elif item.GetTbldat().byItem_Type != ITEM_TYPE_COSTUME_SET and item.GetTbldat().byItem_Type != ITEM_TYPE_COSTUME_HAIR_STYLE and item.GetTbldat().byItem_Type != ITEM_TYPE_COSTUME_MASK and item.GetTbldat().byItem_Type != ITEM_TYPE_COSTUME_HAIR_ACCESSORY and item.GetTbldat().byItem_Type != ITEM_TYPE_COSTUME_BACK_ACCESSORY:
                resultcode = GAME_ITEM_CANNOT_INSERT_BEAD_BY_NO_MATCH_ITEM
                ERR_LOG(LOG_GENERAL, "Error item %u item_type %u is not a costume.", item.GetTblidx(), item.GetTbldat().byItem_Type)
            else:
                if Dbo_CheckProbability(20):  #check if fail
                    resultcode = GAME_ITEM_INSERT_BEAD_FAIL_AND_DEL
            #	printf("bead->GetTbldat()->byItem_Type %u item->GetTbldat()->byItem_Type %u \n", bead->GetTbldat()->byItem_Type, item->GetTbldat()->byItem_Type);
    else:
        resultcode = GAME_ITEM_POSITION_FAIL

    CNtlPacket packet(len(sGU_ITEM_SOCKET_INSERT_BEAD_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_ITEM_SOCKET_INSERT_BEAD_RES
    res.byBeadPlace = req.byBeadPlace
    res.byBeadPos = req.byBeadPos
    res.byItemPlace = req.byItemPlace
    res.byItemPos = req.byItemPos

    if resultcode == GAME_ITEM_INSERT_BEAD_FAIL_AND_DEL:
        memcpy(res.sItemRandomOption[0], item.GetOptionSet().aRandomOption[6], len(sITEM_RANDOM_OPTION))
        memcpy(res.sItemRandomOption[1], item.GetOptionSet().aRandomOption[7], len(sITEM_RANDOM_OPTION))
        res.byRestrictState = item.GetRestrictState()
        res.byDurationType = item.GetDurationtype()
        res.nUseStartTime = 0
        res.nUseEndTime = 0

        res.byBeadRemainStack = bead.GetCount() - 1
        bead.SetCount(res.byBeadRemainStack, False, True)
    elif resultcode == GAME_SUCCESS:
        resultcode = item.InsertSocketBead(bead)  #insert bead aka dogi ball
        if resultcode == GAME_SUCCESS:
            # If item is equipped, make sure to recalculate stats.
            if item.IsEquipped():
                cPlayer.GetCharAtt().CalculateAll()
            return

    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_ITEM_SOCKET_INSERT_BEAD_RES))
    g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		REMOVE DOGI BALL FROM DOGI SOCKET
#--------------------------------------------------------------------------------------//
def RecvItemSocketDestroyBeadReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()
    resultcode = GAME_ITEM_NOT_FOUND

    if IsInvenContainer(req.byItemPlace):
        pItem = cPlayer.GetPlayerItemContainer().GetItem(req.byItemPlace, req.byItemPos)
        if pItem and pItem.GetCount() > 0:
            if pItem.IsLocked():
                resultcode = GAME_ITEM_IS_LOCK
            else:
                pItem.DestroySocketBead(False)
                return

    CNtlPacket packet(len(sGU_ITEM_SOCKET_DESTROY_BEAD_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_ITEM_SOCKET_DESTROY_BEAD_RES
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_ITEM_SOCKET_DESTROY_BEAD_RES))
    g_pApp.Send(GetHandle(), packet)

def RecvDynamicFieldSystemBossPositionReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    g_pDynamicFieldSystemEvent.GetBosses(cPlayer)

def RecvEventRewardLoadReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    wResultCode = GAME_SUCCESS

    pNpc = g_pObjectManager.GetNpc(req.hNpcHandle)
    if pNpc == None or pNpc.IsNPC() == False:
        wResultCode = GAME_TARGET_NOT_FOUND
    elif pNpc.IsInRange(cPlayer, DBO_DISTANCE_CHECK_TOLERANCE) == False:
        wResultCode = GAME_TARGET_TOO_FAR
    elif pNpc.HasFunction(NPC_FUNC_FLAG_EVENT_NPC) == False:
        wResultCode = GAME_TARGET_HAS_NOT_FUNCTION

    if wResultCode == GAME_SUCCESS:
        if cPlayer.NeedEventRewardLoad(app.GetCurTickCount()):
            cPlayer.SetLastEventRewardLoad(app.GetCurTickCount())

            CNtlPacket packet(len(sGQ_EVENT_REWARD_LOAD_REQ))
            res = packet.GetPacketData()
            res.wOpCode = GQ_EVENT_REWARD_LOAD_REQ
            res.accountId = cPlayer.GetAccountID()
            res.charId = cPlayer.GetCharID()
            res.handle = cPlayer.GetID()
            app.SendTo(app.GetQueryServerSession(), packet)
        else:  # load current shit
            cPlayer.LoadExistingEventReward()
    else:
        CNtlPacket pRes(len(sGU_EVENT_REWARD_LOAD_RES))
        rRes = pRes.GetPacketData()
        rRes.wOpCode = GU_EVENT_REWARD_LOAD_RES
        rRes.wResultCode = wResultCode
        app.Send(cPlayer.GetClientSessionID(), pRes)

def RecvEventRewardSelectReq(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    app = g_pApp

    req = pPacket.GetPacketData()

    wResultCode = GAME_SUCCESS

    pEventTbldat = None
    pItemTbldat = None

    pNpc = g_pObjectManager.GetNpc(req.hNpcHandle)
    if pNpc == None or pNpc.IsNPC() == False:
        wResultCode = GAME_TARGET_NOT_FOUND
    elif pNpc.IsInRange(cPlayer, DBO_DISTANCE_CHECK_TOLERANCE) == False:
        wResultCode = GAME_TARGET_TOO_FAR
    elif pNpc.HasFunction(NPC_FUNC_FLAG_EVENT_NPC) == False:
        wResultCode = GAME_TARGET_HAS_NOT_FUNCTION
    elif cPlayer.HasEventReward(req.eventTblidx, cPlayer.GetCharID()) == False:
        wResultCode = GAME_TARGET_HAS_NOT_FUNCTION
    elif cPlayer.GetPlayerItemContainer().CountEmptyInventory() == 0:
        wResultCode = GAME_ITEM_INVEN_FULL
    else:
        pEventTbldat = g_pTableContainer.GetEventSystemTable().FindData(req.eventTblidx)
        if pEventTbldat:
            pItemTbldat = g_pTableContainer.GetItemTable().FindData(pEventTbldat.aIndex)
            if pItemTbldat == None:
                wResultCode = GAME_ITEM_NOT_FOUND
        else:
            wResultCode = GAME_COMMON_CAN_NOT_FIND_TABLE_DATA

    if wResultCode == GAME_SUCCESS:
        #remove event reward
        cPlayer.EraseEventReward(req.eventTblidx)

        CNtlPacket packet(len(sGQ_EVENT_REWARD_SELECT_REQ))
        res = packet.GetPacketData()
        res.wOpCode = GQ_EVENT_REWARD_SELECT_REQ
        res.eventTblidx = req.eventTblidx
        res.accountId = cPlayer.GetAccountID()
        res.charId = cPlayer.GetCharID()
        res.handle = cPlayer.GetID()

        std.pair<BYTE, BYTE> inv = cPlayer.GetPlayerItemContainer().GetEmptyInventory()

        cPlayer.GetPlayerItemContainer().AddReservedInventory(inv.first, inv.second)

        res.sItem.Init()

        res.sItem.charId = cPlayer.GetCharID()
        res.sItem.itemNo = pItemTbldat.tblidx
        res.sItem.byStackcount = 1  # adwSetting[0] is the receiver type (1 character, 2 account), not a count
        res.sItem.byPlace = inv.first
        res.sItem.byPosition = inv.second
        res.sItem.byCurrentDurability = pItemTbldat.byDurability
        res.sItem.byRank = pItemTbldat.byRank
        res.sItem.bNeedToIdentify = False
        res.sItem.byRestrictState = GetDefaultRestrictState(pItemTbldat.byRestrictType, pItemTbldat.byItem_Type, True)
        res.sItem.sOptionSet.Init()
        res.sItem.byDurationType = pItemTbldat.byDurationType

        if pItemTbldat.bIsCanHaveOption and pItemTbldat.Item_Option_Tblidx != INVALID_TBLIDX:
            res.sItem.sOptionSet.aOptionTblidx[0] = pItemTbldat.Item_Option_Tblidx

        if pItemTbldat.byDurationType == eDURATIONTYPE_FLATSUM:
            res.sItem.nUseStartTime = app.GetTime()
            res.sItem.nUseEndTime = res.sItem.nUseStartTime + pItemTbldat.dwUseDurationMax

        app.SendTo(app.GetQueryServerSession(), packet)
    else:
        CNtlPacket pRes(len(sGU_EVENT_REWARD_SELECT_RES))
        rRes = pRes.GetPacketData()
        rRes.wOpCode = GU_EVENT_REWARD_SELECT_RES
        rRes.wResultCode = wResultCode
        app.Send(cPlayer.GetClientSessionID(), pRes)


#--------------------------------------------------------------------------------------//
#		CANCEL SKILL CASTING NFY
#--------------------------------------------------------------------------------------//
def RecvCancelSkillCastingNfy(self, pPacket) -> None:
    if not cPlayer or not cPlayer.IsInitialized():
        return

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGU_SKILL_CASTING_CANCELED_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_SKILL_CASTING_CANCELED_NFY

    if not cPlayer.IsCastingSkill():
        res.wResultCode = GAME_FAIL
    else:
        cPlayer.SendCharStateStanding()

    res.handle = cPlayer.GetID()
    packet.SetPacketLen(len(sGU_SKILL_CASTING_CANCELED_NFY))
    cPlayer.Broadcast(packet)
