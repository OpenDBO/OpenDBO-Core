# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlStorageGroupCharacter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlStorageGroupCharacter.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlStorageGroupCharacter.h
# Author		: HaeSung, Cho
# Copyright		: (주)NTL
# Date			: 2009. 8. 16
# Abstract		: 캐릭터 별로 묶을 수 있는 옵션들
#
# Desc         :
#

# #ifndef __NTL_STORAGE_GROUP_CHARACTER_H__  (preprocessor? i barely know her)
__NTL_STORAGE_GROUP_CHARACTER_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

from NtlStorageGroup import *  # noqa: F403 (it is fine)

class CNtlStorageGroupCharacter(CNtlStorageGroup):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "bool": ...

# #endif//__NTL_STORAGE_GROUP_CHARACTER_H__
