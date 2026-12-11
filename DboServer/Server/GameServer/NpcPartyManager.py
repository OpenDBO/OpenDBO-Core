# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/NpcPartyManager.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/NpcPartyManager.cpp` (174 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from Npc import *  # noqa: F403 (it is fine)


def __init__(self):
    self.Init()

def __del__(self):
    Destroy()



def Destroy(self) -> None:
    for d in :vector<CNpcParty*>.iterator it = m_vecNpcPartyPtr.begin(); it != m_vecNpcPartyPtr.end(); it += 1:
        del *it

    m_vecNpcPartyPtr.clear()
    m_lstNpcPartyPtrPool.clear()


def Init(self) -> None:
    m_vecNpcPartyPtr.reserve(256)


def TickProcess(self, dwTickDiff, fMultiple) -> None:
    pass  # TODO(snake): port the rest of this


def FindParty(self, partyId) -> "CNpcParty":
    dict.iterator it = m_mapNpcPartyId.find(partyId)
    if it == m_mapNpcPartyId.end():
        return None

    if m_vecNpcPartyPtr.size() > it.second:
        return m_vecNpcPartyPtr[it.second]
    else:
        ERR_LOG(LOG_SYSTEM, "m_vecNpcPartyPtr.size() %u <= it->second %u", m_vecNpcPartyPtr.size(), it.second)

    return None


def FindParty(self, partyId, partyPtr) -> "CNpcParty":
    if m_vecNpcPartyPtr.size() > partyPtr:
        pParty = m_vecNpcPartyPtr[partyPtr]
        if pParty and pParty.GetPartyId() == partyId:
            return pParty

    return None


def CreateParty(self, partyId) -> "CNpcParty":
    partyPtr = INVALID_NPCPARTY_PTR

    if m_lstNpcPartyPtrPool.size() > 0:
        partyPtr = m_lstNpcPartyPtrPool.front()
        m_lstNpcPartyPtrPool.pop_front()

        if m_vecNpcPartyPtr.size() <= partyPtr:
            ERR_LOG(LOG_SYSTEM, "m_vecNpcPartyPtr.size() %u <= partyPtr[%u]", m_vecNpcPartyPtr.size(), partyPtr)
            return None

        if m_vecNpcPartyPtr[partyPtr]:
            ERR_LOG(LOG_SYSTEM, "m_vecNpcPartyPtr[partyPtr] != NULL %u", partyPtr)
            return None
    else:
        partyPtr = m_vecNpcPartyPtr.size()
        m_vecNpcPartyPtr.push_back(None)

    pParty = CNpcParty

    if pParty.Create(partyId, partyPtr):
        m_mapNpcPartyId.insert(dict.value_type(partyId, partyPtr))
        m_vecNpcPartyPtr[partyPtr] = pParty
    else:
        m_lstNpcPartyPtrPool.push_back(partyPtr)
        SAFE_DELETE(pParty)

    return pParty


def DestroyParty(self, pParty) -> None:
    if pParty:
        m_mapNpcPartyId.erase(pParty.GetPartyId())
        m_lstNpcPartyPtrPool.push_back(pParty.GetPartyPtr())
        if m_vecNpcPartyPtr.size() > pParty.GetPartyPtr():
            m_vecNpcPartyPtr[pParty.GetPartyPtr()] = None
        else:
            ERR_LOG(LOG_SYSTEM, "m_vecNpcPartyPtr.size() <= pParty->GetPartyPtr()")

        SAFE_DELETE(pParty)


def JoinParty(self, pBot, partyId, bLeader) -> "bool":
    pParty = FindParty(partyId)
    if not pParty:
        pParty = CreateParty(partyId)

    if pParty:
        if pParty.AddMember(pBot, bLeader):
            pBot.SetPartyPtr(pParty.GetPartyPtr())
            return True

    return False


def LeaveParty(self, pBot) -> None:
    if pBot:
        pParty = FindParty(pBot.GetPartyID(), pBot.GetPartyPtr())
        if pParty:
            pParty.DeleteHelpList(pBot.GetID())
            pParty.RemoveMemberWithHandle(pBot.GetID())

            if pParty.IsEmpty():
                DestroyParty(pParty)

            pBot.SetPartyPtr(INVALID_NPCPARTY_PTR)
        else:
            ERR_LOG(LOG_SYSTEM, "can not find npc party. tblidx[%u] partyid[%u] partyptr[%u]", pBot.GetTblidx(), pBot.GetPartyID(), pBot.GetPartyPtr())
    else:
        ERR_LOG(LOG_SYSTEM, "NULL == pBot")
