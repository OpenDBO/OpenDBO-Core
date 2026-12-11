# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/ItemManager.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/ItemManager.cpp` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ItemManager import *  # noqa: F403 (it is fine)
from QueryServer import *  # noqa: F403 (it is fine)
from Repository.ItemRepository import *  # noqa: F403 (it is fine)


def __init__(self):
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this



def Init(self) -> None:
    m_lastItemID = 0

    result = g_pItemRepository.GetMaxId()
    if result:
        f = result.Fetch()

        m_lastItemID = f[0].GetUInt64()

    ERR_LOG(LOG_GENERAL, "Last ITEMID %I64u", m_lastItemID)


def CreateItem(self, rItemData) -> "ITEMID":
    m_lastItemID += 1

    g_pItemRepository.Insert(m_lastItemID, rItemData, rItemData.charId)

    return m_lastItemID

def CreateItem(self, rData, charID) -> "ITEMID":
    m_lastItemID += 1

    g_pItemRepository.Insert(m_lastItemID, rData, charID)

    return m_lastItemID


def CreateBank(self, charID, itemTblidx, byPlace, byPos, byRank, byDurType, nUseStartTime, nUseEndTime) -> "ITEMID":
    m_lastItemID += 1

    g_pItemRepository.InsertBank(m_lastItemID, charID, itemTblidx, byPlace, byPos, byRank, byDurType, nUseStartTime, nUseEndTime)

    return m_lastItemID

def CreateGuildItem(self, rItemData, guildId) -> "ITEMID":
    m_lastItemID += 1

    g_pItemRepository.InsertGuildItem(m_lastItemID, rItemData, guildId)

    return m_lastItemID

def CreateSharedBankItem(self, rItemData, accountId) -> "ITEMID":
    m_lastItemID += 1

    g_pItemRepository.InsertSharedBankItem(m_lastItemID, rItemData, accountId)

    return m_lastItemID
