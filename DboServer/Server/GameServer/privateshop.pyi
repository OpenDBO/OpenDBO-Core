# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/privateshop.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/privateshop.h` (87 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DBOG_PRIVATESHOP__  (preprocessor? i barely know her)
__DBOG_PRIVATESHOP__ = True


CPlayer = object  # forward declaration (python: "what is a forward declaration")
CNtlPacket = object  # forward declaration (python: "what is a forward declaration")
CItem = object  # forward declaration (python: "what is a forward declaration")

from NtlItem import *  # noqa: F403 (it is fine)

class CPrivateShop:
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetShopData(self) -> "sPACKET_PRIVATESHOP_SHOP_DATA":
        return &shop_data

    # public:  (we are all consenting adults here)  #shop owner

    def SetOwner(self, ch) -> None:
        m_pkPC = ch
    def GetOwner(self) -> "CPlayer":
        return m_pkPC

    def AddItem(self, invPlace, invPos, shopPos) -> None: ...
    def DelItem(self, bySlot) -> None: ...
    def GetItem(self, bySlot) -> "sPRIVATESHOP_ITEM_DATA": ...

    def UpdatePrice(self, bySlot, dwNewPrice) -> None: ...

    def OpenShop(self, bIsOwnerEmpty, byNoticeSize, wcNotice, wcPrivateShopName) -> None: ...
    def CloseShop(self) -> None: ...

    def IsShopEditAble(self) -> "bool": ...

    # public:  (we are all consenting adults here)

    def BroadcastGuests(self, pPacket, pException=None) -> None: ...

    # public:  (we are all consenting adults here)  # visitors

    def EnterShop(self, visitor) -> None: ...
    def LeaveShop(self, visitor, bIsLogout=False) -> None: ...
    def SelectItem(self, byPos, byNewItemState, visitor) -> None: ...
    def BuyItem(self, byPos, visitor) -> None: ...

    # private:  (we are all consenting adults here)

    GuestSetType = set
    self.m_set_guest: "GuestSetType" = None

    ItemsMapType = dict
    self.m_map_items: "ItemsMapType" = None

    SelectedItemsMapType = dict
    self.m_map_selectedItems: "SelectedItemsMapType" = None

    self.m_pkPC: "CPlayer" = None  #owner

    # private:  (we are all consenting adults here)
    self.shop_data: "sPACKET_PRIVATESHOP_SHOP_DATA" = None



class CShopManager(CNtlSingleton<CShopManager>):
    # public:  (we are all consenting adults here)
    TPrivateShopMap = dict

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def CreatePrivateShop(self, ch) -> "CPrivateShop": ...
    def GetPrivateShop(self, hOwner) -> "CPrivateShop": ...
    def DestroyPrivateShop(self, ch) -> "bool": ...

    # private:  (we are all consenting adults here)
    self.m_map_pkShop: "TPrivateShopMap" = None
GetPrivateShopManager = lambda : CShopManager.GetInstance()
g_pPShopManager = GetPrivateShopManager()

# #endif
