# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/SkillRepository.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/Repository/SkillRepository.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSingleton import *  # noqa: F403 (it is fine)
from DatabaseEnv import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)

class CSkillRepository(CNtlSingleton<CSkillRepository>):

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    # public:  (we are all consenting adults here)

    def InsertSkill(self, skillId, ownerId, slotId) -> None: ...
    def DeleteSkills(self, charId) -> None: ...
    def DeleteHtbSkills(self, charId) -> None: ...

    def UpdateSkill(self, skillId, bIsRpBonusAuto, byRpBonusType, nRemainSec, charId, skillIndex) -> None: ...
    def UpdateSkillId(self, newSkillId, charId, bySlot) -> None: ...
    def UpdateSkillTimeRemaining(self, nRemainSec, charId, skillIndex) -> None: ...
    def UpdateHtbSkillTimeRemaining(self, dwSkillTime, skillId, charId) -> None: ...
    def InsertHtbSkill(self, skillId, charId, skillIndex) -> None: ...
    def DeleteSkillBySlot(self, bySlotId, charId) -> None: ...
    def UpdateSkillIdAndBonus(self, newSkillTblidx, bRpBonusAuto, byRpBonusType, bySlotId, charId) -> None: ...


GetSkillRepository = lambda : CSkillRepository.GetInstance()
g_pSkillRepository = GetSkillRepository()
