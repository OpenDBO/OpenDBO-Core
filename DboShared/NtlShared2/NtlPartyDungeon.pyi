# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPartyDungeon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPartyDungeon.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlPartyDungeon.h
#
#	Begin		:	2008-07-22
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Chung, Doo-Sup (mailto:john@ntl-inc.com)
#
#	Desc		:
#
#***********************************************************************************
# pragma once: Python only imports a module once, so this is now a feature

from NtlSharedType import *  # noqa: F403 (it is fine)

class ePARTY_DUNGEON_STATE(IntEnum):
    PARTY_DUNGEON_STATE_NORMAL = auto()  # normal
    PARTY_DUNGEON_STATE_HARD = auto()  # hard
    PARTY_DUNGEON_STATE_LEGENDARY = auto()  # legendary (new)
    PARTY_DUNGEON_STATE_HERO = auto()  # hero

    PARTY_DUNGEON_STATE_FIRST = PARTY_DUNGEON_STATE_NORMAL
    PARTY_DUNGEON_STATE_LAST = PARTY_DUNGEON_STATE_HERO

    PARTY_DUNGEON_STATE_INVALID = 0xFF



NTL_MIN_MEMBER_IN_DUNGEON = 1
NTL_MIN_DUNGEON_CHECK_TIME = 1 * 1000
NTL_MIN_DUNGEON_PARTYOUT_TIME = 30 * 1000



#-----------------------------------------------------------------------------
# TLQ Define

# TLQ Rule State Type
class eTLQ_STATE_TYPE(IntEnum):
    TLQ_STATE_WAIT = auto()  # TLQ 생성 및 플레이어 진입 대기
    TLQ_STATE_PREPARE = auto()  # 플레이어 진입후 WPS 실행
    TLQ_STATE_RUN = auto()  # 플레이 상태
    TLQ_STATE_FAIL = auto()  # 실패
    TLQ_STATE_END = auto()  # 정상 종료

    TLQ_STATE_COUNT = auto()

#-----------------------------------------------------------------------------
