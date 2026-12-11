# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobProjectileAttr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobProjectileAttr.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobProjectileAttr.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 11. 30
# Abstract		: Simulation object projectile attribute base class
#
# Desc         :
#


# #ifndef __NTL_SOBPROJECTILE_ATTR_H__  (preprocessor? i barely know her)
__NTL_SOBPROJECTILE_ATTR_H__ = True

from NtlSobAttr import *  # noqa: F403 (it is fine)

class CNtlSobProjectileAttr(CNtlSobAttr):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self):
        pass

    def Create(self) -> "RwBool":
        SetClassID(SLCLASS_PROJECTILE)
        return True

    def Destroy(self) -> None:
        pass

    # public:  (we are all consenting adults here)


# #endif
