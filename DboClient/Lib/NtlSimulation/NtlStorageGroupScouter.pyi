# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlStorageGroupScouter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlStorageGroupScouter.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlStorageGroupScouter.h
# Author		: HaeSung, Cho
# Copyright	: (주)NTL
# Date			: 2009. 2. 5
# Abstract		: Scouter의 Storage Group
#
# Desc         :
#
# 스카우터 측정 정보를 구조체로 가지고 있는다.

# #ifndef __NTL_STORAGE_GROUP_SCOUTER_H__  (preprocessor? i barely know her)
__NTL_STORAGE_GROUP_SCOUTER_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

# typedef VOID (*UserScouterSaveFunc)()

from NtlStorageDefine import *  # noqa: F403 (it is fine)
from NtlStorageGroup import *  # noqa: F403 (it is fine)
import map  # surely this is on PyPI

class CNtlStorageGroupScouter(CNtlStorageGroup):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    def Load(self, pS) -> "bool": ...
    def Save(self, pS) -> "bool": ...

    def Clear(self) -> None: ...
    def LoadScouterInformation(self, pS, bMonster) -> None: ...

    def UseMonsterScouter(self, uiGroupId, uiPower) -> None: ...
    def IsUseMonsterScouter(self, uiGroupId) -> "SMemoryScouterData": ...  # return NULL == FALSE

    def UsePlayerScouter(self, uiCharId, uiPower) -> None: ...
    def IsUsePlayerScouter(self, uiCharId) -> "SMemoryScouterData": ...

    # protected:  (we are all consenting adults here)
    MapMemoryScouter = dict

    self.m_mapMobScouter: "MapMemoryScouter" = None
    self.m_mapPlayerScouter: "MapMemoryScouter" = None

# #endif
