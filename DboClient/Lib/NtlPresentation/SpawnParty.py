# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/SpawnParty.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/SpawnParty.cpp` (322 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from SpawnParty import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from Spawn import *  # noqa: F403 (it is fine)


DWORD CSpawnPartyContainer.m_PartyIdx = 0
CSpawnPartyContainer.SPAWN_PARTY_MAP CSpawnPartyContainer.m_mapSpawnParty
RwInt32 CSpawnPartyContainer.m_PartyColorIdx
RwRGBA CSpawnPartyContainer.m_PartyColor[7]


def Create(self) -> "VOID":
    m_PartyIdx = 0
    m_PartyColorIdx = -1

    RwUInt8 PartyColor[7][3] = [[255, 0, 0], [255, 128, 64], [255, 255, 0], [0, 255, 0], [0, 0, 255], [0, 0, 64], [128, 0, 128]]
    for i in range(0, 7):
        m_PartyColor[i].red = PartyColor[i][0]
        m_PartyColor[i].green = PartyColor[i][1]
        m_PartyColor[i].blue = PartyColor[i][2]
        m_PartyColor[i].alpha = 255

    m_mapSpawnParty.clear()

def Destroy(self) -> "VOID":
    The = m_mapSpawnParty.begin()
    while The != m_mapSpawnParty.end():
        pSpawnParty = The.second
        NTL_DELETE(pSpawnParty)
        The += 1
    m_mapSpawnParty.clear()

def GetSpawnParty(self, Index) -> "CSpawnParty":
    return m_mapSpawnParty.find(Index).second

def GetNextPartyColor(self) -> "RwRGBA":
    m_PartyColorIdx += 1

    if m_PartyColorIdx >= 7:
        m_PartyColorIdx = 0

    return m_PartyColor[m_PartyColorIdx]

def Save(self, _pFile) -> "VOID":
    fwrite(m_PartyIdx, len(DWORD), 1, _pFile)
    fwrite(m_PartyColorIdx, len(RwInt32), 1, _pFile)

    # Party count
    Num = m_mapSpawnParty.size()
    fwrite(Num, len(RwInt32), 1, _pFile)

    The = m_mapSpawnParty.begin()
    while The != m_mapSpawnParty.end():
        # Party index
        fwrite(The.first, len(DWORD), 1, _pFile)

        # Party prop.
        The.second.Save(_pFile)

        The += 1

def Load(self, _pFile) -> "VOID":
    fread(m_PartyIdx, len(DWORD), 1, _pFile)
    fread(m_PartyColorIdx, len(RwInt32), 1, _pFile)

    # Party count
    Num = 0
    fread(Num, len(RwInt32), 1, _pFile)

    for i in range(0, Num):
        # Party index
        PartyIndex: "DWORD" = None
        fread(PartyIndex, len(DWORD), 1, _pFile)

        # Party prop.
        RGBA: "RwRGBA" = None
        fread(RGBA.red, len(RwUInt8), 1, _pFile)
        fread(RGBA.green, len(RwUInt8), 1, _pFile)
        fread(RGBA.blue, len(RwUInt8), 1, _pFile)
        RGBA.alpha = 255

        # Follow
        Follow: "RwBool" = None
        fread(Follow, len(RwBool), 1, _pFile)

        CurPartyIdx: "DWORD" = None
        fread(CurPartyIdx, len(DWORD), 1, _pFile)

        # Create a party
        pSpawnParty = NTL_NEW CSpawnParty(PartyIndex)
        pSpawnParty.SetColor(RGBA)
        pSpawnParty.SetFollow(Follow)

def __init__(self):
    m_pLeaderSpawn = None
    m_IsFollow = False
    m_pPath = None
    m_CurPartyIdx = CSpawnPartyContainer.GetNextPartyIdx()

    CSpawnPartyContainer.m_mapSpawnParty.insert(CSpawnPartyContainer.SPAWN_PARTY_VALUE(m_CurPartyIdx, self))

def __init__(self, _PartyIdx):
    m_pLeaderSpawn = None
    m_IsFollow = False
    m_pPath = None
    m_CurPartyIdx = _PartyIdx

    CSpawnPartyContainer.m_mapSpawnParty.insert(CSpawnPartyContainer.SPAWN_PARTY_VALUE(_PartyIdx, self))

