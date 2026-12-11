# -*- coding: utf-8 -*-
"""
DboServer/Server/ChatServer/DojoManager.py

Python module, lovingly hand-ported from `DboServer/Server/ChatServer/DojoManager.cpp` (228 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from .........NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from ChatServer import *  # noqa: F403 (it is fine)
from DojoManager import *  # noqa: F403 (it is fine)
from NtlPacketTG import *  # noqa: F403 (it is fine)
from NtlPacketTU import *  # noqa: F403 (it is fine)
from NtlPacketTQ import *  # noqa: F403 (it is fine)
from GuildManager import *  # noqa: F403 (it is fine)



def __init__(self):
    Init()

def __del__(self):
    Destroy()



def Init(self) -> None:
    app = g_pApp

    CNtlPacket packet(len(sTQ_DOJO_DATA_REQ))
    res = packet.GetPacketData()
    res.wOpCode = TQ_DOJO_DATA_REQ
    packet.SetPacketLen(len(sTQ_DOJO_DATA_REQ))
    app.SendTo(app.GetQueryServerSession(), packet)

def Destroy(self) -> None:
    for P in :iterator it = m_map_Dojos.begin(); it != m_map_Dojos.end();:
        del it.second
        it = m_map_Dojos.erase(it)


def GetDojo(self, guildId) -> "CDojo":
    it = m_map_Dojos.find(guildId)
    if it != m_map_Dojos.end():
        return it.second

    return None

def GetDojoByDojoTblidx(self, dojoTblidx) -> "CDojo":
    for P in :iterator it = m_map_Dojos.begin(); it != m_map_Dojos.end(); it += 1:
        dojo = it.second
        if dojo.GetDojoData().dojoTblidx == dojoTblidx:
            return dojo

    return None


def CreateDojo(self, rData) -> "sDBO_DOJO_DATA":
    if CGuild* pGuild = g_pGuildManager.GetGuild(rData.guildId):
        dojo = CDojo(rData)
        dojo.SetGuild(pGuild)
        pGuild.SetDojo(dojo)
        m_map_Dojos.insert(std.make_pair(rData.guildId, dojo))

        return dojo.GetDojoData()

    return None

#--------------------------------------------------------------------------------------//
#		CREATE DOJO
#--------------------------------------------------------------------------------------//
def CreateDojo(self, charId, guildId, dojoTblidx) -> "sDBO_DOJO_DATA":
    if CGuild* pGuild = g_pGuildManager.GetGuild(guildId):
        dojodata: "sDBO_DOJO_DATA" = None
        dojodata.guildId = guildId
        dojodata.dojoTblidx = dojoTblidx
        dojodata.byLevel = 1
        NTL_SAFE_WCSCPY(dojodata.wszName, pGuild.GetInfo().wszName)

        dojo = CDojo(dojodata)
        dojo.SetGuild(pGuild)
        pGuild.SetDojo(dojo)
        m_map_Dojos.insert(std.make_pair(dojodata.guildId, dojo))

        #send to client
        CNtlPacket packet2(len(sTU_DOJO_BRIEF_NFY))
        res2 = packet2.GetPacketData()
        res2.wOpCode = TU_DOJO_BRIEF_NFY
        res2.sDojoData.byLevel = 1
        res2.sDojoData.dojoTblidx = dojoTblidx
        res2.sDojoData.guildId = dojodata.guildId
        memcpy(res2.sDojoData.sMark, pGuild.GetInfo().sMark, len(sDBO_GUILD_MARK))
        packet2.SetPacketLen(len(sTU_DOJO_BRIEF_NFY))
        g_pPlayerManager.SendMsgToAll(packet2)

        #send dojo created nfy to all channels
        CNtlPacket gPacket2(len(sTG_DOJO_CREATED_NFY))
        gRes2 = gPacket2.GetPacketData()
        gRes2.wOpCode = TG_DOJO_CREATED_NFY
        memcpy(gRes2.sDojoData, dojodata, len(sDBO_DOJO_DATA))
        gPacket2.SetPacketLen(len(sTG_DOJO_CREATED_NFY))
        g_pServerInfoManager.Broadcast(gPacket2)


        return dojo.GetDojoData()

    return None

#--------------------------------------------------------------------------------------//
#		DESTROY DOJO
#--------------------------------------------------------------------------------------//
def DestroyDojo(self, guildId, dojoTblidx) -> None:
    dojo = GetDojo(guildId)
    if dojo:
        #send to client
        CNtlPacket packet(len(sTU_DOJO_DESTROYED_NFY))
        res = packet.GetPacketData()
        res.wOpCode = TU_DOJO_DESTROYED_NFY
        res.dojoTblidx = dojoTblidx
        packet.SetPacketLen(len(sTU_DOJO_DESTROYED_NFY))
        g_pPlayerManager.SendMsgToAll(packet)

        #send dojo destroyed nfy to all channels
        CNtlPacket gPacket2(len(sTG_DOJO_DESTROYED_NFY))
        gRes2 = gPacket2.GetPacketData()
        gRes2.wOpCode = TG_DOJO_DESTROYED_NFY
        gRes2.guildId = guildId
        gPacket2.SetPacketLen(len(sTG_DOJO_DESTROYED_NFY))
        g_pServerInfoManager.Broadcast(gPacket2)

        m_map_Dojos.erase(guildId)
        del dojo

    if CGuild* pGuild = g_pGuildManager.GetGuild(guildId):
        pGuild.SetDojo(None)

#--------------------------------------------------------------------------------------//
#		SEND DOJO NPC INFO
#--------------------------------------------------------------------------------------//
def SendDojoInfo(self, dojoTblidx, pNpcInfo, rwResultcode) -> None:
    pDojo = GetDojoByDojoTblidx(dojoTblidx)

    if pDojo == None:
        rwResultcode = GAME_GUILD_DOJO_NOT_FOUND
        return

    if pDojo.GetGuild() == None:  #does the dojo belong to anyone?
        rwResultcode = GAME_GUILD_DOJO_NOT_FOUND
        return

    data = pDojo.GetDojoData()
    info = pDojo.GetGuild().GetInfo()

    pNpcInfo.byLevel = data.byLevel
    pNpcInfo.byPeaceStatus = data.byPeaceStatus
    pNpcInfo.dojoTblidx = dojoTblidx
    pNpcInfo.dwGuildReputation = info.dwGuildReputation
    pNpcInfo.dwMaxGuildPointEver = info.dwMaxGuildPointEver
    NTL_SAFE_WCSCPY(pNpcInfo.wchLeaderName, data.wchLeaderName)
    NTL_SAFE_WCSCPY(pNpcInfo.wchNotice, data.wchNotice)

    # the leader name is cleared when the dojo changes owner, show the guild master instead
    if pNpcInfo.wchLeaderName[0] == NTL_W('\0'):
        if sDBO_GUILD_MEMBER_INFO* pOwnerLeader = pDojo.GetGuild().GetMemberInfo(info.guildMaster):
            NTL_SAFE_WCSCPY(pNpcInfo.wchLeaderName, pOwnerLeader.wszMemberName)

    dojoChallenger = g_pGuildManager.GetGuild(data.challengeGuildId)
    if dojoChallenger:
        pGuildLeader = dojoChallenger.GetMemberInfo(dojoChallenger.GetInfo().guildMaster)
        if pGuildLeader:
            NTL_SAFE_WCSCPY(pNpcInfo.wszChallengeLeaderName, dojoChallenger.GetMemberInfo(dojoChallenger.GetInfo().guildMaster).wszMemberName)

        NTL_SAFE_WCSCPY(pNpcInfo.wszChallengeName, dojoChallenger.GetInfo().wszName)

    NTL_SAFE_WCSCPY(pNpcInfo.wszName, data.wszName)
    NTL_SAFE_WCSCPY(pNpcInfo.wszSeedCharName, data.wszSeedCharName)

def SendDojoData(self, hSession) -> None:
    for P in :iterator it = m_map_Dojos.begin(); it != m_map_Dojos.end(); it += 1:
        pDojo = it.second
            CNtlPacket packet(len(sTG_DOJO_CREATED_NFY))
            res = packet.GetPacketData()
            res.wOpCode = TG_DOJO_CREATED_NFY
            memcpy(res.sDojoData, pDojo.GetDojoData(), len(sDBO_DOJO_DATA))
            packet.SetPacketLen(len(sTG_DOJO_CREATED_NFY))
            g_pApp.Send(hSession, packet)
