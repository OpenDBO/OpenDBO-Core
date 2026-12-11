# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlBudokai.py

Python module, lovingly hand-ported from `DboShared/NtlShared2/NtlBudokai.cpp` (84 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlBudokai.cpp
#
#	Begin		:	2009-07-28
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Lee Ju-hyeong
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from NtlBudokai import *  # noqa: F403 (it is fine)
from time import *  # noqa: F403 (it is fine)

def GetBudokaiType(byState) -> "eBUDOKAI_TYPE":
    if byState >= BUDOKAI_STATE_JUNIOR_FIRST and byState <= BUDOKAI_STATE_JUNIOR_LAST:
        return BUDOKAI_TYPE_JUNIOR

    if byState >= BUDOKAI_STATE_ADULT_FIRST and byState <= BUDOKAI_STATE_ADULT_LAST:
        return BUDOKAI_TYPE_ADULT

    return INVALID_BUDOKAI_TYPE


# is open
def IsBudokaiOpen(byState) -> "bool":
    match byState:
        case BUDOKAI_STATE_JUNIOR_OPEN:
            case BUDOKAI_STATE_OPEN:
                return True

    return False


#-----------------------------------------------------------------------------------
#		Purpose	: 천하제일무도회의 다음주기를 알아낸다.
#		Return	:
#-----------------------------------------------------------------------------------
def CalcBudokaiNextStartTime(tmDefaultTime, byOpenTerm, byOpenDayOfWeek, byOpenHour, byOpenMinute) -> "BUDOKAITIME":
    tmPrevOpenTime = tmDefaultTime

    sPrevOpenTime: "tm" = None

    # 64bit
    errid = _localtime32_s( sPrevOpenTime, tmPrevOpenTime )
    if 0 != errid:
        return 0

    # 다음주기 첫번째 일요일 시작 시간
    tmSunday = tmPrevOpenTime
    - ( sPrevOpenTime.tm_wday * 24 * 60 * 60 + sPrevOpenTime.tm_hour * 60 * 60 + sPrevOpenTime.tm_min * 60 + sPrevOpenTime.tm_sec )
    + 7 * 24 * 60 * 60


    # 다음 천하제일 무도회 시간
    tmNextBudokaiTime = tmSunday
    + ( byOpenTerm * 7 * 24 * 60 * 60 + byOpenDayOfWeek * 24 * 60 * 60 + byOpenHour * 60 * 60 + byOpenMinute * 60 )

    return tmNextBudokaiTime
