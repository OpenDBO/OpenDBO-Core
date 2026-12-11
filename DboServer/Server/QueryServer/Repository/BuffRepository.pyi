# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/BuffRepository.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/Repository/BuffRepository.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSingleton import *  # noqa: F403 (it is fine)
from DatabaseEnv import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)

class CBuffRepository(CNtlSingleton<CBuffRepository>):

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    # public:  (we are all consenting adults here)

    def DeleteBuffs(self, charId) -> None: ...
    def DeleteBuff(self, charId, buffIndex) -> None: ...

    def InsertBuff(self, charId, sourceTblidx, bySourceType, buffIndex, byBuffGroup, dwInitialDuration, dwTimeRemaining, effectValue1, effectValue2, arg1_0, arg1_1, arg1_2, arg2_0, arg2_1, arg2_2) -> None: ...

    def UpdateBuffTime(self, dwTimeRemaining, arg1_1, arg1_2, charId, buffIndex) -> None: ...


GetBuffRepository = lambda : CBuffRepository.GetInstance()
g_pBuffRepository = GetBuffRepository()
