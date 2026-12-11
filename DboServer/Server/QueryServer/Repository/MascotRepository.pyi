# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/MascotRepository.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/Repository/MascotRepository.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSingleton import *  # noqa: F403 (it is fine)
from DatabaseEnv import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlMascot import *  # noqa: F403 (it is fine)

class CMascotRepository(CNtlSingleton<CMascotRepository>):

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    # public:  (we are all consenting adults here)

    def DeleteMascots(self, charId) -> None: ...
    def InsertMascot(self, charId, bySlotId, tblidx, curVP, maxVP) -> None: ...
    def InsertMascotData(self, charId, rData) -> None: ...
    def DeleteMascotBySlot(self, charId, bySlotId) -> None: ...
    def UpdateMascotSkill(self, bySlotId, skillTblidx, charId, byMascotIndex) -> None: ...
    def UpdateMascotFusion(self, nextMascotTblidx, dwMaxVP, charId, byMascotIndex) -> None: ...
    def UpdateMascotVpExp(self, curVP, curExp, charId, bySlotId) -> None: ...


GetMascotRepository = lambda : CMascotRepository.GetInstance()
g_pMascotRepository = GetMascotRepository()
