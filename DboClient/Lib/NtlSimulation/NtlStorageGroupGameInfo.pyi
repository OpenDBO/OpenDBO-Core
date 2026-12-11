# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlStorageGroupGameInfo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlStorageGroupGameInfo.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlStorageGroupGameInfo.h
# Author		: HaeSung, Cho
# Copyright		: (주)NTL
# Date			: 2009. 2. 5
# Abstract		: GameInfo 의 관련 Unit들
#
# Desc         :
#

# #ifndef __NTL_STORAGE_GROUP_GAMEINFO_H__  (preprocessor? i barely know her)
__NTL_STORAGE_GROUP_GAMEINFO_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

from NtlStorageGroup import *  # noqa: F403 (it is fine)

class CNtlStorageGroupGameInfo(CNtlStorageGroup):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "bool": ...

# #endif//__NTL_STORAGE_GROUP_GAMEINFO_H__
