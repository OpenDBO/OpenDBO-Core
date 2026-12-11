# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/ItemManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/ItemManager.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __ITEM_MANAGER_H__  (preprocessor? i barely know her)
__ITEM_MANAGER_H__ = True

from NtlSingleton import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)

class CItemManager(CNtlSingleton<CItemManager>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...


    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def IncLastItemID(self) -> "ITEMID":
        return m_lastItemID += 1

    def CreateItem(self, rItemData) -> "ITEMID": ...

    def CreateItem(self, rData, charID) -> "ITEMID": ...

    def CreateBank(self, charID, itemTblidx, byPlace, byPos, byRank, byDurType, nUseStartTime, nUseEndTime) -> "ITEMID": ...

    def CreateGuildItem(self, rItemData, guildId) -> "ITEMID": ...

    def CreateSharedBankItem(self, rItemData, accountId) -> "ITEMID": ...

    # private:  (we are all consenting adults here)

    self.m_lastItemID: "ITEMID" = None


GetItemManager = lambda : CItemManager.GetInstance()
g_pItemManager = GetItemManager()

# #endif
