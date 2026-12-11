# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/CashShopRepository.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/Repository/CashShopRepository.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSingleton import *  # noqa: F403 (it is fine)
from DatabaseEnv import *  # noqa: F403 (it is fine)
from HLSItemTable import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)

class CCashShopRepository(CNtlSingleton<CCashShopRepository>):

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    # public:  (we are all consenting adults here)

    def GetMaxProductId(self) -> "smart_ptr<QueryResult>": ...

    def InsertStorageItem(self, productId, accountId, hlsItemTblidx, stackCount, year, month, day, hour, minute, second, millisecond, buyer, price) -> None: ...
    def UpdateStorageItemMoved(self, itemId, productId) -> None: ...
    def UpdateStorageItemMovedOnly(self, productId) -> None: ...
    def InsertGiftStorageItem(self, productId, accountId, hlsItemTblidx, stackCount, giftCharId, wszSenderName, year, month, day, hour, minute, second, millisecond, buyer, price) -> None: ...


GetCashShopRepository = lambda : CCashShopRepository.GetInstance()
g_pCashShopRepository = GetCashShopRepository()
