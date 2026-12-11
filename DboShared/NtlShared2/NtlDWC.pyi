# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlDWC.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlDWC.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSharedDef import *  # noqa: F403 (it is fine)

#-----------------------------------------------------------------------------------
# DWC 2.12.2014
#-----------------------------------------------------------------------------------
MAX_DWC_COUNT = 30
MAX_DWC_ADMISSION_CONDITION_COUNT = 10
MAX_DWC_REWARD_COUNT = 4
MAX_DWC_MISSION_COUNT_PER_SCENARIO = 5



class eDWC_REWARD_GRADE(IntEnum):
    DWC_REWARD_GRADE_NORMAL = auto()
    DWC_REWARD_GRADE_SUPERIOR = auto()
    DWC_REWARD_GRADE_EXCELLENT = auto()
    DWC_REWARD_GRADE_RARE = auto()
    DWC_REWARD_GRADE_LEGENDARY = auto()

    MAX_DWC_REWARD_GRADE_COUNT = auto()
    INVALID_DWC_REWARD_GRADE = 0xff

class eDWC_REWARD_TYPE(IntEnum):
    DWC_REWARD_TITLE = auto()
    DWC_REWARD_ITEM = auto()
    DWC_REWARD_TYPE_COUNT = auto()

    INVALID_DWC_REWARD_TYPE = 0xff


@dataclass  # was a struct
class sDWC_MISSION_DATA:
    self.byRewardGrade: "BYTE" = None
    self.wClearCount: "WORD" = None

@dataclass  # was a struct
class sDWCMISSION_REWARD_ENTITY:
    self.byType: "BYTE" = None
    self.tblidx: "TBLIDX" = None
    self.byValue: "BYTE" = None


@dataclass  # was a struct
class sDWCMISSION_REWARD:
    self.cardNameTblidx: "TBLIDX" = None
    self.byRequireCount: "BYTE" = None
    self.fAcquireRate: "float" = None
    self.asBasicReward = [None] * MAX_DWC_REWARD_COUNT  # was sDWCMISSION_REWARD_ENTITY[MAX_DWC_REWARD_COUNT]
    self.asRepeatReward = [None] * MAX_DWC_REWARD_COUNT  # was sDWCMISSION_REWARD_ENTITY[MAX_DWC_REWARD_COUNT]


@dataclass  # was a struct
class sDWC_SCENARIO_DATA:
    self.dwcTblidx: "TBLIDX" = None
    self.asMission = [None] * MAX_DWC_MISSION_COUNT_PER_SCENARIO  # was sDWC_MISSION_DATA[MAX_DWC_MISSION_COUNT_PER_SCENARIO]

@dataclass  # was a struct
class sDWC_SCENARIO_INFO:
    self.dwcTblidx: "TBLIDX" = None
    self.asMission = [None] * MAX_DWC_MISSION_COUNT_PER_SCENARIO  # was sDWC_MISSION_DATA[MAX_DWC_MISSION_COUNT_PER_SCENARIO]

@dataclass  # was a struct
class sDWC_WORLD_COUNT_INFO:
    self.tblidx: "TBLIDX" = None
    self.wUseCount: "WORD" = None

# GU_ACHIEVEMENTS_COMPLETE_INFO carries the completed achievements as bit chunks
DWC_ACHIEVEMENT_INFO_BYTE_COUNT = 200
DWC_ACHIEVEMENT_INFO_BIT_COUNT = DWC_ACHIEVEMENT_INFO_BYTE_COUNT * 8

# Achievements used as DWC admission conditions (sDWC_TBLDAT::aConditionTblidx)
class eDWC_CONDITION(IntEnum):
    DWC_CONDITION_COMPLETE_10_QUESTS = 1
    DWC_CONDITION_CLEAR_DWC_SCENARIO_1 = 50
    DWC_CONDITION_LEARN_KI_GATHERING = 100
    DWC_CONDITION_CLEAR_DWC_SCENARIO_2 = 150
    DWC_CONDITION_COMPLETE_3_TMQ = 200
    DWC_CONDITION_DEFEAT_UD_BOSS_3_TIMES = 250

DWC_CONDITION_QUEST_COUNT = 10

# The dwc npcs give a quest of this category that sends the avatar into the first dwc
DWC_QUEST_CATEGORY = 20
DWC_QUEST_FIRST_DWC = 1
