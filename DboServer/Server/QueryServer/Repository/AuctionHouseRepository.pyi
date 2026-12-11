# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/AuctionHouseRepository.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/Repository/AuctionHouseRepository.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSingleton import *  # noqa: F403 (it is fine)
from DatabaseEnv import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)

class CAuctionHouseRepository(CNtlSingleton<CAuctionHouseRepository>):

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    # public:  (we are all consenting adults here)

    def LoadAuctionHouse(self) -> "smart_ptr<QueryResult>": ...

    def DeleteListing(self, itemId) -> None: ...
    def DeleteListingsByChar(self, charId) -> None: ...

    def InsertListing(self, id, charId, byTabType, wszItemName, wszSeller, dwPrice, itemId, nStartSellTime, nEndSellTime, byItemLevel, dwNeedClass, byItemType) -> None: ...
    def InsertLog(self, sellerCharId, buyerCharId, dwPrice, itemTblidx, itemId) -> None: ...
    def UpdateSellerName(self, wszName, charId) -> None: ...


GetAuctionHouseRepository = lambda : CAuctionHouseRepository.GetInstance()
g_pAuctionHouseRepository = GetAuctionHouseRepository()