def __del__(self):
    The = CSpawnPartyContainer.m_mapSpawnParty.begin()
    while The != CSpawnPartyContainer.m_mapSpawnParty.end():
        if The.second == self and not The.second.GetPartyMemberCnt():
            CSpawnPartyContainer.m_mapSpawnParty.erase(The)
            break

        The += 1

def InsertSpawn(self, _pSpawn) -> "VOID":
    m_vecSpawn.push_back(_pSpawn)

def DeleteSpawn(self, _pSpawn) -> "RwInt32":
    for i in range(0, m_vecSpawn.size()):
        if _pSpawn == m_vecSpawn[i]:
            # Party leader's gonna be deleted; consider leader pointer, follow function
            if m_pLeaderSpawn == _pSpawn:
                m_pLeaderSpawn = None
                m_IsFollow = False

            m_vecSpawn.erase(m_vecSpawn.begin() + i)

            break

    for i in range(0, m_vecSpawn.size()):
        m_vecSpawn[i].RefreshNameBox()

    return m_vecSpawn.size()

def SetLeader(self, _pSpawn, _IsLeader) -> "VOID":
    m_IsFollow = False

    if _IsLeader:
        self.SetLeader(_pSpawn, False)
        m_pLeaderSpawn = _pSpawn
    else:
        m_pLeaderSpawn = None

    for i in range(0, m_vecSpawn.size()):
        m_vecSpawn[i].RefreshNameBox()

def RefreshFollowDist4AllMembers(self) -> "RwBool":
    if not m_pLeaderSpawn:
        return False

    LeaderPos = CNtlPLCharacter(m_pLeaderSpawn.GetNtlPLEntity()).GetPosition()
    CurMemberPos: "RwV3d" = None
    FollowDist = LeaderPos

    for i in range(0, m_vecSpawn.size()):
        pCurSpawn = m_vecSpawn[i]

        if pCurSpawn == m_pLeaderSpawn:
            continue

        CurMemberPos = CNtlPLCharacter(pCurSpawn.GetNtlPLEntity()).GetPosition()

        FollowDist.x = RwReal(fabs(FollowDist.x - CurMemberPos.x))
        FollowDist.y = 0.0
        FollowDist.z = RwReal(fabs(FollowDist.z - CurMemberPos.z))

        pCurSpawn.SetFollowDist(FollowDist)

    return True

def SetFollow(self, _IsFollow) -> "VOID":
    if _IsFollow:
        m_IsFollow = True
    else:
        m_IsFollow = False

    for i in range(0, m_vecSpawn.size()):
        m_vecSpawn[i].RefreshNameBox()

def GetPartyIdx(self) -> "RwInt32":
    The = CSpawnPartyContainer.m_mapSpawnParty.begin()
    while The != CSpawnPartyContainer.m_mapSpawnParty.end():
        if The.second == self:
            return The.first

        The += 1

    return -1

def Save(self, _pFile) -> "VOID":
    fwrite(m_RGBA.red, len(RwUInt8), 1, _pFile)
    fwrite(m_RGBA.green, len(RwUInt8), 1, _pFile)
    fwrite(m_RGBA.blue, len(RwUInt8), 1, _pFile)

    fwrite(m_IsFollow, len(RwBool), 1, _pFile)
    fwrite(m_CurPartyIdx, len(DWORD), 1, _pFile)

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    bIsFollow = False
    dwPartyIdx = (DWORD)-1

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Load(self, pFile) -> "RwBool":
    fread(dwPartyIdx, len(DWORD), 1, pFile)

    fread(rgba.red, len(RwUInt8), 1, pFile)
    fread(rgba.green, len(RwUInt8), 1, pFile)
    fread(rgba.blue, len(RwUInt8), 1, pFile)

    fread(bIsFollow, len(RwBool), 1, pFile)

    fread(dwCurPartyIdx, len(DWORD), 1, pFile)

    return True

def Save(self, pFile) -> "RwBool":
    fwrite(dwPartyIdx, len(DWORD), 1, pFile)

    fwrite(rgba.red, len(RwUInt8), 1, pFile)
    fwrite(rgba.green, len(RwUInt8), 1, pFile)
    fwrite(rgba.blue, len(RwUInt8), 1, pFile)

    fwrite(bIsFollow, len(RwBool), 1, pFile)

    fwrite(dwCurPartyIdx, len(DWORD), 1, pFile)

    return True
