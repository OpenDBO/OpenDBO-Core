# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ItemManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ItemManager.h` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DBOG_SERVER_ITEM_MANAGER__  (preprocessor? i barely know her)
__DBOG_SERVER_ITEM_MANAGER__ = True

from NtlSingleton import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)


CItem = object  # forward declaration (python: "what is a forward declaration")
CMonster = object  # forward declaration (python: "what is a forward declaration")
CPlayer = object  # forward declaration (python: "what is a forward declaration")
CItemDrop = object  # forward declaration (python: "what is a forward declaration")
sITEM_TBLDAT = object  # forward declaration (python: "what is a forward declaration")

class CItemManager(CNtlSingleton<CItemManager>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def TickProcess(self, dwTickDiff, fMultiple) -> None: ...

    def AddItem(self, item) -> None: ...
    def RemoveItem(self, hId) -> None: ...

    def DestroyItem(self, item) -> None: ...
    def DestroyItemDropOverTime(self, item) -> None: ...

    def CreateFromDB(self, hHandle, rData, ch) -> "CItem": ...  # only used when player login
    def CreateItemDrop(self, pkMob, pkKiller, vec_item) -> "bool": ...
    def CreateSingleDrop(self, fRate, itemTblidx) -> "CItemDrop": ...
    def CreateItemDrop(self, dropItem_ProbabilityTblidx, vec_item) -> None: ...

    def CreateItem(self, pPlayer, pItemData, bSendPacket=True) -> "CItem": ...  #only create the item without database etc
    def CreateItem(self, ch, uiIdx, byCount, byDestPlace=255, byDestPos=255, bEnchantAble=False) -> "bool": ...
    def CreateItem(self, ch, pDrop) -> "bool": ...
    def CreateQuestRewardItem(self, ch, uiIdx, byCount) -> "bool": ...
    def CreateShenronRewardItem(self, ch, uiIdx, byCount) -> "bool": ...

    def Find(self, hHandle) -> "CItem": ...
    def FindDrop(self, hHandle) -> "CItemDrop": ...

    def SwitchOwner(self, owner, receiver, hItem) -> "CItem": ...

    # protected:  (we are all consenting adults here)

    dict m_map_pkItemByID
    set m_set_pkItemForDelayedSave

    dict m_map_pkItemDrop

    # private:  (we are all consenting adults here)

    dict m_mapItemDropDelayedDestroy  #DWORD = time in milliseconds
    dict m_mapItemDelayedDestroy  #DWORD = time in milliseconds


GetItemManager = lambda : CItemManager.GetInstance()
g_pItemManager = GetItemManager()


# #endif
