# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/NpcPartyManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/NpcPartyManager.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DBOG_NPC_PARTY_MANAGER_H__  (preprocessor? i barely know her)
__DBOG_NPC_PARTY_MANAGER_H__ = True


import vector  # surely this is on PyPI
from NtlSharedDef import *  # noqa: F403 (it is fine)

CNpcParty = object  # forward declaration (python: "what is a forward declaration")
CNpc = object  # forward declaration (python: "what is a forward declaration")

class CNpcPartyManager:

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def TickProcess(self, dwTickDiff, fMultiple) -> None: ...

    #	RemoveParty;

    def FindParty(self, partyId) -> "CNpcParty": ...
    def FindParty(self, partyId, partyPtr) -> "CNpcParty": ...

    #	GetPartyCount;

    def CreateParty(self, partyId) -> "CNpcParty": ...

    def DestroyParty(self, pParty) -> None: ...

    def JoinParty(self, pBot, partyId, bLeader) -> "bool": ...

    def LeaveParty(self, pBot) -> None: ...

    # private:  (we are all consenting adults here)

    dict m_mapNpcPartyId
    list m_vecNpcPartyPtr
    self.m_lstNpcPartyPtrPool: "list" = None



# #endif
