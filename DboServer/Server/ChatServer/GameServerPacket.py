# -*- coding: utf-8 -*-
"""
DboServer/Server/ChatServer/GameServerPacket.py

Python module, lovingly hand-ported from `DboServer/Server/ChatServer/GameServerPacket.cpp` (2072 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ChatServer import *  # noqa: F403 (it is fine)
from NtlPacketTQ import *  # noqa: F403 (it is fine)
from NtlPacketTU import *  # noqa: F403 (it is fine)
from AuctionHouse import *  # noqa: F403 (it is fine)
from DojoManager import *  # noqa: F403 (it is fine)
from Party import *  # noqa: F403 (it is fine)
from GuildManager import *  # noqa: F403 (it is fine)
from NtlPacketGT import *  # noqa: F403 (it is fine)
from NtlPacketTG import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from DojoWar import *  # noqa: F403 (it is fine)


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def OnInvalid(self, pPacket) -> None:
    pass  # TODO(snake): port the rest of this


#--------------------------------------------------------------------------------------//
#		RECEIVE GAME INFO FROM GAME SERVER
#--------------------------------------------------------------------------------------//
def RecGameInfo(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    SetChannelID(req.serverChannelId)
    g_pServerInfoManager.AddGameServerChannel(req.serverChannelId, self.GetHandle())


#--------------------------------------------------------------------------------------//
#		RECEIVE WORLD CREATE FROM GAME SERVER
#--------------------------------------------------------------------------------------//
def RecWorldCreateNfy(self, pPacket) -> None:
    pass  # TODO(snake): port the rest of this


#--------------------------------------------------------------------------------------//
#		RECEIVE WORLD DESTROY FROM GAME SERVER
#--------------------------------------------------------------------------------------//
def RecWorldDestroyNfy(self, pPacket) -> None:
    pass  # TODO(snake): port the rest of this


#--------------------------------------------------------------------------------------//
#		RECEIVE USER ENTER GAME FROM GAME SERVER
#--------------------------------------------------------------------------------------//
def RecUserEnterGame(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    pPlayer = g_pPlayerManager.FindPlayerWithAccID(req.accountId)

    if pPlayer == None:
        pPlayer = g_pPlayerManager.CreatePlayer(req.accountId)

    pPlayer.SetCharID(req.charId)
    pPlayer.SetAccountID(req.accountId)
    pPlayer.SetClass(req.byClass)
    pPlayer.SetLevel(req.byLevel)
    pPlayer.SetRace(req.byRace)
    pPlayer.SetReputation(req.dwReputation)
    pPlayer.SetID(req.hHandle)
    pPlayer.SetCharName(req.awchName)
    pPlayer.SetWorldID(req.worldId)
    pPlayer.SetLocation(req.vCurrentPosition)
    pPlayer.SetGuildID(req.guildId)
    pPlayer.SetMapNameTblidx(req.mapNameTblidx)
    pPlayer.SetWaguMachineCoin(req.wWaguWaguCoin)
    pPlayer.SetEventMachineCoin(req.wEventCoin)

    pPlayer.SetChannel(req.channelId)
    pPlayer.SetWaguWaguPoints(req.dwWaguPoints)


    if req.bForSyncCommunity:  #I guess only when we sync. Otherwise it wouldnt be required
        CNtlPacket packet(len(sTG_USER_ENTER_GAME_ACK))
        res = packet.GetPacketData()
        res.wOpCode = TG_USER_ENTER_GAME_ACK
        res.wResultCode = GAME_SUCCESS
        res.accountId = req.accountId
        res.bForSyncCommunity = req.bForSyncCommunity

        g_pServerInfoManager.GenerateAuthKey(res.abyAuthKey, req.accountId)

        packet.SetPacketLen(len(sTG_USER_ENTER_GAME_ACK))
        g_pApp.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		RECEIVE USER LEAVE GAME FROM GAME SERVER
#--------------------------------------------------------------------------------------//
def RecUserLeaveGame(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    pPlayer = g_pPlayerManager.FindPlayerWithAccID(req.accountId)
    if pPlayer and pPlayer.GetClientSession():
        pDojo = g_pDojoManager.GetDojo(pPlayer.GetGuildID())
        if pDojo:
            if pDojo.GetWarRequest() and pDojo.GetWarInProgress() == False and pDojo.GetDojoData().challengeGuildId != INVALID_GUILDID:
                pDojo.BeginWarPreparation()

        if req.bIsKickOut or req.eCharLeavingType != CHARLEAVING_CHANNEL_CHANGE:
            pSession = pPlayer.GetClientSession()
            g_pPlayerManager.RemovePlayer(req.accountId)

            pSession.Disconnect(False)
        else:
            pPlayer.SetChannel(req.destGameServerChannelID)
            pPlayer.SetReadyForCommunityServer(False)
            pPlayer.SetCanLoadFromDB(True)

#--------------------------------------------------------------------------------------//
#		RECEIVE USER AUTH KEY GAME SERVER
#--------------------------------------------------------------------------------------//
def RecvUserAuthKeyCreatedNfy(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    g_pServerInfoManager.StoreAuthKey(req.abyAuthKey, req.accountId)

    CNtlPacket packet(len(sTG_USER_AUTH_KEY_CREATED_ACK))
    res = packet.GetPacketData()
    res.wOpCode = TG_USER_AUTH_KEY_CREATED_ACK
    res.wResultCode = GAME_SUCCESS
    res.accountId = req.accountId
    memcpy(res.abyAuthKey, req.abyAuthKey, NTL_MAX_SIZE_AUTH_KEY)
    packet.SetPacketLen(len(sTG_USER_AUTH_KEY_CREATED_ACK))
    g_pApp.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		RECEIVE PC POS FROM GAME SERVER
#--------------------------------------------------------------------------------------//
def RecUpdatePcPos(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    player = g_pPlayerManager.FindPlayerWithAccID(req.accountId)
    if player:
        player.SetWorldID(req.worldId)
        player.SetLocation(req.vCurrentPosition)

        #if map name changed then send to friend, guild & store
        if player.GetMapNameTblidx() != req.mapNameTblidx:
            player.SetMapNameTblidx(req.mapNameTblidx)

            player.UpdateFriendInfo(eFRIEND_CHANGE_TYPE_POSITION, req.mapNameTblidx)

            if player.GetGuild():
                player.GetGuild().UpdateMemberInfoMapName(player.GetCharID(), req.mapNameTblidx)

#--------------------------------------------------------------------------------------//
#		RECEIVE PC CLASS FROM GAME SERVER
#--------------------------------------------------------------------------------------//
def RecUpdatePcClass(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    player = g_pPlayerManager.FindPlayerWithAccID(req.accountId)
    if player:
        player.SetClass(req.byNewClass)

        #send to friend
        player.UpdateFriendInfo(eFRIEND_CHANGE_TYPE_CLASS,req.byNewClass)

        #send to guild
        if player.GetGuild():
            player.GetGuild().UpdateMemberInfoClass(player.GetCharID(), req.byNewClass)

#--------------------------------------------------------------------------------------//
#		RECEIVE PC LEVEL FROM GAME SERVER
#--------------------------------------------------------------------------------------//
def RecUpdatePcLevel(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    player = g_pPlayerManager.FindPlayerWithAccID(req.accountId)
    if player:
        player.SetLevel(req.byNewLevel)

        #send to friend
        player.UpdateFriendInfo(eFRIEND_CHANGE_TYPE_LEVEL,req.byNewLevel)

        #send to guild
        if player.GetGuild():
            player.GetGuild().UpdateMemberInfoLevel(player.GetCharID(), req.byNewLevel)

#--------------------------------------------------------------------------------------//
#		RECEIVE PC REPUTATION FROM GAME SERVER
#--------------------------------------------------------------------------------------//
def RecUpdatePcReputation(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    player = g_pPlayerManager.FindPlayerWithAccID(req.accountId)
    if player:
        player.SetReputation(req.dwNewReputation)

        #send to guild
        if player.GetGuild():
            player.GetGuild().UpdateMemberInfoReputation(player.GetCharID(), req.dwNewReputation)

#--------------------------------------------------------------------------------------//
#		RECEIVE PC PUNISH FROM GAME SERVER
#--------------------------------------------------------------------------------------//
def RecUpdatePcPunish(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    app = g_pApp

    player = g_pPlayerManager.FindPlayerByName(req.awchCharName)
    if player:
        if req.dwDurationInMinute > 0:  #check if we mute
            player.SetMuteDuration(req.dwDurationInMinute * 60 * 1000)  #convert minutes to milliseconds

            CNtlPacket packet(len(sTQ_MUTE_PLAYER_NFY))
            res = packet.GetPacketData()
            res.wOpCode = TQ_MUTE_PLAYER_NFY
            res.accountId = req.accountId
            res.dwDurationInMinute = req.dwDurationInMinute
            NTL_SAFE_WCSCPY(res.awchGmCharName, req.awchGmCharName)
            NTL_SAFE_WCSCPY(res.awchCharName, req.awchCharName)
            NTL_SAFE_WCSCPY(res.wchReason, req.wchReason)
            res.charId = player.GetCharID()
            packet.SetPacketLen(len(sTQ_MUTE_PLAYER_NFY))
            app.SendTo(app.GetQueryServerSession(), packet)
        else:  # unmute
            player.SetMuteDuration(0)
            player.Unmute()
    else:
        if req.dwDurationInMinute > 0:  #check if we mute
            CNtlPacket packet(len(sTQ_MUTE_PLAYER_NFY))
            res = packet.GetPacketData()
            res.wOpCode = TQ_MUTE_PLAYER_NFY
            res.accountId = req.accountId
            res.dwDurationInMinute = req.dwDurationInMinute
            NTL_SAFE_WCSCPY(res.awchGmCharName, req.awchGmCharName)
            NTL_SAFE_WCSCPY(res.awchCharName, req.awchCharName)
            NTL_SAFE_WCSCPY(res.wchReason, req.wchReason)
            res.charId = INVALID_CHARACTERID
            packet.SetPacketLen(len(sTQ_MUTE_PLAYER_NFY))
            app.SendTo(app.GetQueryServerSession(), packet)


#--------------------------------------------------------------------------------------//
#		SWITCH GAMESERVER CHANNEL
#--------------------------------------------------------------------------------------//
def RecvConnectChannelChangeReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    wResultcode = GAME_SUCCESS


    #Currently disabled because we do not send game server data to the chat server yet
    # sSERVER_CHANNEL_INFO* pChannel = g_pServerInfoManager->GetServerChannelInfo(req->gameServerIndex, req->gameServerChannelID);
    # if (pChannel == NULL)
    # wResultcode = GAME_WRONG_SERVER_CHANNEL_HAS_BEEN_SPECIFIED;
    # else if (pChannel->byServerStatus != DBO_SERVER_STATUS_UP)
    # wResultcode = GAME_SERVER_LOCKED;
    # else if (pChannel->dwLoad >= pChannel->dwMaxLoad)
    # wResultcode = GAME_CANNOT_CONNECT_TARGET_CHANNEL_FULL;
    # else
    # {

    pPlayer = g_pPlayerManager.FindPlayerWithAccID(req.accountID)
    if pPlayer == None or pPlayer.GetPcInitState() == False:
        wResultcode = GAME_CANNOT_CONNECT_DUE_TO_INVAlID_CHARACTER
    elif pPlayer.GetCharID() != req.characterID:
        wResultcode = GAME_CANNOT_CONNECT_DUE_TO_INVAlID_CHARACTER
    else:
        pPlayer.SetChannel(req.gameServerChannelID)  #set new channel id
        pPlayer.SetReadyForCommunityServer(False)
        pPlayer.SetCanLoadFromDB(True)

    #}

    #send request

    CNtlPacket packet(len(sTG_CONNECT_CHANNEL_CHANGE_RES))
    res = packet.GetPacketData()
    res.wOpCode = TG_CONNECT_CHANNEL_CHANGE_RES
    res.accountID = req.accountID
    res.characterID = req.characterID
    res.hObject = req.hObject
    res.wResultCode = wResultcode
    packet.SetPacketLen(len(sTG_CONNECT_CHANNEL_CHANGE_RES))
    g_pApp.Send(GetHandle(), packet)



#--------------------------------------------------------------------------------------//
#		RECEIVE PARTY CREATED
#--------------------------------------------------------------------------------------//
def RecvPartyCreated(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    g_pPartyManager.CreateParty(req.partyId, req.leaderCharId)


#--------------------------------------------------------------------------------------//
#		RECEIVE PARTY DISBANDED
#--------------------------------------------------------------------------------------//
def RecvPartyDisbanded(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    g_pPartyManager.DisbandParty(req.partyId)


#--------------------------------------------------------------------------------------//
#		RECEIVE USER JOIN PARTY
#--------------------------------------------------------------------------------------//
def RecvPartyMemberJoined(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    g_pPartyManager.AddMember(req.partyId, req.memberCharId)

#--------------------------------------------------------------------------------------//
#		RECEIVE USER LEAVE PARTY
#--------------------------------------------------------------------------------------//
def RecvPartyMemberLeft(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    g_pPartyManager.RemoveMember(req.partyId, req.memberCharId)

#--------------------------------------------------------------------------------------//
#		RECEIVE PARTY LEADER CHANGED NFY
#--------------------------------------------------------------------------------------//
def RecvPartyLeaderChanged(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    g_pPartyManager.ChangePartyLeader(req.partyId, req.newLeaderCharId)


#--------------------------------------------------------------------------------------//
#		RECEIVE USER CREATE GUILD
#--------------------------------------------------------------------------------------//
def RecPcCreateGuild(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    app = g_pApp
    wResultcode = GAME_SUCCESS
    pPlayer = g_pPlayerManager.FindPlayerWithCharID(req.creatorCharId)

    if pPlayer == None or pPlayer.GetPcInitState() == False:
        wResultcode = GAME_FAIL
    elif pPlayer.GetPartyID() == INVALID_PARTYID:
        wResultcode = GAME_PARTY_YOU_ARE_NOT_IN_PARTY
    else:
        namecheck = GetCharDB.Query("SELECT id FROM guilds WHERE guild_name= \"%s\" ", GetCharDB.EscapeWideString(req.wszGuildName).c_str())
        if namecheck:
            wResultcode = 2107  # GAME_GUILD_SAME_GUILD_NAME_EXIST
        elif CParty* pParty = g_pPartyManager.GetParty(pPlayer.GetPartyID()):
            CNtlPacket packet(len(sTQ_GUILD_CREATE_REQ))
            res = packet.GetPacketData()
            res.wOpCode = TQ_GUILD_CREATE_REQ
            res.byServerChannelIndex = pPlayer.GetChannel()
            NTL_SAFE_WCSCPY(res.wszGuildName, req.wszGuildName)
            res.qwGuildFunctionFlag = 0x01 << DBO_GUILD_FUNCTION_MAX_MEMBER_30 | DBO_GUILD_FUNCTION_MAX_SECOND_MASTER_1 | DBO_GUILD_FUNCTION_NOTICE_BOARD | DBO_GUILD_FUNCTION_POST | DBO_GUILD_FUNCTION_WAREHOUSE
            res.dwRequiredZenny = DBO_ZENNY_FOR_NEW_GUILD
            res.creatorAccountId = pPlayer.GetAccountID()
            res.partyId = pPlayer.GetPartyID()
            res.memberCharId[res.byMemberCount += 1] = pPlayer.GetCharID()
            pParty.FillMembersCharID(res.memberCharId, res.byMemberCount, pPlayer.GetCharID())
            packet.SetPacketLen(len(sTQ_GUILD_CREATE_REQ))
            app.SendTo(app.GetQueryServerSession(), packet)

            return
        else:
            wResultcode = GAME_PARTY_YOU_ARE_NOT_IN_PARTY

    CNtlPacket gamePacket0(len(sTG_GUILD_CREATE_RES))
    gameRes0 = gamePacket0.GetPacketData()
    gameRes0.wOpCode = TG_GUILD_CREATE_RES
    gameRes0.creatorCharId = req.creatorCharId
    gameRes0.wResultCode = wResultcode
    gamePacket0.SetPacketLen(len(sTG_GUILD_CREATE_RES))
    app.Send(GetHandle(), gamePacket0)
#--------------------------------------------------------------------------------------//
#		RECEIVE USER INVITE GUILD
#--------------------------------------------------------------------------------------//
def RecPcInviteGuild(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    invitor = g_pPlayerManager.FindPlayerWithCharID(req.invitorCharId)
    target = g_pPlayerManager.FindPlayerWithCharID(req.targetCharId)

    rescode = GAME_SUCCESS

    if target and target.GetPcInitState() and invitor and invitor.GetPcInitState():
        if target.GetGuild() or target.GetGuildID () != 0:
            rescode = COMMUNITY_GUILD_TARGET_IS_ALREADY_IN_A_GUILD
        elif target.GetGuildInvitedByID() != INVALID_CHARACTERID:
            rescode = COMMUNITY_GUILD_TARGET_ALREADY_HAS_INVITATION
        elif invitor.GetGuild() == None or invitor.GetGuildID() == 0:
            rescode = COMMUNITY_GUILD_YOU_DONT_BELONG_TO_GUILD
        elif invitor.GetGuild().GetTotalMemberCount() >= Dbo_GetMaxGuildMemberCount(invitor.GetGuild().GetInfo().qwGuildFunctionFlag):
            rescode = COMMUNITY_GUILD_MAX_NUMBER_OF_MEMBERS
        else:
            target.SetGuildInvitedByID(req.invitorCharId)

            #send request
            CNtlPacket packet(len(sTU_GUILD_INVITED_NFY))
            res = packet.GetPacketData()
            res.wOpCode = TU_GUILD_INVITED_NFY
            NTL_SAFE_WCSCPY(res.wszGuildName, invitor.GetGuild().GetGuildName())
            packet.SetPacketLen( len(sTU_GUILD_INVITED_NFY) )
            g_pApp.Send(target.GetClientSessionID(), packet)
    else:
        rescode = GAME_TARGET_NOT_FOUND

    CNtlPacket gPacket(len(sTG_GUILD_INVITE_RES))
    gRes = gPacket.GetPacketData()
    gRes.wOpCode = TG_GUILD_INVITE_RES
    gRes.invitorCharId = req.invitorCharId
    NTL_SAFE_WCSCPY(gRes.wszTargetName, req.wszTargetName)
    gRes.wResultCode = rescode
    gPacket.SetPacketLen(len(sTG_GUILD_INVITE_RES))
    g_pApp.Send(GetHandle(), gPacket)

def RecvSystemDisplayText(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    app = g_pApp

    CNtlPacket packet(len(sTU_SYSTEM_DISPLAY_TEXT))
    res = packet.GetPacketData()
    res.wOpCode = TU_SYSTEM_DISPLAY_TEXT
    res.byDisplayType = req.byDisplayType
    res.wMessageLengthInUnicode = wcslen(req.wszMessage)
    NTL_SAFE_WCSCPY(res.wszMessage, req.wszMessage)
    packet.SetPacketLen(len(sTU_SYSTEM_DISPLAY_TEXT))
    g_pPlayerManager.SendMsgToAll(packet)


#--------------------------------------------------------------------------------------//
#		RECEIVE USER GIVE ZENNY TO GUILD
#--------------------------------------------------------------------------------------//
def RecGuildGiveZenny(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    app = g_pApp
    resultcode = GAME_SUCCESS

    player = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if player:
        if player.GetGuild() == None:
            resultcode = GAME_GUILD_NO_GUILD_FOUND
        else:
            CNtlPacket qPacket(len(sTQ_GUILD_GIVE_ZENNY_REQ))
            qRes = qPacket.GetPacketData()
            qRes.wOpCode = TQ_GUILD_GIVE_ZENNY_REQ
            qRes.charId = req.charId
            qRes.dwZenny = req.dwZenny
            qRes.byServerChannelIndex = player.GetChannel()
            qRes.byServerIndex = 0
            qRes.guildId = player.GetGuildID()
            qPacket.SetPacketLen(len(sTQ_GUILD_GIVE_ZENNY_REQ))
            app.SendTo(app.GetQueryServerSession(), qPacket)

            return
    else:
        resultcode = GAME_FAIL

    CNtlPacket gPacket(len(sTG_GUILD_GIVE_ZENNY_RES))
    gRes = gPacket.GetPacketData()
    gRes.wOpCode = TG_GUILD_GIVE_ZENNY_RES
    gRes.wResultCode = resultcode
    gRes.charId = req.charId
    gRes.dwZenny = req.dwZenny
    gPacket.SetPacketLen(len(sTG_GUILD_GIVE_ZENNY_RES))
    g_pApp.Send(GetHandle(), gPacket)

#--------------------------------------------------------------------------------------//
#		RECEIVE ADD FUNCTION REQUEST
#--------------------------------------------------------------------------------------//
def RecGuildFunctionAddReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    app = g_pApp
    resultcode = GAME_SUCCESS

    player = g_pPlayerManager.FindPlayerWithCharID(req.masterCharId)
    if player:
        pGuild = player.GetGuild()

        if pGuild == None:
            resultcode = GAME_GUILD_NO_GUILD_FOUND
        else:
            eGuildFunction = eDBO_GUILD_FUNCTION(req.byFunction)

            if pGuild.IsGuildMaster(req.masterCharId) == False:
                resultcode = COMMUNITY_GUILD_YOU_ARE_NOT_GUILD_MASTER
            elif Dbo_CanGetGuildFunction(pGuild.GetInfo().qwGuildFunctionFlag, pGuild.GetInfo().dwGuildReputation, req.dwZenny, eGuildFunction, resultcode) == False:
                pass  # TODO(snake): port the rest of this
            else:
                CNtlPacket packet(len(sTQ_GUILD_FUNCTION_ADD_REQ))
                res = packet.GetPacketData()
                res.wOpCode = TQ_GUILD_FUNCTION_ADD_REQ
                res.byServerChannelIndex = player.GetChannel()
                res.byFunction = req.byFunction
                res.byServerIndex = 0
                res.dwZenny = req.dwZenny
                res.guildId = player.GetGuildID()
                res.masterCharId = req.masterCharId
                res.qwGuildFunctionFlag = AddGuildFunction(pGuild.GetInfo().qwGuildFunctionFlag, req.byFunction)
                packet.SetPacketLen(len(sTQ_GUILD_FUNCTION_ADD_REQ))
                app.SendTo(app.GetQueryServerSession(), packet)

                return
    else:
        resultcode = GAME_FAIL

    #send to gameserver
    CNtlPacket gPacket(len(sTG_GUILD_FUNCTION_ADD_RES))
    gRes = gPacket.GetPacketData()
    gRes.wOpCode = TG_GUILD_FUNCTION_ADD_RES
    gRes.wResultCode = resultcode
    gRes.masterCharId = req.masterCharId
    gRes.dwZenny = req.dwZenny
    gRes.qwGuildFunctionFlag = resultcode
    gPacket.SetPacketLen(len(sTG_GUILD_FUNCTION_ADD_RES))
    g_pApp.Send(GetHandle(), gPacket)


def RecvGuildBankStartReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    app = g_pApp
    wResultCode = GAME_SUCCESS

    pPlayer = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if pPlayer and pPlayer.GetPcInitState():
        if pPlayer.GetGuild() == None:
            wResultCode = GAME_GUILD_NO_GUILD_FOUND
        else:
            wResultCode = pPlayer.GetGuild().CanOpenGuildBank(req.charId)
    else:
        wResultCode = GAME_FAIL


    #send to gameserver
    CNtlPacket gPacket(len(sTG_GUILD_BANK_START_RES))
    gRes = gPacket.GetPacketData()
    gRes.wOpCode = TG_GUILD_BANK_START_RES
    gRes.charId = req.charId
    gRes.hNpcHandle = req.hNpcHandle
    gRes.wResultCode = wResultCode
    gPacket.SetPacketLen(len(sTG_GUILD_BANK_START_RES))
    g_pApp.Send(GetHandle(), gPacket)


def RecvGuildBankEndNfy(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    wResultCode = GAME_SUCCESS

    pPlayer = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if pPlayer and pPlayer.GetPcInitState():
        if pPlayer.GetGuild() == None:
            wResultCode = GAME_GUILD_NO_GUILD_FOUND
        elif pPlayer.GetGuild().GetGuildBankUser() != req.charId:
            wResultCode = COMMUNITY_GUILD_BANK_QUERY
        else:
            pPlayer.GetGuild().CloseGuildBank()
    else:
        wResultCode = GAME_FAIL

    #send to gameserver
    CNtlPacket gPacket(len(sTG_GUILD_BANK_END_NFY))
    gRes = gPacket.GetPacketData()
    gRes.wOpCode = TG_GUILD_BANK_END_NFY
    gRes.charId = req.charId
    gRes.wResultCode = wResultCode
    gPacket.SetPacketLen(len(sTG_GUILD_BANK_END_NFY))
    g_pApp.Send(self.GetHandle(), gPacket)


#--------------------------------------------------------------------------------------//
#		CREATE GUILD MARK (EMBLEM)
#--------------------------------------------------------------------------------------//
def RecGuildCreateMarkReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    app = g_pApp
    resultcode = GAME_SUCCESS

    player = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if player:
        if player.GetGuild() == None:
            resultcode = GAME_GUILD_NO_GUILD_FOUND
        elif not player.GetGuild().IsGuildMaster(player.GetCharID()):
            resultcode = COMMUNITY_GUILD_YOU_ARE_NOT_GUILD_MASTER
        elif not Dbo_HasGuildFunction(player.GetGuild().GetInfo().qwGuildFunctionFlag, DBO_GUILD_FUNCTION_CAN_SET_EMBLEM):
            resultcode = COMMUNITY_GUILD_FUNCTION_NOT_FOUND
        else:
            CNtlPacket qPacket(len(sTQ_GUILD_CREATE_MARK_REQ))
            qRes = qPacket.GetPacketData()
            qRes.wOpCode = TQ_GUILD_CREATE_MARK_REQ
            qRes.charId = req.charId
            qRes.byServerChannelIndex = player.GetChannel()
            qRes.byServerIndex = 0
            qRes.guildId = player.GetGuildID()
            memcpy(qRes.sMark, req.sMark, len(sDBO_GUILD_MARK))
            qPacket.SetPacketLen(len(sTQ_GUILD_CREATE_MARK_REQ))
            app.SendTo(app.GetQueryServerSession(), qPacket)

            return
    else:
        resultcode = GAME_FAIL

    #send to gameserver
    CNtlPacket gPacket(len(sTG_GUILD_CREATE_MARK_RES))
    gRes = gPacket.GetPacketData()
    gRes.wOpCode = TG_GUILD_CREATE_MARK_RES
    gRes.wResultCode = resultcode
    gRes.charId = req.charId
    gPacket.SetPacketLen(len(sTG_GUILD_CREATE_MARK_RES))
    app.Send(GetHandle(), gPacket)

#--------------------------------------------------------------------------------------//
#		CREATE GUILD MARK (EMBLEM)
#--------------------------------------------------------------------------------------//
def RecGuildChangeMarkReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    app = g_pApp
    resultcode = GAME_SUCCESS

    player = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if player:
        if player.GetGuild() == None:
            resultcode = GAME_GUILD_NO_GUILD_FOUND
        elif not player.GetGuild().IsGuildMaster(player.GetCharID()):
            resultcode = COMMUNITY_GUILD_YOU_ARE_NOT_GUILD_MASTER
        elif not Dbo_HasGuildFunction(player.GetGuild().GetInfo().qwGuildFunctionFlag, DBO_GUILD_FUNCTION_CAN_SET_EMBLEM):
            resultcode = COMMUNITY_GUILD_FUNCTION_NOT_FOUND
        else:
            CNtlPacket qPacket(len(sTQ_GUILD_CHANGE_MARK_REQ))
            qRes = qPacket.GetPacketData()
            qRes.wOpCode = TQ_GUILD_CHANGE_MARK_REQ
            qRes.charId = req.charId
            qRes.byServerChannelIndex = player.GetChannel()
            qRes.byServerIndex = 0
            qRes.guildId = player.GetGuildID()
            memcpy(qRes.sMark, req.sMark, len(sDBO_GUILD_MARK))
            qRes.dwZenny = req.dwZenny
            qPacket.SetPacketLen(len(sTQ_GUILD_CHANGE_MARK_REQ))
            app.SendTo(app.GetQueryServerSession(), qPacket)

            return
    else:
        resultcode = GAME_FAIL

    #send to gameserver
    CNtlPacket gPacket(len(sTG_GUILD_CHANGE_MARK_RES))
    gRes = gPacket.GetPacketData()
    gRes.wOpCode = TG_GUILD_CHANGE_MARK_RES
    gRes.wResultCode = resultcode
    gRes.charId = req.charId
    gPacket.SetPacketLen(len(sTG_GUILD_CHANGE_MARK_RES))
    g_pApp.Send(self.GetHandle(), gPacket)


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecGuildChangeNameReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    app = g_pApp
    resultcode = GAME_SUCCESS

    player = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if player:
        if player.GetGuild() == None:
            resultcode = GAME_GUILD_NO_GUILD_FOUND
        elif not player.GetGuild().IsGuildMaster(player.GetCharID()):
            resultcode = COMMUNITY_GUILD_YOU_ARE_NOT_GUILD_MASTER
        elif smart_ptr<QueryResult> namecheck = GetCharDB.Query("SELECT id FROM guilds WHERE guild_name=\"%s\" ", GetCharDB.EscapeWideString(req.wszGuildName).c_str()):
            resultcode = GAME_GUILD_SAME_GUILD_NAME_EXIST
        else:
            CNtlPacket qPacket(len(sTQ_GUILD_CHANGE_NAME_REQ))
            qRes = qPacket.GetPacketData()
            qRes.wOpCode = TQ_GUILD_CHANGE_NAME_REQ
            qRes.charId = req.charId
            qRes.byServerChannelIndex = player.GetChannel()
            qRes.byServerIndex = 0
            qRes.guildId = player.GetGuildID()
            qRes.byPlace = req.byPlace
            qRes.byPos = req.byPos
            qRes.itemId = req.itemId
            NTL_SAFE_WCSCPY(qRes.wszGuildName, req.wszGuildName)
            qPacket.SetPacketLen(len(sTQ_GUILD_CHANGE_NAME_REQ))
            app.SendTo(app.GetQueryServerSession(), qPacket)

            return
    else:
        resultcode = GAME_FAIL

    CNtlPacket packet(len(sTG_GUILD_CHANGE_NAME_RES))
    res = packet.GetPacketData()
    res.wOpCode = TG_GUILD_CHANGE_NAME_RES
    res.wResultCode = resultcode
    res.charId = req.charId
    res.byPlace = req.byPlace
    res.byPos = req.byPos
    res.guildId = player.GetGuildID()
    res.itemId = req.itemId
    NTL_SAFE_WCSCPY(res.wszGuildName, req.wszGuildName)
    packet.SetPacketLen(len(sTG_GUILD_CHANGE_NAME_RES))
    g_pApp.Send(GetHandle(), packet)

def RecvBudokaiChannelSateInfoNfy(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sTG_BUDOKAI_CHANNEL_STATE_INFO_NFY))
    res = packet.GetPacketData()
    res.wOpCode = TG_BUDOKAI_CHANNEL_STATE_INFO_NFY
    res.tmDefaultOpenTime = req.tmDefaultOpenTime
    res.bRankbattleAllow = req.bRankbattleAllow
    memcpy(res.sStateInfo, req.sStateInfo, len(sBUDOKAI_UPDATE_STATE_INFO))
    memcpy(res.aMatchStateInfo, req.aMatchStateInfo, len(req.aMatchStateInfo))
    packet.SetPacketLen(len(sTG_BUDOKAI_CHANNEL_STATE_INFO_NFY))
    g_pServerInfoManager.Broadcast(packet, DOJO_CHANNEL_INDEX)

def RecvBudokaiChannelUpdateState(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sTG_BUDOKAI_CHANNEL_UPDATE_STATE))
    res = packet.GetPacketData()
    res.wOpCode = TG_BUDOKAI_CHANNEL_UPDATE_STATE
    res.tmDefaultOpenTime = req.tmDefaultOpenTime
    res.bRankbattleAllow = req.bRankbattleAllow
    memcpy(res.sStateInfo, req.sStateInfo, len(sBUDOKAI_UPDATE_STATE_INFO))
    packet.SetPacketLen(len(sTG_BUDOKAI_CHANNEL_UPDATE_STATE))
    g_pServerInfoManager.Broadcast(packet, DOJO_CHANNEL_INDEX)

def RecvBudokaiChannelUpdateMatchState(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sTG_BUDOKAI_CHANNEL_UPDATE_MATCH_STATE))
    res = packet.GetPacketData()
    res.wOpCode = TG_BUDOKAI_CHANNEL_UPDATE_MATCH_STATE
    res.byMatchType = req.byMatchType
    memcpy(res.sStateInfo, req.sStateInfo, len(sBUDOKAI_UPDATE_MATCH_STATE_INFO))
    packet.SetPacketLen(len(sTG_BUDOKAI_CHANNEL_UPDATE_MATCH_STATE))
    g_pServerInfoManager.Broadcast(packet, DOJO_CHANNEL_INDEX)

def RecvBudokaiTournamentIndividualListRes(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    pPlayer = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if pPlayer and pPlayer.GetPcInitState():
        if req.wResultCode == CHAT_SUCCESS:
            sData: "sVARIABLE_DATA" = None
            sData.Init(2000)

            wEntryTeam = INVALID_WORD

            if req.bSetEntryTeam:
                info = [None] * BUDOKAI_MAJOR_MATCH_PLAYER_NUMBER  # was sBUDOKAI_TOURNAMENT_ENTRY_TEAM_INFO_VAR[BUDOKAI_MAJOR_MATCH_PLAYER_NUMBER]
                memset(info, 0, len(info))

                for i in range(0, BUDOKAI_MAJOR_MATCH_PLAYER_NUMBER):
                    if req.aEntryTeam[i].wJoinId == 0:
                        break

                    info[i].wJoinId = req.aEntryTeam[i].wJoinId
                    info[i].bDojoRecommender = req.aEntryTeam[i].bDojoRecommender
                    info[i].wTeamName = sData.Write(len(req.aEntryTeam[i].wszTeamName), req.aEntryTeam[i].wszTeamName)

                wEntryTeam = sData.Write(len(info), info)

            wMatchData = sData.Write(len(req.aMatchData), req.aMatchData)

            wPacketSize = sData.GetPacketSize(len(sTU_BUDOKAI_TOURNAMENT_INDIVIDUAL_LIST_RES))

            CNtlPacket packet(wPacketSize)
            res = packet.GetPacketData()
            res.wOpCode = TU_BUDOKAI_TOURNAMENT_INDIVIDUAL_LIST_RES
            res.wResultCode = req.wResultCode
            res.wEntryTeam = wEntryTeam
            res.byMatchDataCount = req.byMatchDataCount
            res.wMatchData = wMatchData
            sData.CopyTo(res.sData, sData.GetDataSize())
            pPlayer.SendPacket(packet)

            ERR_LOG(LOG_GENERAL, "BUDOKAI: wPacketSize %u, wMatchData %u, GetDataSize() %u, GetTotalSize %u, byTeamCount %u", wPacketSize, wMatchData, sData.GetDataSize(), sData.GetTotalSize(), req.byMatchDataCount)
        else:
            CNtlPacket packet(len(sTU_BUDOKAI_TOURNAMENT_INDIVIDUAL_LIST_RES))
            res = packet.GetPacketData()
            res.wOpCode = TU_BUDOKAI_TOURNAMENT_INDIVIDUAL_LIST_RES
            res.wResultCode = req.wResultCode
            pPlayer.SendPacket(packet)

def RecvBudokaiTournamentIndividualInfoRes(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    pPlayer = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if pPlayer and pPlayer.GetPcInitState():
        if req.wResultCode == CHAT_SUCCESS:
            sData: "sVARIABLE_DATA" = None
            sData.Init(1024)

            awTeamType = [None] * 2  # was TEAMTYPE[2]
            awTeamType[0] = INVALID_WORD
            awTeamType[1] = INVALID_WORD

            for i in range(0, 2):
                if req.asEntryData[i].charId != 0:
                    asEntryData: "sBUDOKAI_TOURNAMENT_INDIVIDUAL_ENTRY_DATA_VAR" = None

                    asEntryData.bDojoRecommender = req.asEntryData[i].bDojoRecommender
                    asEntryData.byClass = req.asEntryData[i].byClass
                    asEntryData.byLevel = req.asEntryData[i].byLevel
                    asEntryData.byMinorMatch_MatchIndex = req.asEntryData[i].byMinorMatch_MatchIndex
                    asEntryData.charId = req.asEntryData[i].charId
                    asEntryData.fRankPoint = req.asEntryData[i].fRankPoint
                    asEntryData.wCharName = sData.Write(len(req.asEntryData[i].wszCharName), req.asEntryData[i].wszCharName)
                    asEntryData.wGuildName = sData.Write(len(req.asEntryData[i].wszGuildName), req.asEntryData[i].wszGuildName)
                    asEntryData.wJoinId = req.asEntryData[i].wJoinId
                    asEntryData.wRankBattleDrawCount = req.asEntryData[i].wRankBattleDrawCount
                    asEntryData.wRankBattleLoseCount = req.asEntryData[i].wRankBattleLoseCount
                    asEntryData.wRankBattleWinCount = req.asEntryData[i].wRankBattleWinCount

                    awTeamType[i] = sData.Write(len(sBUDOKAI_TOURNAMENT_INDIVIDUAL_ENTRY_DATA_VAR), asEntryData)


            wPacketSize = sData.GetPacketSize(len(sTU_BUDOKAI_TOURNAMENT_INDIVIDUAL_INFO_RES))

            CNtlPacket packet(wPacketSize)
            res = packet.GetPacketData()
            res.wOpCode = TU_BUDOKAI_TOURNAMENT_INDIVIDUAL_INFO_RES
            res.wResultCode = req.wResultCode
            res.awTeamType[0] = awTeamType[0]
            res.awTeamType[1] = awTeamType[1]
            sData.CopyTo(res.sData, sData.GetDataSize())
            pPlayer.SendPacket(packet)

            ERR_LOG(LOG_GENERAL, "BUDOKAI: wPacketSize %u, sData.GetDataSize() %u", wPacketSize, sData.GetDataSize())
        else:
            CNtlPacket packet(len(sTU_BUDOKAI_TOURNAMENT_INDIVIDUAL_INFO_RES))
            res = packet.GetPacketData()
            res.wOpCode = TU_BUDOKAI_TOURNAMENT_INDIVIDUAL_INFO_RES
            res.wResultCode = req.wResultCode
            pPlayer.SendPacket(packet)

def RecvBudokaiTournamentTeamListRes(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    pPlayer = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if pPlayer and pPlayer.GetPcInitState():
        if req.wResultCode == CHAT_SUCCESS:
            sData: "sVARIABLE_DATA" = None
            sData.Init(2000)

            wEntryTeam = INVALID_WORD

            if req.bSetEntryTeam:
                info = [None] * BUDOKAI_MAJOR_MATCH_TEAM_NUMBER  # was sBUDOKAI_TOURNAMENT_ENTRY_TEAM_INFO_VAR[BUDOKAI_MAJOR_MATCH_TEAM_NUMBER]
                memset(info, 0, len(info))

                for i in range(0, BUDOKAI_MAJOR_MATCH_TEAM_NUMBER):
                    if req.aEntryTeam[i].wJoinId == 0:
                        break

                    info[i].wJoinId = req.aEntryTeam[i].wJoinId
                    info[i].bDojoRecommender = req.aEntryTeam[i].bDojoRecommender
                    info[i].wTeamName = sData.Write(len(req.aEntryTeam[i].wszTeamName), req.aEntryTeam[i].wszTeamName)

                wEntryTeam = sData.Write(len(info), info)

            wMatchData = sData.Write(len(req.aMatchData), req.aMatchData)

            wPacketSize = sData.GetPacketSize(len(sTU_BUDOKAI_TOURNAMENT_TEAM_LIST_RES))

            CNtlPacket packet(wPacketSize)
            res = packet.GetPacketData()
            res.wOpCode = TU_BUDOKAI_TOURNAMENT_TEAM_LIST_RES
            res.wResultCode = req.wResultCode
            res.wEntryTeam = wEntryTeam
            res.byMatchDataCount = req.byMatchDataCount
            res.wMatchData = wMatchData
            sData.CopyTo(res.sData, sData.GetDataSize())
            pPlayer.SendPacket(packet)

            ERR_LOG(LOG_GENERAL, "BUDOKAI: wPacketSize %u, wMatchData %u, GetDataSize() %u, GetTotalSize %u, byTeamCount %u", wPacketSize, wMatchData, sData.GetDataSize(), sData.GetTotalSize(), req.byMatchDataCount)
        else:
            CNtlPacket packet(len(sTU_BUDOKAI_TOURNAMENT_TEAM_LIST_RES))
            res = packet.GetPacketData()
            res.wOpCode = TU_BUDOKAI_TOURNAMENT_TEAM_LIST_RES
            res.wResultCode = req.wResultCode
            pPlayer.SendPacket(packet)

def RecvBudokaiTournamentTeamInfoRes(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    pPlayer = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if pPlayer and pPlayer.GetPcInitState():
        if req.wResultCode == CHAT_SUCCESS:
            sData: "sVARIABLE_DATA" = None
            sData.Init(1024)

            awTeamType = [None] * 2  # was TEAMTYPE[2]
            awTeamType[0] = INVALID_WORD
            awTeamType[1] = INVALID_WORD

            asEntryData = [None] * 2  # was sBUDOKAI_TOURNAMENT_TEAM_ENTRY_DATA_VAR[2]

            for i in range(0, 2):
                if req.asEntryData[i].wJoinId != 0:
                    aMembers = [None] * NTL_MAX_MEMBER_IN_PARTY  # was sBUDOKAI_TOURNAMENT_TEAM_ENTRY_MEMBER_DATA_VAR[NTL_MAX_MEMBER_IN_PARTY]

                    asEntryData[i].wTeamName = sData.Write(len(req.asEntryData[i].wszTeamName), req.asEntryData[i].wszTeamName)
                    asEntryData[i].byMemberCount = req.asEntryData[i].byMemberCount

                    for ii in range(0, asEntryData[i].byMemberCount):
                        aMembers[ii].byClass = req.asEntryData[i].aMembers[ii].byClass
                        aMembers[ii].byLevel = req.asEntryData[i].aMembers[ii].byLevel
                        aMembers[ii].charId = req.asEntryData[i].aMembers[ii].charId
                        aMembers[ii].fRankPoint = req.asEntryData[i].aMembers[ii].fRankPoint
                        aMembers[ii].wCharName = sData.Write(len(req.asEntryData[i].aMembers[ii].wszCharName), req.asEntryData[i].aMembers[ii].wszCharName)

                    asEntryData[i].wMembers = sData.Write(len(aMembers), aMembers)
                    asEntryData[i].byMinorMatch_MatchIndex = req.asEntryData[i].byMinorMatch_MatchIndex
                    asEntryData[i].wJoinId = req.asEntryData[i].wJoinId


                    awTeamType[i] = sData.Write(len(sBUDOKAI_TOURNAMENT_TEAM_ENTRY_DATA_VAR), asEntryData[i])


            wPacketSize = sData.GetPacketSize(len(sTU_BUDOKAI_TOURNAMENT_TEAM_INFO_RES))

            CNtlPacket packet(wPacketSize)
            res = packet.GetPacketData()
            res.wOpCode = TU_BUDOKAI_TOURNAMENT_TEAM_INFO_RES
            res.wResultCode = req.wResultCode
            res.awTeamType[0] = awTeamType[0]
            res.awTeamType[1] = awTeamType[1]
            sData.CopyTo(res.sData, sData.GetDataSize())
            pPlayer.SendPacket(packet)

            ERR_LOG(LOG_GENERAL, "BUDOKAI: wPacketSize %u, sData.GetDataSize() %u", wPacketSize, sData.GetDataSize())
        else:
            CNtlPacket packet(len(sTU_BUDOKAI_TOURNAMENT_TEAM_INFO_RES))
            res = packet.GetPacketData()
            res.wOpCode = TU_BUDOKAI_TOURNAMENT_TEAM_INFO_RES
            res.wResultCode = req.wResultCode
            pPlayer.SendPacket(packet)

def RecvBudokaiMinorMatchIndividualListNfy(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sTG_BUDOKAI_MINOR_MATCH_INDIVIDUAL_LIST_NFY))
    res = packet.GetPacketData()
    res.wOpCode = TG_BUDOKAI_MINOR_MATCH_INDIVIDUAL_LIST_NFY
    res.byServerChannelId = req.byServerChannelId
    res.byServerIndex = req.byServerIndex
    memcpy(res.aTeleportData, req.aTeleportData, len(req.aTeleportData))
    packet.SetPacketLen(len(sTG_BUDOKAI_MINOR_MATCH_INDIVIDUAL_LIST_NFY))
    g_pServerInfoManager.Broadcast(packet, DOJO_CHANNEL_INDEX)

def RecvBudokaiMinorMatchTeamListNfy(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sTG_BUDOKAI_MINOR_MATCH_TEAM_LIST_NFY))
    res = packet.GetPacketData()
    res.wOpCode = TG_BUDOKAI_MINOR_MATCH_TEAM_LIST_NFY
    res.byServerChannelId = req.byServerChannelId
    res.byServerIndex = req.byServerIndex
    memcpy(res.aTeleportData, req.aTeleportData, len(req.aTeleportData))
    packet.SetPacketLen(len(sTG_BUDOKAI_MINOR_MATCH_TEAM_LIST_NFY))
    g_pServerInfoManager.Broadcast(packet, DOJO_CHANNEL_INDEX)

def RecvBudokaiMinorMatchTeleportInfoReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    pPlayer = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if pPlayer and pPlayer.GetPcInitState():
        CNtlPacket packet(len(sTG_BUDOKAI_MINOR_MATCH_TELEPORT_INFO_REQ))
        res = packet.GetPacketData()
        res.wOpCode = TG_BUDOKAI_MINOR_MATCH_TELEPORT_INFO_REQ
        res.handle = req.handle
        res.charId = req.charId
        res.byMatchType = req.byMatchType
        res.joinId = req.joinId
        res.byServerChannelId = pPlayer.GetChannel()
        res.byServerIndex = 0
        packet.SetPacketLen(len(sTG_BUDOKAI_MINOR_MATCH_TELEPORT_INFO_REQ))
        g_pApp.Send(g_pServerInfoManager.GetGsSession(DOJO_CHANNEL_INDEX), packet)

def RecvBudokaiMinorMatchTeleportInfoRes(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    pPlayer = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if pPlayer and pPlayer.GetPcInitState():
        CNtlPacket packet(len(sTG_BUDOKAI_MINOR_MATCH_TELEPORT_INFO_RES))
        res = packet.GetPacketData()
        res.wOpCode = TG_BUDOKAI_MINOR_MATCH_TELEPORT_INFO_RES
        res.handle = req.handle
        res.charId = req.charId
        res.byMatchType = req.byMatchType
        res.joinId = req.joinId
        res.wResultCode = req.wResultCode
        res.byTeleportType = req.byTeleportType
        res.byDestServerChannelId = req.byDestServerChannelId
        res.byDestServerIndex = req.byDestServerIndex
        res.worldTblidx = req.worldTblidx
        res.worldId = req.worldId
        res.vLoc.x = req.vLoc.x
        res.vLoc.y = req.vLoc.y
        res.vLoc.z = req.vLoc.z
        res.vDir.x = req.vDir.x
        res.vDir.y = req.vDir.y
        res.vDir.z = req.vDir.z
        packet.SetPacketLen(len(sTG_BUDOKAI_MINOR_MATCH_TELEPORT_INFO_RES))
        g_pApp.Send(g_pServerInfoManager.GetGsSession(req.byServerChannelId), packet)

def RecvBudokaiProgressMessageNfy(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sTG_BUDOKAI_PROGRESS_MESSAGE_NFY))
    res = packet.GetPacketData()
    res.wOpCode = TG_BUDOKAI_PROGRESS_MESSAGE_NFY
    res.byMatchType = req.byMatchType
    res.byMsgId = req.byMsgId
    packet.SetPacketLen(len(sTG_BUDOKAI_PROGRESS_MESSAGE_NFY))
    g_pServerInfoManager.Broadcast(packet, DOJO_CHANNEL_INDEX)

def RecvCharReadyForCommunityServerNfy(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    pPlayer = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if pPlayer:
        #printf("sGT_CHAR_READY_FOR_COMMUNITY_SERVER_NFY \n");
        pPlayer.SetReadyForCommunityServer(True)


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecAuctionHouseSellReq(self, pPacket) -> None:
    app = g_pApp
    req = pPacket.GetPacketData()

    wResultCode: "WORD" = None

    player = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if player:
        CNtlPacket packet(len(sTQ_TENKAICHIDAISIJYOU_SELL_REQ))
        res = packet.GetPacketData()
        res.wOpCode = TQ_TENKAICHIDAISIJYOU_SELL_REQ
        res.byServerChannelIndex = 0
        res.byServerIndex = 0
        res.charId = req.charId
        res.itemId = req.itemId
        res.dwPrice = req.dwPrice
        res.byCount = req.byCount
        res.byTabType = req.byTabType
        res.byItemType = req.byItemType
        res.byItemLevel = req.byItemLevel
        NTL_SAFE_WCSCPY(res.awchSeller, req.awchSeller)
        NTL_SAFE_WCSCPY(res.awchItemName, req.awchItemName)
        res.nStartSellTime = time(None)
        res.nEndSellTime = req.dwTime
        res.byPlace = req.byPlace
        res.byPosition = req.byPosition
        res.dwFee = req.dwFee
        res.dwClassBitFlag = req.dwClassBitFlag
        packet.SetPacketLen(len(sTQ_TENKAICHIDAISIJYOU_SELL_REQ))
        app.SendTo(app.GetQueryServerSession(), packet)

        return
    else:
        wResultCode = GAME_FAIL

    CNtlPacket packet(len(sTG_TENKAICHIDAISIJYOU_SELL_RES))
    res = packet.GetPacketData()
    res.wOpCode = TG_TENKAICHIDAISIJYOU_SELL_RES
    res.wResultCode = wResultCode
    res.charId = req.charId
    packet.SetPacketLen(len(sTG_TENKAICHIDAISIJYOU_SELL_RES))
    app.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecAuctionHouseSellCancelReq(self, pPacket) -> None:
    app = g_pApp
    req = pPacket.GetPacketData()

    wResultCode: "WORD" = None

    player = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if player:
        if sTENKAICHIDAISIJYOU_DATA* pData = g_pAH.GetItem(req.nItem):
            if req.charId == pData.charId:
                CNtlPacket packet(len(sTQ_TENKAICHIDAISIJYOU_SELL_CANCEL_REQ))
                res = packet.GetPacketData()
                res.wOpCode = TQ_TENKAICHIDAISIJYOU_SELL_CANCEL_REQ
                res.charId = req.charId
                res.nItem = req.nItem
                res.byMailType = eMAIL_TYPE_ITEM
                res.bySenderType = eMAIL_SENDER_TYPE_SYSTEM
                NTL_SAFE_WCSCPY(res.wchText, req.awchText)
                packet.SetPacketLen(len(sTQ_TENKAICHIDAISIJYOU_SELL_CANCEL_REQ))
                app.SendTo(app.GetQueryServerSession(), packet)

                return
            else:
                wResultCode = TENKAICHIDAISIJYOU_CANNOT_CANCEL_OTHER_ITEM
        else:
            wResultCode = TENKAICHIDAISIJYOU_CANNOT_NOT_EXIST
    else:
        wResultCode = GAME_FAIL

    CNtlPacket packet(len(sTG_TENKAICHIDAISIJYOU_SELL_CANCEL_RES))
    res = packet.GetPacketData()
    res.wOpCode = TG_TENKAICHIDAISIJYOU_SELL_CANCEL_RES
    res.wResultCode = wResultCode
    res.charId = req.charId
    res.nItem = req.nItem
    packet.SetPacketLen(len(sTG_TENKAICHIDAISIJYOU_SELL_CANCEL_RES))
    app.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecAuctionHousePriceInfoReq(self, pPacket) -> None:
    app = g_pApp

    req = pPacket.GetPacketData()

    player = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if player:
        CNtlPacket packet(len(sTG_TENKAICHIDAISIJYOU_PRICE_INFO_RES))
        res = packet.GetPacketData()
        res.wOpCode = TG_TENKAICHIDAISIJYOU_PRICE_INFO_RES
        res.dwPrice = g_pAH.ReturnPrice(req.nItem)
        res.charId = req.charId
        res.nItem = req.nItem
        packet.SetPacketLen(len(sTG_TENKAICHIDAISIJYOU_PRICE_INFO_RES))
        app.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecAuctionHouseBuyReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()
    app = g_pApp

    wResultCode: "WORD" = None

    player = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if player:
        if sTENKAICHIDAISIJYOU_DATA* pData = g_pAH.GetItem(req.nItem):
            if req.charId != pData.charId:
                CNtlPacket packet(len(sTQ_TENKAICHIDAISIJYOU_BUY_REQ))
                res = packet.GetPacketData()
                res.wOpCode = TQ_TENKAICHIDAISIJYOU_BUY_REQ
                res.charId = req.charId
                res.dwMoney = req.dwMoney
                res.nItem = req.nItem
                res.sellcharId = pData.charId
                NTL_SAFE_WCSCPY(res.wchSellText, req.awchSellText)
                NTL_SAFE_WCSCPY(res.wchBuyText, req.awchBuyText)
                packet.SetPacketLen(len(sTQ_TENKAICHIDAISIJYOU_BUY_REQ))
                app.SendTo(app.GetQueryServerSession(), packet)

                return
            else:
                wResultCode = TENKAICHIDAISIJYOU_CANNOT_BUY_MYITEM
        else:
            wResultCode = TENKAICHIDAISIJYOU_CANNOT_NOT_EXIST
    else:
        wResultCode = GAME_FAIL

    CNtlPacket packet(len(sTG_TENKAICHIDAISIJYOU_BUY_RES))
    res = packet.GetPacketData()
    res.wOpCode = TG_TENKAICHIDAISIJYOU_BUY_RES
    res.wResultCode = wResultCode
    res.charId = req.charId
    res.nItem = req.nItem
    res.dwMoney = req.dwMoney
    packet.SetPacketLen(len(sTG_TENKAICHIDAISIJYOU_BUY_RES))
    app.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecAuctionHouseListDataReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    player = g_pPlayerManager.FindPlayerWithAccID(req.accountId)
    if player:
        g_pAH.LoadAuctionHouseData(player, req)

        return
    else:
        ERR_LOG(LOG_USER, "Account %u not found. Cant load auction house", req.accountId)

    CNtlPacket packet2(len(sTG_TENKAICHIDAISIJYOU_LIST_RES))
    res2 = packet2.GetPacketData()
    res2.wOpCode = TG_TENKAICHIDAISIJYOU_LIST_RES
    res2.byPage = req.byPage
    res2.charId = req.charId
    res2.uiPage = req.uiPage
    res2.wResultCode = GAME_FAIL
    packet2.SetPacketLen(len(sTG_TENKAICHIDAISIJYOU_LIST_RES))
    g_pApp.Send(GetHandle(), packet2)

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RecAuctionHousePeriodEndText(self, pPacket) -> None:
    req = pPacket.GetPacketData()



def RecvCharServerTeleport(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    pPlayer = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if pPlayer:
        #printf("sGT_CHAR_SERVER_TELEPORT \n");
        pPlayer.SetReadyForCommunityServer(False)
        pPlayer.SetCanLoadFromDB(True)

        byDestChannel = req.sTeleportInfo.serverChannelId
        destWorldId = req.sTeleportInfo.worldId
        CNtlVector vDestLoc(req.sTeleportInfo.vLoc)

        #check if enter/leave dojo
        if req.sTeleportInfo.serverChannelId == DOJO_CHANNEL_INDEX:
            #increase dojo player counter
            pDojo = g_pDojoWarManager.GetDojo(pPlayer.GetGuildID())
            if pDojo:
                if pDojo.CanEnterDojo(pPlayer.GetGuildID()):
                    pDojo.UpdatePlayerCount(pPlayer.GetGuildID(), pPlayer.GetCharID(), True)
                else:
                    byDestChannel = pPlayer.GetChannel()
                    destWorldId = pPlayer.GetWorldID()
                    vDestLoc = pPlayer.GetLocation()

                    ERR_LOG(LOG_USER, "Player %u could not enter dojo. GuildID: %u", req.charId, pPlayer.GetGuildID())
        elif pPlayer.GetChannel() == DOJO_CHANNEL_INDEX and req.sTeleportInfo.serverChannelId != DOJO_CHANNEL_INDEX:
            #decrease dojo player counter
            pDojo = g_pDojoWarManager.GetDojo(pPlayer.GetGuildID())
            if pDojo:
                pDojo.UpdatePlayerCount(pPlayer.GetGuildID(), pPlayer.GetCharID(), False)

        pPlayer.SetChannel(byDestChannel)
        pPlayer.SetWorldID(destWorldId)
        pPlayer.SetLocation(vDestLoc)

        CNtlPacket packet(len(sTG_CHAR_SERVER_TELEPORT))
        res = packet.GetPacketData()
        res.wOpCode = TG_CHAR_SERVER_TELEPORT
        res.charId = req.charId
        res.sTeleportInfo = req.sTeleportInfo
        res.sTeleportInfo.serverChannelId = byDestChannel
        vDestLoc.CopyTo(res.sTeleportInfo.vLoc)
        res.sTeleportInfo.worldId = destWorldId
        memcpy(res.abyAuthKey, req.abyAuthKey, NTL_MAX_SIZE_AUTH_KEY)
        packet.SetPacketLen(len(sTG_CHAR_SERVER_TELEPORT))
        g_pApp.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		Change name nfy
#--------------------------------------------------------------------------------------//
def RecvChangeNameNfy(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    player = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if player:
        CNtlPacket packet(len(sTU_CHAR_NAME_CHANGED_NFY))
        res = packet.GetPacketData()
        res.wOpCode = TU_CHAR_NAME_CHANGED_NFY
        res.targetID = req.charId
        NTL_SAFE_WCSCPY(res.wszCharName, req.wszCharName)
        NTL_SAFE_WCSCPY(res.wszOldCharName, player.GetCharName())
        packet.SetPacketLen(len(sTU_CHAR_NAME_CHANGED_NFY))
        g_pPlayerManager.SendMsgToAll(packet)

        if player.GetGuild():
            player.GetGuild().UpdateMemberInfoCharName(player.GetCharID(), req.wszCharName)

        player.SetCharName(req.wszCharName)

        chCurName = Ntl_WC2MB(res.wszOldCharName)
        chNewName = Ntl_WC2MB(res.wszCharName)

        ERR_LOG(LOG_USER, "Player %u changed name from %s to %s", player.GetCharID(), chCurName, chNewName)

        Ntl_CleanUpHeapString(chCurName)
        Ntl_CleanUpHeapString(chNewName)


#--------------------------------------------------------------------------------------//
#		DOJO CREATE REQ
#--------------------------------------------------------------------------------------//
def RecvDojoCreateReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    app = g_pApp
    resultcode = GAME_SUCCESS

    player = g_pPlayerManager.FindPlayerWithCharID(req.charId)

    if player == None or player.GetPcInitState() == False:
        resultcode = GAME_FAIL
    elif player.GetGuild() == None:
        resultcode = GAME_GUILD_NO_GUILD_FOUND
    elif player.GetGuild().HasDojo():
        resultcode = GAME_GUILD_DOJO_ALREADY_HAVE
    elif Dbo_HasGuildFunction(player.GetGuild().GetInfo().qwGuildFunctionFlag, DBO_GUILD_FUNCTION_CAN_HAVE_DOJO) == False:
        resultcode = COMMUNITY_GUILD_FUNCTION_NOT_FOUND
    elif player.GetGuild().GetInfo().sMark.IsIntialized() == False:
        resultcode = GAME_GUILD_MARK_NOT_CREATED
    elif g_pDojoManager.GetDojoByDojoTblidx(req.dojoTblidx):
        resultcode = GAME_GUILD_MAKE_DOJO_ALREADY_TAKEN
    elif player.GetGuild().IsGuildMaster(req.charId) == False:
        resultcode = COMMUNITY_GUILD_YOU_ARE_NOT_GUILD_MASTER
    else:
        CNtlPacket packet(len(sTQ_DOJO_CREATE_REQ))
        res = packet.GetPacketData()
        res.wOpCode = TQ_DOJO_CREATE_REQ
        res.byServerChannelId = player.GetChannel()
        res.charId = req.charId
        res.dojoTblidx = req.dojoTblidx
        res.guildId = player.GetGuildID()
        packet.SetPacketLen(len(sTQ_DOJO_CREATE_REQ))
        app.SendTo(app.GetQueryServerSession(), packet)

        return

    CNtlPacket gPacket(len(sTG_DOJO_CREATE_RES))
    gRes = gPacket.GetPacketData()
    gRes.wOpCode = TG_DOJO_CREATE_RES
    gRes.charId = req.charId
    gRes.wResultCode = resultcode
    gPacket.SetPacketLen(len(sTG_DOJO_CREATE_RES))
    app.Send(GetHandle(), gPacket)
#--------------------------------------------------------------------------------------//
#		DOJO DELETE REQ
#--------------------------------------------------------------------------------------//
def RecvDojoDeleteReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    app = g_pApp
    resultcode = GAME_SUCCESS

    player = g_pPlayerManager.FindPlayerWithCharID(req.charId)

    if player == None or player.GetPcInitState() == False:
        resultcode = GAME_FAIL
    elif player.GetGuild() == None:
        resultcode = GAME_GUILD_NO_GUILD_FOUND
    elif player.GetGuild().HasDojo() == False:
        resultcode = GAME_GUILD_NEED_DOJO_NOT_FOUND
    elif player.GetGuild().GetDojo().GetDojoData().dojoTblidx != req.dojoTblidx:
        resultcode = GAME_GUILD_DOJO_NOT_FOUND
    elif g_pDojoWarManager.GetDojo(player.GetGuildID()):
        resultcode = GAME_FAIL
    elif player.GetGuild().IsGuildMaster(req.charId) == False:
        resultcode = COMMUNITY_GUILD_YOU_ARE_NOT_GUILD_MASTER
    else:
        CNtlPacket packet(len(sTQ_DOJO_DEL_REQ))
        res = packet.GetPacketData()
        res.wOpCode = TQ_DOJO_DEL_REQ
        res.byServerChannelId = player.GetChannel()
        res.charId = req.charId
        res.dojoTblidx = req.dojoTblidx
        res.guildId = player.GetGuildID()
        packet.SetPacketLen(len(sTQ_DOJO_DEL_REQ))
        app.SendTo(app.GetQueryServerSession(), packet)

        return

    #send result
    CNtlPacket gPacket(len(sTG_DOJO_DELETE_RES))
    gRes = gPacket.GetPacketData()
    gRes.wOpCode = TG_DOJO_DELETE_RES
    gRes.charId = req.charId
    gRes.wResultCode = resultcode
    gPacket.SetPacketLen(len(sTG_DOJO_DELETE_RES))
    g_pApp.Send(GetHandle(), gPacket)
#--------------------------------------------------------------------------------------//
#		DOJO FUNCTION ADD REQ
#--------------------------------------------------------------------------------------//
def RecvDojoFunctionAddReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    app = g_pApp
    resultcode = GAME_SUCCESS
    byDojoLv = 0

    player = g_pPlayerManager.FindPlayerWithCharID(req.masterCharId)
    if player:
        pGuild = player.GetGuild()

        if pGuild == None:
            resultcode = GAME_GUILD_NO_GUILD_FOUND
        # else if(pGuild->GetDojo() == NULL)						//DONT ENABLE THIS CHECK! OTHERWISE PEOPLE ARE NOT ABLE TO BUY "OWN DOJO" FUNCTION
        # resultcode = GAME_GUILD_NEED_DOJO_NOT_FOUND;
        else:
            eGuildFunction = eDBO_GUILD_FUNCTION(req.byFunction)

            if pGuild.IsGuildMaster(req.masterCharId) == False:
                resultcode = COMMUNITY_GUILD_YOU_ARE_NOT_GUILD_MASTER
            elif Dbo_CanGetDojoFunction(pGuild.GetInfo().qwGuildFunctionFlag, pGuild.GetInfo().dwGuildReputation, req.dwZenny, eGuildFunction, resultcode) == False:
                pass  # TODO(snake): port the rest of this
            else:
                byDojoLv = Dbo_GetDojoLevel(req.byFunction)

                if byDojoLv > 0 and pGuild.GetDojo() == None:
                    resultcode = GAME_GUILD_NEED_DOJO_NOT_FOUND
                else:
                    CNtlPacket packet(len(sTQ_DOJO_FUNCTION_ADD_REQ))
                    res = packet.GetPacketData()
                    res.wOpCode = TQ_DOJO_FUNCTION_ADD_REQ
                    res.byServerChannelIndex = player.GetChannel()
                    res.byFunction = req.byFunction
                    res.byServerIndex = 0
                    res.dwZenny = req.dwZenny
                    res.guildId = player.GetGuildID()
                    res.masterCharId = req.masterCharId
                    res.qwGuildFunctionFlag = AddGuildFunction(pGuild.GetInfo().qwGuildFunctionFlag, req.byFunction)
                    packet.SetPacketLen(len(sTQ_DOJO_FUNCTION_ADD_REQ))
                    app.SendTo(app.GetQueryServerSession(), packet)

                    return
    else:
        resultcode = GAME_FAIL

    #send to gameserver
    CNtlPacket gPacket(len(sTG_DOJO_FUNCTION_ADD_RES))
    gRes = gPacket.GetPacketData()
    gRes.wOpCode = TG_DOJO_FUNCTION_ADD_RES
    gRes.wResultCode = resultcode
    gRes.masterCharId = req.masterCharId
    gRes.byFunction = req.byFunction
    gRes.dwZenny = req.dwZenny
    gPacket.SetPacketLen(len(sTG_DOJO_FUNCTION_ADD_RES))
    g_pApp.Send(GetHandle(), gPacket)


def RecvDojoScrambleReq(self, pPacket) -> None:
    resulcode = GAME_FAIL
    req = pPacket.GetPacketData()

    pPlayer = g_pPlayerManager.FindPlayerWithCharID(req.charId)

    if pPlayer == None or pPlayer.GetPcInitState() == False:
        resulcode = GAME_FAIL
    elif pPlayer.GetGuild() == None or pPlayer.GetGuildID() == 0:
        resulcode = GAME_GUILD_NO_GUILD_FOUND
    elif Dbo_HasGuildFunction(pPlayer.GetGuild().GetInfo().qwGuildFunctionFlag, DBO_GUILD_FUNCTION_CAN_HAVE_DOJO) == False:
        resulcode = GAME_GUILD_DOJO_NEED_FUNCTION
    elif pPlayer.GetGuild().IsGuildMaster(req.charId) == False:
        resulcode = GAME_GUILD_DOJO_YOU_ARE_NOT_A_PARTY_LEADER
    elif pPlayer.GetGuild().HasDojo() == True:  #dont allow war request if guild already has a dojo
        resulcode = GAME_GUILD_DOJO_SCRAMBLE_CHALLENGE_HAVE_DOJO
    elif pPlayer.GetGuild().GetDojoTblidxWarRequest() != INVALID_TBLIDX:
        resulcode = GAME_GUILD_DOJO_SCRAMBLE_CHALLENGE_ONLY_ONETIME
    else:
        pDojo = g_pDojoManager.GetDojoByDojoTblidx(req.dojoTblidx)

        if pDojo == None:
            resulcode = GAME_GUILD_DOJO_NOT_FOUND
        elif pDojo.GetDojoData().guildId == pPlayer.GetGuildID():
            resulcode = GAME_GUILD_DOJO_SELF_SCRAMBLE_FAIL
        elif pDojo.GetWarRequest():
            resulcode = GAME_GUILD_DOJO_SCRAMBLE_CHALLENGER_CANT_DO
        elif pDojo.GetWarInProgress():
            resulcode = GAME_GUILD_DOJO_SCRAMBLE_CHALLENGER_CANT_DO
        else:
            pDojo.RequestWar(pPlayer.GetGuildID(), pPlayer.GetCharID(), resulcode)

        if resulcode == GAME_SUCCESS:
            pPlayer.GetGuild().SetDojoTblidxWarRequest(req.dojoTblidx)
            #get dojo owner. If owner not online, then war will begin

            # the owner is only asked while they can still refuse (DBO_DOJO_SCRAMBLE_MAX_REJECT_COUNT per challenge period)
            pDojoOwner = g_pPlayerManager.FindPlayerWithCharID(pDojo.GetGuild().GetInfo().guildMaster)
            if pDojoOwner and pDojoOwner.GetPcInitState() and pDojo.CanRejectWar():
                pDojo.SetWarRequest(True)  #only do this if the owner is online.. otherwise we wont be able to receive another request if the first one has been rejected
                g_pEventMgr.AddEvent(pDojo, CDojo.OnEvent_WarRequestTimer, EVENT_DOJO_WAR_REQUEST, DBO_DOJO_SCRAMBLE_MAX_WAIT_TICK, 1, 0)  #start timer

                #send nfy to dojo owner that guild requested war. This will pop-up a request window wether if he want to accept or not.
                CNtlPacket packet2(len(sTU_DOJO_SCRAMBLE_NFY))
                res2 = packet2.GetPacketData()
                res2.wOpCode = TU_DOJO_SCRAMBLE_NFY
                NTL_SAFE_WCSCPY(res2.wszName, pPlayer.GetGuild().GetInfo().wszName)
                packet2.SetPacketLen(len(sTU_DOJO_SCRAMBLE_NFY))
                pDojoOwner.SendPacket(packet2)
            else:
                #begin war Preparation
                pDojo.BeginWarPreparation()

    CNtlPacket packet(len(sTG_DOJO_SCRAMBLE_RES))
    res = packet.GetPacketData()
    res.wOpCode = TG_DOJO_SCRAMBLE_RES
    res.charId = req.charId
    res.wResultCode = resulcode
    res.dwReqZenny = req.dwReqZenny
    packet.SetPacketLen(len(sTG_DOJO_SCRAMBLE_RES))
    g_pApp.Send(GetHandle(), packet)


def RecvDojoScrambleResponse(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    resulcode = GAME_FAIL
    bIsRetry = False
    bIsAccept = req.bIsAccept

    pPlayer = g_pPlayerManager.FindPlayerWithCharID(req.charId)

    if pPlayer == None or pPlayer.GetPcInitState() == False:
        resulcode = GAME_FAIL
    elif pPlayer.GetGuild() == None or pPlayer.GetGuildID() == 0:
        resulcode = GAME_GUILD_NO_GUILD_FOUND
    elif pPlayer.GetGuild().IsGuildMaster(req.charId) == False:
        resulcode = GAME_GUILD_DOJO_YOU_ARE_NOT_A_PARTY_LEADER
    else:
        pDojo = pPlayer.GetGuild().GetDojo()

        if pDojo == None:
            resulcode = GAME_GUILD_DOJO_NOT_FOUND
        elif pDojo.GetWarRequest() == False:
            resulcode = GAME_GUILD_DOJO_SCRAMBLE_CHALLENGER_CANT_DO
        elif pDojo.GetWarInProgress():
            resulcode = GAME_GUILD_DOJO_SCRAMBLE_CHALLENGER_CANT_DO
        elif pDojo.GetDojoData().challengeGuildId == INVALID_GUILDID:
            resulcode = GAME_FAIL
        else:
            pDojo.WarRequestReponse(bIsAccept, resulcode, bIsRetry)  #here we might begin war

    CNtlPacket packet(len(sTG_DOJO_SCRAMBLE_RESPONSE))
    res = packet.GetPacketData()
    res.wOpCode = TG_DOJO_SCRAMBLE_RESPONSE
    res.charId = req.charId
    res.wResultCode = resulcode
    res.bIsAccept = bIsAccept
    res.bIsRetry = bIsRetry
    packet.SetPacketLen(len(sTG_DOJO_SCRAMBLE_RESPONSE))
    g_pApp.Send(GetHandle(), packet)

def RecvDojoScrambleStateChange(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    pDojo = g_pDojoManager.GetDojoByDojoTblidx(req.dojoTblidx)
    if pDojo:
        pDojo.UpdateState(req.byState, req.tmNextStepTime)
    else:
        ERR_LOG(LOG_GENERAL, "Could not find dojo %u, byState %u", req.dojoTblidx, req.byState)


def RecvDojoScrambleRewardReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    app = g_pApp

    pDojo = g_pDojoManager.GetDojoByDojoTblidx(req.dojoTblidx)
    if pDojo:
        pGuild = g_pGuildManager.GetGuild(req.guildId)
        if pGuild:
            #printf("RecvDojoScrambleRewardReq: Winner %u \n", req->guildId);
            CNtlPacket packet(len(sTU_DOJO_SCRAMBLE_RESULT_NFY))
            res = packet.GetPacketData()
            res.wOpCode = TU_DOJO_SCRAMBLE_RESULT_NFY
            res.winGuildId = req.guildId
            packet.SetPacketLen(len(sTU_DOJO_SCRAMBLE_RESULT_NFY))

            pGuild.Broadcast(packet)

            challengeGuildId = (pDojo.GetDojoData().challengeGuildId == req.guildId) ? pDojo.GetDojoData().guildId : pDojo.GetDojoData().challengeGuildId

            pOpponent = g_pGuildManager.GetGuild(challengeGuildId)
            if pOpponent:
                pOpponent.Broadcast(packet)
                pOpponent.SetDojo(None)

            if pDojo.GetDojoData().guildId != req.guildId:
                pDojo.ChangeDojoOwner(pGuild)

            CNtlPacket packet2(len(sTQ_DOJO_SCRAMBLE_REWARD_REQ))
            res2 = packet2.GetPacketData()
            res2.wOpCode = TQ_DOJO_SCRAMBLE_REWARD_REQ
            res2.dojoTblidx = req.dojoTblidx
            res2.dwAddGuildReputation = req.dwAddGuildReputation
            res2.guildId = req.guildId
            res2.qwGuildFunctionFlag = pGuild.GetInfo().qwGuildFunctionFlag
            memcpy(res2.sItem, req.sItem, len(sITEM_DATA))
            packet2.SetPacketLen(len(sTQ_DOJO_SCRAMBLE_REWARD_REQ))
            app.SendTo(app.GetQueryServerSession(), packet2)
    else:
        ERR_LOG(LOG_GENERAL, "Could not find dojo %u", req.dojoTblidx)


def RecvDojoScrambleReset(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    pDojo = g_pDojoManager.GetDojoByDojoTblidx(req.dojoTblidx)
    if pDojo:
        pDojo.Reset(req.byState, req.tmNextStepTime)
    else:
        ERR_LOG(LOG_GENERAL, "Could not find dojo %u, byState %u", req.dojoTblidx, req.byState)

def RecvDojoScramblePointNfy(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    pDojo = g_pDojoManager.GetDojoByDojoTblidx(req.sData.dojoTblidx)
    if pDojo:
        pDojo.UpdateWarPoints(req.sData)

def RecvDojoScrambleShieftSealStateNfy(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    pDojo = g_pDojoManager.GetDojoByDojoTblidx(req.dojoTblidx)
    if pDojo:
        pDojo.UpdateSeal(req.guildId, req.objectTblidx)


#--------------------------------------------------------------------------------------//
#		DOJO INFO REQ
#--------------------------------------------------------------------------------------//
def RecvDojoNpcInfoReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket gPacket(len(sTG_DOJO_NPC_INFO_RES))
    gRes = gPacket.GetPacketData()
    gRes.wOpCode = TG_DOJO_NPC_INFO_RES
    gRes.charId = req.charId
    gRes.wResultCode = GAME_SUCCESS

    g_pDojoManager.SendDojoInfo(req.dojoTblidx, gRes.sData, gRes.wResultCode)

    gPacket.SetPacketLen(len(sTG_DOJO_NPC_INFO_RES))
    g_pApp.Send(GetHandle(), gPacket)

def RecvDojoSendTeleportProposal(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    # remember it for members that come online or leave the dojo during the war
    if CDojo* pDojo = g_pDojoManager.GetDojo(req.defGuildId):
        teleportData: "sDBO_DOJO_TELEPORT_DATA" = None
        teleportData.byTeleportType = req.byTeleportType
        teleportData.wWaitTime = req.wWaitTime
        teleportData.destWorldId = req.destWorldId
        teleportData.destWorldTblidx = req.destWorldTblidx
        teleportData.vDestDefLoc = req.vDestDefLoc
        teleportData.vDestAttLoc = req.vDestAttLoc
        teleportData.destServerChannelId = DOJO_CHANNEL_INDEX
        teleportData.destServerIndex = 0
        pDojo.SetTeleportData(teleportData)

    pDefGuild = g_pGuildManager.GetGuild(req.defGuildId)

    CNtlPacket gPacket(len(sTG_DOJO_SEND_TELEPORT_PROPOSAL_NFY))
    res = gPacket.GetPacketData()
    res.wOpCode = TG_DOJO_SEND_TELEPORT_PROPOSAL_NFY
    res.byTeleportType = req.byTeleportType
    res.wWaitTime = req.wWaitTime
    res.destWorldId = req.destWorldId
    res.destWorldTblidx = req.destWorldTblidx
    res.vDestLoc = req.vDestDefLoc
    res.destServerChannelId = DOJO_CHANNEL_INDEX
    res.destServerIndex = 0
    pDefGuild.FillOnlineMember(res.aMemberId, res.byCount)
    gPacket.SetPacketLen(len(sTG_DOJO_SEND_TELEPORT_PROPOSAL_NFY))
    g_pServerInfoManager.Broadcast(gPacket, DOJO_CHANNEL_INDEX)


    pAttGuild = g_pGuildManager.GetGuild(req.attGuildId)

    CNtlPacket gPacket2(len(sTG_DOJO_SEND_TELEPORT_PROPOSAL_NFY))
    res2 = gPacket2.GetPacketData()
    res2.wOpCode = TG_DOJO_SEND_TELEPORT_PROPOSAL_NFY
    res2.byTeleportType = req.byTeleportType
    res2.wWaitTime = req.wWaitTime
    res2.destWorldId = req.destWorldId
    res2.destWorldTblidx = req.destWorldTblidx
    res2.vDestLoc = req.vDestAttLoc
    res2.destServerChannelId = DOJO_CHANNEL_INDEX
    res2.destServerIndex = 0
    pAttGuild.FillOnlineMember(res2.aMemberId, res2.byCount)
    gPacket2.SetPacketLen(len(sTG_DOJO_SEND_TELEPORT_PROPOSAL_NFY))
    g_pServerInfoManager.Broadcast(gPacket2, DOJO_CHANNEL_INDEX)

#--------------------------------------------------------------------------------------//
#		DOJO GM COMMAND (start / next / stop), the war itself runs on the dojo channel
#--------------------------------------------------------------------------------------//
def RecvDojoCommand(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    hDojoChannel = g_pServerInfoManager.GetGsSession(DOJO_CHANNEL_INDEX)
    if hDojoChannel == INVALID_HSESSION:
        ERR_LOG(LOG_GENERAL, "Dojo command %u ignored, dojo channel %u is not connected", req.byCommand, DOJO_CHANNEL_INDEX)
        return

    CNtlPacket packet(len(sTG_DOJO_COMMAND))
    res = packet.GetPacketData()
    res.wOpCode = TG_DOJO_COMMAND
    res.byCommand = req.byCommand
    res.dojoTblidx = req.dojoTblidx
    packet.SetPacketLen(len(sTG_DOJO_COMMAND))
    g_pApp.Send(hDojoChannel, packet)


#--------------------------------------------------------------------------------------//
#		BROADCAST MESSAGE
#--------------------------------------------------------------------------------------//
def RecvBroadcastingSystemNfy(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    #send result
    CNtlPacket packet(len(sTU_BROADCASTING_SYSTEM_NFY))
    res = packet.GetPacketData()
    res.wOpCode = TU_BROADCASTING_SYSTEM_NFY
    res.byMsgType = req.byMsgType

    match res.byMsgType:
        case DBO_BROADCASTING_MSG_TYPE_ITEMUPGRADE:
            memcpy(res.sData.sItemUpgrade, req.sData.sItemUpgrade, len(req.sData.sItemUpgrade))
            break
        case DBO_BROADCASTING_MSG_TYPE_ITEMMIX:
            memcpy(res.sData.sItemMix, req.sData.sItemMix, len(req.sData.sItemMix))
            break
        case DBO_BROADCASTING_MSG_TYPE_TMQ:
            memcpy(res.sData.sTmqRecord, req.sData.sTmqRecord, len(req.sData.sTmqRecord))
            break
        case DBO_BROADCASTING_MSG_TYPE_BUDOKAI:
            memcpy(res.sData.sBudokaiRecord, req.sData.sBudokaiRecord, len(req.sData.sBudokaiRecord))
            break
        case DBO_BROADCASTING_MSG_TYPE_WAGUWAGU_1ST:
            memcpy(res.sData.sWaguWagu1st, req.sData.sWaguWagu1st, len(req.sData.sWaguWagu1st))
            break
        case DBO_BROADCASTING_MSG_TYPE_CCBD:
            memcpy(res.sData.sCCBD, req.sData.sCCBD, len(req.sData.sCCBD))
            break

    packet.SetPacketLen(len(sTU_BROADCASTING_SYSTEM_NFY))
    g_pPlayerManager.SendMsgToAll(packet)


def RecvWaguCoinIncreaseNfy(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    player = g_pPlayerManager.FindPlayerWithAccID(req.accountId)
    if player and player.GetPcInitState():
        player.SetWaguMachineCoin(req.dwWaguCoin)

        CNtlPacket packet(len(sTU_WAGUWAGUCOIN_UPDATE_INFO))
        res = packet.GetPacketData()
        res.wOpCode = TU_WAGUWAGUCOIN_UPDATE_INFO
        res.wWaguWaguCoin = req.dwWaguCoin
        packet.SetPacketLen(len(sTU_WAGUWAGUCOIN_UPDATE_INFO))
        g_pApp.Send(player.GetClientSessionID(), packet)


def RecvEventCoinIncreaseNfy(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    player = g_pPlayerManager.FindPlayerWithAccID(req.accountId)
    if player and player.GetPcInitState():
        player.SetEventMachineCoin(req.dwEventCoin)

        CNtlPacket packet(len(sTU_EVENTCOIN_UPDATE_INFO))
        res = packet.GetPacketData()
        res.wOpCode = TU_EVENTCOIN_UPDATE_INFO
        res.wEventCoin = req.dwEventCoin
        packet.SetPacketLen(len(sTU_EVENTCOIN_UPDATE_INFO))
        g_pApp.Send(player.GetClientSessionID(), packet)
