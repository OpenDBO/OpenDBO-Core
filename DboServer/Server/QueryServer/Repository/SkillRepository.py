# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/SkillRepository.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/Repository/SkillRepository.cpp` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SkillRepository import *  # noqa: F403 (it is fine)
from ...QueryServer import *  # noqa: F403 (it is fine)


def InsertSkill(self, skillId, ownerId, slotId) -> None:
    GetCharDB.Execute("INSERT INTO skills (skill_id,char_id,slot_id) VALUES (%u,%u,%u)", skillId, ownerId, slotId)

def DeleteSkills(self, charId) -> None:
    GetCharDB.Execute("DELETE FROM skills WHERE char_id=%u", charId)

def DeleteHtbSkills(self, charId) -> None:
    GetCharDB.Execute("DELETE FROM htb_skills WHERE char_id=%u", charId)

def UpdateSkill(self, skillId, bIsRpBonusAuto, byRpBonusType, nRemainSec, charId, skillIndex) -> None:
    GetCharDB.Execute("UPDATE skills SET skill_id=%u, rp_bonus_auto=%u, rp_bonus_type=%u, time_remaining=%u WHERE char_id=%u AND slot_id=%u", skillId, bIsRpBonusAuto, byRpBonusType, nRemainSec, charId, skillIndex)

def UpdateSkillId(self, newSkillId, charId, bySlot) -> None:
    GetCharDB.Execute("UPDATE skills SET skill_id=%u WHERE char_id=%u and slot_id=%u", newSkillId, charId, bySlot)

def UpdateSkillTimeRemaining(self, nRemainSec, charId, skillIndex) -> None:
    GetCharDB.Execute("UPDATE skills SET time_remaining=%u WHERE char_id=%u AND slot_id=%u", nRemainSec, charId, skillIndex)

def UpdateHtbSkillTimeRemaining(self, dwSkillTime, skillId, charId) -> None:
    GetCharDB.Execute("UPDATE htb_skills SET time_remaining=%u WHERE skill_id=%u AND char_id=%u", dwSkillTime, skillId, charId)

def InsertHtbSkill(self, skillId, charId, skillIndex) -> None:
    GetCharDB.Execute("INSERT INTO htb_skills (skill_id,char_id,slot_id) VALUES (%u,%u,%u)", skillId, charId, skillIndex)

def DeleteSkillBySlot(self, bySlotId, charId) -> None:
    GetCharDB.Execute("DELETE FROM skills WHERE slot_id=%u AND char_id=%u", bySlotId, charId)

def UpdateSkillIdAndBonus(self, newSkillTblidx, bRpBonusAuto, byRpBonusType, bySlotId, charId) -> None:
    GetCharDB.Execute("UPDATE skills SET skill_id=%u, rp_bonus_auto=%i, rp_bonus_type=%u WHERE slot_id=%u AND char_id=%u", newSkillTblidx, bRpBonusAuto, byRpBonusType, bySlotId, charId)
