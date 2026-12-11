# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/QuickSlotRepository.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/Repository/QuickSlotRepository.cpp` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from QuickSlotRepository import *  # noqa: F403 (it is fine)
from ...QueryServer import *  # noqa: F403 (it is fine)


def DeleteQuickSlots(self, charId) -> None:
    GetCharDB.Execute("DELETE FROM quickslot WHERE char_id=%u", charId)

def DeleteQuickTeleports(self, charId) -> None:
    GetCharDB.Execute("DELETE FROM quick_teleport WHERE char_id=%u", charId)

def UpsertQuickSlot(self, charId, tblidx, bySlotID, byType, item) -> None:
    GetCharDB.Execute("INSERT INTO quickslot (char_id,tblidx,slot,type,item_id)VALUES(%u,%u,%u,%u,%I64u)" "ON DUPLICATE KEY UPDATE char_id=VALUES(char_id),tblidx=VALUES(tblidx),slot=VALUES(slot),type=VALUES(type),item_id=VALUES(item_id)", charId, tblidx, bySlotID, byType, item)

def DeleteQuickSlot(self, charId, bySlot) -> None:
    GetCharDB.Execute("DELETE FROM quickslot WHERE char_id=%u AND slot=%u", charId, bySlot)

def LoadQuickTeleports(self, charId) -> "smart_ptr<QueryResult>":
    return GetCharDB.Query("SELECT * FROM quick_teleport WHERE char_id=%u LIMIT 10", charId)  # limit NTL_QUICK_PORTAL_MAX_COUNT

def UpsertQuickTeleport(self, charId, bySlotNum, worldTblidx, locX, locY, locZ, mapNameTblidx, day, hour, minute, month, second, year) -> None:
    GetCharDB.Execute("INSERT INTO quick_teleport (char_id,slot_num,world_tblidx,loc_x,loc_y,loc_z,map_name_tblidx,day,hour,minute,month,second,year)" "VALUES (%u,%u,%u,%f,%f,%f,%u,%u,%u,%u,%u,%u,%u) " "ON DUPLICATE KEY UPDATE char_id=VALUES(char_id),slot_num=VALUES(slot_num),world_tblidx=VALUES(world_tblidx),loc_x=VALUES(loc_x),loc_y=VALUES(loc_y),loc_z=VALUES(loc_z),map_name_tblidx=VALUES(map_name_tblidx),day=VALUES(day),hour=VALUES(hour),minute=VALUES(minute),month=VALUES(month),second=VALUES(second),year=VALUES(year)" , charId, bySlotNum, worldTblidx, locX, locY, locZ, mapNameTblidx, day, hour, minute, month, second, year)

def DeleteQuickTeleportBySlot(self, charId, bySlot) -> None:
    GetCharDB.Execute("DELETE FROM quick_teleport WHERE char_id=%u AND slot_num=%u", charId, bySlot)
