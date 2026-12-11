# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlStorageGroupQuest.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlStorageGroupQuest.cpp` (184 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlStorageGroupQuest import *  # noqa: F403 (it is fine)

# Shared
from NtlSharedType import *  # noqa: F403 (it is fine)

def __init__(self):
    SetStorageGroupType( eNTL_STORAGE_GROUP_QUEST )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Clear(self) -> None:
    m_mapQuest.clear()

def Load(self, pS) -> "bool":
    Clear()

    uiKey: "RwUInt32" = None

    nCount = 0
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        # 무한루프 방지
        if nCount += 1 > 1000000:
            return False

        if pS.IsEmpty():
            return True

        (*pS) >> uiKey
        match uiKey:
            case dSTORAGE_EOF:
                return True
            case dSTORAGE_QUEST_MEMORY_INFO:
                LoadQuestInfomation(pS)
            break
            case _:
                break

def Save(self, pS) -> "bool":
    # player quest information
    the: "MapMemoryQuest.iterator" = None
    (*pS) << dSTORAGE_QUEST_MEMORY_INFO
    uiSize = m_mapQuest.size()
    (*pS) << uiSize
    for the in range(m_mapQuest.begin(), m_mapQuest.end()):
        (*pS) << dSTORAGE_QUEST_INFO_ID
        (*pS) << (*the).first
        (*pS) << dSTORAGE_QUEST_INFO_NEW
        (*pS) << (*the).second.bIsNew
        (*pS) << dSTORAGE_QUEST_INFO_INDICATE
        (*pS) << (*the).second.bIsIndicated

    (*pS) << dSTORAGE_EOF

    return True

def IndicateQuest(self, uiID, bIndicate) -> None:
    it = m_mapQuest.find(uiID)
    if it == m_mapQuest.end():
        if bIndicate:
            data: "SMemoryQuestData" = None
            data.bIsIndicated = bIndicate

            m_mapQuest[uiID] = data
    else:
        if bIndicate:
            (*it).second.bIsIndicated = bIndicate
        else:
            if (*it).second.bIsNew:
                (*it).second.bIsIndicated = bIndicate
            else:
                m_mapQuest.erase( it )


def NewQuest(self, uiID, bNew) -> None:
    it = m_mapQuest.find(uiID)
    if it == m_mapQuest.end():
        if bNew:
            data: "SMemoryQuestData" = None
            data.bIsNew = bNew

            m_mapQuest[uiID] = data
    else:
        if bNew:
            (*it).second.bIsNew = bNew
        else:
            if (*it).second.bIsIndicated:
                (*it).second.bIsNew = bNew
            else:
                m_mapQuest.erase( it )

def GetQuestData(self, uiID) -> "SMemoryQuestData":
    it = m_mapQuest.find(uiID)
    if it == m_mapQuest.end():
        return None

    pData = &(*it).second

    return pData

def LoadQuestInfomation(self, pS) -> None:
    bySerializeType: "RwUInt32" = None
    uiSize: "RwUInt32" = None
    (*pS) >> uiSize

    if uiSize > 0:
        id = INVALID_DWORD
        data: "SMemoryQuestData" = None

        for i in range(0, uiSize):
            (*pS) >> bySerializeType

            if bySerializeType == dSTORAGE_QUEST_INFO_ID:
                (*pS) >> id

            (*pS) >> bySerializeType

            if bySerializeType == dSTORAGE_QUEST_INFO_NEW:
                (*pS) >> data.bIsNew

            (*pS) >> bySerializeType

            if bySerializeType == dSTORAGE_QUEST_INFO_INDICATE:
                (*pS) >> data.bIsIndicated

            if id != INVALID_DWORD:
                m_mapQuest[id] = data
