# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlWorld.py

Python module, lovingly hand-ported from `DboShared/NtlShared2/NtlWorld.cpp` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlWorld.cpp
#
#	Begin		:	2006-11-15
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from NtlWorld import *  # noqa: F403 (it is fine)

import crtdbg  # surely this is on PyPI


#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
const char * s_game_rule_string[ GAMERULE_TYPE_COUNT ] =
    "GAMERULE_NORMAL",
    "GAMERULE_RANKBATTLE",
    "GAMERULE_BUDOKAI",
    "GAMERULE_DOJO",
    "GAMERULE_RAID",
    "GAMERULE_HUNT",
    "GAMERULE_TIMEQUEST",
    "GAMERULE_TUTORIAL",
    "GAMERULE_MINORMATCH",
    "GAMERULE_MAJORMATCH",
    "GAMERULE_FINALMATCH",
    "GAMERULE_TEINKAICHIBUDOKAI",
    "GAMERULE_TLQ",


#-----------------------------------------------------------------------------------
# 게임룰 타입 함수 정의 :
#-----------------------------------------------------------------------------------
def NtlGetGameRuleTypeString(byRuleType) -> "char":
    if byRuleType >= GAMERULE_TYPE_COUNT:
        return "UNDEFINED_GAME_RULE"

    return s_game_rule_string[ byRuleType ]


#-----------------------------------------------------------------------------------
# 트리거 오브젝트 핸들값 생성 함수
#-----------------------------------------------------------------------------------
def MakeTriggerObjectHandle(hWorldTriggerObjectOffset, dwTriggerObjectSequence) -> "HOBJECT":
    return hWorldTriggerObjectOffset + dwTriggerObjectSequence
