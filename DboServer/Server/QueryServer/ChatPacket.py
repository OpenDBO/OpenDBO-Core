# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/ChatPacket.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/ChatPacket.cpp` (1342 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from QueryServer import *  # noqa: F403 (it is fine)
from ChatServerSession import *  # noqa: F403 (it is fine)
from NtlPacketTQ import *  # noqa: F403 (it is fine)
from NtlPacketQT import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from PlayerCache import *  # noqa: F403 (it is fine)
from AuctionHouse import *  # noqa: F403 (it is fine)
from Dojo import *  # noqa: F403 (it is fine)
from Guild import *  # noqa: F403 (it is fine)
from Utils import *  # noqa: F403 (it is fine)
from CashshopManager import *  # noqa: F403 (it is fine)
from ItemManager import *  # noqa: F403 (it is fine)
from Repository.GuildRepository import *  # noqa: F403 (it is fine)
from Repository.DojoRepository import *  # noqa: F403 (it is fine)
from Repository.CharacterRepository import *  # noqa: F403 (it is fine)
from Repository.ItemRepository import *  # noqa: F403 (it is fine)
from Repository.AuctionHouseRepository import *  # noqa: F403 (it is fine)
from Repository.MailRepository import *  # noqa: F403 (it is fine)
from Repository.AuditLogRepository import *  # noqa: F403 (it is fine)
from Repository.CashShopRepository import *  # noqa: F403 (it is fine)
from Repository.AccountRepository import *  # noqa: F403 (it is fine)



def RecvGuildCreateReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_GUILD_CREATE_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_GUILD_CREATE_RES
    res.wResultCode = GAME_SUCCESS
    res.byServerChannelIndex = req.byServerChannelIndex
    res.dwSpentZenny = req.dwRequiredZenny
    res.creatorAccountId = req.creatorAccountId
    res.partyId = req.partyId
    res.byMemberCount = 0
    res.aMemberData[0].charId = req.memberCharId[0]

    #create guild
    if CPlayerCache* pCache = g_pPlayerCache.GetCharacter(req.memberCharId[0]):
        if pCache.GetZeni() >= req.dwRequiredZenny and pCache.GetGuildID() == 0:
            pGuildData = g_pGuild.CreateGuild(req.memberCharId[0], req.wszGuildName, req.qwGuildFunctionFlag)
            memcpy(res.guildData, pGuildData, len(sDBO_GUILD_DATA))

            pCache.SetZeni(pCache.GetZeni() - req.dwRequiredZenny)
            g_pCharacterRepository.UpdateMoney(req.memberCharId[0], pCache.GetZeni())

            #add guild members
            for i in range(0, req.byMemberCount):
                if CPlayerCache* pMember = g_pPlayerCache.GetCharacter(req.memberCharId[i]):
                    if pMember.GetGuildID() == 0:
                        pData = sDBO_GUILD_MEMBER_DATA
                        pData.accountId = pMember.GetAccountID()
                        pData.byClass = pMember.GetClass()
                        pData.byLevel = pMember.GetLevel()
                        pData.byRace = pMember.GetRace()
                        pData.charId = pMember.GetCharID()
                        pData.dwReputation = pMember.GetReputation()
                        NTL_SAFE_WCSCPY(pData.wszMemberName, pMember.GetCharName())

                        g_pGuild.AddGuildMember(pGuildData.guildId, pData, pGuildData.wszName)
                        memcpy(res.aMemberData[res.byMemberCount += 1], pData, len(sDBO_GUILD_MEMBER_DATA))

                        #set member guild data
                        pMember.SetGuild(pGuildData.guildId, pGuildData.wszName)
        else:
            res.wResultCode = QUERY_FAIL
    else:
        res.wResultCode = QUERY_FAIL


    packet.SetPacketLen(len(sQT_GUILD_CREATE_RES))
    app.Send(GetHandle(), packet)

def RecvGuildDataReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    UNREFERENCED_PARAMETER(app)
    UNREFERENCED_PARAMETER(req)

    g_pGuild.SendGuildData(GetHandle())

def RecvGuildDisbandReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_GUILD_DISBAND_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_GUILD_DISBAND_RES
    res.wResultCode = CHAT_SUCCESS
    res.bByUser = req.bByUser
    res.guildId = req.guildId
    res.timeToDisband = req.timeToDisband


    if sDBO_GUILD_DATA* pGuildData = g_pGuild.GetGuildData(req.guildId):
        g_pGuild.RemoveGuild(req.guildId)
        del pGuildData

        if g_pDojo.DeleteDojo(req.guildId):
            g_pDojoRepository.DeleteByGuildId(req.guildId)
    else:
        res.wResultCode = QUERY_FAIL


    packet.SetPacketLen(len(sQT_GUILD_DISBAND_RES))
    app.Send(GetHandle(), packet)

def RecvGuildInviteReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_GUILD_INVITE_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_GUILD_INVITE_RES
    res.wResultCode = GAME_SUCCESS
    res.guildId = req.guildId
    res.inviteeCharId = req.inviteeCharId

    #create guild
    if CPlayerCache* pCache = g_pPlayerCache.GetCharacter(req.inviteeCharId):
        if pCache.GetGuildID() == 0:  #check if not inside a guild
            if sDBO_GUILD_DATA* pGuild = g_pGuild.GetGuildData(req.guildId):
                pData = sDBO_GUILD_MEMBER_DATA
                pData.accountId = pCache.GetAccountID()
                pData.byClass = pCache.GetClass()
                pData.byLevel = pCache.GetLevel()
                pData.byRace = pCache.GetRace()
                pData.charId = pCache.GetCharID()
                pData.dwReputation = pCache.GetReputation()
                NTL_SAFE_WCSCPY(pData.wszMemberName, pCache.GetCharName())

                g_pGuild.AddGuildMember(pGuild.guildId, pData, pGuild.wszName)

                #set member guild data
                pCache.SetGuild(pGuild.guildId, pGuild.wszName)
            else:
                res.wResultCode = QUERY_FAIL
        else:
            res.wResultCode = QUERY_FAIL
    else:
        res.wResultCode = QUERY_FAIL


    packet.SetPacketLen(len(sQT_GUILD_INVITE_RES))
    app.Send(GetHandle(), packet)

def RecvGuildLeaveReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_GUILD_LEAVE_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_GUILD_LEAVE_RES
    res.wResultCode = CHAT_SUCCESS
    res.leavingMemberCharId = req.leavingMemberCharId


    if CPlayerCache* pCache = g_pPlayerCache.GetCharacter(req.leavingMemberCharId):
        if pCache.GetGuildID() != 0:  #check if inside guild
            if sDBO_GUILD_DATA* pGuildData = g_pGuild.GetGuildData(pCache.GetGuildID()):
                if g_pGuild.RemoveGuildMember(pCache.GetGuildID(), req.leavingMemberCharId):  #remove from guild
                    res.guildId = pGuildData.guildId

                    #if is second guild master then unset
                    for i in range(0, DBO_MAX_SECOND_MASTER_IN_GUILD):
                        if pGuildData.guildSecondMaster[i] == req.leavingMemberCharId:
                            pGuildData.guildSecondMaster[i] = INVALID_CHARACTERID

                            CNtlString rowName("second_master_char_id")
                            if i > 0:
                                rowName.Format("second_master_%i_char_id", i + 1)

                            g_pGuildRepository.UpdateSecondMaster(rowName.c_str(), INVALID_CHARACTERID, pCache.GetGuildID())

                            break

                    pCache.SetGuild(0, None)
                else:
                    res.wResultCode = QUERY_FAIL
            else:
                res.wResultCode = QUERY_FAIL
        else:
            res.wResultCode = QUERY_FAIL
    else:
        res.wResultCode = QUERY_FAIL


    packet.SetPacketLen(len(sQT_GUILD_LEAVE_RES))
    app.Send(GetHandle(), packet)

def RecvGuildKickOutReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_GUILD_KICK_OUT_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_GUILD_KICK_OUT_RES
    res.wResultCode = CHAT_SUCCESS
    res.kickedOutMemberCharId = req.kickedOutMemberCharId
    res.guildId = req.guildId


    if CPlayerCache* pCache = g_pPlayerCache.GetCharacter(req.kickedOutMemberCharId):
        if pCache.GetGuildID() != 0:  #check if inside guild
            if sDBO_GUILD_DATA* pGuildData = g_pGuild.GetGuildData(pCache.GetGuildID()):
                if g_pGuild.RemoveGuildMember(pCache.GetGuildID(), req.kickedOutMemberCharId):  #remove from guild
                    #if is second guild master then unset
                    for i in range(0, DBO_MAX_SECOND_MASTER_IN_GUILD):
                        if pGuildData.guildSecondMaster[i] == req.kickedOutMemberCharId:
                            pGuildData.guildSecondMaster[i] = INVALID_CHARACTERID

                            CNtlString rowName("second_master_char_id")
                            if i > 0:
                                rowName.Format("second_master_%i_char_id", i + 1)

                            g_pGuildRepository.UpdateSecondMaster(rowName.c_str(), INVALID_CHARACTERID, pCache.GetGuildID())

                            break

                    pCache.SetGuild(0, None)
                else:
                    res.wResultCode = QUERY_FAIL
            else:
                res.wResultCode = QUERY_FAIL
        else:
            res.wResultCode = QUERY_FAIL
    else:
        if smart_ptr<QueryResult> result = g_pCharacterRepository.GetGuildIdByCharId(req.kickedOutMemberCharId):
            f = result.Fetch()

            if f[0].GetUInt32() != req.guildId:
                res.wResultCode = COMMUNITY_COMMON_TARGET_IS_NOT_YOUR_GUILD_MEMBER
            else:
                if sDBO_GUILD_DATA* pGuildData = g_pGuild.GetGuildData(req.guildId):
                    if g_pGuild.RemoveGuildMember(req.guildId, req.kickedOutMemberCharId):  #remove from guild
                        #if is second guild master then unset
                        for i in range(0, DBO_MAX_SECOND_MASTER_IN_GUILD):
                            if pGuildData.guildSecondMaster[i] == req.kickedOutMemberCharId:
                                pGuildData.guildSecondMaster[i] = INVALID_CHARACTERID

                                CNtlString rowName("second_master_char_id")
                                if i > 0:
                                    rowName.Format("second_master_%i_char_id", i + 1)

                                g_pGuildRepository.UpdateSecondMaster(rowName.c_str(), INVALID_CHARACTERID, req.guildId)

                                break
                    else:
                        res.wResultCode = QUERY_FAIL
                else:
                    res.wResultCode = QUERY_FAIL
        else:
            res.wResultCode = COMMUNITY_COMMON_NO_SUCH_A_TARGET


    packet.SetPacketLen(len(sQT_GUILD_KICK_OUT_RES))
    app.Send(GetHandle(), packet)


def RecvGuildAppointSecondMasterReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_GUILD_APPOINT_SECOND_MASTER_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_GUILD_APPOINT_SECOND_MASTER_RES
    res.wResultCode = QUERY_FAIL
    res.targetMemberCharId = req.targetMemberCharId
    res.guildId = req.guildId

    if sDBO_GUILD_DATA* pGuildData = g_pGuild.GetGuildData(req.guildId):
        for secondMasterSpot in range(0, DBO_MAX_SECOND_MASTER_IN_GUILD):
            if pGuildData.guildSecondMaster[secondMasterSpot] == INVALID_CHARACTERID:
                pGuildData.guildSecondMaster[secondMasterSpot] = req.targetMemberCharId

                CNtlString rowName("second_master_char_id")
                if secondMasterSpot > 0:
                    rowName.Format("second_master_%i_char_id", secondMasterSpot + 1)

                g_pGuildRepository.UpdateSecondMaster(rowName.c_str(), req.targetMemberCharId, req.guildId)

                res.wResultCode = CHAT_SUCCESS
                break
    else:
        res.wResultCode = QUERY_FAIL

    packet.SetPacketLen(len(sQT_GUILD_APPOINT_SECOND_MASTER_RES))
    app.Send(GetHandle(), packet)


def RecvGuildDismissSecondMasterReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_GUILD_DISMISS_SECOND_MASTER_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_GUILD_DISMISS_SECOND_MASTER_RES
    res.wResultCode = QUERY_FAIL
    res.targetMemberCharId = req.targetMemberCharId
    res.guildId = req.guildId

    if sDBO_GUILD_DATA* pGuildData = g_pGuild.GetGuildData(req.guildId):
        for secondMasterSpot in range(0, DBO_MAX_SECOND_MASTER_IN_GUILD):
            if pGuildData.guildSecondMaster[secondMasterSpot] == req.targetMemberCharId:
                pGuildData.guildSecondMaster[secondMasterSpot] = INVALID_CHARACTERID

                CNtlString rowName("second_master_char_id")
                if secondMasterSpot > 0:
                    rowName.Format("second_master_%i_char_id", secondMasterSpot + 1)

                g_pGuildRepository.UpdateSecondMaster(rowName.c_str(), INVALID_CHARACTERID, req.guildId)

                res.wResultCode = CHAT_SUCCESS
                break
    else:
        res.wResultCode = QUERY_FAIL

    packet.SetPacketLen(len(sQT_GUILD_DISMISS_SECOND_MASTER_RES))
    app.Send(GetHandle(), packet)


def RecvGuildChangeGuildMasterReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_GUILD_CHANGE_GUILD_MASTER_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_GUILD_CHANGE_GUILD_MASTER_RES
    res.wResultCode = CHAT_SUCCESS
    res.newMasterCharId = req.targetMemberCharId
    res.guildId = req.guildId

    if sDBO_GUILD_DATA* pGuildData = g_pGuild.GetGuildData(req.guildId):
        pGuildData.guildMaster = req.targetMemberCharId
        g_pGuildRepository.UpdateGuildMaster(req.targetMemberCharId, req.guildId)
    else:
        res.wResultCode = QUERY_FAIL

    packet.SetPacketLen(len(sQT_GUILD_CHANGE_GUILD_MASTER_RES))
    app.Send(GetHandle(), packet)


def RecvGuildFunctionAddReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_GUILD_FUNCTION_ADD_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_GUILD_FUNCTION_ADD_RES
    res.wResultCode = GAME_SUCCESS
    res.byServerChannelIndex = req.byServerChannelIndex
    res.byFunction = req.byFunction
    res.byServerIndex = req.byServerIndex
    res.dwZenny = req.dwZenny
    res.guildId = req.guildId
    res.masterCharId = req.masterCharId
    res.qwGuildFunctionFlag = req.qwGuildFunctionFlag

    #create guild
    if CPlayerCache* pCache = g_pPlayerCache.GetCharacter(req.masterCharId):
        if pCache.GetZeni() >= req.dwZenny and pCache.GetGuildID() != 0:
            pGuildData = g_pGuild.GetGuildData(req.guildId)
            if pGuildData:
                pGuildData.dwGuildReputation = UnsignedSafeDecrease<DWORD>(pGuildData.dwGuildReputation, Dbo_GetGuildFunctionInfo(eDBO_GUILD_FUNCTION(req.byFunction)).dwRequiredPoint)
                pGuildData.qwGuildFunctionFlag = req.qwGuildFunctionFlag

                g_pGuildRepository.UpdateReputationAndFunctionFlag(pGuildData.dwGuildReputation, pGuildData.qwGuildFunctionFlag, req.guildId)

                if req.dwZenny > 0:
                    pCache.SetZeni(pCache.GetZeni() - req.dwZenny)
                    g_pCharacterRepository.UpdateMoney(req.masterCharId, pCache.GetZeni())
            else:
                res.wResultCode = QUERY_FAIL
        else:
            res.wResultCode = QUERY_FAIL
    else:
        res.wResultCode = QUERY_FAIL


    packet.SetPacketLen(len(sQT_GUILD_FUNCTION_ADD_RES))
    app.Send(GetHandle(), packet)

def RecvGuildGiveZeniReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_GUILD_GIVE_ZENNY_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_GUILD_GIVE_ZENNY_RES
    res.wResultCode = GAME_SUCCESS
    res.byServerChannelIndex = req.byServerChannelIndex
    res.charId = req.charId
    res.guildId = req.guildId
    res.byServerIndex = req.byServerIndex
    res.dwAddReputaion = Dbo_GetGuildPoint(req.dwZenny)
    res.dwZenny = req.dwZenny

    if CPlayerCache* pCache = g_pPlayerCache.GetCharacter(req.charId):
        if pCache.GetZeni() >= req.dwZenny:
            if sDBO_GUILD_DATA* pGuild = g_pGuild.GetGuildData(req.guildId):
                pCache.SetZeni(pCache.GetZeni() - req.dwZenny)
                g_pCharacterRepository.UpdateMoney(req.charId, pCache.GetZeni())

                pGuild.dwGuildReputation = UnsignedSafeIncrease<DWORD>(pGuild.dwGuildReputation, res.dwAddReputaion)
                pGuild.dwMaxGuildPointEver = UnsignedSafeIncrease<DWORD>(pGuild.dwMaxGuildPointEver, res.dwAddReputaion)

                g_pGuildRepository.UpdateReputationAndPointEver(pGuild.dwGuildReputation, pGuild.dwMaxGuildPointEver, req.guildId)
            else:
                res.wResultCode = QUERY_FAIL
        else:
            res.wResultCode = QUERY_FAIL
    else:
        res.wResultCode = QUERY_FAIL

    packet.SetPacketLen(len(sQT_GUILD_GIVE_ZENNY_RES))
    app.Send(GetHandle(), packet)


def RecvGuildChangeNoticeReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_GUILD_CHANGE_NOTICE_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_GUILD_CHANGE_NOTICE_RES
    res.wResultCode = CHAT_SUCCESS
    res.charId = req.charId
    res.guildId = req.guildId
    res.wNoticeLengthInUnicode = req.wNoticeLengthInUnicode
    NTL_SAFE_WCSCPY(res.awchCharName, req.awchCharName)
    NTL_SAFE_WCSCPY(res.awchNotice, req.awchNotice)

    if sDBO_GUILD_DATA* pGuild = g_pGuild.GetGuildData(req.guildId):
        NTL_SAFE_WCSCPY(pGuild.awchName, req.awchCharName)
        NTL_SAFE_WCSCPY(pGuild.awchNotice, req.awchNotice)

        message = Ntl_WC2MB(req.awchNotice)

        g_pGuildRepository.UpdateNotice(pGuild.awchName, message, req.guildId)

        Ntl_CleanUpHeapString(message)
    else:
        res.wResultCode = QUERY_FAIL

    packet.SetPacketLen(len(sQT_GUILD_CHANGE_NOTICE_RES))
    app.Send(GetHandle(), packet)


def RecvGuildCreateMarkReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_GUILD_CREATE_MARK_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_GUILD_CREATE_MARK_RES
    res.wResultCode = GAME_SUCCESS
    res.byServerChannelIndex = req.byServerChannelIndex
    res.charId = req.charId
    res.guildId = req.guildId
    memcpy(res.sMark, req.sMark, len(sDBO_GUILD_MARK))

    if sDBO_GUILD_DATA* pGuild = g_pGuild.GetGuildData(req.guildId):
        memcpy(pGuild.sMark, req.sMark, len(sDBO_GUILD_MARK))

        g_pGuildRepository.UpdateMark(req.sMark, req.guildId)
    else:
        res.wResultCode = QUERY_FAIL

    packet.SetPacketLen(len(sQT_GUILD_CREATE_MARK_RES))
    app.Send(GetHandle(), packet)


def RecvGuildChangeMarkReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_GUILD_CHANGE_MARK_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_GUILD_CHANGE_MARK_RES
    res.wResultCode = GAME_SUCCESS
    res.byServerChannelIndex = req.byServerChannelIndex
    res.charId = req.charId
    res.guildId = req.guildId
    memcpy(res.sMark, req.sMark, len(sDBO_GUILD_MARK))
    res.dwZenny = req.dwZenny

    if CPlayerCache* pCache = g_pPlayerCache.GetCharacter(req.charId):
        if pCache.GetZeni() >= req.dwZenny:
            if sDBO_GUILD_DATA* pGuild = g_pGuild.GetGuildData(req.guildId):
                pCache.SetZeni(pCache.GetZeni() - req.dwZenny)
                g_pCharacterRepository.UpdateMoney(req.charId, pCache.GetZeni())

                memcpy(pGuild.sMark, req.sMark, len(sDBO_GUILD_MARK))

                g_pGuildRepository.UpdateMark(req.sMark, req.guildId)
            else:
                res.wResultCode = QUERY_FAIL
        else:
            res.wResultCode = QUERY_FAIL
    else:
        res.wResultCode = QUERY_FAIL

    packet.SetPacketLen(len(sQT_GUILD_CHANGE_MARK_RES))
    app.Send(GetHandle(), packet)

