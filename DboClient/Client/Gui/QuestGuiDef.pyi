# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuestGuiDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/QuestGuiDef.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: QuestGuiDef.h
# Desc: Quest 공통 Define
#
# 2006.11.8 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __QUEST_GUI_DEF_H__  (preprocessor? i barely know her)
__QUEST_GUI_DEF_H__ = True

QUEST_MAX_REWARD_SLOT = 4
QUEST_MAX_TOTAL_REWARD_SLOT = 8

QUEST_REWARD_ICONNAME_EXP = "reward_exp.png"
QUEST_REWARD_ICONNAME_ZENY = "reward_money.png"
QUEST_REWARD_ICONNAME_CLASS = "I_Class.png"
QUEST_REWARD_ICONNAME_PROB = "reward_probability.png"
QUEST_REWARD_ICONNAME_REPUTATION = "reward_reputation.png"
QUEST_REWARD_ICONNAME_CHANGE_ADULT = "reward_adultchange.png"
QUEST_REWARD_ICONNAME_GET_CONVERT_CLASS_RIGHT = "reward_classchange.png"

QUEST_REWARDSLOT_X = 80
QUEST_REWARDSLOT_Y = 419
QUEST_REWARDSLOT_X_DIFF = 40
QUEST_REWARDSLOT_Y2 = 457

QUEST_MAX_GOAL_COUNT = 3

QUEST_TITLE_COLOR = RGB(250,210,69)
QUEST_TEXT_COLOR = RGB(0xFF,0xFF,0xFF)

# #endif//__QUEST_GUI_DEF_H__
