# -*- coding: utf-8 -*-
"""
DboServer/Server/ChatServer/PacketChatServer.py

Python module, lovingly hand-ported from `DboServer/Server/ChatServer/PacketChatServer.cpp` (1664 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from .........NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from ChatServer import *  # noqa: F403 (it is fine)
from NtlChat import *  # noqa: F403 (it is fine)
from Dojo import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from SlotMachineTable import *  # noqa: F403 (it is fine)
from HLSItemTable import *  # noqa: F403 (it is fine)
from Party import *  # noqa: F403 (it is fine)
from GuildManager import *  # noqa: F403 (it is fine)
from NtlRandom import *  # noqa: F403 (it is fine)
from RankBattle import *  # noqa: F403 (it is fine)
from DojoWar import *  # noqa: F403 (it is fine)
from HlsSlotMachine import *  # noqa: F403 (it is fine)

from NtlPacketTU import *  # noqa: F403 (it is fine)
from NtlPacketUT import *  # noqa: F403 (it is fine)
from NtlPacketTG import *  # noqa: F403 (it is fine)
from NtlPacketTQ import *  # noqa: F403 (it is fine)



def LockGlobalChat(byLevel) -> "DWORD":
    if byLevel < 10:
        return 10000  # 10 seconds
    elif byLevel < 30:
        return 5000  # 5 seconds

    return 1000  # 1 second


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def OnInvalid(self, pPacket) -> None:
    pass  # TODO(snake): port the rest of this


#--------------------------------------------------------------------------------------//
#		Enter Chat Server
#--------------------------------------------------------------------------------------//
def RecvEnterChat(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    self.accountId = req.accountId
    resultcode = CHAT_SUCCESS

    pPlayer = g_pPlayerManager.FindPlayerWithAccID(req.accountId)

    if pPlayer:
        if g_pServerInfoManager.CheckAuthKey(req.abyAuthKey, req.accountId) == True:
            pPlayer.SetClientSessionID(GetHandle())
            pPlayer.SetClientSession(self)

            self.cPlayer = pPlayer

            cPlayer.LoadFromDB()
        else:
            resultcode = COMMUNITY_INVALID_AUTH_KEY
            ERR_LOG(LOG_USER, "ERROR: Account %u auth-key check failed", req.accountId)
    else:
        resultcode = COMMUNITY_ALREADY_IN_SERVER
        ERR_LOG(LOG_USER, "ERROR: Account %u does not exist", req.accountId)

    CNtlPacket loginP(len(sTU_ENTER_CHAT_RES))
    loginRes = loginP.GetPacketData()
    loginRes.wOpCode = TU_ENTER_CHAT_RES
    loginRes.wResultCode = resultcode
    loginP.SetPacketLen(len(sTU_ENTER_CHAT_RES))
    g_pApp.Send(GetHandle(), loginP)

#--------------------------------------------------------------------------------------//
#		Normal Chat
#--------------------------------------------------------------------------------------//
def RecvChatMessageSay(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    dwCurTick = GetTickCount()

    if dwCurTick < m_dwLastMessage:
        return

    m_dwLastMessage = dwCurTick + 500

    wMessageLengthInUnicode = (req.wMessageLengthInUnicode <= NTL_MAX_LENGTH_OF_CHAT_MESSAGE) ? req.wMessageLengthInUnicode : 0
    if wMessageLengthInUnicode == 0:
        return

    if cPlayer.IsMuted():
        return

    CNtlPacket packet(len(sTU_CHAT_MESSAGE_SAY))
    res = packet.GetPacketData()
    res.wOpCode = TU_CHAT_MESSAGE_SAY
    NTL_SAFE_WCSNCPY(res.awchMessage, req.awchMessage, req.wMessageLengthInUnicode)
    res.wMessageLengthInUnicode = req.wMessageLengthInUnicode
    res.hSubject = cPlayer.GetID()
    NTL_SAFE_WCSCPY(res.awchSenderCharName, cPlayer.GetCharName() )
    packet.SetPacketLen( len(sTU_CHAT_MESSAGE_SAY) )
    g_pPlayerManager.SendMsgToInRange(packet, cPlayer, NTL_SAY_MESSAGE_RANGE_IN_METER, cPlayer.GetChannel(), cPlayer.GetWorldID(), True)

#--------------------------------------------------------------------------------------//
#		Shout Chat
#--------------------------------------------------------------------------------------//
def RecvChatShout(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    dwCurTick = GetTickCount()

    if dwCurTick < m_dwLastMessage:
        return

    m_dwLastMessage = dwCurTick + 500

    wMessageLengthInUnicode = (req.wMessageLengthInUnicode <= NTL_MAX_LENGTH_OF_CHAT_MESSAGE) ? req.wMessageLengthInUnicode : 0
    if wMessageLengthInUnicode == 0:
        return

    if cPlayer.IsMuted():
        return

    CNtlPacket packet(len(sTU_CHAT_MESSAGE_SHOUT))
    res = packet.GetPacketData()
    res.wOpCode = TU_CHAT_MESSAGE_SHOUT
    NTL_SAFE_WCSNCPY(res.awchMessage, req.awchMessage, req.wMessageLengthInUnicode)
    res.wMessageLengthInUnicode = req.wMessageLengthInUnicode
    res.hSubject = cPlayer.GetID()
    NTL_SAFE_WCSCPY(res.awchSenderCharName, cPlayer.GetCharName())
    packet.SetPacketLen( len(sTU_CHAT_MESSAGE_SHOUT) )
    g_pPlayerManager.SendMsgToInRange(packet, cPlayer, NTL_SHOUT_MESSAGE_RANGE_IN_METER, cPlayer.GetChannel(), cPlayer.GetWorldID(), True)

#--------------------------------------------------------------------------------------//
#		whisper Chat
#--------------------------------------------------------------------------------------//
def RecvChatWhisper(self, pPacket) -> None:
    app = g_pApp

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    dwCurTick = GetTickCount()

    if dwCurTick < m_dwLastMessage:
        return

    m_dwLastMessage = dwCurTick + 500

    req = pPacket.GetPacketData()

    wMessageLengthInUnicode = (req.wMessageLengthInUnicode <= NTL_MAX_LENGTH_OF_CHAT_MESSAGE) ? req.wMessageLengthInUnicode : 0
    if wMessageLengthInUnicode == 0:
        return

    if cPlayer.IsMuted():
        return

    whisperto = g_pPlayerManager.FindPlayerByName( req.awchReceiverCharName )
    if whisperto and whisperto.IsBlackListed(cPlayer.GetCharID()) == False:
        CNtlPacket packet(len(sTU_CHAT_MESSAGE_WHISPER))
        res = packet.GetPacketData()
        res.wOpCode = TU_CHAT_MESSAGE_WHISPER
        NTL_SAFE_WCSNCPY(res.awchMessage, req.awchMessage, req.wMessageLengthInUnicode)
        res.wMessageLengthInUnicode = req.wMessageLengthInUnicode
        NTL_SAFE_WCSCPY(res.uCharName.wszMessageSenderCharName, cPlayer.GetCharName())
        res.bIsMessageFromYou = False
        packet.SetPacketLen( len(sTU_CHAT_MESSAGE_WHISPER) )
        g_pApp.Send(whisperto.GetClientSessionID(), packet)

        CNtlPacket packet2(len(sTU_CHAT_MESSAGE_WHISPER))
        res2 = packet2.GetPacketData()
        res2.wOpCode = TU_CHAT_MESSAGE_WHISPER
        NTL_SAFE_WCSNCPY(res2.awchMessage, req.awchMessage, req.wMessageLengthInUnicode)
        res2.wMessageLengthInUnicode = req.wMessageLengthInUnicode
        NTL_SAFE_WCSCPY(res2.uCharName.wszMessageReceiverCharName, req.awchReceiverCharName )
        res2.bIsMessageFromYou = True
        packet2.SetPacketLen( len(sTU_CHAT_MESSAGE_WHISPER) )
        app.Send(GetHandle(), packet2)
    else:
        CNtlPacket packet(len(sTU_CHAT_MESSAGE_WHISPER_FAILED_NFY))
        res = packet.GetPacketData()
        res.wOpCode = TU_CHAT_MESSAGE_WHISPER_FAILED_NFY
        NTL_SAFE_WCSCPY(res.awchReceiverCharName, req.awchReceiverCharName )
        packet.SetPacketLen( len(sTU_CHAT_MESSAGE_WHISPER_FAILED_NFY) )
        app.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		Party Chat
#--------------------------------------------------------------------------------------//
def RecvChatParty(self, pPacket) -> None:
    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    req = pPacket.GetPacketData()

    if cPlayer.GetPartyID() == INVALID_PARTYID:
        return

    if req.byChattingType > DBO_CHATTING_TYPE_PARTY_NOTICE:
        return

    dwCurTick = GetTickCount()

    if dwCurTick < m_dwLastMessage:
        return

    m_dwLastMessage = dwCurTick + 500

    wMessageLengthInUnicode = (req.wMessageLengthInUnicode <= NTL_MAX_LENGTH_OF_CHAT_MESSAGE) ? req.wMessageLengthInUnicode : 0
    if wMessageLengthInUnicode == 0:
        return

    if cPlayer.IsMuted():
        return

    CNtlPacket packet(len(sTU_CHAT_MESSAGE_PARTY))
    res = packet.GetPacketData()
    res.wOpCode = TU_CHAT_MESSAGE_PARTY
    NTL_SAFE_WCSNCPY(res.awchMessage, req.awchMessage, req.wMessageLengthInUnicode)
    res.wMessageLengthInUnicode = req.wMessageLengthInUnicode
    res.hSubject = cPlayer.GetID()
    NTL_SAFE_WCSCPY(res.awchSenderCharName, cPlayer.GetCharName())
    res.byChattingType = req.byChattingType
    packet.SetPacketLen( len(sTU_CHAT_MESSAGE_PARTY) )
    g_pPartyManager.Broadcast(cPlayer.GetPartyID(), packet)

#--------------------------------------------------------------------------------------//
#		Guild Chat
#--------------------------------------------------------------------------------------//
def RecvChatGuild(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    if req.byChattingType != DBO_CHATTING_TYPE_GENERAL and req.byChattingType != DBO_CHATTING_TYPE_GUILD_SCRAMBLE_NOTICE:
        return

    dwCurTick = GetTickCount()

    if dwCurTick < m_dwLastMessage:
        return

    m_dwLastMessage = dwCurTick + 500

    wMessageLengthInUnicode = (req.wMessageLengthInUnicode <= NTL_MAX_LENGTH_OF_CHAT_MESSAGE) ? req.wMessageLengthInUnicode : 0
    if wMessageLengthInUnicode == 0:
        return

    if cPlayer.GetGuild():
        if cPlayer.IsMuted():
            return

        CNtlPacket packet(len(sTU_CHAT_MESSAGE_GUILD))
        res = packet.GetPacketData()
        res.wOpCode = TU_CHAT_MESSAGE_GUILD
        NTL_SAFE_WCSNCPY(res.awchMessage, req.awchMessage, req.wMessageLengthInUnicode)
        res.wMessageLengthInUnicode = req.wMessageLengthInUnicode
        NTL_SAFE_WCSCPY(res.wszSenderCharName, cPlayer.GetCharName())
        res.byChattingType = req.byChattingType
        packet.SetPacketLen( len(sTU_CHAT_MESSAGE_GUILD) )
        cPlayer.GetGuild().Broadcast(packet)

#--------------------------------------------------------------------------------------//
#		Trade Chat
#--------------------------------------------------------------------------------------//
def RecvChatTrade(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    if cPlayer.GetLevel() < 5:
        return

    dwCurTick = GetTickCount()

    if dwCurTick < m_dwLastGlobalMessage:
        return

    m_dwLastGlobalMessage = dwCurTick + LockGlobalChat(cPlayer.GetLevel())

    wMessageLengthInUnicode = (req.wMessageLengthInUnicode <= NTL_MAX_LENGTH_OF_CHAT_MESSAGE) ? req.wMessageLengthInUnicode : 0
    if wMessageLengthInUnicode == 0:
        return

    if cPlayer.IsMuted():
        return

    if cPlayer.SpamCheck(req.awchMessage) == False:
        return

    CNtlPacket packet(len(sTU_CHAT_MESSAGE_TRADE))
    res = packet.GetPacketData()
    res.wOpCode = TU_CHAT_MESSAGE_TRADE
    NTL_SAFE_WCSNCPY(res.awchMessage, req.awchMessage, req.wMessageLengthInUnicode)
    res.wMessageLengthInUnicode = req.wMessageLengthInUnicode
    res.hSubject = cPlayer.GetID()
    NTL_SAFE_WCSCPY(res.awchSenderCharName, cPlayer.GetCharName())
    res.serverChannelId = cPlayer.GetChannel()
    packet.SetPacketLen( len(sTU_CHAT_MESSAGE_TRADE) )
    g_pPlayerManager.SendMsgToAll(packet, cPlayer.GetCharID(), True)

#--------------------------------------------------------------------------------------//
#		Looking for Group Chat
#--------------------------------------------------------------------------------------//
def RecvChatFindParty(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    if cPlayer.GetLevel() < 5:
        return

    dwCurTick = GetTickCount()

    if dwCurTick < m_dwLastGlobalMessage:
        return

    m_dwLastGlobalMessage = dwCurTick + LockGlobalChat(cPlayer.GetLevel())

    wMessageLengthInUnicode = (req.wMessageLengthInUnicode <= NTL_MAX_LENGTH_OF_CHAT_MESSAGE) ? req.wMessageLengthInUnicode : 0
    if wMessageLengthInUnicode == 0:
        return

    if cPlayer.IsMuted():
        return

    if cPlayer.SpamCheck(req.awchMessage) == False:
        return

    CNtlPacket packet(len(sTU_CHAT_MESSAGE_FIND_PARTY))
    res = packet.GetPacketData()
    res.wOpCode = TU_CHAT_MESSAGE_FIND_PARTY
    NTL_SAFE_WCSNCPY(res.awchMessage, req.awchMessage, req.wMessageLengthInUnicode)
    res.wMessageLengthInUnicode = req.wMessageLengthInUnicode
    res.hSubject = cPlayer.GetID()
    NTL_SAFE_WCSCPY(res.awchSenderCharName, cPlayer.GetCharName())
    res.serverChannelId = cPlayer.GetChannel()
    packet.SetPacketLen( len(sTU_CHAT_MESSAGE_FIND_PARTY) )
    g_pPlayerManager.SendMsgToAll(packet, cPlayer.GetCharID(), True)

def RecvChatUserOnChannelUpdateNfy(self, pPacket) -> None:
    req = pPacket.GetPacketData()
    #printf("sUT_CHAT_USER_ON_CHANNEL_UPDATE_NFY: dwUserOnChannelFlag %u \n", req->dwUserOnChannelFlag);

    if cPlayer:
        cPlayer.LoadFromDB()

#--------------------------------------------------------------------------------------//
#		Disband Guild
#--------------------------------------------------------------------------------------//
def RecvDisbandGuildReq(self, pPacket) -> None:
    app = g_pApp

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    resultcode = CHAT_SUCCESS

    if CGuild* pGuild = cPlayer.GetGuild():
        if pGuild.GetDojo() and pGuild.GetDojo().GetDojoWarStatus() != eDBO_DOJO_STATUS_NORMAL:
            resultcode = COMMUNITY_GUILD_INVITE_FAIL_FOR_BEING_SCRAMBLE
        elif g_pDojoWarManager.GetDojo(cPlayer.GetGuildID()):
            resultcode = COMMUNITY_GUILD_INVITE_FAIL_FOR_BEING_SCRAMBLE
        elif pGuild.IsGuildBankInUse() == False:
            if pGuild.IsGuildMaster(cPlayer.GetCharID()):
                CNtlPacket packet2(len(sTQ_GUILD_DISBAND_REQ))
                res2 = packet2.GetPacketData()
                res2.wOpCode = TQ_GUILD_DISBAND_REQ
                res2.guildId = cPlayer.GetGuildID()
                res2.bByUser = True
                packet2.SetPacketLen(len(sTQ_GUILD_DISBAND_REQ))
                app.SendTo(app.GetQueryServerSession(), packet2)

                return
            else:
                resultcode = COMMUNITY_GUILD_YOU_ARE_NOT_GUILD_MASTER
        else:
            resultcode = COMMUNITY_GUILD_BANK_USING_NOW
    else:
        resultcode = COMMUNITY_GUILD_YOU_DONT_BELONG_TO_GUILD

    CNtlPacket packet(len(sTU_GUILD_DISBAND_RES))
    res = packet.GetPacketData()
    res.wOpCode = TU_GUILD_DISBAND_RES
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sTU_GUILD_DISBAND_RES))
    app.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#		Guild invitation response
#--------------------------------------------------------------------------------------//
def RecvGuildResponseInv(self, pPacket) -> None:
    app = g_pApp

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    req = pPacket.GetPacketData()

    invitor = None

    CNtlPacket packet(len(sTU_GUILD_RESPONSE_INVITATION_RES))
    res = packet.GetPacketData()
    res.wOpCode = TU_GUILD_RESPONSE_INVITATION_RES
    res.wResultCode = CHAT_SUCCESS

    if cPlayer.GetGuildID() > 0 or cPlayer.GetGuild() != None:
        res.wResultCode = COMMUNITY_GUILD_YOU_ARE_ALREADY_IN_A_GUILD
    elif cPlayer.GetGuildInvitedByID() == INVALID_CHARACTERID:
        res.wResultCode = COMMUNITY_GUILD_YOU_HAVE_NO_INVITATION
    else:
        invitor = g_pPlayerManager.FindPlayerWithCharID(cPlayer.GetGuildInvitedByID())

        if invitor == None or not invitor.GetPcInitState():
            res.wResultCode = COMMUNITY_FAIL
        elif invitor.GetGuild() == None:
            res.wResultCode = COMMUNITY_FAIL
        elif invitor.GetGuild().GetTotalMemberCount() >= Dbo_GetMaxGuildMemberCount(invitor.GetGuild().GetInfo().qwGuildFunctionFlag):
            res.wResultCode = COMMUNITY_GUILD_MAX_NUMBER_OF_MEMBERS
        elif invitor.GetGuild().GetDojo() and invitor.GetGuild().GetDojo().GetDojoWarStatus() != eDBO_DOJO_STATUS_NORMAL:
            res.wResultCode = COMMUNITY_GUILD_INVITE_FAIL_FOR_BEING_SCRAMBLE
        elif g_pDojoWarManager.GetDojo(invitor.GetGuildID()):
            res.wResultCode = COMMUNITY_GUILD_INVITE_FAIL_FOR_BEING_SCRAMBLE

    packet.SetPacketLen(len(sTU_GUILD_RESPONSE_INVITATION_RES))
    app.Send(GetHandle(), packet)

    if res.wResultCode == CHAT_SUCCESS:
        if req.byResponse == NTL_INVITATION_RESPONSE_ACCEPT:
            CNtlPacket packet2(len(sTQ_GUILD_INVITE_REQ))
            res2 = packet2.GetPacketData()
            res2.wOpCode = TQ_GUILD_INVITE_REQ
            res2.guildId = invitor.GetGuildID()
            res2.inviteeCharId = cPlayer.GetCharID()
            packet2.SetPacketLen(len(sTQ_GUILD_INVITE_REQ))
            app.SendTo(app.GetQueryServerSession(), packet2)
        elif req.byResponse == NTL_INVITATION_RESPONSE_DECLINE:
            CNtlPacket packet2(len(sTU_GUILD_INVITATION_DECLINED_NFY))
            res2 = packet2.GetPacketData()
            res2.wOpCode = TU_GUILD_INVITATION_DECLINED_NFY
            NTL_SAFE_WCSCPY(res2.wszTargetName, cPlayer.GetCharName())
            packet2.SetPacketLen(len(sTU_GUILD_INVITATION_DECLINED_NFY))
            g_pApp.Send(invitor.GetClientSessionID(), packet2)
        else:  # NTL_INVITATION_RESPONSE_EXPIRE
            CNtlPacket packet2(len(sTU_GUILD_INVITATION_EXPIRED_NFY))
            res2 = packet2.GetPacketData()
            res2.wOpCode = TU_GUILD_INVITATION_EXPIRED_NFY
            NTL_SAFE_WCSCPY(res2.wszTargetName, cPlayer.GetCharName())
            packet2.SetPacketLen(len(sTU_GUILD_INVITATION_EXPIRED_NFY))
            g_pApp.Send(invitor.GetClientSessionID(), packet2)

    cPlayer.SetGuildInvitedByID(INVALID_CHARACTERID)

#--------------------------------------------------------------------------------------//
#		Change guild notice
#--------------------------------------------------------------------------------------//
def RecvGuildChangeNoticeReq(self, pPacket) -> None:
    app = g_pApp

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    req = pPacket.GetPacketData()

    if cPlayer.GetGuild():
        CNtlPacket packet2(len(sTQ_GUILD_CHANGE_NOTICE_REQ))
        res2 = packet2.GetPacketData()
        res2.wOpCode = TQ_GUILD_CHANGE_NOTICE_REQ
        res2.charId = cPlayer.GetCharID()
        res2.guildId = cPlayer.GetGuildID()
        NTL_SAFE_WCSCPY(res2.awchCharName, cPlayer.GetCharName())
        res2.wNoticeLengthInUnicode = req.wNoticeLengthInUnicode
        NTL_SAFE_WCSCPY(res2.awchNotice, req.awchNotice)
        packet2.SetPacketLen(len(sTQ_GUILD_CHANGE_NOTICE_REQ))
        app.SendTo(app.GetQueryServerSession(), packet2)
    else:
        CNtlPacket packet(len(sTU_GUILD_CHANGE_NOTICE_RES))
        res = packet.GetPacketData()
        res.wOpCode = TU_GUILD_CHANGE_NOTICE_RES
        res.wResultCode = COMMUNITY_GUILD_YOU_DONT_BELONG_TO_GUILD
        packet.SetPacketLen(len(sTU_GUILD_CHANGE_NOTICE_RES))
        g_pApp.SendTo(self, packet)

#--------------------------------------------------------------------------------------//
#		Leave Guild
#--------------------------------------------------------------------------------------//
def RecvLeaveGuildReq(self, pPacket) -> None:
    app = g_pApp

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    resultcode = CHAT_SUCCESS

    guild = cPlayer.GetGuild()

    if guild == None:
        resultcode = COMMUNITY_GUILD_YOU_DONT_BELONG_TO_GUILD
    elif guild.IsGuildMaster(cPlayer.GetCharID()):
        resultcode = COMMUNITY_GUILD_LEADER_CANT_LEAVE
    elif guild.GetGuildBankUser() == cPlayer.GetCharID():
        resultcode = COMMUNITY_GUILD_BANK_USING_NOW
    elif guild.GetDojo() and guild.GetDojo().GetDojoWarStatus() != eDBO_DOJO_STATUS_NORMAL:
        resultcode = COMMUNITY_GUILD_INVITE_FAIL_FOR_BEING_SCRAMBLE
    elif g_pDojoWarManager.GetDojo(cPlayer.GetGuildID()):
        resultcode = COMMUNITY_GUILD_INVITE_FAIL_FOR_BEING_SCRAMBLE
    else:
        CNtlPacket packet(len(sTQ_GUILD_LEAVE_REQ))
        res = packet.GetPacketData()
        res.wOpCode = TQ_GUILD_LEAVE_REQ
        res.leavingMemberCharId = cPlayer.GetCharID()
        packet.SetPacketLen(len(sTQ_GUILD_LEAVE_REQ))
        app.SendTo(app.GetQueryServerSession(), packet)

        return

    CNtlPacket packet(len(sTU_GUILD_LEAVE_RES))
    res = packet.GetPacketData()
    res.wOpCode = TU_GUILD_LEAVE_RES
    res.wResultCode = resultcode
    packet.SetPacketLen( len(sTU_GUILD_LEAVE_RES))
    app.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#		Kick from Guild
#--------------------------------------------------------------------------------------//
def RecvKickFromGuildReq(self, pPacket) -> None:
    app = g_pApp

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    req = pPacket.GetPacketData()

    resultcode = CHAT_SUCCESS

    if CGuild* pGuild = cPlayer.GetGuild():
        if not pGuild.IsGuildMaster(cPlayer.GetCharID()):
            resultcode = COMMUNITY_GUILD_YOU_ARE_NOT_GUILD_MASTER
        elif pGuild.GetMemberInfo(req.targetMemberCharId) == None:
            resultcode = COMMUNITY_COMMON_TARGET_IS_NOT_YOUR_GUILD_MEMBER
        elif cPlayer.GetCharID() == req.targetMemberCharId:
            resultcode = COMMUNITY_GUILD_CANT_KICK_YOURSELF_OUT
        elif pGuild.GetDojo() and pGuild.GetDojo().GetDojoWarStatus() != eDBO_DOJO_STATUS_NORMAL:
            resultcode = COMMUNITY_GUILD_INVITE_FAIL_FOR_BEING_SCRAMBLE
        elif g_pDojoWarManager.GetDojo(cPlayer.GetGuildID()):
            resultcode = COMMUNITY_GUILD_INVITE_FAIL_FOR_BEING_SCRAMBLE
        else:
            CNtlPacket packet(len(sTQ_GUILD_KICK_OUT_REQ))
            res = packet.GetPacketData()
            res.wOpCode = TQ_GUILD_KICK_OUT_REQ
            res.kickedOutMemberCharId = req.targetMemberCharId
            res.guildId = cPlayer.GetGuildID()
            packet.SetPacketLen(len(sTQ_GUILD_KICK_OUT_REQ))
            app.SendTo(app.GetQueryServerSession(), packet)

            return
    else:
        resultcode = COMMUNITY_GUILD_YOU_DONT_BELONG_TO_GUILD


    CNtlPacket packet(len(sTU_GUILD_KICK_OUT_RES))
    res = packet.GetPacketData()
    res.wOpCode = TU_GUILD_KICK_OUT_RES
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sTU_GUILD_KICK_OUT_RES))
    g_pApp.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#		Appoint second guildmaster
#--------------------------------------------------------------------------------------//
def RecvNewSecondGuildMasterReq(self, pPacket) -> None:
    app = g_pApp

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    req = pPacket.GetPacketData()

    resultcode = CHAT_SUCCESS

    if CGuild* pGuild = cPlayer.GetGuild():
        if not pGuild.IsGuildMaster(cPlayer.GetCharID()):
            resultcode = COMMUNITY_GUILD_YOU_ARE_NOT_GUILD_MASTER
        elif pGuild.GetMemberInfo(req.targetMemberCharId) == None:
            resultcode = COMMUNITY_COMMON_TARGET_IS_NOT_YOUR_GUILD_MEMBER
        elif cPlayer.GetCharID() == req.targetMemberCharId:
            resultcode = COMMUNITY_GUILD_TRIED_TO_APPOINT_YOURSELF
        elif pGuild.CanAppointSecondMaster(resultcode, req.targetMemberCharId) == False:
            pass  # TODO(snake): port the rest of this
        else:
            CNtlPacket packet(len(sTQ_GUILD_APPOINT_SECOND_MASTER_REQ))
            res = packet.GetPacketData()
            res.wOpCode = TQ_GUILD_APPOINT_SECOND_MASTER_REQ
            res.targetMemberCharId = req.targetMemberCharId
            res.guildId = cPlayer.GetGuildID()
            packet.SetPacketLen(len(sTQ_GUILD_APPOINT_SECOND_MASTER_REQ))
            app.SendTo(app.GetQueryServerSession(), packet)

            return
    else:
        resultcode = COMMUNITY_GUILD_YOU_DONT_BELONG_TO_GUILD


    CNtlPacket packet(len(sTU_GUILD_APPOINT_SECOND_MASTER_RES))
    res = packet.GetPacketData()
    res.wOpCode = TU_GUILD_APPOINT_SECOND_MASTER_RES
    res.wResultCode = resultcode
    res.secondMasterCharId = req.targetMemberCharId
    packet.SetPacketLen(len(sTU_GUILD_APPOINT_SECOND_MASTER_RES))
    app.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#		Remove second guild master
#--------------------------------------------------------------------------------------//
def RecvRemoveSecondGuildMasterReq(self, pPacket) -> None:
    app = g_pApp

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    req = pPacket.GetPacketData()

    resultcode = CHAT_SUCCESS

    if CGuild* pGuild = cPlayer.GetGuild():
        if not pGuild.IsGuildMaster(cPlayer.GetCharID()):
            resultcode = COMMUNITY_GUILD_YOU_ARE_NOT_GUILD_MASTER
        elif pGuild.GetMemberInfo(req.targetMemberCharId) == None:
            resultcode = COMMUNITY_COMMON_TARGET_IS_NOT_YOUR_GUILD_MEMBER
        elif pGuild.IsSecondGuildMaster(req.targetMemberCharId) == INVALID_BYTE:
            resultcode = COMMUNITY_GUILD_TARGET_IS_NOT_SECOND_MASTER
        else:
            CNtlPacket packet(len(sTQ_GUILD_DISMISS_SECOND_MASTER_REQ))
            res = packet.GetPacketData()
            res.wOpCode = TQ_GUILD_DISMISS_SECOND_MASTER_REQ
            res.targetMemberCharId = req.targetMemberCharId
            res.guildId = cPlayer.GetGuildID()
            packet.SetPacketLen(len(sTQ_GUILD_DISMISS_SECOND_MASTER_REQ))
            app.SendTo(app.GetQueryServerSession(), packet)

            return
    else:
        resultcode = COMMUNITY_GUILD_YOU_DONT_BELONG_TO_GUILD


    CNtlPacket packet(len(sTU_GUILD_DISMISS_SECOND_MASTER_RES))
    res = packet.GetPacketData()
    res.wOpCode = TU_GUILD_DISMISS_SECOND_MASTER_RES
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sTU_GUILD_DISMISS_SECOND_MASTER_RES))
    app.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#		Change Guild Master
#--------------------------------------------------------------------------------------//
def RecvUpdateGuildMasterReq(self, pPacket) -> None:
    app = g_pApp

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    req = pPacket.GetPacketData()

    resultcode = CHAT_SUCCESS

    if CGuild* pGuild = cPlayer.GetGuild():
        if not pGuild.IsGuildMaster(cPlayer.GetCharID()):
            resultcode = COMMUNITY_GUILD_YOU_ARE_NOT_GUILD_MASTER
        elif pGuild.GetMemberInfo(req.targetMemberCharId) == None:
            resultcode = COMMUNITY_COMMON_TARGET_IS_NOT_YOUR_GUILD_MEMBER
        elif not pGuild.IsSecondGuildMaster(req.targetMemberCharId):
            resultcode = COMMUNITY_GUILD_TARGET_IS_ALREADY_SECOND_MASTER
        else:
            CNtlPacket packet(len(sTQ_GUILD_CHANGE_GUILD_MASTER_REQ))
            res = packet.GetPacketData()
            res.wOpCode = TQ_GUILD_CHANGE_GUILD_MASTER_REQ
            res.targetMemberCharId = req.targetMemberCharId
            res.guildId = cPlayer.GetGuildID()
            packet.SetPacketLen(len(sTQ_GUILD_CHANGE_GUILD_MASTER_REQ))
            app.SendTo(app.GetQueryServerSession(), packet)

            return
    else:
        resultcode = COMMUNITY_GUILD_YOU_DONT_BELONG_TO_GUILD

    CNtlPacket packet(len(sTU_GUILD_CHANGE_GUILD_MASTER_RES))
    res = packet.GetPacketData()
    res.wOpCode = TU_GUILD_CHANGE_GUILD_MASTER_RES
    res.wResultCode = resultcode
    res.newMasterCharId = req.targetMemberCharId
    packet.SetPacketLen(len(sTU_GUILD_CHANGE_GUILD_MASTER_RES))
    app.Send(GetHandle(), packet)

def RecvBudokaiTournamentIndividualListReq(self, pPacket) -> None:
    app = g_pApp

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sTG_BUDOKAI_TOURNAMENT_INDIVIDUAL_LIST_REQ))
    res = packet.GetPacketData()
    res.wOpCode = TG_BUDOKAI_TOURNAMENT_INDIVIDUAL_LIST_REQ
    res.charId = cPlayer.GetCharID()
    res.byReceivedListCount = req.byReceivedListCount
    packet.SetPacketLen(len(sTG_BUDOKAI_TOURNAMENT_INDIVIDUAL_LIST_REQ))
    app.Send(g_pServerInfoManager.GetGsSession(DOJO_CHANNEL_INDEX), packet)

def RecvBudokaiTournamentIndividualInfoReq(self, pPacket) -> None:
    app = g_pApp

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sTG_BUDOKAI_TOURNAMENT_INDIVIDUAL_INFO_REQ))
    res = packet.GetPacketData()
    res.wOpCode = TG_BUDOKAI_TOURNAMENT_INDIVIDUAL_INFO_REQ
    res.charId = cPlayer.GetCharID()
    res.awJoinId[0] = req.awJoinId[0]
    res.awJoinId[1] = req.awJoinId[1]
    packet.SetPacketLen(len(sTG_BUDOKAI_TOURNAMENT_INDIVIDUAL_INFO_REQ))
    app.Send(g_pServerInfoManager.GetGsSession(DOJO_CHANNEL_INDEX), packet)

def RecvBudokaiTournamentTeamListReq(self, pPacket) -> None:
    app = g_pApp

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sTG_BUDOKAI_TOURNAMENT_TEAM_LIST_REQ))
    res = packet.GetPacketData()
    res.wOpCode = TG_BUDOKAI_TOURNAMENT_TEAM_LIST_REQ
    res.charId = cPlayer.GetCharID()
    res.byReceivedListCount = req.byReceivedListCount
    packet.SetPacketLen(len(sTG_BUDOKAI_TOURNAMENT_TEAM_LIST_REQ))
    app.Send(g_pServerInfoManager.GetGsSession(DOJO_CHANNEL_INDEX), packet)

def RecvBudokaiTournamentTeamInfoReq(self, pPacket) -> None:
    app = g_pApp

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sTG_BUDOKAI_TOURNAMENT_TEAM_INFO_REQ))
    res = packet.GetPacketData()
    res.wOpCode = TG_BUDOKAI_TOURNAMENT_TEAM_INFO_REQ
    res.charId = cPlayer.GetCharID()
    res.awJoinId[BUDOKAI_MATCH_TYPE_INDIVIDIAUL] = req.awJoinId[BUDOKAI_MATCH_TYPE_INDIVIDIAUL]
    res.awJoinId[BUDOKAI_MATCH_TYPE_TEAM] = req.awJoinId[BUDOKAI_MATCH_TYPE_TEAM]
    packet.SetPacketLen(len(sTG_BUDOKAI_TOURNAMENT_TEAM_INFO_REQ))
    app.Send(g_pServerInfoManager.GetGsSession(DOJO_CHANNEL_INDEX), packet)

#---------------------------------------------
#ADD FRIEND
#---------------------------------------------
def RecvAddFriendReq(self, pPacket) -> None:
    app = g_pApp

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    req = pPacket.GetPacketData()

    resultcode = CHAT_SUCCESS
    charid = INVALID_CHARACTERID

    if _wcsicmp(req.wchName, cPlayer.GetCharName()) == 0:
        resultcode = COMMUNITY_FRIEND_SELF_FAIL

    elif cPlayer.GetFriendData(req.wchName):
        resultcode = COMMUNITY_FRIEND_CHAR_ARLEADY_ADDED

    elif cPlayer.GetFriendsCount() >= NTL_MAX_COUNT_FRIEND:
        resultcode = COMMUNITY_FRIEND_MAX_COUNT_OVER

    if resultcode == CHAT_SUCCESS:
        target = Ntl_WC2MB(req.wchName)
        escapeTarget = GetCharDB.EscapeString(target)
        result = GetCharDB.Query("SELECT id FROM characters WHERE char_name=\"%s\"", escapeTarget.c_str())
        if result:
            f = result.Fetch()
            charid = f[0].GetUInt32()

            GetCharDB.Execute("INSERT INTO friendlist (char_id,friend_char_id,friend_name)VALUES(%u,%u,\"%s\")", cPlayer.GetCharID(), charid, escapeTarget.c_str())

            friendinfo: "sFRIEND_FULL_INFO" = None
            friendinfo.bIsBlack = False
            friendinfo.charID = charid
            NTL_SAFE_WCSCPY(friendinfo.wchName, req.wchName)
            cPlayer.AddFriend(friendinfo)
        else:
            resultcode = COMMUNITY_FRIEND_CHAR_NOT_FOUND

        Ntl_CleanUpHeapString(target)

    CNtlPacket packet(len(sTU_FRIEND_ADD_RES))
    res = packet.GetPacketData()
    res.wOpCode = TU_FRIEND_ADD_RES
    res.wResultCode = resultcode
    res.targetID = charid
    NTL_SAFE_WCSCPY(res.wchName, req.wchName)
    packet.SetPacketLen(len(sTU_FRIEND_ADD_RES))
    app.Send(GetHandle(), packet)

    #send friend info to me
    if resultcode == CHAT_SUCCESS:
        target = g_pPlayerManager.FindPlayerWithCharID(charid)
        if target:
            CNtlPacket pFriendInfo(len(sTU_FRIEND_INFO_CHANGE))
            rFriendInfo = pFriendInfo.GetPacketData()
            rFriendInfo.wOpCode = TU_FRIEND_INFO_CHANGE
            rFriendInfo.targetID = charid
            rFriendInfo.byChangeType = eFRIEND_CHANGE_TYPE_OFFLINE
            rFriendInfo.dwChangeValue = 2
            pFriendInfo.SetPacketLen(len(sTU_FRIEND_INFO_CHANGE))
            g_pApp.Send(GetHandle(), pFriendInfo)

            CNtlPacket pFriendInfo2(len(sTU_FRIEND_INFO))
            rFriendInfo2 = pFriendInfo2.GetPacketData()
            rFriendInfo2.wOpCode = TU_FRIEND_INFO
            rFriendInfo2.bIsFirst = False
            rFriendInfo2.sInfo.byChannel = target.GetChannel()
            rFriendInfo2.sInfo.byClass = target.GetClass()
            rFriendInfo2.sInfo.byLevel = target.GetLevel()
            rFriendInfo2.sInfo.charID = charid
            rFriendInfo2.sInfo.hHandle = target.GetID()
            rFriendInfo2.sInfo.mapNameTblidx = target.GetMapNameTblidx()
            pFriendInfo2.SetPacketLen(len(sTU_FRIEND_INFO))
            g_pApp.Send(GetHandle(), pFriendInfo2)
#---------------------------------------------
#DELETE FRIEND
#---------------------------------------------
def RecvDelFriendReq(self, pPacket) -> None:
    app = g_pApp

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    req = pPacket.GetPacketData()

    resultcode = CHAT_SUCCESS

    if cPlayer.GetFriendData(req.targetID) == None:
        resultcode = COMMUNITY_FRIEND_CHAR_NOT_FOUND

    if resultcode == CHAT_SUCCESS:
        GetCharDB.Execute("DELETE FROM friendlist WHERE char_id=%u AND friend_char_id=%u", cPlayer.GetCharID(), req.targetID)
        cPlayer.DelFriend(req.targetID)


    CNtlPacket packet(len(sTU_FRIEND_DEL_RES))
    res = packet.GetPacketData()
    res.wOpCode = TU_FRIEND_DEL_RES
    res.wResultCode = resultcode
    res.targetID = req.targetID
    NTL_SAFE_WCSCPY(res.wchName, req.wchName)
    packet.SetPacketLen(len(sTU_FRIEND_DEL_RES))
    app.Send(GetHandle(), packet)
#----------------------------------------------------------------------
#MOVE FRIEND FROM FRIENDLIST TO BLACKLIST
#----------------------------------------------------------------------
def RecvMoveFriendReq(self, pPacket) -> None:
    app = g_pApp

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    req = pPacket.GetPacketData()

    resultcode = CHAT_SUCCESS
    finfo = cPlayer.GetFriendData(req.targetID)

    if finfo:
        if finfo.bIsBlack == True:
            resultcode = COMMUNITY_FRIEND_BLACK_CHAR_EXIST
        elif cPlayer.GetBlacklistCount() >= NTL_MAX_COUNT_FRIEND:
            resultcode = COMMUNITY_FRIEND_MAX_COUNT_OVER
    else:
        resultcode = COMMUNITY_FRIEND_CHAR_NOT_FOUND

    if resultcode == CHAT_SUCCESS:
        GetCharDB.Execute("UPDATE friendlist SET blacklist=1 WHERE char_id=%u AND friend_char_id=%u", cPlayer.GetCharID(), req.targetID)
        finfo.bIsBlack = True

    CNtlPacket packet(len(sTU_FRIEND_MOVE_RES))
    res = packet.GetPacketData()
    res.wOpCode = TU_FRIEND_MOVE_RES
    res.wResultCode = resultcode
    res.targetID = req.targetID
    NTL_SAFE_WCSCPY(res.wchName, req.wchName)
    packet.SetPacketLen(len(sTU_FRIEND_MOVE_RES))
    app.Send(GetHandle(), packet)
#---------------------------------------------
#ADD USER TO BLACKLIST
#---------------------------------------------
def RecvBlackListAddReq(self, pPacket) -> None:
    app = g_pApp

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    req = pPacket.GetPacketData()

    resultcode = CHAT_SUCCESS
    charid = INVALID_CHARACTERID

    if _wcsicmp(req.awchName, cPlayer.GetCharName()) == 0:
        resultcode = COMMUNITY_FRIEND_SELF_FAIL

    elif cPlayer.GetFriendData(req.awchName):
        resultcode = COMMUNITY_FRIEND_CHAR_ARLEADY_ADDED

    elif cPlayer.GetBlacklistCount() >= NTL_MAX_COUNT_FRIEND:
        resultcode = COMMUNITY_FRIEND_MAX_COUNT_OVER

    else:
        target = Ntl_WC2MB(req.awchName)
        escapeTarget = GetCharDB.EscapeString(target)

        result = GetCharDB.Query("SELECT id FROM characters WHERE char_name=\"%s\"", escapeTarget.c_str())
        if result:
            f = result.Fetch()
            charid = f[0].GetUInt32()

            GetCharDB.Execute("INSERT INTO friendlist (char_id,friend_char_id,blacklist,friend_name)VALUES(%u,%u,%i,\"%s\")", cPlayer.GetCharID(), charid, True, escapeTarget.c_str())

            friendinfo: "sFRIEND_FULL_INFO" = None
            friendinfo.bIsBlack = True
            friendinfo.charID = charid
            NTL_SAFE_WCSCPY(friendinfo.wchName, req.awchName)
            cPlayer.AddFriend(friendinfo)
        else:
            resultcode = COMMUNITY_FRIEND_CHAR_NOT_FOUND

        Ntl_CleanUpHeapString(target)

    CNtlPacket packet(len(sTU_FRIEND_BLACK_ADD_RES))
    res = packet.GetPacketData()

    res.wOpCode = TU_FRIEND_BLACK_ADD_RES
    res.wResultCode = resultcode
    res.targetID = charid
    NTL_SAFE_WCSCPY(res.wchName, req.awchName)
    packet.SetPacketLen(len(sTU_FRIEND_BLACK_ADD_RES))
    app.SendTo(self, packet)
#---------------------------------------------
#DELETE FROM BLACKLIST
#---------------------------------------------
def RecvBlackListDelReq(self, pPacket) -> None:
    app = g_pApp

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    req = pPacket.GetPacketData()

    resultcode = CHAT_SUCCESS

    if cPlayer.GetFriendData(req.targetID) == None:
        resultcode = COMMUNITY_FRIEND_CHAR_NOT_FOUND

    else:
        GetCharDB.Execute("DELETE FROM friendlist WHERE char_id=%u AND friend_char_id=%u", cPlayer.GetCharID(), req.targetID)
        cPlayer.DelFriend(req.targetID)

    CNtlPacket packet(len(sTU_FRIEND_BLACK_DEL_RES))
    res = packet.GetPacketData()
    res.wOpCode = TU_FRIEND_BLACK_DEL_RES
    res.wResultCode = resultcode
    res.targetID = req.targetID
    NTL_SAFE_WCSCPY(res.wchName, req.wchName)
    packet.SetPacketLen(len(sTU_FRIEND_BLACK_DEL_RES))
    app.SendTo(self, packet)


def RecvRankBattleRankListReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    g_pRankBattle.LoadRankBattleList(GetHandle(), req.dwPage, req.byCompareDay)


def RecvRankBattleRankFindCharacterReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    g_pRankBattle.LoadRankBattleListFindName(GetHandle(), req.wszCharName, req.dwPage, req.byCompareDay)


def RecvRankBattleRankCompareDayReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    CNtlPacket packet(len(sTU_RANKBATTLE_RANK_COMPARE_DAY_RES))
    res = packet.GetPacketData()
    res.wOpCode = TU_RANKBATTLE_RANK_COMPARE_DAY_RES
    res.wResultCode = COMMUNITY_FAIL
    g_pApp.Send(GetHandle(), packet)


def RecvDojoBudokaiSeedAddReq(self, pPacket) -> None:
    app = g_pApp

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    req = pPacket.GetPacketData()

    resultcode = CHAT_SUCCESS

    if cPlayer.GetGuild():
        guild = cPlayer.GetGuild()
        if guild.IsGuildMaster(cPlayer.GetCharID()):
            dojo = guild.GetDojo()
            if dojo:
                if guild.GetMemberInfo(req.wszCharName):
                    if _wcsicmp(dojo.GetDojoData().wszSeedCharName, req.wszCharName) != 0:
                        CNtlPacket packet2(len(sTQ_DOJO_BUDOKAI_SEED_ADD_REQ))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = TQ_DOJO_BUDOKAI_SEED_ADD_REQ
                        res2.charId = cPlayer.GetCharID()
                        res2.dojoTblidx = dojo.GetDojoData().dojoTblidx
                        NTL_SAFE_WCSCPY(res2.wszCharName, req.wszCharName)
                        packet2.SetPacketLen(len(sTQ_DOJO_BUDOKAI_SEED_ADD_REQ))
                        app.SendTo(app.GetQueryServerSession(), packet2)

                        return
                    else:
                        resultcode = COMMUNITY_DOJO_SEED_ALREADY_SETTING
                else:
                    resultcode = COMMUNITY_DOJO_SEED_NAME_FAIL
            else:
                resultcode = COMMUNITY_DOJO_YOU_ARE_NOT_OWNNER
        else:
            resultcode = COMMUNITY_GUILD_YOU_ARE_NOT_GUILD_MASTER
    else:
        resultcode = COMMUNITY_GUILD_YOU_DONT_BELONG_TO_GUILD

    CNtlPacket packet(len(sTU_DOJO_BUDOKAI_SEED_ADD_RES))
    res = packet.GetPacketData()
    res.wOpCode = TU_DOJO_BUDOKAI_SEED_ADD_RES
    res.wResultCode = resultcode
    NTL_SAFE_WCSCPY(res.wszCharName, req.wszCharName)
    packet.SetPacketLen(len(sTU_DOJO_BUDOKAI_SEED_ADD_RES))
    app.Send(GetHandle(), packet)

def RecvDojoBudokaiSeedDelReq(self, pPacket) -> None:
    app = g_pApp

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    req = pPacket.GetPacketData()

    resultcode = CHAT_SUCCESS

    if cPlayer.GetGuild():
        guild = cPlayer.GetGuild()
        if guild.IsGuildMaster(cPlayer.GetCharID()):
            dojo = guild.GetDojo()
            if dojo:
                if _wcsicmp(dojo.GetDojoData().wszSeedCharName, req.wszCharName) == 0:
                    CNtlPacket packet2(len(sTQ_DOJO_BUDOKAI_SEED_DEL_REQ))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = TQ_DOJO_BUDOKAI_SEED_DEL_REQ
                    res2.charId = cPlayer.GetCharID()
                    res2.dojoTblidx = dojo.GetDojoData().dojoTblidx
                    NTL_SAFE_WCSCPY(res2.wszCharName, req.wszCharName)
                    packet2.SetPacketLen(len(sTQ_DOJO_BUDOKAI_SEED_DEL_REQ))
                    app.SendTo(app.GetQueryServerSession(), packet2)

                    return
                else:
                    resultcode = COMMUNITY_DOJO_SEED_NAME_FAIL
            else:
                resultcode = COMMUNITY_DOJO_YOU_ARE_NOT_OWNNER
        else:
            resultcode = COMMUNITY_GUILD_YOU_ARE_NOT_GUILD_MASTER
    else:
        resultcode = COMMUNITY_GUILD_YOU_DONT_BELONG_TO_GUILD

    CNtlPacket packet(len(sTU_DOJO_BUDOKAI_SEED_DEL_RES))
    res = packet.GetPacketData()
    res.wOpCode = TU_DOJO_BUDOKAI_SEED_DEL_RES
    res.wResultCode = resultcode
    NTL_SAFE_WCSCPY(res.wszCharName, req.wszCharName)
    packet.SetPacketLen(len(sTU_DOJO_BUDOKAI_SEED_DEL_RES))
    app.Send(GetHandle(), packet)

#---------------------------------------------
# DOJO NOTICE CHANGE REQUEST
#---------------------------------------------
def RecvDojoNoticeChangeReq(self, pPacket) -> None:
    app = g_pApp

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    req = pPacket.GetPacketData()

    resultcode = CHAT_SUCCESS

    if cPlayer.GetGuild():
        guild = cPlayer.GetGuild()
        if guild.IsGuildMaster(cPlayer.GetCharID()):
            dojo = guild.GetDojo()
            if dojo:
                CNtlPacket packet2(len(sTQ_DOJO_CHANGE_NOTICE_REQ))
                res2 = packet2.GetPacketData()
                res2.wOpCode = TQ_DOJO_CHANGE_NOTICE_REQ
                res2.charId = cPlayer.GetCharID()
                res2.dojoTblidx = dojo.GetDojoData().dojoTblidx
                NTL_SAFE_WCSCPY(res2.awchCharName, cPlayer.GetCharName())
                res2.wNoticeLengthInUnicode = req.wNoticeLengthInUnicode
                NTL_SAFE_WCSCPY(res2.awchNotice, req.awchNotice)
                res2.guildId = cPlayer.GetGuildID()
                packet2.SetPacketLen(len(sTQ_DOJO_CHANGE_NOTICE_REQ))
                app.SendTo(app.GetQueryServerSession(), packet2)

                return
            else:
                resultcode = COMMUNITY_DOJO_YOU_ARE_NOT_OWNNER
        else:
            resultcode = COMMUNITY_GUILD_YOU_ARE_NOT_GUILD_MASTER
    else:
        resultcode = COMMUNITY_GUILD_YOU_DONT_BELONG_TO_GUILD

    CNtlPacket packet(len(sTU_DOJO_NOTICE_CHANGE_RES))
    res = packet.GetPacketData()
    res.wOpCode = TU_DOJO_NOTICE_CHANGE_RES
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sTU_DOJO_NOTICE_CHANGE_RES))
    app.Send(GetHandle(), packet)


#---------------------------------------------
# DOJO NOTICE CHANGE REQUEST
#---------------------------------------------
def RecvHlsSlotMachineInfoReq(self, pPacket) -> None:
    app = g_pApp

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    req = pPacket.GetPacketData()

    g_pHlsSlotMachine.LoadSlotMachines(cPlayer, req.byType)


def RecvHlsSlotMachineExtractReq(self, pPacket) -> None:
    app = g_pApp

    req = pPacket.GetPacketData()

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    CNtlPacket packet(len(sTU_HLS_SLOT_MACHINE_EXTRACT_RES))
    res = packet.GetPacketData()
    res.wOpCode = TU_HLS_SLOT_MACHINE_EXTRACT_RES
    res.wResultCode = CHAT_SUCCESS
    res.wMachineIndex = req.wMachineIndex

    # holds sSLOT_MACHINE*/sHLS_SLOT_ITEM* pointers into g_pHlsSlotMachine's internal maps
    # for the whole extract sequence below; Init() (called on this same machine emptying
    # out or on a top prize win) deletes and rebuilds those maps, so a concurrent extract
    # on another IOCP worker thread must not be allowed to run while this one is still
    # dereferencing pointers obtained before its own Init() call
    CNtlLock lock(g_pHlsSlotMachine.GetMutex())

    pSlotMachine = g_pHlsSlotMachine.GetSlotMachine(req.wMachineIndex)
    if pSlotMachine:
        if pSlotMachine.pTbldat.byType == HLS_MACHINE_TYPE_WAGUWAGU or pSlotMachine.pTbldat.byType == HLS_MACHINE_TYPE_EVENT:
            byMachineType = pSlotMachine.pTbldat.byType
            dwPlayerCoin = (byMachineType == HLS_MACHINE_TYPE_WAGUWAGU) ? cPlayer.GetWaguMachineCoin() : cPlayer.GetEventMachineCoin()

            if req.byExtractCount <= DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS:
                if pSlotMachine.wCurrentCapsule >= req.byExtractCount:
                    if dwPlayerCoin >= DWORD(pSlotMachine.pTbldat.byCoin * req.byExtractCount):  #check if enough coins
                        list vecSlotItems
                        g_pHlsSlotMachine.GetSlotItems(pSlotMachine.pTbldat.tblidx, vecSlotItems)

                        if vecSlotItems.size() > 0:
                            bHasTop1 = False
                            top1ItemTblidx = INVALID_TBLIDX

                            CNtlPacket packet2(len(sTQ_HLS_SLOT_MACHINE_EXTRACT_REQ))
                            res2 = packet2.GetPacketData()
                            res2.wOpCode = TQ_HLS_SLOT_MACHINE_EXTRACT_REQ
                            res2.accountId = cPlayer.GetAccountID()
                            res2.charId = cPlayer.GetCharID()
                            res2.machineIndex = req.wMachineIndex
                            res2.byHlsMachineType = byMachineType
                            res2.waguPoint = 0
                            NTL_SAFE_WCSCPY(res2.wszWinnerName, cPlayer.GetCharName())

                            for i in range(0, req.byExtractCount):
                                cPlayer.IncreaseSlotMachineCount()

                                if vecSlotItems.size() > 0:
                                    # weighted pick: scan the pool rolling each item's stock-share
                                    # probability, keep the last hit of the pass; repeat until one hits
                                    pSlotItem = None
                                    while pSlotItem == None:
                                        for s in range(0, vecSlotItems.size()):
                                            if Dbo_CheckProbabilityF(vecSlotItems[s].fPercent * 100.):
                                                pSlotItem = vecSlotItems[s]

                                    res2.aItemTblidx[i] = pSlotItem.pHlsItem.tblidx
                                    res2.abyStackCount[i] = pSlotItem.pHlsItem.byStackCount
                                    res2.abySetCount[i] = 1
                                    res2.byRanking[i] = pSlotItem.byRank

                                    if byMachineType == HLS_MACHINE_TYPE_WAGUWAGU:
                                        res2.waguPoint += 1

                                    if pSlotItem.byRank == 1:  # congratulation.. Won top 10 item
                                        bHasTop1 = True
                                        top1ItemTblidx = pSlotItem.pHlsItem.itemTblidx

                                        g_pHlsSlotMachine.AddWinner(req.wMachineIndex, pSlotItem.pHlsItem.tblidx, cPlayer)

                                    res2.byExtractCount += 1

                                    g_pHlsSlotMachine.SetWaguItemCount(pSlotMachine.pTbldat.tblidx, 1, pSlotItem.pHlsItem.tblidx)
                                    vecSlotItems.clear()
                                    g_pHlsSlotMachine.GetSlotItems(pSlotMachine.pTbldat.tblidx, vecSlotItems)

                                    if bHasTop1:
                                        break

                            res2.wCoin = WORD(pSlotMachine.pTbldat.byCoin * res2.byExtractCount)

                            pSlotMachine.wCurrentCapsule -= res2.byExtractCount

                            if pSlotMachine.wCurrentCapsule == 0 or bHasTop1:
                                g_pHlsSlotMachine.Init()

                            packet2.SetPacketLen(len(sTQ_HLS_SLOT_MACHINE_EXTRACT_REQ))
                            app.SendTo(app.GetQueryServerSession(), packet2)

                            # server-wide notice when a wagu-wagu top prize is won
                            if bHasTop1 and byMachineType == HLS_MACHINE_TYPE_WAGUWAGU:
                                CNtlPacket packetBc(len(sTU_BROADCASTING_SYSTEM_NFY))
                                resBc = packetBc.GetPacketData()
                                resBc.wOpCode = TU_BROADCASTING_SYSTEM_NFY
                                resBc.byMsgType = DBO_BROADCASTING_MSG_TYPE_WAGUWAGU_1ST
                                NTL_SAFE_WCSCPY(resBc.sData.sWaguWagu1st.wszName, cPlayer.GetCharName())
                                resBc.sData.sWaguWagu1st.itemTblidx = top1ItemTblidx
                                packetBc.SetPacketLen(len(sTU_BROADCASTING_SYSTEM_NFY))
                                g_pPlayerManager.SendMsgToAll(packetBc)

                            return
                        else:
                            res.wResultCode = WAGUWAGUMACHINE_FAIL
                            print("[HlsSlotMachine] extract FAIL: machine %u type %u had capsules but GetSlotItems returned empty (all remaining items may have wCountLeft <= 0)\n", req.wMachineIndex, byMachineType)
                    else:
                        res.wResultCode = WAGUWAGUMACHINE_NOT_ENOUGH_COIN
                        print("[HlsSlotMachine] extract NOT_ENOUGH_COIN: machine %u type %u player has %u coin(s), needs %u (byCoin=%u * count=%u)\n", req.wMachineIndex, byMachineType, dwPlayerCoin, DWORD(pSlotMachine.pTbldat.byCoin * req.byExtractCount), pSlotMachine.pTbldat.byCoin, req.byExtractCount)
                else:
                    res.wResultCode = WAGUWAGUMACHINE_NOT_EXIST_QNTT
                    print("[HlsSlotMachine] extract NOT_EXIST_QNTT: machine %u type %u wCurrentCapsule=%u < byExtractCount=%u\n", req.wMachineIndex, byMachineType, pSlotMachine.wCurrentCapsule, req.byExtractCount)
            else:
                res.wResultCode = WAGUWAGUMACHINE_NOT_EXIST_QNTT
                print("[HlsSlotMachine] extract NOT_EXIST_QNTT: machine %u type %u byExtractCount=%u exceeds max %u\n", req.wMachineIndex, byMachineType, req.byExtractCount, DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS)
        else:
            res.wResultCode = WAGUWAGUMACHINE_NOT_EXIST_MACHINE
            print("[HlsSlotMachine] extract NOT_EXIST_MACHINE: machine %u has byType=%u (expected WAGUWAGU=%u or EVENT=%u)\n", req.wMachineIndex, pSlotMachine.pTbldat.byType, HLS_MACHINE_TYPE_WAGUWAGU, HLS_MACHINE_TYPE_EVENT)
    else:
        res.wResultCode = WAGUWAGUMACHINE_NOT_EXIST_MACHINE
        print("[HlsSlotMachine] extract NOT_EXIST_MACHINE: machine index %u not found in g_pHlsSlotMachine\n", req.wMachineIndex)
        g_pHlsSlotMachine.DebugDumpSlotMachines(req.wMachineIndex)

    res.wNewWaguWaguPoints = 0
    res.byReallyExtractCount = 0
    packet.SetPacketLen(len(sTU_HLS_SLOT_MACHINE_EXTRACT_RES))
    app.Send(GetHandle(), packet)


def RecvHlsSlotMachineWinnerInfoReq(self, pPacket) -> None:
    app = g_pApp

    if cPlayer == None or cPlayer.GetPcInitState() == False:
        return

    if cPlayer.GetReadyForCommunityServer() == False:
        return

    req = pPacket.GetPacketData()

    g_pHlsSlotMachine.GetWinnerInfo(req.wMachineIndex, cPlayer)
