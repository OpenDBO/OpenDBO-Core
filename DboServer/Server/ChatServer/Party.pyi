# -*- coding: utf-8 -*-
"""
DboServer/Server/ChatServer/Party.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/ChatServer/Party.h` (89 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_PARTY_H__  (preprocessor? i barely know her)
__INC_DBOG_PARTY_H__ = True

from NtlParty import *  # noqa: F403 (it is fine)
from NtlSingleton import *  # noqa: F403 (it is fine)


CNtlPacket = object  # forward declaration (python: "what is a forward declaration")
CPlayer = object  # forward declaration (python: "what is a forward declaration")

class CParty:

    # public:  (we are all consenting adults here)

    def __init__(self, hPartyID, pLeader): ...
    def __del__(self): ...


    # private:  (we are all consenting adults here)

    self.m_hLeader: "CHARACTERID" = None
    self.m_hPartyID: "PARTYID" = None
    self.m_serverChannelId: "SERVERCHANNELID" = None
    list m_vecMember

    # public:  (we are all consenting adults here)

    def GetChannelID(self) -> "SERVERCHANNELID":
        return m_serverChannelId

    def AddMember(self, hMember) -> None: ...

    def RemoveMember(self, hMember) -> None: ...

    def ChangeLeader(self, hNewLeader) -> None: ...

    def Broadcast(self, pPacket, hException) -> None: ...

    def GetMemberCount(self) -> "BYTE":
        return m_vecMember.size()

    def FillMembersCharID(self, pCharID, rCount, charException) -> None: ...



# PARTY MANAGER
class CPartyManager(CNtlSingleton<CPartyManager>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    self.m_PartyHandler: "PARTYID" = None

    dict m_map_Party  #Each Channel can only create max 1000 parties. Channel 0 = 0-999, Channel 1 = 1000-1999, Channel 2 = 2000-2999... etc..


    # public:  (we are all consenting adults here)

    def CreateParty(self, partyId, hLeader) -> None: ...

    def GetParty(self, partyid) -> "CParty": ...

    def DisbandParty(self, partyId) -> None: ...

    def AddMember(self, partyId, hMember) -> None: ...

    def RemoveMember(self, partyId, hMember) -> None: ...

    def ChangePartyLeader(self, partyId, newLeaderCharId) -> None: ...

    def Broadcast(self, partyId, pPacket, hException=INVALID_CHARACTERID) -> None: ...


    # public:  (we are all consenting adults here)

    def RemoveAllParties(self, channelid) -> None: ...


GetPartyManager = lambda : CPartyManager.GetInstance()
g_pPartyManager = GetPartyManager()


# #endif
