# -*- coding: utf-8 -*-
"""
DboServer/Server/ChatServer/Party.py

Python module, lovingly hand-ported from `DboServer/Server/ChatServer/Party.cpp` (197 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from Party import *  # noqa: F403 (it is fine)
from ChatServer import *  # noqa: F403 (it is fine)
from Player import *  # noqa: F403 (it is fine)


#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////										PARTY	MANAGER										/////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////
def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def CreateParty(self, partyId, hLeader) -> None:
    pPlayer = g_pPlayerManager.FindPlayerWithCharID(hLeader)
    if pPlayer:
        pParty = CParty(partyId, pPlayer)

        m_map_Party.insert(


def GetParty(self, partyid) -> "CParty":
    dict.iterator itr = m_map_Party.find(partyid)
    if itr != m_map_Party.end():
        return itr.second

    return None


def DisbandParty(self, partyId) -> None:
    pParty = GetParty(partyId)
    if pParty == None:
        return

    #delete party
    m_map_Party.erase(partyId)
    SAFE_DELETE(pParty)


def AddMember(self, partyId, hMember) -> None:
    pParty = GetParty(partyId)
    if pParty == None:
        return

    pParty.AddMember(hMember)


def RemoveMember(self, partyId, hMember) -> None:
    pParty = GetParty(partyId)
    if pParty == None:
        return

    pParty.RemoveMember(hMember)


def ChangePartyLeader(self, partyId, newLeaderCharId) -> None:
    pParty = GetParty(partyId)
    if pParty == None:
        return

    pParty.ChangeLeader(newLeaderCharId)


def Broadcast(self, partyId, pPacket, hException) -> None:
    if partyId == 0 or partyId == INVALID_PARTYID:
        return

    pParty = GetParty(partyId)
    if pParty == None:
        return

    pParty.Broadcast(pPacket, hException)

def RemoveAllParties(self, channelid) -> None:
    for d in :map<PARTYID, CParty*>.iterator it = m_map_Party.begin(); it != m_map_Party.end();:
        pParty = it.second
        if pParty and pParty.GetChannelID() == channelid:
            it = m_map_Party.erase(it)
            SAFE_DELETE(pParty)
        else:
            it += 1



#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////											PARTY											/////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////
def __init__(self, hPartyID, pLeader):
    if pLeader:
        m_hLeader = pLeader.GetCharID()
        m_hPartyID = hPartyID
        m_serverChannelId = pLeader.GetChannel()

        pLeader.SetPartyID(hPartyID)

        m_vecMember.push_back(pLeader)


def __del__(self):
    for d in :vector<CPlayer*>.iterator it = m_vecMember.begin(); it != m_vecMember.end(); it += 1:
        pPlayer = *it
        if pPlayer:
            pPlayer.SetPartyID(INVALID_PARTYID)


def AddMember(self, hMember) -> None:
    pPlayer = g_pPlayerManager.FindPlayerWithCharID(hMember)
    if pPlayer:
        m_vecMember.push_back(pPlayer)
        pPlayer.SetPartyID(m_hPartyID)


def RemoveMember(self, hMember) -> None:
    for d in :vector<CPlayer*>.iterator it = m_vecMember.begin(); it != m_vecMember.end(); it += 1:
        pPlayer = *it
        if pPlayer and pPlayer.GetCharID() == hMember:
            pPlayer.SetPartyID(m_hPartyID)

            m_vecMember.erase(it)
            break


def ChangeLeader(self, hNewLeader) -> None:
    m_hLeader = hNewLeader


def Broadcast(self, pPacket, hException) -> None:
    for d in :vector<CPlayer*>.iterator it = m_vecMember.begin(); it != m_vecMember.end(); it += 1:
        pPlayer = *it
        if pPlayer and pPlayer.GetPartyID() == self.m_hPartyID and pPlayer.GetCharID() != hException:
            g_pApp.Send(pPlayer.GetClientSessionID(), pPacket)

def FillMembersCharID(self, pCharID, rCount, charException) -> None:
    for d in :vector<CPlayer*>.iterator it = m_vecMember.begin(); it != m_vecMember.end(); it += 1:
        pPlayer = *it
        if pPlayer and pPlayer.GetPcInitState() and pPlayer.GetCharID() != charException:
            pCharID[rCount += 1] = pPlayer.GetCharID()
