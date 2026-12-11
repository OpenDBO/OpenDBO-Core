# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlStorageGroupScouter.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlStorageGroupScouter.cpp` (187 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlStorageGroupScouter import *  # noqa: F403 (it is fine)

# Shared
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)

def __init__(self):
    SetStorageGroupType( eNTL_STORAGE_GROUP_SCOUTER )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Load(self, pS) -> "bool":
    # Binary 버퍼가 아니면 모드가 아니면 읽지 못한다.
    if pS.GetStorageSerializerType() != eNTL_STORAGE_SERIALIZER_BINARY:
        return False

    Clear()

    uiSerializeType: "RwUInt32" = None

    nCount = 0
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        # 무한루프 방지
        if nCount += 1 > 1000000:
            return False

        if pS.IsEmpty():
            return True

        (*pS) >> uiSerializeType
        match uiSerializeType:
            case dSTORAGE_EOF:
                return True
            case dSTORAGE_SCOUTER_MONSTER_SCOUTER_MEMORY_INFO:
                LoadScouterInformation(pS, True)
            break
            case dSTORAGE_SCOUTER_PLAYER_SCOUTER_MEMORY_INFO:
                LoadScouterInformation(pS, False)
            break
            case _:
                break

def Save(self, pS) -> "bool":
    uiSize: "RwUInt32" = None
    it: "MapMemoryScouter.iterator" = None

    # monster scouter information
    (*pS) << dSTORAGE_SCOUTER_MONSTER_SCOUTER_MEMORY_INFO
    uiSize = m_mapMobScouter.size()

    (*pS) << uiSize
    for it in range(m_mapMobScouter.begin(), m_mapMobScouter.end()):
        (*pS) << dSTORAGE_SCOUTER_INFO_TBLID
        (*pS) << (*it).first
        (*pS) << dSTORAGE_SCOUTER_INFO_POWER
        (*pS) << (*it).second.uiPower

    # player scouter information
    (*pS) << dSTORAGE_SCOUTER_PLAYER_SCOUTER_MEMORY_INFO
    uiSize = m_mapPlayerScouter.size()
    (*pS) << uiSize
    for it in range(m_mapPlayerScouter.begin(), m_mapPlayerScouter.end()):
        (*pS) << dSTORAGE_SCOUTER_INFO_TBLID
        (*pS) << (*it).first
        (*pS) << dSTORAGE_SCOUTER_INFO_POWER
        (*pS) << (*it).second.uiPower

    (*pS) << dSTORAGE_EOF

    return True

def Clear(self) -> None:
    m_mapMobScouter.clear()
    m_mapPlayerScouter.clear()

def LoadScouterInformation(self, pS, bMonster) -> None:
    bySerializeType: "RwUInt32" = None
    uiSize: "RwUInt32" = None
    (*pS) >> uiSize

    if uiSize > 0:
        tblid = INVALID_TBLIDX
        data: "SMemoryScouterData" = None

        for i in range(0, uiSize):
            (*pS) >> bySerializeType

            if bySerializeType == dSTORAGE_SCOUTER_INFO_TBLID:
                (*pS) >> tblid

            (*pS) >> bySerializeType

            if bySerializeType == dSTORAGE_SCOUTER_INFO_POWER:
                (*pS) >> data.uiPower

            if tblid != INVALID_TBLIDX:
                if bMonster:
                    m_mapMobScouter[tblid] = data
                else:
                    m_mapPlayerScouter[tblid] = data

def UseMonsterScouter(self, uiGroupId, uiPower) -> None:
    it = m_mapMobScouter.find(uiGroupId)
    if it == m_mapMobScouter.end():
        data: "SMemoryScouterData" = None
        data.uiPower = uiPower

        m_mapMobScouter[uiGroupId] = data
    else:
        if (*it).second.uiPower < uiPower:
            (*it).second.uiPower = uiPower

def IsUseMonsterScouter(self, uiGroupId) -> "SMemoryScouterData":
    it = m_mapMobScouter.find(uiGroupId)
    if it == m_mapMobScouter.end():
        return None

    pData = &(*it).second

    return pData

def UsePlayerScouter(self, uiCharId, uiPower) -> None:
    it = m_mapPlayerScouter.find(uiCharId)
    if it == m_mapPlayerScouter.end():
        data: "SMemoryScouterData" = None
        data.uiPower = uiPower

        m_mapPlayerScouter[uiCharId] = data
    else:
        (*it).second.uiPower = uiPower

def IsUsePlayerScouter(self, uiCharId) -> "SMemoryScouterData":
    it = m_mapPlayerScouter.find(uiCharId)
    if it == m_mapPlayerScouter.end():
        return None

    pData = &(*it).second

    return pData
