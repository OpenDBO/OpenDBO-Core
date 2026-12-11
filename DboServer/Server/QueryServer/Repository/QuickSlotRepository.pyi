# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/QuickSlotRepository.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/Repository/QuickSlotRepository.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSingleton import *  # noqa: F403 (it is fine)
from DatabaseEnv import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)

class CQuickSlotRepository(CNtlSingleton<CQuickSlotRepository>):

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    # public:  (we are all consenting adults here)

    def DeleteQuickSlots(self, charId) -> None: ...
    def DeleteQuickTeleports(self, charId) -> None: ...

    def UpsertQuickSlot(self, charId, tblidx, bySlotID, byType, item) -> None: ...
    def DeleteQuickSlot(self, charId, bySlot) -> None: ...

    def LoadQuickTeleports(self, charId) -> "smart_ptr<QueryResult>": ...
    def UpsertQuickTeleport(self, charId, bySlotNum, worldTblidx, locX, locY, locZ, mapNameTblidx, day, hour, minute, month, second, year) -> None: ...
    def DeleteQuickTeleportBySlot(self, charId, bySlot) -> None: ...


GetQuickSlotRepository = lambda : CQuickSlotRepository.GetInstance()
g_pQuickSlotRepository = GetQuickSlotRepository()
