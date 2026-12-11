# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLCommunityAgent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLCommunityAgent.h` (129 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSLCommunityAgent.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 3. 24
# Abstract		: Simulation community agent class
#
# Desc         :
#

# #ifndef __NTL_COMMUNITY_AGENT_H__  (preprocessor? i barely know her)
__NTL_COMMUNITY_AGENT_H__ = True

# simulation
from NtlSLParty import *  # noqa: F403 (it is fine)
from NtlSLGuild import *  # noqa: F403 (it is fine)
from NtlSLBlackList import *  # noqa: F403 (it is fine)
from NtlSLFriendList import *  # noqa: F403 (it is fine)

class eCommunityAgentType(IntEnum):
    COMMUNITY_AGENT_PARTY = auto()
    COMMUNITY_AGENT_GUILD = auto()
    COMMUNITY_AGENT_BLACKLIST = auto()
    COMMUNITY_AGENT_FRIEND = auto()

    NUM_COMMUNITY_AGENT = auto()

    NONE_COMMUNITY_AGENT = auto()

class NtlSLCommunityAgent:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, eAgentType) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...
    def Clear(self) -> "VOID": ...

    def SetAgentType(self, eAgentType) -> "VOID": ...
    def GetAgentType(self) -> "eCommunityAgentType": ...

    def GetMemberbyIndex(self, iIndex) -> "sCommunityMember": ...
    def GetMemberbyKey(self, uikey) -> "sCommunityMember": ...
    def GetMemberCount(self) -> "RwInt32": ...

    def Begin(self) -> "COMMUNITY_ITER": ...
    def End(self) -> "COMMUNITY_ITER": ...

    # Sort를 실행하고 나서는 이전에 GetMemberbyIndex()로 받은 맴버 구조체와 다를 수 있다
    def Sort(self, byDataType, bAscent) -> "VOID": ...

    def IsHaveGroup(self) -> "RwBool": ...
    def IsMember(self, uiKey) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    self.m_pCommunityGroup = [None] * NUM_COMMUNITY_AGENT  # was CNtlSLCommunityGroup[NUM_COMMUNITY_AGENT]
    self.m_eAgentType: "eCommunityAgentType" = None


def Clear(self) -> "VOID":
    if m_eAgentType == NONE_COMMUNITY_AGENT:
        return

    m_eAgentType = NONE_COMMUNITY_AGENT

def GetMemberbyIndex(self, iIndex) -> "sCommunityMember":
    if m_eAgentType >= NONE_COMMUNITY_AGENT:
        return None

    return m_pCommunityGroup[m_eAgentType].GetMemberbyIndex(iIndex)

def GetMemberbyKey(self, hSerial) -> "sCommunityMember":
    if m_eAgentType >= NONE_COMMUNITY_AGENT:
        return None

    return m_pCommunityGroup[m_eAgentType].GetMemberbyKey(hSerial)

def GetMemberCount(self) -> "RwInt32":
    if m_eAgentType >= NONE_COMMUNITY_AGENT:
        return 0

    return m_pCommunityGroup[m_eAgentType].GetMemberCount()

def Begin(self) -> "COMMUNITY_ITER":
    # return default community list end
    if m_eAgentType >= NONE_COMMUNITY_AGENT:
        return m_pCommunityGroup[COMMUNITY_AGENT_PARTY].End()

    return m_pCommunityGroup[m_eAgentType].Begin()

def End(self) -> "COMMUNITY_ITER":
    return m_pCommunityGroup[m_eAgentType].End()

def IsHaveGroup(self) -> "RwBool":
    if m_eAgentType >= NONE_COMMUNITY_AGENT:
        return False

    return m_pCommunityGroup[m_eAgentType].IsHaveGroup()

def IsMember(self, hSerial) -> "RwBool":
    if m_eAgentType >= NONE_COMMUNITY_AGENT:
        return False

    return m_pCommunityGroup[m_eAgentType].IsMember(hSerial)

# #endif
