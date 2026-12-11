# -*- coding: utf-8 -*-
"""
DboServer/Server/ChatServer/PlayerManager.py

Python module, lovingly hand-ported from `DboServer/Server/ChatServer/PlayerManager.cpp` (241 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ChatServer import *  # noqa: F403 (it is fine)
from NtlChat import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Init(self) -> None:
    pass  # TODO(snake): port the rest of this



#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def TickProcess(self, dwTickDiff) -> None:
    for it in range(m_map_Player.begin(), m_map_Player.end()):
        pPlayer = it.second
        if pPlayer and pPlayer.GetPcInitState():
            pPlayer.TickProcess(dwTickDiff)


#--------------------------------------------------------------------------------------//
#		CREATE/ADD PLAYER TO MAP
#--------------------------------------------------------------------------------------//
def CreatePlayer(self, AccID) -> "CPlayer":
    player = CPlayer
    m_map_Player.insert(std.make_pair(AccID, player))

    return player
#--------------------------------------------------------------------------------------//
#		REMOVE PLAYER FROM MAP
#--------------------------------------------------------------------------------------//
def RemovePlayer(self, AccID) -> None:
    it = m_map_Player.find(AccID)
    if it == m_map_Player.end():
        return  # prevent duplicated destrunction

    player = it.second
    m_map_Player.erase(AccID)

    player.Logout()
    SAFE_DELETE(player)

#--------------------------------------------------------------------------------------//
#		REMOVE ALL PLAYERS
#--------------------------------------------------------------------------------------//
def RemoveAllPlayers(self, channelId=INVALID_SERVERCHANNELID*/) -> None:
    it = m_map_Player.begin()

    while True:  # was: for(; it != m_map_Player.end();)  TODO(snake): figure out what this loop does
        player = it.second
        if player and (player.GetChannel() == channelId or channelId == INVALID_SERVERCHANNELID):
            if player.GetClientSession():
                if channelId != INVALID_SERVERCHANNELID:
                    player.Logout()

                player.GetClientSession().SetPlayer(None)
                player.GetClientSession().Disconnect(False)

            SAFE_DELETE(player)
            it = m_map_Player.erase(it)
        else:
            it += 1


#--------------------------------------------------------------------------------------//
#		find player
#--------------------------------------------------------------------------------------//
def Find(self, hClientSession) -> "CPlayer":
    for it in range(m_map_Player.begin(), m_map_Player.end()):
        player = it.second
        if player.GetClientSession():
            if player.GetClientSession().GetHandle() == hClientSession:
                return it.second

    return None
#--------------------------------------------------------------------------------------//
#		find player by object id
#--------------------------------------------------------------------------------------//
def FindPlayer(self, hPlayerID) -> "CPlayer":
    for it in range(m_map_Player.begin(), m_map_Player.end()):
        player = it.second
        if player.GetCharID() == hPlayerID:
            return it.second

    return None
#--------------------------------------------------------------------------------------//
#		find player by account id
#--------------------------------------------------------------------------------------//
def FindPlayerWithAccID(self, AccID) -> "CPlayer":
    it = m_map_Player.find(AccID)
    if m_map_Player.end() == it:
        return None

    return it.second
#--------------------------------------------------------------------------------------//
#		find player by character id
#--------------------------------------------------------------------------------------//
def FindPlayerWithCharID(self, CharID) -> "CPlayer":
    for it in range(m_map_Player.begin(), m_map_Player.end()):
        pcdata = it.second
        if pcdata:
            if pcdata.GetCharID() == CharID:
                return pcdata

    return None
#--------------------------------------------------------------------------------------//
#		find player by character name
#--------------------------------------------------------------------------------------//
def FindPlayerByName(self, wchName) -> "CPlayer":
    for it in range(m_map_Player.begin(), m_map_Player.end()):
        pcdata = it.second
        if pcdata:
            if _wcsicmp(pcdata.GetCharName(), wchName) == 0 and pcdata.GetClientSession():
                return pcdata

    return None


#--------------------------------------------------------------------------------------//
#		send packet to friends
#--------------------------------------------------------------------------------------//
def UserSendMsgToFriends(self, pPacket, CharId) -> None:
    for it in range(m_map_Player.begin(), m_map_Player.end()):
        player = it.second
        if player and player.GetPcInitState() and player.GetReadyForCommunityServer() and player.GetCharID() != CharId:
            friendinfo = player.GetFriendData(CharId)
            if friendinfo and friendinfo.bIsBlack == False:
                player.SendPacket(pPacket)
#--------------------------------------------------------------------------------------//
#		Send packet to everyone in chat server
#--------------------------------------------------------------------------------------//
def SendMsgToAll(self, pPacket, senderCharId=INVALID_CHARATACTERID*/, bCheckBlacklist=False*/) -> None:
    for it in range(m_map_Player.begin(), m_map_Player.end()):
        pPlayer = it.second
        if pPlayer:
            if bCheckBlacklist:
                if pPlayer.IsBlackListed(senderCharId) == False:
                    g_pApp.Send(pPlayer.GetClientSessionID(), pPacket)
            else:
                g_pApp.Send(pPlayer.GetClientSessionID(), pPacket)
#--------------------------------------------------------------------------------------//
#		send packet to all within range
#--------------------------------------------------------------------------------------//
def SendMsgToInRange(self, pPacket, pPlayer, fRange, channel, worldid, bCheckBlacklist=False*/) -> None:
    for it in range(m_map_Player.begin(), m_map_Player.end()):
        pTarget = it.second
        if pTarget:
            if pTarget.GetPcInitState() == True and pTarget.GetChannel() == channel and pTarget.GetWorldID() == worldid:
                if NtlGetDistance(pPlayer.GetLocation(), pTarget.GetLocation()) <= fRange:
                    if bCheckBlacklist:
                        if pTarget.IsBlackListed(pPlayer.GetCharID()) == False:
                            g_pApp.Send(pTarget.GetClientSessionID(), pPacket)
                    else:
                        g_pApp.Send(pTarget.GetClientSessionID(), pPacket)
