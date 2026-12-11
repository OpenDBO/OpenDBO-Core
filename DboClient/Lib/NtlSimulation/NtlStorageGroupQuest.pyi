# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlStorageGroupQuest.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlStorageGroupQuest.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlStorageGroupQuest.h
# Author		: HaeSung, Cho
# Copyright		: (주)NTL
# Date			: 2009. 2. 5
# Abstract		: 플레이어의 퀘스트 정보를 보관하고 있는 Quest Group
#
# Desc         :
#

# #ifndef __NTL_STORAGE_GROUP_QUEST_H__  (preprocessor? i barely know her)
__NTL_STORAGE_GROUP_QUEST_H__ = True

# typedef VOID (*UserQuestSaveFunc)()

# pragma once: Python only imports a module once, so this is now a feature

from NtlStorageDefine import *  # noqa: F403 (it is fine)
from NtlStorageGroup import *  # noqa: F403 (it is fine)

class CNtlStorageGroupQuest(CNtlStorageGroup):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Clear(self) -> None: ...

    def Load(self, pS) -> "bool": ...
    def Save(self, pS) -> "bool": ...

    def IndicateQuest(self, uiID, bIndicate) -> None: ...
    def NewQuest(self, uiID, bNew) -> None: ...
    def GetQuestData(self, uiID) -> "SMemoryQuestData": ...

    def LoadQuestInfomation(self, pS) -> None: ...

    # protected:  (we are all consenting adults here)
    MapMemoryQuest = dict
    self.m_mapQuest: "MapMemoryQuest" = None

# #endif//__NTL_STORAGE_GROUP_QUEST_H__
