# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlStorageGroupAccount.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlStorageGroupAccount.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlStorageGroupAccount.h
# Author		: HaeSung, Cho
# Copyright		: (주)NTL
# Date			: 2009. 2. 5
# Abstract		: Account의 Storage group
#
# Desc         :
#

# #ifndef __NTL_STORAGE_GROUP_ACCOUNT_H__  (preprocessor? i barely know her)
__NTL_STORAGE_GROUP_ACCOUNT_H__ = True

# pragma once: Python only imports a module once, so this is now a feature
from NtlStorageGroup import *  # noqa: F403 (it is fine)

class CNtlStorageGroupAccount(CNtlStorageGroup):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "bool": ...

# #endif//__NTL_STORAGE_GROUP_ACCOUNT_H__
