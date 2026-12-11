# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLCommunityAgent.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLCommunityAgent.cpp` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSLCommunityAgent import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_eAgentType(NONE_COMMUNITY_AGENT)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, eAgentType) -> "RwBool":
    NTL_FUNCTION("NtlSLCommunityAgent::Create")

    m_eAgentType = eAgentType

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    m_pCommunityGroup[COMMUNITY_AGENT_PARTY] = pAvatar.GetParty()
    m_pCommunityGroup[COMMUNITY_AGENT_GUILD] = pAvatar.GetGuild()
    m_pCommunityGroup[COMMUNITY_AGENT_BLACKLIST] = pAvatar.GetBlackList()
    m_pCommunityGroup[COMMUNITY_AGENT_FRIEND] = pAvatar.GetFriendList()

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("NtlSLCommunityAgent::Destroy")

    if m_eAgentType != NONE_COMMUNITY_AGENT:
        m_pCommunityGroup[m_eAgentType].Destroy()

    NTL_RETURNVOID()

def SetAgentType(self, eAgentType) -> "VOID":
    NTL_ASSERT(m_eAgentType == NONE_COMMUNITY_AGENT, "NtlSLCommunityAgent::SetAgentType, Exist agent type  : " << m_eAgentType)
    m_eAgentType = eAgentType

def GetAgentType(self) -> "eCommunityAgentType":
    return m_eAgentType

def Sort(self, byDataType, bAscent) -> "VOID":
    if m_eAgentType >= NUM_COMMUNITY_AGENT:
        return

    m_pCommunityGroup[m_eAgentType].Sort(byDataType, bAscent)
