# -*- coding: utf-8 -*-
"""
DboServer/Server/ChatServer/AuctionHouse.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/ChatServer/AuctionHouse.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_AUCTIONHOUSE_MANAGER__  (preprocessor? i barely know her)
__SERVER_AUCTIONHOUSE_MANAGER__ = True


from NtlSingleton import *  # noqa: F403 (it is fine)
from EventableObject import *  # noqa: F403 (it is fine)

sGT_TENKAICHIDAISIJYOU_LIST_REQ = object  # forward declaration (python: "what is a forward declaration")

class CAutionhouse(EventableObject, CNtlSingleton<CAutionhouse>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    self.UPDATE_AUCTIONHOUSE_TICK = 60000

    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def Update(self) -> None: ...

    # public:  (we are all consenting adults here)

    def AddItem(self, rData) -> None: ...

    def DelItem(self, nItem) -> None: ...

    def LoadAuctionHouseData(self, pPlayer, req) -> None: ...

    def ReturnPrice(self, nItem) -> "DWORD": ...

    def GetItem(self, nitem) -> "sTENKAICHIDAISIJYOU_DATA": ...

    # private:  (we are all consenting adults here)

    dict m_mapAuctionhouse


GetAuctionHouseManager = lambda : CAutionhouse.GetInstance()
g_pAH = GetAuctionHouseManager()

# #endif
