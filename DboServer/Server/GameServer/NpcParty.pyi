# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/NpcParty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/NpcParty.h` (76 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_NPC_PARTY_H__  (preprocessor? i barely know her)
__INC_DBOG_NPC_PARTY_H__ = True

from PartyPublicSight import *  # noqa: F403 (it is fine)

CNpc = object  # forward declaration (python: "what is a forward declaration")

class CNpcParty:

    # public:  (we are all consenting adults here)

    @dataclass  # was a struct
    class sMEMBER_INFO:
        self.handle: "HOBJECT" = None
        self.bLeader: "bool" = None

    MEMBER_MAP = dict
    MEMBER_VAL = MEMBER_MAP.value_type

    SHARETARGET_MAP = dict

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, partyId, partyPtr) -> "bool": ...

    def GetPartyId(self) -> "PARTYID":
        return m_partyId
    def GetPartyPtr(self) -> "NPC_PARTYPTR":
        return m_partyPtr

    def GetMemberCount(self) -> "size_t":
        return m_mapMember.size()

    def Begin(self) -> "MEMBER_MAP.iterator":
        return m_mapMember.begin()
    def End(self) -> "MEMBER_MAP.iterator":
        return m_mapMember.end()

    def AddMember(self, pBot, bLeader) -> "bool": ...

    def RemoveMemberWithHandle(self, hMember) -> None: ...

    def IsEmpty(self) -> "bool":
        return m_mapMember.size() == 0

    def GetLeaderHandle(self) -> "HOBJECT":
        return m_hLeader

    def GetLeader(self) -> "CNpc": ...

    def GetMember_LowLP(self) -> "CNpc": ...

    def IsOutOfNest(self) -> "bool": ...

    def AddHelpList(self, hCallObj, hTarget, dwAggroPoint) -> None: ...
    def DeleteHelpList(self, hCallObj) -> None: ...
    def DeleteHelpList(self, hTarget, hCallObj) -> None: ...
    def IsHelpTarget(self, hTarget) -> "bool": ...

    def AddShareTarget(self, hTarget) -> None: ...
    def RemoveShareTarget(self, hTarget) -> None: ...
    def OnShareTargetList(self, pBot) -> "HOBJECT": ...



    # private:  (we are all consenting adults here)

    self.m_partyId: "PARTYID" = None
    self.m_partyPtr: "NPC_PARTYPTR" = None
    self.m_hLeader: "HOBJECT" = None
    self.m_mapMember: "MEMBER_MAP" = None
    self.m_cPartyPublicSight: "CPartyPublicSight" = None
    self.m_mapShareTarget: "SHARETARGET_MAP" = None


# #endif
