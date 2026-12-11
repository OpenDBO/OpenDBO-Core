# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlStatistics.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlStatistics.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlStatistics.h
#
#	Begin		:	2009-08-02
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)

from Utils import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class sDBO_MONSTER_STATISTICS:
    def __init__(self):
        Reset()

    def Reset(self) -> None:
        mobTblidx = INVALID_TBLIDX
        byMobGrade = MOB_GRADE_UNKNOWN
        dwSpawnCount = 0
        dwFaintCount = 0

    sDBO_MONSTER_STATISTICS& operator+=(sDBO_MONSTER_STATISTICS rStatistics)
        dwSpawnCount = UnsignedSafeIncrease(dwSpawnCount, rStatistics.dwSpawnCount)
        dwFaintCount = UnsignedSafeIncrease(dwFaintCount, rStatistics.dwFaintCount)

        return *self

    self.mobTblidx: "TBLIDX" = None
    self.byMobGrade: "BYTE" = None
    self.dwSpawnCount: "DWORD" = None
    self.dwFaintCount: "DWORD" = None

DBO_MONSTER_STATISTICS_COUNT_PER_GRADE = 50
DBO_MONSTER_STATISTICS_COUNT_FOR_BOSS_OR_HIGHER_GRADE = 120
DBO_MAX_MONSTER_STATISTICS_COUNT_PER_PACKET = 200
DBO_MAX_MONSTER_STATISTICS_PACKET_COUNT_PER_FLUSH = 10
