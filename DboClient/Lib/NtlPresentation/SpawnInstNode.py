# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/SpawnInstNode.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/SpawnInstNode.cpp` (239 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from SpawnInstNode import *  # noqa: F403 (it is fine)
from SpawnMOB import *  # noqa: F403 (it is fine)
from SpawnNPC import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)


def __init__(self):
    m_vecSpawn.reserve(10)

def __del__(self):
    for i in range(0, m_vecSpawn.size()):
        pSpawn = m_vecSpawn[i]
        NTL_DELETE(pSpawn)

    m_vecSpawn.clear()

def CreateEntity(self, pMgr) -> "VOID":
    for i in range(0, m_vecSpawn.size()):
        m_vecSpawn[i].CreateEntity(pMgr)

def DestroyEntity(self) -> "VOID":
    for i in range(0, m_vecSpawn.size()):
        m_vecSpawn[i].DestroyEntity()

def Insert(self, _pSpawn) -> "CSpawn":
    m_vecSpawn.push_back(_pSpawn)

    return _pSpawn

def Insert(self, _pNtlPLEntity, _eSpawnType) -> "CSpawn":
    pSpawn = None

    if _eSpawnType == eSPAWN_MOB:
        pSpawn = NTL_NEW CSpawnMOB
    elif _eSpawnType == eSPAWN_NPC:
        pSpawn = NTL_NEW CSpawnNPC

    if pSpawn:
        pSpawn.SetNtlPLEntity(_pNtlPLEntity)

    m_vecSpawn.push_back(pSpawn)

    return pSpawn

def DeleteSpawnElement(self, _pSpawn) -> "VOID":
    vector<CSpawn*>.iterator The = m_vecSpawn.begin()

    while The != m_vecSpawn.end():
        if (*The) == _pSpawn:
            m_vecSpawn.erase(The)

            if not m_vecSpawn.size():
                m_vecSpawn.clear()

            return

        The += 1

def Delete(self, _Pos) -> "VOID":
    vector<CSpawn*>.iterator The = m_vecSpawn.begin()

    while The != m_vecSpawn.end():
        pCurSpawn = CSpawn(*The)

        if RwInt32(pCurSpawn.m_T.x) == DWORD(_Pos.x) and RwInt32(pCurSpawn.m_T.y) == DWORD(_Pos.y) and RwInt32(pCurSpawn.m_T.z) == DWORD(_Pos.z):
            NTL_DELETE(pCurSpawn)
            m_vecSpawn.erase(The)

            if not m_vecSpawn.size():
                m_vecSpawn.clear()

            return

        The += 1

def Delete(self, _pSpawn) -> "VOID":
    vector<CSpawn*>.iterator The = m_vecSpawn.begin()

    while The != m_vecSpawn.end():
        if (*The) == _pSpawn:
            NTL_DELETE(_pSpawn)
            m_vecSpawn.erase(The)

            if not m_vecSpawn.size():
                m_vecSpawn.clear()

            return

        The += 1

def Delete(self, _pNtlPLEntity) -> "VOID":
    vector<CSpawn*>.iterator The = m_vecSpawn.begin()

    while The != m_vecSpawn.end():
        if (*The).Compare(_pNtlPLEntity):
            m_vecSpawn.erase(The)

            if not m_vecSpawn.size():
                m_vecSpawn.clear()

            return

        The += 1

def GetSpawn(self, _pNtlPLEntity) -> "CSpawn":
    for i in range(0, m_vecSpawn.size()):
        if m_vecSpawn[i].GetNtlPLEntity() == _pNtlPLEntity:
            return m_vecSpawn[i]

    return None

def DeleteSpawnLoadAtField(self, _vecSpawnLoad) -> "VOID":
    for i in range(0, m_vecSpawn.size()):
        if m_vecSpawn[i].GetNtlPLEntity():
            vector<CSpawn*>.iterator The = _vecSpawnLoad.begin()
            while The != _vecSpawnLoad.end():
                if (*The) == m_vecSpawn[i]:
                    _vecSpawnLoad.erase(The)
                    break

                The += 1

def InsertSpawnLoadAtField(self, _vecSpawnLoad) -> "VOID":
    for i in range(0, m_vecSpawn.size()):
        IsExisted = False

        for j in range(0, _vecSpawnLoad.size()):
            if m_vecSpawn[i] == _vecSpawnLoad[j]:
                IsExisted = True
                break

        if not IsExisted:
            _vecSpawnLoad.push_back(m_vecSpawn[i])

def Save(self, _pFile) -> "VOID":
    for i in range(0, m_vecSpawn.size()):
        m_vecSpawn[i].Save(_pFile)

def GetSpawnNestCnt(self) -> "RwInt32":
    RetCnt = 0

    for i in range(0, m_vecSpawn.size()):
        RetCnt += m_vecSpawn[i].GetNestMemberCnt()

    return RetCnt
