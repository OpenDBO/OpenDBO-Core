# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/AuctionHouseRepository.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/Repository/AuctionHouseRepository.cpp` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from AuctionHouseRepository import *  # noqa: F403 (it is fine)
from ...QueryServer import *  # noqa: F403 (it is fine)


def LoadAuctionHouse(self) -> "smart_ptr<QueryResult>":
    return GetCharDB.Query("SELECT * FROM auctionhouse")

def DeleteListing(self, itemId) -> None:
    GetCharDB.Execute("DELETE FROM auctionhouse WHERE id=%I64u", itemId)

def DeleteListingsByChar(self, charId) -> None:
    GetCharDB.Execute("DELETE FROM auctionhouse WHERE char_id=%u", charId)

def InsertListing(self, id, charId, byTabType, wszItemName, wszSeller, dwPrice, itemId, nStartSellTime, nEndSellTime, byItemLevel, dwNeedClass, byItemType) -> None:
    GetCharDB.Execute("INSERT INTO auctionhouse (id,char_id,tab_type,item_name,seller_name,price,item_id,time_start,time_end,item_level,need_class,item_type) VALUES (%I64u, %u, %u,\"%s\",\"%s\", %u, %I64u, %I64u, %u, %u, %u, %u)", id, charId, byTabType, GetCharDB.EscapeWideString(wszItemName).c_str(), GetCharDB.EscapeWideString(wszSeller).c_str(), dwPrice, itemId, nStartSellTime, nEndSellTime, byItemLevel, dwNeedClass, byItemType)

def InsertLog(self, sellerCharId, buyerCharId, dwPrice, itemTblidx, itemId) -> None:
    GetLogDB.Execute("INSERT INTO auctionhouse_log (seller_char_id,buyer_char_id,price,item_tblidx,item_id) VALUES (%u,%u,%u,%u,%I64u)", sellerCharId, buyerCharId, dwPrice, itemTblidx, itemId)

def UpdateSellerName(self, wszName, charId) -> None:
    GetCharDB.Execute("UPDATE auctionhouse SET seller_name=\"%s\" WHERE char_id=%u", GetCharDB.EscapeWideString(wszName).c_str(), charId)
