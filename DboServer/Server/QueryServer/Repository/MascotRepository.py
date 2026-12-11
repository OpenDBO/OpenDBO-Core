# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/MascotRepository.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/Repository/MascotRepository.cpp` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from MascotRepository import *  # noqa: F403 (it is fine)
from ...QueryServer import *  # noqa: F403 (it is fine)


def DeleteMascots(self, charId) -> None:
    GetCharDB.Execute("DELETE FROM mascots WHERE char_id=%u", charId)

def InsertMascot(self, charId, bySlotId, tblidx, curVP, maxVP) -> None:
    GetCharDB.Execute("INSERT INTO mascots (char_id, slot_id, mascot_tblidx, cur_vp, max_vp) VALUES (%u,%u,%u,%u,%u)", charId, bySlotId, tblidx, curVP, maxVP)

def InsertMascotData(self, charId, rData) -> None:
    static_assert(DBO_MASCOT_MAX_SKILL_COUNT == 4, "the mascots table has four skill columns")

    GetCharDB.Execute("INSERT INTO mascots (char_id, slot_id, mascot_tblidx, cur_vp, max_vp, cur_exp, skill_tblidx_0, skill_tblidx_1, skill_tblidx_2, skill_tblidx_3) VALUES (%u,%u,%u,%u,%u,%u,%u,%u,%u,%u)", charId, rData.byIndex, rData.tblidx, rData.dwCurVP, rData.dwMaxVP, rData.dwCurExp, rData.skillTblidx[0], rData.skillTblidx[1], rData.skillTblidx[2], rData.skillTblidx[3])

def DeleteMascotBySlot(self, charId, bySlotId) -> None:
    GetCharDB.Execute("DELETE FROM mascots WHERE char_id=%u AND slot_id=%u", charId, bySlotId)

def UpdateMascotSkill(self, bySlotId, skillTblidx, charId, byMascotIndex) -> None:
    GetCharDB.Execute("UPDATE mascots SET skill_tblidx_%u=%u WHERE char_id=%u AND slot_id=%u", bySlotId, skillTblidx, charId, byMascotIndex)

def UpdateMascotFusion(self, nextMascotTblidx, dwMaxVP, charId, byMascotIndex) -> None:
    GetCharDB.Execute("UPDATE mascots SET mascot_tblidx=%u, max_vp=%u, cur_exp=0 WHERE char_id=%u AND slot_id=%u", nextMascotTblidx, dwMaxVP, charId, byMascotIndex)

def UpdateMascotVpExp(self, curVP, curExp, charId, bySlotId) -> None:
    GetCharDB.Execute("UPDATE mascots SET cur_vp=%u, cur_exp=%u WHERE char_id=%u AND slot_id=%u", curVP, curExp, charId, bySlotId)
