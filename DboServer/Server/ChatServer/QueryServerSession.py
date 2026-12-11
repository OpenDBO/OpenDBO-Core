# -*- coding: utf-8 -*-
"""
DboServer/Server/ChatServer/QueryServerSession.py

Python module, lovingly hand-ported from `DboServer/Server/ChatServer/QueryServerSession.cpp` (1110 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from QueryServerSession import *  # noqa: F403 (it is fine)
from ChatServer import *  # noqa: F403 (it is fine)
from NtlPacketQT import *  # noqa: F403 (it is fine)
from NtlPacketTG import *  # noqa: F403 (it is fine)
from NtlPacketTU import *  # noqa: F403 (it is fine)
from AuctionHouse import *  # noqa: F403 (it is fine)
from DojoManager import *  # noqa: F403 (it is fine)
from GuildManager import *  # noqa: F403 (it is fine)


def OnConnect(self) -> "int":
    NTL_PRINT(PRINT_APP, "CONNECTED TO QUERY SERVER")
    app = g_pApp
    app.SetQueryServerSession(self)

    NTL_PRINT(PRINT_APP, "Init Auctionhouse Manager")
    auctionhouse_manager = CAutionhouse

    NTL_PRINT(PRINT_APP, "Init Guild Manager")
    guild_manager = CGuildManager

    NTL_PRINT(PRINT_APP, "Init Dojo Manager")
    dojo_manager = CDojoManager

    return CNtlSession.OnConnect()


def OnClose(self) -> None:
    NTL_PRINT(PRINT_APP, "DISCONNECTED FROM QUERY SERVER")
    app = g_pApp
    app.SetQueryServerSession(None)


def OnDispatch(self, pPacket) -> "int":
    app = g_pApp
    pHeader = pPacket.GetPacketData()

    #printf("pHeader->wOpCode %d \n", pHeader->wOpCode);
    match pHeader.wOpCode:
        case QT_GUILD_CREATE_RES:
            RecvGuildCreateRes(pPacket, app)
            break
        case QT_GUILD_DATA:
            RecvGuildData(pPacket, app)
            break
        case QT_GUILD_MEMBER_DATA:
            RecvGuildMemberData(pPacket, app)
            break
        case QT_GUILD_DISBAND_RES:
            RecvGuildDisbandRes(pPacket, app)
            break
        case QT_GUILD_INVITE_RES:
            RecvGuildInviteRes(pPacket, app)
            break
        case QT_GUILD_LEAVE_RES:
            RecvGuildLeaveRes(pPacket, app)
            break
        case QT_GUILD_KICK_OUT_RES:
            RecvGuildKickOutRes(pPacket, app)
            break
        case QT_GUILD_APPOINT_SECOND_MASTER_RES:
            RecvGuildAppointSecondMasterRes(pPacket, app)
            break
        case QT_GUILD_DISMISS_SECOND_MASTER_RES:
            RecvGuildDismissSecondMasterRes(pPacket, app)
            break
        case QT_GUILD_CHANGE_GUILD_MASTER_RES:
            RecvGuildChangeGuildMasterRes(pPacket, app)
            break
        case QT_GUILD_FUNCTION_ADD_RES:
            RecvGuildFunctionAddRes(pPacket, app)
            break
        case QT_GUILD_GIVE_ZENNY_RES:
            RecvGuildGiveZeniRes(pPacket, app)
            break
        case QT_GUILD_CHANGE_NOTICE_RES:
            RecvGuildChangeNoticeRes(pPacket, app)
            break
        case QT_GUILD_CREATE_MARK_RES:
            RecvGuildCreateMarkRes(pPacket, app)
            break
        case QT_GUILD_CHANGE_MARK_RES:
            RecvGuildChangeMarkRes(pPacket, app)
            break
        case QT_GUILD_CHANGE_NAME_RES:
            RecvGuildChangeNameRes(pPacket, app)
            break

        case QT_DOJO_DATA_RES:
            RecvDojoDataRes(pPacket, app)
            break
        case QT_DOJO_CREATE_RES:
            RecvDojoCreateRes(pPacket, app)
            break
        case QT_DOJO_UPDATE_RES:
            RecvDojoUpdateRes(pPacket, app)
            break
        case QT_DOJO_DEL_RES:
            RecvDojoDeleteRes(pPacket, app)
            break
        case QT_DOJO_FUNCTION_ADD_RES:
            RecvDojoFunctionAddRes(pPacket, app)
            break

        case QT_DOJO_BUDOKAI_SEED_ADD_RES:
            RecvDojoBudokaiSeedAddRes(pPacket, app)
            break
        case QT_DOJO_BUDOKAI_SEED_DEL_RES:
            RecvDojoBudokaiSeedDelRes(pPacket, app)
            break
        case QT_DOJO_SCRAMBLE_REWARD_RES:
            RecvDojoScrambleRewardRes(pPacket, app)
            break
        case QT_DOJO_CHANGE_NOTICE_RES:
            RecvDojoChangeNoticeRes(pPacket, app)
            break
        case QT_TENKAICHIDAISIJYOU_SELL_RES:
            RecvAuctionHouseSellRes(pPacket, app)
            break
        case QT_TENKAICHIDAISIJYOU_SELL_CANCEL_RES:
            RecvAuctionHouseSellCancelRes(pPacket, app)
            break
        case QT_TENKAICHIDAISIJYOU_BUY_RES:
            RecvAuctionHouseBuyRes(pPacket, app)
            break
        case QT_TENKAICHIDAISIJYOU_SERVERDATA_RES:
            RecvAuctionHouseServerDataRes(pPacket, app)
            break
        case QT_TENKAICHIDAISIJYOU_PERIODEND_RES:
            RecvAuctionHousePeriodEndRes(pPacket, app)
            break

        case QT_HLS_SLOT_MACHINE_EXTRACT_RES:
            RecvHlsSlotMachineExtractRes(pPacket, app)
            break

        case _:
            pass


    return NTL_SUCCESS


def RecvGuildCreateRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    pPlayer = g_pPlayerManager.FindPlayerWithCharID(req.aMemberData[0].charId)
    if pPlayer:
        CNtlPacket gamePacket0(len(sTG_GUILD_CREATE_RES))
        gameRes0 = gamePacket0.GetPacketData()
        gameRes0.wOpCode = TG_GUILD_CREATE_RES
        gameRes0.creatorCharId = req.aMemberData[0].charId
        gameRes0.wResultCode = req.wResultCode
        gameRes0.dwSpentZenny = req.dwSpentZenny
        gamePacket0.SetPacketLen(len(sTG_GUILD_CREATE_RES))
        app.Send(g_pServerInfoManager.GetGsSession(pPlayer.GetChannel()), gamePacket0)

    if req.wResultCode == GAME_SUCCESS:
        g_pGuildManager.CreateGuild(req.guildData, req.aMemberData, req.byMemberCount)

def RecvGuildData(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    g_pGuildManager.CreateGuild(req.guildData)

    #send to all channels (required if chat server restarts)
    CNtlPacket gamePacket(len(sTG_GUILD_CREATED_NFY))
    gameRes = gamePacket.GetPacketData()
    gameRes.wOpCode = TU_GUILD_CREATED_NFY
    gameRes.guildId = req.guildData.guildId
    NTL_SAFE_WCSCPY(gameRes.wszGuildName, req.guildData.wszName)
    memcpy(gameRes.guildMark, req.guildData.sMark, len(sDBO_GUILD_MARK))
    memcpy(gameRes.sDogi, req.guildData.sDogi, len(sDBO_DOGI_DATA))
    gameRes.qwGuildFunctionFlag = req.guildData.qwGuildFunctionFlag
    gamePacket.SetPacketLen(len(sTG_GUILD_CREATED_NFY))
    g_pServerInfoManager.Broadcast(gamePacket)

def RecvGuildMemberData(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    if CGuild* pGuild = g_pGuildManager.GetGuild(req.guildId):
        pGuild.AddMemberInfo(req.guildMemberData)


def RecvGuildDisbandRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    if CGuild* pGuild = g_pGuildManager.GetGuild(req.guildId):
        if req.bByUser:
            if CPlayer* pPlayer = g_pPlayerManager.FindPlayerWithCharID(pGuild.GetGuildMaster()):
                CNtlPacket packet(len(sTU_GUILD_DISBAND_RES))
                res = packet.GetPacketData()
                res.wOpCode = TU_GUILD_DISBAND_RES
                res.wResultCode = req.wResultCode
                packet.SetPacketLen(len(sTU_GUILD_DISBAND_RES))
                app.Send(pPlayer.GetClientSessionID(), packet)

        if req.wResultCode == CHAT_SUCCESS:
            pGuild.DisbandGuild()

            CNtlPacket packet2(len(sTG_GUILD_DESTROYED_NFY))
            res2 = packet2.GetPacketData()
            res2.wOpCode = TG_GUILD_DESTROYED_NFY
            res2.guildId = req.guildId
            packet2.SetPacketLen(len(sTG_GUILD_DESTROYED_NFY))
            g_pServerInfoManager.Broadcast(packet2)


def RecvGuildInviteRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    if req.wResultCode == GAME_SUCCESS:
        pGuild = g_pGuildManager.GetGuild(req.guildId)
        if pGuild:
            pNewMember = g_pPlayerManager.FindPlayerWithCharID(req.inviteeCharId)

            #send new member joined info to guild
            CNtlPacket packet(len(sTU_GUILD_MEMBER_JOINED_NFY))
            res = packet.GetPacketData()
            res.wOpCode = TU_GUILD_MEMBER_JOINED_NFY

            if pNewMember:
                res.memberInfo.bIsOnline = True
                res.memberInfo.byClass = pNewMember.GetClass()
                res.memberInfo.byLevel = pNewMember.GetLevel()
                res.memberInfo.byRace = pNewMember.GetRace()
                res.memberInfo.charId = pNewMember.GetCharID()
                res.memberInfo.dwReputation = pNewMember.GetReputation()
                res.memberInfo.mapNameTblidx = pNewMember.GetMapNameTblidx()
                NTL_SAFE_WCSCPY(res.memberInfo.wszMemberName, pNewMember.GetCharName())
            else:
                res.memberInfo.bIsOnline = False

            packet.SetPacketLen(len(sTU_GUILD_MEMBER_JOINED_NFY))
            pGuild.Broadcast(packet)

            pGuild.AddMemberInfo(res.memberInfo)

            #send to gameserver
            CNtlPacket gamePacket(len(sTG_GUILD_PLAYER_GUILDID_CHANGED_NFY))
            gameRes = gamePacket.GetPacketData()
            gameRes.wOpCode = TG_GUILD_PLAYER_GUILDID_CHANGED_NFY
            gameRes.newGuildId = req.guildId
            gameRes.charId = req.inviteeCharId
            gamePacket.SetPacketLen(len(sTG_GUILD_PLAYER_GUILDID_CHANGED_NFY))
            g_pServerInfoManager.Broadcast(gamePacket)

            if pNewMember:
                pGuild.InsertOnlineMember(pNewMember.GetCharID(), pNewMember)
                pNewMember.SetGuild(pGuild)

                #load guild info
                CNtlPacket packet2(len(sTU_GUILD_INFO))
                res2 = packet2.GetPacketData()
                res2.wOpCode = TU_GUILD_INFO
                memcpy(res2.guildInfo, pGuild.GetInfo(), len(sDBO_GUILD_INFO))
                packet2.SetPacketLen(len(sTU_GUILD_INFO))
                g_pApp.Send(pNewMember.GetClientSessionID(), packet2)

                #load member info
                pGuild.LoadGuildMembers(pNewMember)

def RecvGuildLeaveRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    pPlayer = g_pPlayerManager.FindPlayerWithCharID(req.leavingMemberCharId)

    if req.wResultCode == CHAT_SUCCESS:
        if CGuild* pGuild = g_pGuildManager.GetGuild(req.guildId):
            if pPlayer:
                pPlayer.SetGuild(None)

            pGuild.RemoveSecondGuildMaster(req.leavingMemberCharId)
            pGuild.DelMemberInfo(req.leavingMemberCharId)
            pGuild.EraseOnlineMember(req.leavingMemberCharId)

            CNtlPacket packet(len(sTU_GUILD_MEMBER_LEFT_NFY))
            res = packet.GetPacketData()
            res.wOpCode = TU_GUILD_MEMBER_LEFT_NFY
            res.memberCharId = req.leavingMemberCharId
            packet.SetPacketLen(len(sTU_GUILD_MEMBER_LEFT_NFY))
            pGuild.Broadcast(packet)

            CNtlPacket packet2(len(sTG_GUILD_PLAYER_GUILDID_CHANGED_NFY))
            res2 = packet2.GetPacketData()
            res2.wOpCode = TG_GUILD_PLAYER_GUILDID_CHANGED_NFY
            res2.charId = req.leavingMemberCharId
            res2.newGuildId = 0
            packet2.SetPacketLen(len(sTG_GUILD_PLAYER_GUILDID_CHANGED_NFY))
            g_pServerInfoManager.Broadcast(packet2)

    if pPlayer:
        CNtlPacket packet(len(sTU_GUILD_LEAVE_RES))
        res = packet.GetPacketData()
        res.wOpCode = TU_GUILD_LEAVE_RES
        res.wResultCode = req.wResultCode
        packet.SetPacketLen(len(sTU_GUILD_LEAVE_RES))
        app.Send(pPlayer.GetClientSessionID(), packet)

def RecvGuildKickOutRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    pPlayer = g_pPlayerManager.FindPlayerWithCharID(req.kickedOutMemberCharId)

    if CGuild* pGuild = g_pGuildManager.GetGuild(req.guildId):
        if req.wResultCode == CHAT_SUCCESS:
            CNtlPacket packet(len(sTU_GUILD_MEMBER_KICKED_OUT_NFY))
            res = packet.GetPacketData()
            res.wOpCode = TU_GUILD_MEMBER_KICKED_OUT_NFY
            res.memberCharId = req.kickedOutMemberCharId
            packet.SetPacketLen(len(sTU_GUILD_MEMBER_KICKED_OUT_NFY))
            pGuild.Broadcast(packet)

            if pPlayer:
                pPlayer.SetGuild(None)

            pGuild.RemoveSecondGuildMaster(req.kickedOutMemberCharId)
            pGuild.DelMemberInfo(req.kickedOutMemberCharId)
            pGuild.EraseOnlineMember(req.kickedOutMemberCharId)

            CNtlPacket packet2(len(sTG_GUILD_PLAYER_GUILDID_CHANGED_NFY))
            res2 = packet2.GetPacketData()
            res2.wOpCode = TG_GUILD_PLAYER_GUILDID_CHANGED_NFY
            res2.charId = req.kickedOutMemberCharId
            res2.newGuildId = 0
            packet2.SetPacketLen(len(sTG_GUILD_PLAYER_GUILDID_CHANGED_NFY))
            g_pServerInfoManager.Broadcast(packet2)

        if CPlayer* pMaster = g_pPlayerManager.FindPlayerWithCharID(pGuild.GetGuildMaster()):
            CNtlPacket packet(len(sTU_GUILD_KICK_OUT_RES))
            res = packet.GetPacketData()
            res.wOpCode = TU_GUILD_KICK_OUT_RES
            res.wResultCode = req.wResultCode
            res.kickedOutMemberCharId = req.kickedOutMemberCharId
            packet.SetPacketLen(len(sTU_GUILD_KICK_OUT_RES))
            g_pApp.Send(pMaster.GetClientSessionID(), packet)

def RecvGuildAppointSecondMasterRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    if CGuild* pGuild = g_pGuildManager.GetGuild(req.guildId):
        if req.wResultCode == CHAT_SUCCESS:
            pGuild.AddSecondGuildMaster(req.targetMemberCharId)

            CNtlPacket packet(len(sTU_GUILD_SECOND_MASTER_APPOINTED_NFY))
            res = packet.GetPacketData()
            res.wOpCode = TU_GUILD_SECOND_MASTER_APPOINTED_NFY
            res.memberCharId = req.targetMemberCharId
            packet.SetPacketLen(len(sTU_GUILD_SECOND_MASTER_APPOINTED_NFY))
            pGuild.Broadcast(packet, pGuild.GetGuildMaster())

        if CPlayer* pMaster = g_pPlayerManager.FindPlayerWithCharID(pGuild.GetGuildMaster()):
            CNtlPacket packet(len(sTU_GUILD_APPOINT_SECOND_MASTER_RES))
            res = packet.GetPacketData()
            res.wOpCode = TU_GUILD_APPOINT_SECOND_MASTER_RES
            res.wResultCode = req.wResultCode
            res.secondMasterCharId = req.targetMemberCharId
            packet.SetPacketLen(len(sTU_GUILD_APPOINT_SECOND_MASTER_RES))
            g_pApp.Send(pMaster.GetClientSessionID(), packet)

def RecvGuildDismissSecondMasterRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    if CGuild* pGuild = g_pGuildManager.GetGuild(req.guildId):
        if req.wResultCode == CHAT_SUCCESS:
            pGuild.RemoveSecondGuildMaster(req.targetMemberCharId)

            CNtlPacket packet(len(sTU_GUILD_SECOND_MASTER_DISMISSED_NFY))
            res = packet.GetPacketData()
            res.wOpCode = TU_GUILD_SECOND_MASTER_DISMISSED_NFY
            res.memberCharId = req.targetMemberCharId
            packet.SetPacketLen(len(sTU_GUILD_SECOND_MASTER_DISMISSED_NFY))
            pGuild.Broadcast(packet, pGuild.GetGuildMaster())

        if CPlayer* pMaster = g_pPlayerManager.FindPlayerWithCharID(pGuild.GetGuildMaster()):
            CNtlPacket packet(len(sTU_GUILD_DISMISS_SECOND_MASTER_RES))
            res = packet.GetPacketData()
            res.wOpCode = TU_GUILD_DISMISS_SECOND_MASTER_RES
            res.wResultCode = req.wResultCode
            res.secondMasterCharId = req.targetMemberCharId
            packet.SetPacketLen(len(sTU_GUILD_DISMISS_SECOND_MASTER_RES))
            g_pApp.Send(pMaster.GetClientSessionID(), packet)

def RecvGuildChangeGuildMasterRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    if CGuild* pGuild = g_pGuildManager.GetGuild(req.guildId):
        if CPlayer* pMaster = g_pPlayerManager.FindPlayerWithCharID(pGuild.GetGuildMaster()):
            CNtlPacket packet(len(sTU_GUILD_CHANGE_GUILD_MASTER_RES))
            res = packet.GetPacketData()
            res.wOpCode = TU_GUILD_CHANGE_GUILD_MASTER_RES
            res.wResultCode = req.wResultCode
            res.newMasterCharId = req.newMasterCharId
            packet.SetPacketLen(len(sTU_GUILD_CHANGE_GUILD_MASTER_RES))
            g_pApp.Send(pMaster.GetClientSessionID(), packet)

        if req.wResultCode == CHAT_SUCCESS:
            CNtlPacket packet(len(sTU_GUILD_GUILD_MASTER_CHANGED_NFY))
            res = packet.GetPacketData()
            res.wOpCode = TU_GUILD_GUILD_MASTER_CHANGED_NFY
            res.memberCharId = req.newMasterCharId
            packet.SetPacketLen(len(sTU_GUILD_GUILD_MASTER_CHANGED_NFY))
            pGuild.Broadcast(packet, pGuild.GetGuildMaster())

            pGuild.SetGuildMaster(req.newMasterCharId)


def RecvGuildFunctionAddRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket gamePacket0(len(sTG_GUILD_FUNCTION_ADD_RES))
    gameRes0 = gamePacket0.GetPacketData()
    gameRes0.wOpCode = TG_GUILD_FUNCTION_ADD_RES
    gameRes0.masterCharId = req.masterCharId
    gameRes0.wResultCode = req.wResultCode
    gameRes0.dwZenny = req.dwZenny
    gameRes0.qwGuildFunctionFlag = req.qwGuildFunctionFlag
    gamePacket0.SetPacketLen(len(sTG_GUILD_FUNCTION_ADD_RES))
    app.Send(g_pServerInfoManager.GetGsSession(req.byServerChannelIndex), gamePacket0)

    if req.wResultCode == GAME_SUCCESS:
        pGuild = g_pGuildManager.GetGuild(req.guildId)
        if pGuild:
            pGuild.SetGuildFunctionFlag(req.qwGuildFunctionFlag)
            pGuild.UpdateReputation(Dbo_GetGuildFunctionInfo(eDBO_GUILD_FUNCTION(req.byFunction)).dwRequiredPoint, False)

            #send to user
            CNtlPacket packet2(len(sTU_GUILD_FUNCTION_CHANGE_NFY))
            res2 = packet2.GetPacketData()
            res2.wOpCode = TU_GUILD_FUNCTION_CHANGE_NFY
            res2.byNewFunc = req.byFunction
            res2.qwGuildFunctionFlag = req.qwGuildFunctionFlag
            packet2.SetPacketLen(len(sTU_GUILD_FUNCTION_CHANGE_NFY))
            pGuild.Broadcast(packet2)

            #send to all channels
            CNtlPacket packet(len(sTG_GUILD_INFO_REFRESHED_NFY))
            res = packet.GetPacketData()
            res.wOpCode = TG_GUILD_INFO_REFRESHED_NFY
            res.guildId = req.guildId
            res.qwGuildFunctionFlag = req.qwGuildFunctionFlag
            .ZeroMemory(res.wszGuildName, NTL_MAX_SIZE_GUILD_NAME + 1)
            memset(res.sDogi, -1, len(sDBO_DOGI_DATA))
            memset(res.sMark, -1, len(sDBO_GUILD_MARK))
            packet.SetPacketLen(len(sTG_GUILD_INFO_REFRESHED_NFY))
            g_pServerInfoManager.Broadcast(packet)

def RecvGuildGiveZeniRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket gamePacket0(len(sTG_GUILD_GIVE_ZENNY_RES))
    gameRes0 = gamePacket0.GetPacketData()
    gameRes0.wOpCode = TG_GUILD_GIVE_ZENNY_RES
    gameRes0.charId = req.charId
    gameRes0.wResultCode = req.wResultCode
    gameRes0.dwZenny = req.dwZenny
    gamePacket0.SetPacketLen(len(sTG_GUILD_GIVE_ZENNY_RES))
    app.Send(g_pServerInfoManager.GetGsSession(req.byServerChannelIndex), gamePacket0)

    if req.wResultCode == GAME_SUCCESS:
        pGuild = g_pGuildManager.GetGuild(req.guildId)
        if pGuild:
            #send to user
            CNtlPacket packet(len(sTU_GUILD_GIVE_ZENNY_NFY))
            res = packet.GetPacketData()
            res.wOpCode = TU_GUILD_GIVE_ZENNY_NFY
            res.charId = req.charId
            res.dwZenny = req.dwZenny
            packet.SetPacketLen(len(sTU_GUILD_GIVE_ZENNY_NFY))
            pGuild.Broadcast(packet)

            #update guild
            pGuild.UpdateReputation(req.dwAddReputaion, True)


def RecvGuildChangeNoticeRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    if CPlayer* pPlayer = g_pPlayerManager.FindPlayerWithCharID(req.charId):
        CNtlPacket packet(len(sTU_GUILD_CHANGE_NOTICE_RES))
        res = packet.GetPacketData()
        res.wOpCode = TU_GUILD_CHANGE_NOTICE_RES
        res.wResultCode = req.wResultCode
        packet.SetPacketLen(len(sTU_GUILD_CHANGE_NOTICE_RES))
        g_pApp.Send(pPlayer.GetClientSessionID(), packet)

    if req.wResultCode == CHAT_SUCCESS:
        if CGuild* pGuild = g_pGuildManager.GetGuild(req.guildId):
            pGuild.UpdateNotice(req.awchCharName, req.awchNotice)

            CNtlPacket packet2(len(sTU_GUILD_CHANGE_NOTICE_NFY))
            res2 = packet2.GetPacketData()
            res2.wOpCode = TU_GUILD_CHANGE_NOTICE_NFY
            NTL_SAFE_WCSCPY(res2.awchNotice, req.awchNotice)
            res2.wNoticeLengthInUnicode = req.wNoticeLengthInUnicode
            NTL_SAFE_WCSCPY(res2.awchCharName, req.awchCharName)
            packet2.SetPacketLen(len(sTU_GUILD_CHANGE_NOTICE_NFY))
            pGuild.Broadcast(packet2)


def RecvGuildCreateMarkRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket gamePacket0(len(sTG_GUILD_CREATE_MARK_RES))
    gameRes0 = gamePacket0.GetPacketData()
    gameRes0.wOpCode = TG_GUILD_CREATE_MARK_RES
    gameRes0.charId = req.charId
    gameRes0.wResultCode = req.wResultCode
    memcpy(gameRes0.sMark, req.sMark, len(sDBO_GUILD_MARK))
    gamePacket0.SetPacketLen(len(sTG_GUILD_CREATE_MARK_RES))
    app.Send(g_pServerInfoManager.GetGsSession(req.byServerChannelIndex), gamePacket0)

    if req.wResultCode == GAME_SUCCESS:
        pGuild = g_pGuildManager.GetGuild(req.guildId)
        if pGuild:
            #update guild
            pGuild.SetGuildMark(req.sMark)

            #send to all channels
            CNtlPacket packet(len(sTG_GUILD_INFO_REFRESHED_NFY))
            res = packet.GetPacketData()
            res.wOpCode = TG_GUILD_INFO_REFRESHED_NFY
            res.guildId = req.guildId
            res.qwGuildFunctionFlag = 0
            .ZeroMemory(res.wszGuildName, NTL_MAX_SIZE_GUILD_NAME + 1)
            memset(res.sDogi, -1, len(sDBO_DOGI_DATA))
            memcpy(res.sMark, req.sMark, len(sDBO_GUILD_MARK))
            packet.SetPacketLen(len(sTG_GUILD_INFO_REFRESHED_NFY))
            g_pServerInfoManager.Broadcast(packet)

def RecvGuildChangeMarkRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket gamePacket0(len(sTG_GUILD_CHANGE_MARK_RES))
    gameRes0 = gamePacket0.GetPacketData()
    gameRes0.wOpCode = TG_GUILD_CHANGE_MARK_RES
    gameRes0.charId = req.charId
    gameRes0.wResultCode = req.wResultCode
    memcpy(gameRes0.sMark, req.sMark, len(sDBO_GUILD_MARK))
    gameRes0.dwZenny = req.dwZenny
    gamePacket0.SetPacketLen(len(sTG_GUILD_CHANGE_MARK_RES))
    app.Send(g_pServerInfoManager.GetGsSession(req.byServerChannelIndex), gamePacket0)

    if req.wResultCode == GAME_SUCCESS:
        pGuild = g_pGuildManager.GetGuild(req.guildId)
        if pGuild:
            #update guild
            pGuild.SetGuildMark(req.sMark)

            #send to all channels
            CNtlPacket packet(len(sTG_GUILD_INFO_REFRESHED_NFY))
            res = packet.GetPacketData()
            res.wOpCode = TG_GUILD_INFO_REFRESHED_NFY
            res.guildId = req.guildId
            res.qwGuildFunctionFlag = 0
            .ZeroMemory(res.wszGuildName, NTL_MAX_SIZE_GUILD_NAME + 1)
            memset(res.sDogi, -1, len(sDBO_DOGI_DATA))
            memcpy(res.sMark, req.sMark, len(sDBO_GUILD_MARK))
            packet.SetPacketLen(len(sTG_GUILD_INFO_REFRESHED_NFY))
            g_pServerInfoManager.Broadcast(packet)

def RecvGuildChangeNameRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket gamePacket0(len(sTG_GUILD_CHANGE_NAME_RES))
    gameRes0 = gamePacket0.GetPacketData()
    gameRes0.wOpCode = TG_GUILD_CHANGE_NAME_RES
    gameRes0.charId = req.charId
    gameRes0.wResultCode = req.wResultCode
    gameRes0.byPlace = req.byPlace
    gameRes0.byPos = req.byPos
    gameRes0.guildId = req.guildId
    gameRes0.itemId = req.itemId
    NTL_SAFE_WCSCPY(gameRes0.wszGuildName, req.wszGuildName)
    gamePacket0.SetPacketLen(len(sTG_GUILD_CHANGE_NAME_RES))
    app.Send(g_pServerInfoManager.GetGsSession(req.byServerChannelIndex), gamePacket0)

    if req.wResultCode == GAME_SUCCESS:
        pGuild = g_pGuildManager.GetGuild(req.guildId)
        if pGuild:
            #update guild
            pGuild.SetGuildName(req.wszGuildName)

            if CDojo* pDojo = pGuild.GetDojo():
                NTL_SAFE_WCSCPY(pDojo.GetDojoData().wszName, req.wszGuildName)

            #send to all channels
            CNtlPacket packet(len(sTG_GUILD_INFO_REFRESHED_NFY))
            res = packet.GetPacketData()
            res.wOpCode = TG_GUILD_INFO_REFRESHED_NFY
            res.guildId = req.guildId
            res.qwGuildFunctionFlag = 0
            NTL_SAFE_WCSCPY(res.wszGuildName, req.wszGuildName)
            memset(res.sDogi, -1, len(sDBO_DOGI_DATA))
            memset(res.sMark, -1, len(sDBO_GUILD_MARK))
            packet.SetPacketLen(len(sTG_GUILD_INFO_REFRESHED_NFY))
            g_pServerInfoManager.Broadcast(packet)


def RecvDojoDataRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    for i in range(0, req.byCount):
        pDojo = g_pDojoManager.CreateDojo(req.asDojoData[i])
        if pDojo:
            #send dojo created nfy to all channels. Only used when chat server starts while channels online
            CNtlPacket gPacket2(len(sTG_DOJO_CREATED_NFY))
            gRes2 = gPacket2.GetPacketData()
            gRes2.wOpCode = TG_DOJO_CREATED_NFY
            memcpy(gRes2.sDojoData, pDojo, len(sDBO_DOJO_DATA))
            gPacket2.SetPacketLen(len(sTG_DOJO_CREATED_NFY))
            g_pServerInfoManager.Broadcast(gPacket2)

def RecvDojoCreateRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    pDojoData = None

    if req.wResultCode == GAME_SUCCESS:
        pDojoData = g_pDojoManager.CreateDojo(req.charId, req.guildId, req.dojoTblidx)

    pPlayer = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if pPlayer:
        CNtlPacket packet(len(sTG_DOJO_CREATE_RES))
        res = packet.GetPacketData()
        res.wOpCode = TG_DOJO_CREATE_RES
        res.charId = req.charId
        res.wResultCode = req.wResultCode
        packet.SetPacketLen(len(sTG_DOJO_CREATE_RES))
        app.Send(g_pServerInfoManager.GetGsSession(pPlayer.GetChannel()), packet)

        if pDojoData:
            #send to client
            CNtlPacket packet2(len(sTU_DOJO_CREATED_NFY))
            res2 = packet2.GetPacketData()
            res2.wOpCode = TU_DOJO_CREATED_NFY
            memcpy(res2.sDojoData, pDojoData, len(sDBO_DOJO_DATA))
            packet2.SetPacketLen(len(sTU_DOJO_CREATED_NFY))
            g_pApp.Send(pPlayer.GetClientSessionID(), packet2)

def RecvDojoUpdateRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()
    #printf("RecvDojoUpdateRes: req->guildId %u, req->sDojoData.guildId %u, req->wResultCode %u\n", req->guildId, req->sDojoData.guildId, req->wResultCode);
    if req.wResultCode == CHAT_SUCCESS:
        CNtlPacket packet(len(sTG_DOJO_UPDATE_RES))
        res = packet.GetPacketData()
        res.wOpCode = TG_DOJO_UPDATE_RES
        res.guildId = req.guildId
        res.newGuildId = req.sDojoData.guildId
        res.wResultCode = req.wResultCode
        packet.SetPacketLen(len(sTG_DOJO_UPDATE_RES))
        g_pServerInfoManager.Broadcast(packet)

def RecvDojoDeleteRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    if req.wResultCode == GAME_SUCCESS:
        g_pDojoManager.DestroyDojo(req.guildId, req.dojoTblidx)

    pPlayer = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if pPlayer:
        CNtlPacket packet(len(sTG_DOJO_DELETE_RES))
        res = packet.GetPacketData()
        res.wOpCode = TG_DOJO_DELETE_RES
        res.charId = req.charId
        res.wResultCode = req.wResultCode
        packet.SetPacketLen(len(sTG_DOJO_DELETE_RES))
        app.Send(g_pServerInfoManager.GetGsSession(pPlayer.GetChannel()), packet)

def RecvDojoFunctionAddRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket gamePacket0(len(sTG_DOJO_FUNCTION_ADD_RES))
    gameRes0 = gamePacket0.GetPacketData()
    gameRes0.wOpCode = TG_DOJO_FUNCTION_ADD_RES
    gameRes0.masterCharId = req.masterCharId
    gameRes0.wResultCode = req.wResultCode
    gameRes0.dwZenny = req.dwZenny
    gameRes0.qwGuildFunctionFlag = req.qwGuildFunctionFlag
    gameRes0.byFunction = req.byFunction
    gameRes0.guildId = req.guildId
    gamePacket0.SetPacketLen(len(sTG_DOJO_FUNCTION_ADD_RES))
    g_pServerInfoManager.Broadcast(gamePacket0)

    if req.wResultCode == GAME_SUCCESS:
        pGuild = g_pGuildManager.GetGuild(req.guildId)
        if pGuild:
            pGuild.SetGuildFunctionFlag(req.qwGuildFunctionFlag)
            pGuild.UpdateReputation(Dbo_GetGuildFunctionInfo(eDBO_GUILD_FUNCTION(req.byFunction)).dwRequiredPoint, False)

            byNewDojoLevel = Dbo_GetDojoLevel(req.byFunction)
            if pGuild.GetDojo() and byNewDojoLevel > 0:
                if sDBO_DOJO_DATA* pDojoData = pGuild.GetDojo().GetDojoData():
                    pDojoData.byLevel = byNewDojoLevel

            #send to user
            CNtlPacket packet2(len(sTU_GUILD_FUNCTION_CHANGE_NFY))
            res2 = packet2.GetPacketData()
            res2.wOpCode = TU_GUILD_FUNCTION_CHANGE_NFY
            res2.byNewFunc = req.byFunction
            res2.qwGuildFunctionFlag = req.qwGuildFunctionFlag
            packet2.SetPacketLen(len(sTU_GUILD_FUNCTION_CHANGE_NFY))
            pGuild.Broadcast(packet2)

def RecvDojoBudokaiSeedAddRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    if req.wResultCode == CHAT_SUCCESS:
        dojo = g_pDojoManager.GetDojoByDojoTblidx(req.dojoTblidx)
        if dojo:
            NTL_SAFE_WCSCPY(dojo.GetDojoData().wszSeedCharName, req.wszCharName)

    if CPlayer* pPlayer = g_pPlayerManager.FindPlayerWithCharID(req.charId):
        CNtlPacket packet(len(sTU_DOJO_BUDOKAI_SEED_ADD_RES))
        res = packet.GetPacketData()
        res.wOpCode = TU_DOJO_BUDOKAI_SEED_ADD_RES
        res.wResultCode = req.wResultCode
        res.dojoTblidx = req.dojoTblidx
        NTL_SAFE_WCSCPY(res.wszCharName, req.wszCharName)
        packet.SetPacketLen(len(sTU_DOJO_BUDOKAI_SEED_ADD_RES))
        app.Send(pPlayer.GetClientSessionID(), packet)

def RecvDojoBudokaiSeedDelRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    if req.wResultCode == CHAT_SUCCESS:
        dojo = g_pDojoManager.GetDojoByDojoTblidx(req.dojoTblidx)
        if dojo:
            memset(dojo.GetDojoData().wszSeedCharName, 0, len(dojo.GetDojoData().wszSeedCharName))

    if CPlayer* pPlayer = g_pPlayerManager.FindPlayerWithCharID(req.charId):
        CNtlPacket packet(len(sTU_DOJO_BUDOKAI_SEED_DEL_RES))
        res = packet.GetPacketData()
        res.wOpCode = TU_DOJO_BUDOKAI_SEED_DEL_RES
        res.wResultCode = req.wResultCode
        NTL_SAFE_WCSCPY(res.wszCharName, req.wszCharName)
        packet.SetPacketLen(len(sTU_DOJO_BUDOKAI_SEED_DEL_RES))
        app.Send(pPlayer.GetClientSessionID(), packet)


def RecvDojoScrambleRewardRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    if req.wResultCode == CHAT_SUCCESS:
        if CGuild* pGuild = g_pGuildManager.GetGuild(req.guildId):
            pGuild.UpdateReputation(req.dwAddGuildReputation, True)

            CNtlPacket packet2(len(sTU_DOJO_SCRAMBLE_REWARD_NFY))
            res2 = packet2.GetPacketData()
            res2.wOpCode = TU_DOJO_SCRAMBLE_REWARD_NFY
            res2.byCount = 0
            res2.dwAddGuildReputation = req.dwAddGuildReputation
            res2.itemTblidx = req.itemTblidx
            packet2.SetPacketLen(len(sTU_DOJO_SCRAMBLE_REWARD_NFY))
            pGuild.Broadcast(packet2)

def RecvDojoChangeNoticeRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    if req.wResultCode == CHAT_SUCCESS:
        if CGuild* pGuild = g_pGuildManager.GetGuild(req.guildId):
            if CDojo* pDojo = pGuild.GetDojo():
                NTL_SAFE_WCSCPY(pDojo.GetDojoData().wchLeaderName, req.awchCharName)
                NTL_SAFE_WCSCPY(pDojo.GetDojoData().wchNotice, req.awchNotice)

                CNtlPacket packet0(len(sTU_DOJO_NOTICE_CHANGE_NFY))
                res0 = packet0.GetPacketData()
                res0.wOpCode = TU_DOJO_NOTICE_CHANGE_NFY
                res0.wNoticeLengthInUnicode = req.wNoticeLengthInUnicode
                res0.dojoTblidx = req.dojoTblidx
                NTL_SAFE_WCSCPY(res0.awchCharName, req.awchCharName)
                NTL_SAFE_WCSCPY(res0.awchNotice, req.awchNotice)
                packet0.SetPacketLen(len(sTU_DOJO_NOTICE_CHANGE_NFY))
                pGuild.Broadcast(packet0)

    if CPlayer* pPlayer = g_pPlayerManager.FindPlayerWithCharID(req.charId):
        CNtlPacket packet(len(sTU_DOJO_NOTICE_CHANGE_RES))
        res = packet.GetPacketData()
        res.wOpCode = TU_DOJO_NOTICE_CHANGE_RES
        res.wResultCode = req.wResultCode
        packet.SetPacketLen(len(sTU_DOJO_NOTICE_CHANGE_RES))
        app.Send(pPlayer.GetClientSessionID(), packet)

def RecvAuctionHouseSellRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    if req.wResultCode == GAME_SUCCESS:
        g_pAH.AddItem(req.sData)

    player = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if player:
        CNtlPacket packet(len(sTG_TENKAICHIDAISIJYOU_SELL_RES))
        res = packet.GetPacketData()
        res.wOpCode = TG_TENKAICHIDAISIJYOU_SELL_RES
        res.charId = req.charId
        res.byCount = req.sData.byCount
        res.byPlace = req.byPlace
        res.byPosition = req.byPosition
        res.wResultCode = req.wResultCode
        packet.SetPacketLen(len(sTG_TENKAICHIDAISIJYOU_SELL_RES))
        app.Send(g_pServerInfoManager.GetGsSession(player.GetChannel()), packet)

def RecvAuctionHouseSellCancelRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    if req.wResultCode == GAME_SUCCESS:
        g_pAH.DelItem(req.nItem)

    player = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if player:
        CNtlPacket packet(len(sTG_TENKAICHIDAISIJYOU_SELL_CANCEL_RES))
        res = packet.GetPacketData()
        res.wOpCode = TG_TENKAICHIDAISIJYOU_SELL_CANCEL_RES
        res.charId = req.charId
        res.mailID = req.mailId
        res.nItem = req.nItem
        res.wResultCode = req.wResultCode
        packet.SetPacketLen(len(sTG_TENKAICHIDAISIJYOU_SELL_CANCEL_RES))
        g_pApp.Send(g_pServerInfoManager.GetGsSession(player.GetChannel()), packet)

def RecvAuctionHouseBuyRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    if req.wResultCode == GAME_SUCCESS:
        g_pAH.DelItem(req.nItem)

    player = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if player:
        CNtlPacket packet(len(sTG_TENKAICHIDAISIJYOU_BUY_RES))
        res = packet.GetPacketData()
        res.wOpCode = TG_TENKAICHIDAISIJYOU_BUY_RES
        res.charId = req.charId
        res.nItem = req.nItem
        res.dwMoney = req.dwMoney
        res.wResultCode = req.wResultCode
        packet.SetPacketLen(len(sTG_TENKAICHIDAISIJYOU_BUY_RES))
        g_pApp.Send(g_pServerInfoManager.GetGsSession(player.GetChannel()), packet)

def RecvAuctionHouseServerDataRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    for i in range(0, req.byCurPacketCount):
        g_pAH.AddItem(req.sData[i])

    if req.bEndList:
        g_pEventMgr.AddEvent(g_pAH, CAutionhouse.Update, EVENT_SERVER_SESSION_UPDATE, CAutionhouse.UPDATE_AUCTIONHOUSE_TICK, -1, 0)

def RecvAuctionHousePeriodEndRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()


def RecvHlsSlotMachineExtractRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    player = g_pPlayerManager.FindPlayerWithCharID(req.charId)
    if player:
        CNtlPacket packet(len(sTU_HLS_SLOT_MACHINE_EXTRACT_RES))
        res = packet.GetPacketData()
        res.wOpCode = TU_HLS_SLOT_MACHINE_EXTRACT_RES
        res.wResultCode = req.wResultCode
        res.wMachineIndex = req.wMachineIndex

        for i in range(0, req.byExtractCount):
            res.byRanking[i] = req.byRanking[i]

            res.ItemTblidx[i] = req.ItemTblidx[i]
            res.byStackCount[i] = req.byStackCount[i]
            res.bySetCount[i] = req.bySetCount[i]

        bIsEvent = (req.byHlsMachineType == HLS_MACHINE_TYPE_EVENT)
        dwPlayerCoin = bIsEvent ? player.GetEventMachineCoin() : player.GetWaguMachineCoin()

        if req.wResultCode == CHAT_SUCCESS:
            if req.wCoin > dwPlayerCoin:
                res.wNewWaguWaguPoints = 0
                ERR_LOG(LOG_HACK, "SLOT-MACHINE: Player %u, Account %u used more wagu coins than available !!!", req.charId, req.accountId)
            else:
                res.wNewWaguWaguPoints = req.waguPoint

        res.byReallyExtractCount = req.byExtractCount
        packet.SetPacketLen(len(sTU_HLS_SLOT_MACHINE_EXTRACT_RES))
        player.SendPacket(packet)

        if req.wResultCode == CHAT_SUCCESS:
            if bIsEvent:
                player.SetEventMachineCoin(dwPlayerCoin - req.wCoin)
            else:
                player.SetWaguMachineCoin(dwPlayerCoin - req.wCoin)

            ti: "SYSTEMTIME" = None
            GetLocalTime(ti)

            for i in range(0, req.byExtractCount):
                CNtlPacket packet2(len(sTG_WAGUWAGUMACHINE_UPDATE_CASHITEM_INFO))
                res2 = packet2.GetPacketData()
                res2.wOpCode = TG_WAGUWAGUMACHINE_UPDATE_CASHITEM_INFO
                res2.charId = req.charId
                res2.bySetCount = 1
                res2.sInfo.byStackCount = req.byStackCount[i]
                res2.sInfo.HLSitemTblidx = req.ItemTblidx[i]
                res2.sInfo.qwProductId = req.aProductId[i]
                res2.sInfo.tRegTime.day = ti.wDay
                res2.sInfo.tRegTime.hour = ti.wHour
                res2.sInfo.tRegTime.minute = ti.wMinute
                res2.sInfo.tRegTime.month = ti.wMonth
                res2.sInfo.tRegTime.second = ti.wSecond
                res2.sInfo.tRegTime.year = ti.wYear
                packet2.SetPacketLen(len(sTG_WAGUWAGUMACHINE_UPDATE_CASHITEM_INFO))
                app.Send(g_pServerInfoManager.GetGsSession(player.GetChannel()), packet2)

            if bIsEvent:
                CNtlPacket packet3(len(sTG_EVENTCOIN_DECREASE_NFY))
                res3 = packet3.GetPacketData()
                res3.wOpCode = TG_EVENTCOIN_DECREASE_NFY
                res3.charId = req.charId
                res3.wEventCoin = player.GetEventMachineCoin()
                packet3.SetPacketLen(len(sTG_EVENTCOIN_DECREASE_NFY))
                app.Send(g_pServerInfoManager.GetGsSession(player.GetChannel()), packet3)

                CNtlPacket packet4(len(sTU_EVENTCOIN_UPDATE_INFO))
                res4 = packet4.GetPacketData()
                res4.wOpCode = TU_EVENTCOIN_UPDATE_INFO
                res4.wEventCoin = player.GetEventMachineCoin()
                packet4.SetPacketLen(len(sTU_EVENTCOIN_UPDATE_INFO))
                player.SendPacket(packet4)
            else:
                CNtlPacket packet3(len(sTG_WAGUCOIN_DECREASE_NFY))
                res3 = packet3.GetPacketData()
                res3.wOpCode = TG_WAGUCOIN_DECREASE_NFY
                res3.charId = req.charId
                res3.wWaguWaguCoin = player.GetWaguMachineCoin()
                packet3.SetPacketLen(len(sTG_WAGUCOIN_DECREASE_NFY))
                app.Send(g_pServerInfoManager.GetGsSession(player.GetChannel()), packet3)

                CNtlPacket packet4(len(sTU_WAGUWAGUCOIN_UPDATE_INFO))
                res4 = packet4.GetPacketData()
                res4.wOpCode = TU_WAGUWAGUCOIN_UPDATE_INFO
                res4.wWaguWaguCoin = player.GetWaguMachineCoin()
                packet4.SetPacketLen(len(sTU_WAGUWAGUCOIN_UPDATE_INFO))
                player.SendPacket(packet4)
