# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/CashShopRepository.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/Repository/CashShopRepository.cpp` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from CashShopRepository import *  # noqa: F403 (it is fine)
from ...QueryServer import *  # noqa: F403 (it is fine)


def GetMaxProductId(self) -> "smart_ptr<QueryResult>":
    return GetAccDB.Query("SELECT MAX(id) FROM cashshop_storage")

def InsertStorageItem(self, productId, accountId, hlsItemTblidx, stackCount, year, month, day, hour, minute, second, millisecond, buyer, price) -> None:
    GetAccDB.Execute("INSERT INTO cashshop_storage (id,account_id,hls_item_tblidx,stack_count,year,month,day,hour,minute,second,millisecond,buyer_account_id,price)VALUES(%I64u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u)", productId, accountId, hlsItemTblidx, stackCount, year, month, day, hour, minute, second, millisecond, buyer, price)

def UpdateStorageItemMoved(self, itemId, productId) -> None:
    GetAccDB.Execute("UPDATE cashshop_storage SET is_moved=1, item_id=%I64u WHERE id=%I64u", itemId, productId)

def UpdateStorageItemMovedOnly(self, productId) -> None:
    GetAccDB.Execute("UPDATE cashshop_storage SET is_moved=1 WHERE id=%I64u", productId)

def InsertGiftStorageItem(self, productId, accountId, hlsItemTblidx, stackCount, giftCharId, wszSenderName, year, month, day, hour, minute, second, millisecond, buyer, price) -> None:
    GetAccDB.Execute("INSERT INTO cashshop_storage (id,account_id,hls_item_tblidx,stack_count,gift_char_id,sender_name,year,month,day,hour,minute,second,millisecond,buyer_account_id,price)VALUES(%I64u,%u,%u,%u,%u,\"%s\",%u,%u,%u,%u,%u,%u,%u,%u,%u)", productId, accountId, hlsItemTblidx, stackCount, giftCharId, GetAccDB.EscapeWideString(wszSenderName).c_str(), year, month, day, hour, minute, second, millisecond, buyer, price)
