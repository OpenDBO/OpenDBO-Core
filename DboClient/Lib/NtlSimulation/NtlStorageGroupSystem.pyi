# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlStorageGroupSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlStorageGroupSystem.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlStorageGroupSystem.h
# Author		: HaeSung, Cho
# Copyright		: (주)NTL
# Date			: 2009. 2. 5
# Abstract		: System의 Storage group
#
# Desc         :
#

# #ifndef __NTL_STORAGE_GROUP_SYSTEM_H__  (preprocessor? i barely know her)
__NTL_STORAGE_GROUP_SYSTEM_H__ = True

# pragma once: Python only imports a module once, so this is now a feature
from NtlStorageGroup import *  # noqa: F403 (it is fine)

class CNtlStorageGroupSystem(CNtlStorageGroup):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "bool": ...

# #endif//__NTL_STORAGE_GROUP_SYSTEM_H__
