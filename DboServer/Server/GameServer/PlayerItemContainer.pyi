# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/PlayerItemContainer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/PlayerItemContainer.h` (135 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from item import *  # noqa: F403 (it is fine)

CPlayer = object  # forward declaration (python: "what is a forward declaration")
sAVATAR_ATTRIBUTE = object  # forward declaration (python: "what is a forward declaration")
sQG_INVENTORY_SORT_RES = object  # forward declaration (python: "what is a forward declaration")


class CPlayerItemContainer:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Init(self, pOwner) -> None: ...


    # public:  (we are all consenting adults here)

    def AddItem(self, pItem) -> None: ...  # When receive new item or load from Database. Used inside "CItem::AddToCharacter"

    def MoveItem(self, pItem, byCurPlace, byNewPlace, byOldPos, byNewPos) -> None: ...

    def GetItem(self, byPlace, byPos) -> "CItem": ...

    def RemoveItem(self, byPlace, hHandle) -> None: ...


    #Inventory
    # public:  (we are all consenting adults here)

    def InsertItem(self, hHandle, item) -> None: ...

    def InsertActiveBag(self, byPos, item) -> None:
        m_arr_ActiveBags[byPos] = item
    def RemoveActiveBag(self, byPos) -> None:
        m_arr_ActiveBags[byPos] = None

    def GetActiveBag(self, byPos) -> "CItem":
        return m_arr_ActiveBags[byPos]

    def GetItem(self, hHandle) -> "CItem": ...
    def GetItemByIdx(self, itemTblidx) -> "CItem": ...
    def GetItem(self, itemId) -> "CItem": ...

    def CheckStackItem(self, itemidx, byCount, byMaxStack, byRestrictState) -> "CItem": ...

    def DeleteAllItems(self) -> None: ...  # Used only for GM Command

    def GetEmptyInventory(self) -> "std.pair<BYTE, BYTE>": ...
    def CountBags(self) -> "BYTE": ...
    def CountEmptyInventory(self) -> "BYTE": ...

    def IsBagEmpty(self, byBagPos) -> "bool": ...

    def HasRequiredItem(self, itemTblidx, byCount, nMaxLoopCount=ITEM_BULK_DELETE_COUNT) -> "bool": ...  #Check if has required items
    def RemoveRequiredItem(self, itemTblidx, byCount, rbyUpdateCount, rbyDeleteCount, apUpdate, apDelete) -> "bool": ...  #Remove required items(BEFORE RUN THIS FUNCTION MUST RUN FUNCTION "HasRequiredItem"

    def GetMissingDragonball(self) -> "TBLIDX": ...  #Used for dragonball hunt event. Return id of dragonball which dont have

    def IsInventoryReserved(self, byPlace, byPos) -> "bool": ...
    def AddReservedInventory(self, byPlace, byPos) -> None: ...
    def RemoveReservedInventory(self, byPlace, byPos) -> None: ...

    def SortInventory(self, byInventoryType, hNpcHandle) -> None: ...
    def OnSortInventoryRes(self, pRes) -> None: ...  # query server saved the sort
    def SendSortInventoryRes(self, wResultCode, byInventoryType) -> None: ...

    def ProcessItemWithDuration(self, dwTickDiff) -> None: ...
    def AddItemDuration(self, hHandle, pItem) -> None: ...
    def HasItemInDuration(self, hHandle) -> "bool": ...

    #Equipment
    # public:  (we are all consenting adults here)

    def SetItemBrief(self, byPos, pItemData) -> None: ...
    def UnsetItemBrief(self, byPos) -> None: ...
    def CopyItemBrief(self, pBrief) -> None: ...

    def OnDecreaseEquipmentDurability(self, pbyDur, rbyApplyCount) -> None: ...

    def CopyBaseItemAttributesTo(self, avt) -> None: ...
    def CopyItemAttributesTo(self, pCharAtt) -> None: ...
    def GetEquippedWeight(self) -> "DWORD": ...

    def WearGenderRequiredItem(self, byNewGender) -> "bool": ...

    #Bank
    # public:  (we are all consenting adults here)

    def InsertBankItem(self, hHandle, item) -> None: ...

    def GetBankItem(self, hHandle) -> "CItem": ...

    #Guild Bank
    # public:  (we are all consenting adults here)

    def InsertGuildBankItem(self, hHandle, item) -> None:
        m_map_GuildBankItems.insert(std.make_pair(hHandle, item))

    def SetGuildBankZeni(self, dwZeni) -> None:
        m_dwGuildZeni = dwZeni
    def GetGuildBankZeni(self) -> "DWORD":
        return m_dwGuildZeni

    def FreeGuildBank(self) -> None: ...

    def SetUsingGuildBank(self, bFlag) -> None:
        m_bIsUsingGuildBank = bFlag
    def IsUsingGuildBank(self) -> "bool":
        return m_bIsUsingGuildBank

    # private:  (we are all consenting adults here)

    self.m_pOwner: "CPlayer" = None

    # private:  (we are all consenting adults here)

    dict m_map_CharItems  #store player items except bank
    self.m_arr_ActiveBags = [None] * NTL_MAX_BAGSLOT_COUNT  # was CItem[NTL_MAX_BAGSLOT_COUNT]  #store only bags which are on bag-slot <POS,OBJECT> (POS + 1 = Place inside Bag)

    list> m_vecReservedInventory

    self.m_bIsSorting: "bool" = None  # a sort waits for the query server

    self.m_sItemBrief = [None] * EQUIP_SLOT_TYPE_COUNT  # was sITEM_BRIEF[EQUIP_SLOT_TYPE_COUNT]

    self.m_dwDurationUpdateTick: "DWORD" = None
    dict m_mapItemsWithDuration


    dict m_map_BankItems  #store player items from bank

    self.m_bIsUsingGuildBank: "bool" = None
    self.m_dwGuildZeni: "DWORD" = None
    dict m_map_GuildBankItems  #store player items from Guild bank