def RecvGuildChangeNameRes(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_GUILD_CHANGE_NAME_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_GUILD_CHANGE_NAME_RES
    res.wResultCode = GAME_SUCCESS
    res.byServerChannelIndex = req.byServerChannelIndex
    res.charId = req.charId
    res.guildId = req.guildId
    res.byPlace = req.byPlace
    res.byPos = req.byPos
    res.itemId = req.itemId
    NTL_SAFE_WCSCPY(res.wszGuildName, req.wszGuildName)

    if CPlayerCache* pCache = g_pPlayerCache.GetCharacter(req.charId):
        if sDBO_GUILD_DATA* pGuild = g_pGuild.GetGuildData(req.guildId):
            if pCache.RemoveItem(req.itemId):
                g_pItemRepository.DeleteById(req.itemId)

                g_pGuildRepository.InsertNameChangeLog(req.guildId, pGuild.wszName, req.wszGuildName)

                NTL_SAFE_WCSCPY(pGuild.wszName, req.wszGuildName)

                g_pGuildRepository.UpdateGuildNameWait(req.wszGuildName, req.guildId)
                g_pCharacterRepository.UpdateGuildNameForMembers(req.guildId, req.wszGuildName)

                if sDBO_DOJO_DATA* pDojoData = g_pDojo.GetDojoData(req.guildId):
                    g_pDojoRepository.UpdateGuildName(req.guildId, req.wszGuildName)
                    NTL_SAFE_WCSCPY(pDojoData.wszName, req.wszGuildName)
            else:
                res.wResultCode = QUERY_FAIL
        else:
            res.wResultCode = QUERY_FAIL
    else:
        res.wResultCode = QUERY_FAIL

    packet.SetPacketLen(len(sQT_GUILD_CHANGE_NAME_RES))
    app.Send(GetHandle(), packet)


def RecvDojoDataReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    UNREFERENCED_PARAMETER(app)
    UNREFERENCED_PARAMETER(req)

    g_pDojo.SendDojoData(GetHandle())

def RecvDojoCreateReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_DOJO_CREATE_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_DOJO_CREATE_RES
    res.wResultCode = GAME_SUCCESS
    res.byServerChannelId = req.byServerChannelId
    res.charId = req.charId
    res.dojoTblidx = req.dojoTblidx
    res.guildId = req.guildId
    res.byLevel = 1

    if sDBO_GUILD_DATA* pGuild = g_pGuild.GetGuildData(req.guildId):
        g_pDojo.CreateDojo(req.guildId, req.dojoTblidx, pGuild.wszName)
        g_pDojoRepository.InsertDojo(req.guildId, req.dojoTblidx, pGuild.wszName)
    else:
        res.wResultCode = QUERY_FAIL

    packet.SetPacketLen(len(sQT_DOJO_CREATE_RES))
    app.Send(GetHandle(), packet)

def RecvDojoUpdateReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_DOJO_UPDATE_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_DOJO_UPDATE_RES
    res.wResultCode = CHAT_SUCCESS
    res.byServerChannelId = req.byServerChannelId
    memcpy(res.sDojoData, req.sDojoData, len(sDBO_DOJO_DATA))

    if sDBO_DOJO_DATA* pDojo = g_pDojo.GetDojoDataWithIdx(req.sDojoData.dojoTblidx):
        res.guildId = pDojo.guildId

        memcpy(pDojo, req.sDojoData, len(sDBO_DOJO_DATA))

        g_pDojoRepository.ResetDojo(pDojo.guildId, pDojo.wszName, INVALID_GUILDID, pDojo.dojoTblidx)

        g_pDojo.RemoveDojo(res.guildId)
        g_pDojo.InsertDojo(req.sDojoData.guildId, pDojo)
    else:
        res.wResultCode = QUERY_FAIL

    packet.SetPacketLen(len(sQT_DOJO_UPDATE_RES))
    app.Send(GetHandle(), packet)

def RecvDojoDeleteReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_DOJO_DEL_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_DOJO_DEL_RES
    res.wResultCode = GAME_SUCCESS
    res.byServerChannelId = req.byServerChannelId
    res.charId = req.charId
    res.dojoTblidx = req.dojoTblidx
    res.guildId = req.guildId

    if g_pDojo.DeleteDojo(req.guildId, req.dojoTblidx):
        g_pDojoRepository.DeleteByTblidx(req.dojoTblidx)
    else:
        res.wResultCode = QUERY_FAIL

    packet.SetPacketLen(len(sQT_DOJO_DEL_RES))
    app.Send(GetHandle(), packet)

def RecvDojoFunctionAddReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_DOJO_FUNCTION_ADD_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_DOJO_FUNCTION_ADD_RES
    res.wResultCode = GAME_SUCCESS
    res.byServerChannelIndex = req.byServerChannelIndex
    res.byFunction = req.byFunction
    res.byServerIndex = req.byServerIndex
    res.dwZenny = req.dwZenny
    res.guildId = req.guildId
    res.masterCharId = req.masterCharId
    res.qwGuildFunctionFlag = req.qwGuildFunctionFlag

    #create guild
    if CPlayerCache* pCache = g_pPlayerCache.GetCharacter(req.masterCharId):
        if pCache.GetZeni() >= req.dwZenny and pCache.GetGuildID() != 0:
            pGuildData = g_pGuild.GetGuildData(req.guildId)
            if pGuildData:
                pGuildData.dwGuildReputation = UnsignedSafeDecrease<DWORD>(pGuildData.dwGuildReputation, Dbo_GetGuildFunctionInfo(eDBO_GUILD_FUNCTION(req.byFunction)).dwRequiredPoint)
                pGuildData.qwGuildFunctionFlag = req.qwGuildFunctionFlag

                g_pGuildRepository.UpdateReputationAndFunctionFlag(pGuildData.dwGuildReputation, pGuildData.qwGuildFunctionFlag, req.guildId)

                byNewDojoLevel = Dbo_GetDojoLevel(req.byFunction)
                if byNewDojoLevel > 0:
                    if sDBO_DOJO_DATA* pDojoData = g_pDojo.GetDojoData(req.guildId):
                        pDojoData.byLevel = byNewDojoLevel
                        g_pDojoRepository.UpdateLevel(byNewDojoLevel, req.guildId)

                if req.dwZenny > 0:
                    pCache.SetZeni(pCache.GetZeni() - req.dwZenny)
                    g_pCharacterRepository.UpdateMoney(req.masterCharId, pCache.GetZeni())
            else:
                res.wResultCode = QUERY_FAIL
        else:
            res.wResultCode = QUERY_FAIL
    else:
        res.wResultCode = QUERY_FAIL


    packet.SetPacketLen(len(sQT_DOJO_FUNCTION_ADD_RES))
    app.Send(GetHandle(), packet)


def RecvDojoBudokaiSeedAddReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_DOJO_BUDOKAI_SEED_ADD_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_DOJO_BUDOKAI_SEED_ADD_RES
    res.wResultCode = CHAT_SUCCESS
    res.charId = req.charId
    NTL_SAFE_WCSCPY(res.wszCharName, req.wszCharName)
    res.dojoTblidx = req.dojoTblidx

    pDojo = g_pDojo.GetDojoDataWithIdx(req.dojoTblidx)
    if pDojo:
        NTL_SAFE_WCSCPY(pDojo.wszSeedCharName, req.wszCharName)
        g_pDojoRepository.UpdateSeedCharName(pDojo.wszSeedCharName, req.dojoTblidx)
    else:
        res.wResultCode = COMMUNITY_DOJO_FIND_FAIL

    packet.SetPacketLen(len(sQT_DOJO_BUDOKAI_SEED_ADD_RES))
    app.Send(GetHandle(), packet)

def RecvDojoBudokaiSeedDelReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_DOJO_BUDOKAI_SEED_DEL_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_DOJO_BUDOKAI_SEED_DEL_RES
    res.wResultCode = CHAT_SUCCESS
    res.charId = req.charId
    NTL_SAFE_WCSCPY(res.wszCharName, req.wszCharName)

    pDojo = g_pDojo.GetDojoDataWithIdx(req.dojoTblidx)
    if pDojo:
        memset(pDojo.wszSeedCharName, 0, len(pDojo.wszSeedCharName))
        g_pDojoRepository.ClearSeedCharName(req.dojoTblidx)
    else:
        res.wResultCode = COMMUNITY_DOJO_FIND_FAIL

    packet.SetPacketLen(len(sQT_DOJO_BUDOKAI_SEED_DEL_RES))
    app.Send(GetHandle(), packet)

def RecvDojoScrambleRewardReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_DOJO_SCRAMBLE_REWARD_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_DOJO_SCRAMBLE_REWARD_RES
    res.wResultCode = CHAT_SUCCESS
    res.dojoTblidx = req.dojoTblidx
    res.guildId = req.guildId
    res.dwAddGuildReputation = req.dwAddGuildReputation
    res.qwGuildFunctionFlag = req.qwGuildFunctionFlag
    res.itemTblidx = req.sItem.itemNo
    res.byCount = req.sItem.byStackcount
    res.byLevel = 0

    if sDBO_GUILD_DATA* pGuildData = g_pGuild.GetGuildData(req.guildId):
        pGuildData.dwGuildReputation = UnsignedSafeIncrease<DWORD>(pGuildData.dwGuildReputation, req.dwAddGuildReputation)
        pGuildData.dwMaxGuildPointEver = UnsignedSafeIncrease<DWORD>(pGuildData.dwMaxGuildPointEver, req.dwAddGuildReputation)

        g_pGuildRepository.UpdateReputationAndPointEver(pGuildData.dwGuildReputation, pGuildData.dwMaxGuildPointEver, req.guildId)

        #create item and put into guild bank
        #TODO
    else:
        res.wResultCode = QUERY_FAIL


    packet.SetPacketLen(len(sQT_DOJO_SCRAMBLE_REWARD_RES))
    app.Send(GetHandle(), packet)

def RecvDojoChangeNoticeReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_DOJO_CHANGE_NOTICE_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_DOJO_CHANGE_NOTICE_RES
    res.wResultCode = CHAT_SUCCESS
    res.wNoticeLengthInUnicode = req.wNoticeLengthInUnicode
    res.dojoTblidx = req.dojoTblidx
    NTL_SAFE_WCSCPY(res.awchCharName, req.awchCharName)
    NTL_SAFE_WCSCPY(res.awchNotice, req.awchNotice)
    res.guildId = req.guildId
    res.charId = req.charId


    if CPlayerCache* pCache = g_pPlayerCache.GetCharacter(req.charId):
        pDojoData = g_pDojo.GetDojoData(req.guildId)
        if pDojoData:
            message = Ntl_WC2MB(req.awchNotice)

            g_pDojoRepository.UpdateNotice(req.awchCharName, message, req.guildId)

            NTL_SAFE_WCSCPY(pDojoData.wchLeaderName, req.awchCharName)
            NTL_SAFE_WCSCPY(pDojoData.wchNotice, req.awchNotice)

            Ntl_CleanUpHeapString(message)
        else:
            res.wResultCode = QUERY_FAIL
    else:
        res.wResultCode = QUERY_FAIL


    packet.SetPacketLen(len(sQT_DOJO_CHANGE_NOTICE_RES))
    app.Send(GetHandle(), packet)

def RecvAuctionHouseSellReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_TENKAICHIDAISIJYOU_SELL_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_TENKAICHIDAISIJYOU_SELL_RES
    res.byServerChannelIndex = req.byServerChannelIndex
    res.byServerIndex = req.byServerIndex
    res.charId = req.charId
    res.byPlace = req.byPlace
    res.byPosition = req.byPosition
    res.dwFee = req.dwFee
    res.wResultCode = GAME_SUCCESS

    pCache = g_pPlayerCache.GetCharacter(req.charId)
    if pCache:
        if pCache.GetZeni() >= req.dwFee:
            if sITEM_DATA* pItem = pCache.GetItemData(req.itemId):
                if pItem.byStackcount > req.byCount:  # if we have more stack count than we sell
                    # create new item
                    rItemData: "sITEM_DATA" = None
                    memcpy(rItemData, pItem, len(sITEM_DATA))
                    rItemData.charId = 0
                    rItemData.byStackcount = req.byCount
                    rItemData.itemId = g_pItemManager.CreateItem(rItemData)


                    pData = sTENKAICHIDAISIJYOU_DATA
                    pData.nItem = g_pAH.AcquireID()
                    pData.charId = req.charId
                    pData.byTabType = req.byTabType
                    pData.byItemType = req.byItemType
                    pData.byItemLevel = req.byItemLevel
                    NTL_SAFE_WCSCPY(pData.awchItemName, req.awchItemName)
                    NTL_SAFE_WCSCPY(pData.awchSeller, req.awchSeller)
                    pData.dwPrice = req.dwPrice
                    pData.nStartSellTime = req.nStartSellTime
                    pData.nEndSellTime = req.nEndSellTime
                    pData.itemId = rItemData.itemId
                    pData.itemNo = pItem.itemNo
                    pData.byCount = req.byCount
                    pData.dwNeed_Class_Bit_Flag = req.dwClassBitFlag
                    pData.byRank = pItem.byRank
                    pData.byGrade = pItem.byGrade
                    pData.byCurrentDurability = pItem.byCurrentDurability
                    pData.byBattleAttribute = pItem.byBattleAttribute
                    NTL_SAFE_WCSCPY(pData.awchMaker, pItem.awchMaker)
                    memcpy(pData.sOptionSet, pItem.sOptionSet, len(sITEM_OPTION_SET))
                    pData.nUseEndTime = pItem.nUseEndTime
                    pData.byRestrictState = pItem.byRestrictState

                    #ADD ITEM TO AH MAP
                    g_pAH.InsertItem(pData)

                    #add to db
                    g_pAuctionHouseRepository.InsertListing(pData.nItem, req.charId, req.byTabType, req.awchItemName, pData.awchSeller, req.dwPrice, rItemData.itemId, req.nStartSellTime, req.nEndSellTime, req.byItemLevel, req.dwClassBitFlag, req.byItemType)


                    # update stack count from original item
                    pItem.byStackcount -= req.byCount
                    g_pItemRepository.UpdateCount(pItem.itemId, pItem.byStackcount)

                    #update player zeni & db
                    pCache.SetZeni(pCache.GetZeni() - req.dwFee)
                    g_pCharacterRepository.UpdateMoney(req.charId, pCache.GetZeni())

                    # packet
                    memcpy(res.sData, pData, len(sTENKAICHIDAISIJYOU_DATA))
                elif pItem.byStackcount == req.byCount:
                    pData = sTENKAICHIDAISIJYOU_DATA
                    pData.nItem = g_pAH.AcquireID()
                    pData.charId = req.charId
                    pData.byTabType = req.byTabType
                    pData.byItemType = req.byItemType
                    pData.byItemLevel = req.byItemLevel
                    NTL_SAFE_WCSCPY(pData.awchItemName, req.awchItemName)
                    NTL_SAFE_WCSCPY(pData.awchSeller, req.awchSeller)
                    pData.dwPrice = req.dwPrice
                    pData.nStartSellTime = req.nStartSellTime
                    pData.nEndSellTime = req.nEndSellTime
                    pData.itemId = req.itemId
                    pData.itemNo = pItem.itemNo
                    pData.byCount = req.byCount
                    pData.dwNeed_Class_Bit_Flag = req.dwClassBitFlag
                    pData.byRank = pItem.byRank
                    pData.byGrade = pItem.byGrade
                    pData.byCurrentDurability = pItem.byCurrentDurability
                    pData.byBattleAttribute = pItem.byBattleAttribute
                    NTL_SAFE_WCSCPY(pData.awchMaker, pItem.awchMaker)
                    memcpy(pData.sOptionSet, pItem.sOptionSet, len(sITEM_OPTION_SET))
                    pData.nUseEndTime = pItem.nUseEndTime
                    pData.byRestrictState = pItem.byRestrictState
                    #ADD ITEM TO AH MAP
                    g_pAH.InsertItem(pData)

                    #delete & remove item from seller
                    pCache.RemoveItem(req.itemId)

                    #unset owner
                    g_pItemRepository.ClearOwner(req.itemId)

                    #add to db
                    g_pAuctionHouseRepository.InsertListing(pData.nItem, req.charId, req.byTabType, req.awchItemName, pData.awchSeller, req.dwPrice, req.itemId, req.nStartSellTime, req.nEndSellTime, req.byItemLevel, req.dwClassBitFlag, req.byItemType)

                    #update player zeni & db
                    pCache.SetZeni(pCache.GetZeni() - req.dwFee)
                    g_pCharacterRepository.UpdateMoney(req.charId, pCache.GetZeni())

                    # packet
                    memcpy(res.sData, pData, len(sTENKAICHIDAISIJYOU_DATA))
                else:
                    res.wResultCode = TENKAICHIDAISIJYOU_CANNOT_LACK_OF_ITEM_STACK
            else:
                res.wResultCode = TENKAICHIDAISIJYOU_CANNOT_INVALID_ITEM
        else:
            res.wResultCode = TENKAICHIDAISIJYOU_CANNOT_SELL_NO_MONEY
    else:
        res.wResultCode = QUERY_FAIL

    packet.SetPacketLen(len(sQT_TENKAICHIDAISIJYOU_SELL_RES))
    app.Send(GetHandle(), packet)

def RecvAuctionHouseSellCancelReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_TENKAICHIDAISIJYOU_SELL_CANCEL_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_TENKAICHIDAISIJYOU_SELL_CANCEL_RES
    res.charId = req.charId
    res.wResultCode = GAME_SUCCESS
    res.nItem = req.nItem
    res.mailId = INVALID_MAILID

    pCache = g_pPlayerCache.GetCharacter(req.charId)
    if pCache:
        if sTENKAICHIDAISIJYOU_DATA* pData = g_pAH.GetItem(req.nItem):
            mailtextsize = wcslen(req.wchText)
            createtime = time(None)
            endtime = createtime + (10 * 86400)  # 10 days
            ti: "SYSTEMTIME" = None
            GetLocalTime(ti)

            #enter email to database
            g_pMailRepository.InsertItemMail(req.charId, eMAIL_SENDER_TYPE_SYSTEM, eMAIL_TYPE_ITEM, mailtextsize, req.wchText, pData.itemId, createtime, endtime, 10, ti.wYear, ti.wMonth, ti.wDay, ti.wHour, ti.wMinute, ti.wSecond)

            #delete & remove from AH & DB
            del pData
            g_pAH.EraseItem(req.nItem)
            g_pAuctionHouseRepository.DeleteListing(req.nItem)
        else:
            res.wResultCode = TENKAICHIDAISIJYOU_CANNOT_NOT_EXIST
    else:
        res.wResultCode = QUERY_FAIL

    packet.SetPacketLen(len(sQT_TENKAICHIDAISIJYOU_SELL_CANCEL_RES))
    app.Send(GetHandle(), packet)

def RecvAuctionHouseBuyReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_TENKAICHIDAISIJYOU_BUY_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_TENKAICHIDAISIJYOU_BUY_RES
    res.charId = req.charId
    res.dwMoney = req.dwMoney
    res.nItem = req.nItem
    res.wResultCode = GAME_SUCCESS

    pCache = g_pPlayerCache.GetCharacter(req.charId)
    if pCache:
        if pCache.GetZeni() >= req.dwMoney:
            if sTENKAICHIDAISIJYOU_DATA* pData = g_pAH.GetItem(req.nItem):
                g_pAuctionHouseRepository.InsertLog(req.sellcharId, res.charId, req.dwMoney, pData.itemNo, pData.itemId)

                #insert into log

                createtime = time(None)
                endtime = createtime + (10 * 86400)  # 10 days

                ti: "SYSTEMTIME" = None
                GetLocalTime(ti)

                buyTextSize = wcslen(req.wchBuyText)
                sellTextSize = wcslen(req.wchSellText)

                #enter email to database <buyer>
                g_pMailRepository.InsertItemMail(req.charId, eMAIL_SENDER_TYPE_SYSTEM, eMAIL_TYPE_ITEM, buyTextSize, req.wchBuyText, pData.itemId, createtime, endtime, 10, ti.wYear, ti.wMonth, ti.wDay, ti.wHour, ti.wMinute, ti.wSecond)

                #enter email to database <seller>
                g_pMailRepository.InsertZennyMail(req.sellcharId, eMAIL_SENDER_TYPE_SYSTEM, eMAIL_TYPE_ZENNY, sellTextSize, req.wchSellText, req.dwMoney, createtime, endtime, 10, ti.wYear, ti.wMonth, ti.wDay, ti.wHour, ti.wMinute, ti.wSecond)

                #delete & remove from AH & DB
                del pData
                g_pAH.EraseItem(req.nItem)
                g_pAuctionHouseRepository.DeleteListing(req.nItem)

                #remove & update zeni from buyer
                pCache.SetZeni(pCache.GetZeni() - req.dwMoney)
                g_pCharacterRepository.UpdateMoney(req.charId, pCache.GetZeni())
            else:
                res.wResultCode = TENKAICHIDAISIJYOU_CANNOT_NOT_EXIST
        else:
            res.wResultCode = TENKAICHIDAISIJYOU_CANNOT_BUY_NO_MONEY
    else:
        res.wResultCode = QUERY_FAIL

    packet.SetPacketLen(len(sQT_TENKAICHIDAISIJYOU_BUY_RES))
    app.Send(GetHandle(), packet)

def RecvAuctionHouseServerDataReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()
    UNREFERENCED_PARAMETER(req)

    nCount = 0
    nTotal = g_pAH.GetCount()

    CNtlPacket packet(len(sQT_TENKAICHIDAISIJYOU_SERVERDATA_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_TENKAICHIDAISIJYOU_SERVERDATA_RES
    res.byCurPacketCount = 0
    res.bEndList = False

    for it in range(g_pAH.GetBegin(), g_pAH.GetEnd()):
        nCount += 1
        memcpy(res.sData[res.byCurPacketCount += 1], it.second, len(sTENKAICHIDAISIJYOU_DATA))

        if res.byCurPacketCount == 10:
            packet.SetPacketLen(len(sQT_TENKAICHIDAISIJYOU_SERVERDATA_RES))
            app.Send(GetHandle(), packet)

            res.byCurPacketCount = 0
            memset(res.sData, None, len(res.sData))


    res.bEndList = (nCount >= nTotal) ? True : False
    packet.SetPacketLen(len(sQT_TENKAICHIDAISIJYOU_SERVERDATA_RES))
    app.Send(GetHandle(), packet)

def RecvAuctionHousePeriodEndReq(self, pPacket, app) -> None:
    UNREFERENCED_PARAMETER(app)

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_TENKAICHIDAISIJYOU_PERIODEND_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_TENKAICHIDAISIJYOU_PERIODEND_RES
    res.wResultCode = GAME_SUCCESS
    res.nItem = req.nItem
    res.mailId = INVALID_MAILID
    res.bList = False
    res.charId = req.charId
    res.itemId = req.itemId
    res.dwPrice = req.dwPrice

    if sTENKAICHIDAISIJYOU_DATA* pData = g_pAH.GetItem(req.nItem):
        createtime = time(None)
        endtime = createtime + (10 * 86400)  # 10 days

        ti: "SYSTEMTIME" = None
        GetLocalTime(ti)

        #enter email to database
        g_pMailRepository.InsertItemMail(pData.charId, eMAIL_SENDER_TYPE_SYSTEM, eMAIL_TYPE_ITEM, wcslen(req.wchText), req.wchText, pData.itemId, createtime, endtime, 10, ti.wYear, ti.wMonth, ti.wDay, ti.wHour, ti.wMinute, ti.wSecond)


        #delete & remove from AH & DB
        del pData
        g_pAH.EraseItem(req.nItem)
        g_pAuctionHouseRepository.DeleteListing(req.nItem)
    else:
        res.wResultCode = TENKAICHIDAISIJYOU_CANNOT_NOT_EXIST

    #packet.SetPacketLen(sizeof(sQT_TENKAICHIDAISIJYOU_PERIODEND_RES));
    #app->Send(GetHandle(), &packet);

def RecvMutePlayerNfy(self, pPacket, app) -> None:
    UNREFERENCED_PARAMETER(app)

    req = pPacket.GetPacketData()

    if req.dwDurationInMinute > 0:  #check if we mute
        muteDuration = req.dwDurationInMinute * 60 * 1000  # minutes to milliseconds

        createtime = time(None)
        endtime = createtime + (10 * 86400)  # 10 days

        ti: "SYSTEMTIME" = None
        GetLocalTime(ti)

        charid = req.charId

        if charid == INVALID_CHARACTERID:
            result = g_pCharacterRepository.GetCharIdByName(req.awchCharName)
            if result:
                f = result.Fetch()

                charid = f[0].GetUInt32()
            else:
                return


        #enter log
        g_pAuditLogRepository.InsertMuteLog(charid, req.accountId, req.dwDurationInMinute, req.wchReason, muteDuration)

        #enter mail
        g_pMailRepository.InsertBasicMail(charid, eMAIL_SENDER_TYPE_SYSTEM, eMAIL_TYPE_BASIC, wcslen(req.wchReason), req.wchReason, req.awchGmCharName, createtime, endtime, 10, ti.wYear, ti.wMonth, ti.wDay, ti.wHour, ti.wMinute, ti.wSecond)
    else:  # unmute
        g_pAuditLogRepository.DeleteMuteLog(req.charId)

# serializes HLS slot-machine extract requests against each other; a
# multi-item draw makes several AcquireProductId()/CAccountCache/CPlayerCache
# mutations in a row on this same account+character, and QueryServer's IOCP
# worker pool can otherwise run two extract requests concurrently and
# interleave those mutations (product-id collisions, racing cache writes) -
# the wider window on multi-item draws is exactly why those crash while
# single-item draws mostly don't
s_hlsExtractMutex: "CNtlMutex" = None

def RecvHlsSlotMachineExtractReq(self, pPacket, app) -> None:
    CNtlLock lock(s_hlsExtractMutex)

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sQT_HLS_SLOT_MACHINE_EXTRACT_RES))
    res = packet.GetPacketData()
    res.wOpCode = QT_HLS_SLOT_MACHINE_EXTRACT_RES
    res.wResultCode = CHAT_SUCCESS
    res.accountId = req.accountId
    res.byExtractCount = req.byExtractCount
    res.byHlsMachineType = req.byHlsMachineType
    res.charId = req.charId
    res.wCoin = req.wCoin
    res.wMachineIndex = req.machineIndex

    pCache = g_pPlayerCache.GetAccount(req.accountId)
    if pCache:
        pCharCache = g_pPlayerCache.GetCharacter(req.charId)
        if pCharCache:
            bIsEvent = (req.byHlsMachineType == HLS_MACHINE_TYPE_EVENT)
            dwCurCoin = bIsEvent ? pCache.GetEventCoin() : pCache.GetWaguCoin()

            if dwCurCoin >= req.wCoin:
                ti: "SYSTEMTIME" = None
                GetLocalTime(ti)

                for i in range(0, req.byExtractCount):
                    res.ItemTblidx[i] = req.aItemTblidx[i]
                    res.byStackCount[i] = req.abyStackCount[i]
                    res.bySetCount[i] = req.abySetCount[i]
                    res.byRanking[i] = req.byRanking[i]

                    res.aProductId[i] = g_pCashshopManager.AcquireProductId()

                    #create & add item to cache
                    pBrief = sCASHITEM_BRIEF
                    pBrief.byStackCount = req.abyStackCount[i]
                    pBrief.HLSitemTblidx = req.aItemTblidx[i]
                    pBrief.qwProductId = res.aProductId[i]
                    pBrief.tRegTime.day = ti.wDay
                    pBrief.tRegTime.hour = ti.wHour
                    pBrief.tRegTime.minute = ti.wMinute
                    pBrief.tRegTime.month = ti.wMonth
                    pBrief.tRegTime.second = ti.wSecond
                    pBrief.tRegTime.year = ti.wYear
                    pCache.InsertCashItem(pBrief)

                    g_pCashShopRepository.InsertStorageItem(res.aProductId[i], req.accountId, pBrief.HLSitemTblidx, pBrief.byStackCount, ti.wYear, ti.wMonth, ti.wDay, ti.wHour, ti.wMinute, ti.wSecond, ti.wMilliseconds, req.accountId, 1)

                g_pAuditLogRepository.InsertSlotMachineLog(req.accountId, req.charId, req.byExtractCount, req.byHlsMachineType, req.wCoin, dwCurCoin, dwCurCoin - req.wCoin, res.aProductId[0], res.aProductId[1], res.aProductId[2], res.aProductId[3], res.aProductId[4], res.aProductId[5], res.aProductId[6], res.aProductId[7], res.aProductId[8], res.aProductId[9])

                if bIsEvent:
                    pCache.SetEventCoin(dwCurCoin - req.wCoin)
                    g_pAccountRepository.UpdateEventCoinsWait(req.accountId, pCache.GetEventCoin())
                else:
                    pCache.SetWaguCoin(dwCurCoin - req.wCoin)
                    g_pAccountRepository.UpdateWaguCoinsWait(req.accountId, pCache.GetWaguCoin())

                    if req.waguPoint > 0:
                        dwNewWaguPoints = min(pCharCache.GetWaguPoints() + req.waguPoint, 2000)
                        pCharCache.SetWaguPoints(dwNewWaguPoints)
                        g_pCharacterRepository.UpdateWaguPoint(req.charId, dwNewWaguPoints)

                res.waguPoint = pCharCache.GetWaguPoints()
            else:
                res.wResultCode = QUERY_FAIL
        else:
            res.wResultCode = QUERY_FAIL
    else:
        res.wResultCode = QUERY_FAIL

    packet.SetPacketLen(len(sQT_HLS_SLOT_MACHINE_EXTRACT_RES))
    app.Send(GetHandle(), packet)
