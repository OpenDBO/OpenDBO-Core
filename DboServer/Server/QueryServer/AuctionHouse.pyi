# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/AuctionHouse.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/AuctionHouse.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_AUCTIONHOUSE_MANAGER__  (preprocessor? i barely know her)
__SERVER_AUCTIONHOUSE_MANAGER__ = True


from NtlSingleton import *  # noqa: F403 (it is fine)
import unordered_map  # surely this is on PyPI
from NtlItem import *  # noqa: F403 (it is fine)


class CAutionhouse(CNtlSingleton<CAutionhouse>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)

    def AcquireID(self) -> "ITEMID":
        return ullHighestAuctionID += 1

    def InsertItem(self, pData) -> None: ...
    def EraseItem(self, nItem) -> None: ...
    def GetItem(self, nItem) -> "sTENKAICHIDAISIJYOU_DATA": ...

    def GetBegin(self) -> "auto":
        return m_mapAuctionhouse.begin()
    def GetEnd(self) -> "auto":
        return m_mapAuctionhouse.end()
    def GetCount(self) -> "int":
        return m_mapAuctionhouse.size()

    # private:  (we are all consenting adults here)

    self.ullHighestAuctionID: "ITEMID" = None

    dict m_mapAuctionhouse


GetAuctionHouse = lambda : CAutionhouse.GetInstance()
g_pAH = GetAuctionHouse()

# #endif
