# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlStorageGroupExtra.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlStorageGroupExtra.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlStorageGroupExtra.h
# Author		: Santiago A.K.A Lothkru
# Date			: 2025/05/13
# Abstract		: Extra Storage group   (for new stuff)
#
# Desc         :
#

# #ifndef __NTL_STORAGE_GROUP_EXTRA_H__  (preprocessor? i barely know her)
__NTL_STORAGE_GROUP_EXTRA_H__ = True

# pragma once: Python only imports a module once, so this is now a feature
from NtlStorageGroup import *  # noqa: F403 (it is fine)

class CNtlStorageGroupExtra(CNtlStorageGroup):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "bool": ...

# #endif//__NTL_STORAGE_GROUP_EXTRA_H__
