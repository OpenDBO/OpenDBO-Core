# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLPrivateShop.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLPrivateShop.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __NTL_PRIVATE_SHOP_H__  (preprocessor? i barely know her)
__NTL_PRIVATE_SHOP_H__ = True

# core
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)

class CNtlPrivateShop(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def HandleEvents(self, pMsg) -> None: ...

    def HandleEvents_PrivateShopState(self, pMsg) -> None: ...
    def HandleEvents_PrivateShopStateVisitor(self, pMsg) -> None: ...
    def HandleEvents_PrivateShopItem(self, pMsg) -> None: ...
    def HandleEvents_PrivateShopItemDataInfo(self, pMsg) -> None: ...
    def HandleEvents_PrivateShopItemSelect(self, pMsg) -> None: ...
    def HandleEvents_PrivateShopItemBuying(self, pMsg) -> None: ...
    def HandleEvents_PrivateShopItemState(self, pMsg) -> None: ...

    def GetPrivateShopState(self) -> "ePRIVATESHOP_STATE":
        return m_ePrivateShopState
    def GetPrivateShopData(self) -> "sPRIVATESHOP_SHOP_DATA":
        return &m_PrivateShopData
    def GetPrivateShopItemData(self, byPos) -> "sPRIVATESHOP_ITEM_DATA": ...
    def GetPrivateShopEmptyPos(self) -> "RwUInt8": ...

    def SetPrivateShopState(self, ePrivateShopState, pPrivateShopData) -> None: ...
    def SetPrivateShopItemData(self, byPos, pPrivateShopItemData) -> None: ...

    def ClearPrivateShopItem(self, bCashOnly=False) -> None: ...

    # protected:  (we are all consenting adults here)
    # typedef void (CNtlPrivateShop::*FuncEventHander)(RWS::CMsg &pMsg)
    MapFuncEventHandler = dict
    self.m_mapEventFunc: "MapFuncEventHandler" = None

    self.m_PrivateShopData: "sPRIVATESHOP_SHOP_DATA" = None
    self.m_aPrivateShopItemData = [None] * NTL_MAX_PRIVATESHOP_INVENTORY  # was sPRIVATESHOP_ITEM_DATA[NTL_MAX_PRIVATESHOP_INVENTORY]
    self.m_ePrivateShopState: "ePRIVATESHOP_STATE" = None

# #endif
