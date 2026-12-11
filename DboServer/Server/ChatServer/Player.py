# -*- coding: utf-8 -*-
"""
DboServer/Server/ChatServer/Player.py

Python module, lovingly hand-ported from `DboServer/Server/ChatServer/Player.cpp` (551 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from .........NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from PlayerManager import *  # noqa: F403 (it is fine)
from ChatServer import *  # noqa: F403 (it is fine)
from Party import *  # noqa: F403 (it is fine)
from NtlPacketTU import *  # noqa: F403 (it is fine)
from GuildManager import *  # noqa: F403 (it is fine)
from DojoManager import *  # noqa: F403 (it is fine)
from DojoWar import *  # noqa: F403 (it is fine)
from Utils import *  # noqa: F403 (it is fine)
from NtlPacketTQ import *  # noqa: F403 (it is fine)
from NtlAdmin import *  # noqa: F403 (it is fine)
from NtlStringW import *  # noqa: F403 (it is fine)


#--------------------------------------------------------------------------------------//
#		CONSTRUCTOR
#--------------------------------------------------------------------------------------//
def __init__(self):
    m_bReadyForCommunityServer = False
    m_bCanLoadFromDB = True

    m_hClientSessionID = INVALID_HSESSION
    m_pClientSession = None
    m_bInitialized = True

    m_AccountID = INVALID_ACCOUNTID
    m_CharID = INVALID_CHARACTERID
    m_hHandle = INVALID_HOBJECT
    m_byRace = INVALID_BYTE
    m_byClass = INVALID_BYTE
    m_byLevel = INVALID_BYTE
    m_dwReputation = INVALID_DWORD
    m_WorldID = INVALID_WORLDID
    .ZeroMemory(m_awchCharName, NTL_MAX_SIZE_CHAR_NAME + 1)
    m_dwPunishBitFlag = INVALID_DWORD
    m_mapNameTblidx = INVALID_TBLIDX
    m_byChannel = INVALID_SERVERCHANNELID
    m_vCurrentPos.Reset()

    m_dwWaguMachineCoins = 0
    m_dwEventMachineCoins = 0
    m_dwWaguWaguPoints = 0

    m_map_Friends.clear()

    SetGuild(None)
    m_GuildInvitedByID = INVALID_CHARACTERID

    m_PartyID = INVALID_PARTYID

    m_dwMuteDurationInMilliseconds = 0

    m_dwGlobalChatLock = 0
    .ZeroMemory(m_wLastMsg, 0)
    m_nMsgSpamCount = 0
    m_dwMsgSpamCountResetTick = 30 * 60 * 1000  # 30 minutes


#--------------------------------------------------------------------------------------//
#		DESTRUCTOR
#--------------------------------------------------------------------------------------//
def __del__(self):
    m_bInitialized = False

    for d in :map<CHARACTERID, sFRIEND_FULL_INFO*>.iterator it = m_map_Friends.begin(); it != m_map_Friends.end(); it += 1:
        sFriend = it.second
        SAFE_DELETE(sFriend)

    m_map_Friends.clear()


#--------------------------------------------------------------------------------------//
#		LOAD FROM DATABASE <ASYNC>
#--------------------------------------------------------------------------------------//
def LoadFromDB(self) -> None:
    #printf("m_bCanLoadFromDB %i, GetCharID() %u\n", m_bCanLoadFromDB, GetCharID());

    if m_bCanLoadFromDB:
        m_bCanLoadFromDB = False

        pCallBack = SQLClassCallbackP0<CPlayer>(self, CPlayer.LoadFromDBProc)
        q = AsyncQuery(pCallBack)
        q.AddQuery("SELECT * FROM friendlist WHERE char_id=%u LIMIT 200", GetCharID())  # LIMIT NTL_MAX_COUNT_FRIEND + NTL_MAX_COUNT_FRIEND
        GetCharDB.QueueAsyncQuery(q)

        pCallBack2 = SQLClassCallbackP0<CPlayer>(self, CPlayer.LoadFromLogDBProc)
        q2 = AsyncQuery(pCallBack2)
        q2.AddQuery("SELECT mute_until FROM mute_log WHERE char_id=%u", GetCharID())
        GetLogDB.QueueAsyncQuery(q2)

#--------------------------------------------------------------------------------------//
#		LOAD FROM DATABASE <RESULT>
#--------------------------------------------------------------------------------------//
def LoadFromDBProc(self, results) -> None:
    i = 0

    if g_pPlayerManager.FindPlayerWithCharID(GetCharID()) == None:
        ERR_LOG(LOG_USER, "Player %u not found in player map", GetCharID())
        return

    if GetClientSession() == None or GetClientSessionID() == INVALID_HSESSION:
        ERR_LOG(LOG_USER, "Player %u has no session", GetCharID())
        return


    #GUILD
    if GetGuildID() > 0:
        SetGuild(g_pGuildManager.GetGuild(GetGuildID()))

        if GetGuild():
            GetGuild().SetMember(True, self)
    else:
        SetGuild(None)

    #friend & blacklist info
    result = results[0].result
    if result:
        i = 0
        totalcount = result.GetRowCount()
        #	ERR_LOG(LOG_SYSTEM, "Load friends from user %u COUNT %i \n", GetCharID(), totalcount);
        if totalcount > 0:
            CNtlPacket packet(len(sTU_FRIEND_LIST_INFO))
            res = packet.GetPacketData()
            res.wOpCode = TU_FRIEND_LIST_INFO
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                f = result.Fetch()

                res.asInfo[i].charID = f[1].GetUInt32()
                NTL_SAFE_WCSCPY(res.asInfo[i].wchName, s2ws(f[2].GetString()).c_str())
                res.asInfo[i].bIsBlack = f[3].GetBool()

                self.AddFriend(res.asInfo[i += 1])

                if i == NTL_MAX_COUNT_FRIEND_PACKET or i == totalcount:
                    res.byCount = i
                    packet.SetPacketLen(len(sTU_FRIEND_LIST_INFO))
                    g_pApp.Send(GetClientSessionID(), packet)

                    totalcount -= i

                    i = 0
                    memset(res.asInfo, 0, len(res.asInfo))  #set it to NULL
            if not (result.NextRow()): break  # end of do-while

            #send friends info to me
            ReceiveFriendInfo()

    #send my info to friends (This is send, even if player does not have any friends.. Maybe other have player as friend)
    CNtlPacket pFriendInfo2(len(sTU_FRIEND_INFO))
    rFriendInfo2 = pFriendInfo2.GetPacketData()
    rFriendInfo2.wOpCode = TU_FRIEND_INFO
    rFriendInfo2.bIsFirst = False  #false = show that I have logged in
    rFriendInfo2.sInfo.byChannel = GetChannel()
    rFriendInfo2.sInfo.byClass = GetClass()
    rFriendInfo2.sInfo.byLevel = GetLevel()
    rFriendInfo2.sInfo.charID = GetCharID()
    rFriendInfo2.sInfo.hHandle = GetID()
    rFriendInfo2.sInfo.mapNameTblidx = GetMapNameTblidx()
    pFriendInfo2.SetPacketLen(len(sTU_FRIEND_INFO))
    g_pPlayerManager.UserSendMsgToFriends(pFriendInfo2, GetCharID())

    if GetGuildID() != 0:
        pDojo = g_pDojoWarManager.GetDojo(GetGuildID())
        if pDojo:
            pDojo.SendDojoState(GetClientSessionID())
            pDojo.SendTeleportProposal(self)  # late comers can still join the battle
        else:
            g_pDojoWarManager.SendDojoWarState(GetClientSessionID())


#--------------------------------------------------------------------------------------//
#		LOAD FROM LOG DATABASE <RESULT>
#--------------------------------------------------------------------------------------//
def LoadFromLogDBProc(self, results) -> None:
    if g_pPlayerManager.FindPlayerWithCharID(GetCharID()) == None:
        ERR_LOG(LOG_USER, "Player %u not found in player map", GetCharID())
        return

    if results[0].result:
        f = results[0].result.Fetch()

        m_dwMuteDurationInMilliseconds = f[0].GetDWORD()



def TickProcess(self, dwTickDiff) -> None:
    if m_dwMuteDurationInMilliseconds > 0:
        m_dwMuteDurationInMilliseconds = UnsignedSafeDecrease<DWORD>(m_dwMuteDurationInMilliseconds, dwTickDiff)

        if m_dwMuteDurationInMilliseconds == 0:
            Unmute()

    m_dwGlobalChatLock = UnsignedSafeDecrease<DWORD>(m_dwGlobalChatLock, dwTickDiff)

    if m_dwMsgSpamCountResetTick > 0:
        m_dwMsgSpamCountResetTick = UnsignedSafeDecrease<DWORD>(m_dwMsgSpamCountResetTick, dwTickDiff)

        if m_dwMsgSpamCountResetTick == 0:
            m_nMsgSpamCount = 0
            m_dwMsgSpamCountResetTick = 30 * 60 * 1000  # 30 minutes

#--------------------------------------------------------------------------------------//
#		LOGOUT FROM CHAT SERVER
#--------------------------------------------------------------------------------------//
def Logout(self, bForce=False*/) -> None:
    app = g_pApp

    UpdateFriendInfo(eFRIEND_CHANGE_TYPE_OFFLINE, 1)  #send to friend that player logged out

    #remove player from party
    if GetPartyID() != INVALID_PARTYID:
        g_pPartyManager.RemoveMember(GetPartyID(), GetCharID())

    if m_dwMuteDurationInMilliseconds > 0:
        GetLogDB.Execute("UPDATE mute_log SET mute_until=%u WHERE char_id=%u", m_dwMuteDurationInMilliseconds, GetCharID())

    #notify guild that player logged out
    if GetGuildID() > 0 and GetGuild():
        #check if inside dojo
        if GetChannel() == DOJO_CHANNEL_INDEX:
            #decrease dojo player counter
            pDojo = g_pDojoWarManager.GetDojo(GetGuildID())
            if pDojo:
                pDojo.UpdatePlayerCount(GetGuildID(), GetCharID(), False)

        GetGuild().SetMember(False, self)
        SetGuild(None)

    SetClientSession(None)
    SetClientSessionID(INVALID_HSESSION)


#--------------------------------------------------------------------------------------//
#		SET CHAR NAME
#--------------------------------------------------------------------------------------//
def SetCharName(self, awchName) -> None:
    wcscpy_s(m_awchCharName, NTL_MAX_SIZE_CHAR_NAME + 1, awchName)


def SendPacket(self, pPacket) -> None:
    if GetClientSession():
        g_pApp.Send(GetClientSessionID(), pPacket)


def Unmute(self) -> None:
    app = g_pApp

    CNtlPacket packet(len(sTQ_MUTE_PLAYER_NFY))
    res = packet.GetPacketData()
    res.wOpCode = TQ_MUTE_PLAYER_NFY
    res.dwDurationInMinute = 0
    res.charId = GetCharID()
    packet.SetPacketLen(len(sTQ_MUTE_PLAYER_NFY))
    app.SendTo(app.GetQueryServerSession(), packet)

def IsMuted(self) -> "bool":
    if m_dwMuteDurationInMilliseconds > 0:
        wString: "CNtlStringW" = None

        CNtlPacket packet(len(sTU_SYSTEM_DISPLAY_TEXT))
        res = packet.GetPacketData()
        res.wOpCode = TU_SYSTEM_DISPLAY_TEXT
        res.byDisplayType = SERVER_TEXT_SYSTEM
        res.wMessageLengthInUnicode = wString.Format(NTL_W("You have been muted :) Mute ends in %f minutes"), m_dwMuteDurationInMilliseconds / 60. / 1000.)
        NTL_SAFE_WCSCPY(res.wszMessage, wString.c_str())
        packet.SetPacketLen(len(sTU_SYSTEM_DISPLAY_TEXT))
        g_pApp.Send(GetClientSessionID(), packet)

        return True

    return False

def SpamCheck(self, wMsg) -> "bool":
    if m_dwGlobalChatLock > 0:
        return False

    if wcscmp(m_wLastMsg, wMsg) == 0:
        m_dwGlobalChatLock = DWORD(m_nMsgSpamCount += 1 * 2000)
    else:
        NTL_SAFE_WCSCPY(m_wLastMsg, wMsg)

    return True


#--------------------------------------------------------------------------------------//
#		ADD FRIEND INFO
#--------------------------------------------------------------------------------------//
def AddFriend(self, friendinfo) -> None:
    newfriend = sFRIEND_FULL_INFO(friendinfo)

    m_map_Friends.insert(std.make_pair(friendinfo.charID, newfriend))

#--------------------------------------------------------------------------------------//
#		DEL FRIEND INFO
#--------------------------------------------------------------------------------------//
def DelFriend(self, CharID) -> None:
    dict.iterator it = m_map_Friends.find(CharID)
    if m_map_Friends.end() != it:
        pFriend = it.second
        SAFE_DELETE(pFriend)

        m_map_Friends.erase(it)

#--------------------------------------------------------------------------------------//
#		SET BLACKLIST
#--------------------------------------------------------------------------------------//
def UpdateBlackFriend(self, CharID) -> None:
    dict.iterator it = m_map_Friends.find(CharID)
    if it != m_map_Friends.end():
        friendinfo = it.second
        if friendinfo:
            if friendinfo.charID == CharID:
                friendinfo.bIsBlack = True

#--------------------------------------------------------------------------------------//
#		GET FRIEND INFO BY CHAR ID
#--------------------------------------------------------------------------------------//
def GetFriendData(self, CharID) -> "sFRIEND_FULL_INFO":
    dict.iterator it = m_map_Friends.find(CharID)

    if m_map_Friends.end() == it:
        return None

    return it.second

#--------------------------------------------------------------------------------------//
#		GET FRIEND INFO BY CHAR NAME
#--------------------------------------------------------------------------------------//
def GetFriendData(self, awchCharName) -> "sFRIEND_FULL_INFO":
    for d in :map<CHARACTERID, sFRIEND_FULL_INFO*>.iterator it = m_map_Friends.begin(); it != m_map_Friends.end(); it += 1:
        info = it.second
        if info:
            if _wcsicmp(info.wchName, awchCharName) == 0:
                return info

    return None


#--------------------------------------------------------------------------------------//
#		UPDATE FRIEND INFO
#--------------------------------------------------------------------------------------//
def UpdateFriendInfo(self, byChangeType, dwChangeVlaue) -> None:
    CNtlPacket packet(len(sTU_FRIEND_INFO_CHANGE))
    res = packet.GetPacketData()
    res.wOpCode = TU_FRIEND_INFO_CHANGE
    res.targetID = GetCharID()
    res.byChangeType = byChangeType
    res.dwChangeValue = dwChangeVlaue
    packet.SetPacketLen(len(sTU_FRIEND_INFO_CHANGE))
    g_pPlayerManager.UserSendMsgToFriends(packet, GetCharID())


#--------------------------------------------------------------------------------------//
#		SEND INFO FROM FRIENDS TO ME (USED AT LOGIN)
#--------------------------------------------------------------------------------------//
def ReceiveFriendInfo(self) -> None:
    for d in :map<CHARACTERID, sFRIEND_FULL_INFO*>.iterator it = m_map_Friends.begin(); it != m_map_Friends.end(); it += 1:
        friendinfo = it.second
        if friendinfo:
            if friendinfo.bIsBlack:
                continue

            target = g_pPlayerManager.FindPlayerWithCharID(friendinfo.charID)
            if target and target.GetReadyForCommunityServer():
                CNtlPacket pFriendInfo2(len(sTU_FRIEND_INFO))
                rFriendInfo2 = pFriendInfo2.GetPacketData()
                rFriendInfo2.wOpCode = TU_FRIEND_INFO
                rFriendInfo2.bIsFirst = True
                rFriendInfo2.sInfo.byChannel = target.GetChannel()
                rFriendInfo2.sInfo.byClass = target.GetClass()
                rFriendInfo2.sInfo.byLevel = target.GetLevel()
                rFriendInfo2.sInfo.charID = friendinfo.charID
                rFriendInfo2.sInfo.hHandle = target.GetID()
                rFriendInfo2.sInfo.mapNameTblidx = target.GetMapNameTblidx()
                pFriendInfo2.SetPacketLen(len(sTU_FRIEND_INFO))
                g_pApp.Send(GetClientSessionID(), pFriendInfo2)

def GetFriendsCount(self) -> "int":
    nCount = 0

    for d in :map<CHARACTERID, sFRIEND_FULL_INFO*>.iterator it = m_map_Friends.begin(); it != m_map_Friends.end(); it += 1:
        friendinfo = it.second
        if friendinfo:
            if friendinfo.bIsBlack == False:
                nCount += 1
    #printf("nCount %u \n", nCount);
    return nCount

def GetBlacklistCount(self) -> "int":
    nCount = 0

    for d in :map<CHARACTERID, sFRIEND_FULL_INFO*>.iterator it = m_map_Friends.begin(); it != m_map_Friends.end(); it += 1:
        friendinfo = it.second
        if friendinfo:
            if friendinfo.bIsBlack == True:
                nCount += 1

    return nCount

def IsBlackListed(self, charId) -> "bool":
    dict.iterator it = m_map_Friends.find(charId)
    if it != m_map_Friends.end():
        friendinfo = it.second
        if friendinfo:
            if friendinfo.charID == charId and friendinfo.bIsBlack:
                return True

    return False


#--------------------------------------------------------------------------------------//
#		SET GUILD
#--------------------------------------------------------------------------------------//
def SetGuild(self, _guild) -> None:
    if _guild:
        m_pGuild = _guild
        m_GuildID = _guild.GetInfo().guildId
    else:
        SetGuildID(0)
        m_pGuild = None
