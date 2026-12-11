# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/QuestRepository.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/Repository/QuestRepository.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSingleton import *  # noqa: F403 (it is fine)
from DatabaseEnv import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)

class CQuestRepository(CNtlSingleton<CQuestRepository>):

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    # public:  (we are all consenting adults here)

    def DeleteQuestItems(self, charId) -> None: ...
    def DeleteQuests(self, charId) -> None: ...

    def UpdateQuestItemAmount(self, byCurCount, charId, byPos) -> None: ...
    def InsertQuestItem(self, charId, itemTblidx, byCurCount, byPos) -> None: ...
    def DeleteQuestItem(self, charId, byPos) -> None: ...
    def UpdateQuestItemPos(self, byDestPos, charId, bySrcPos) -> None: ...
    def UpdateQuestItemPosByTblidx(self, byDestPos, charId, tblidx, bySrcPos) -> None: ...
    def DeleteQuestProgress(self, charId, questId) -> None: ...

    def UpsertQuestProgress(self, charId, questId, tcQuestInfo, taQuestInfo, tgExcCGroup, tcPreId, tcCurId, tcId, taId, userData0, userData1, userData2, userData3, exceptTcId, exceptTaId, remainTime, qState) -> None: ...


GetQuestRepository = lambda : CQuestRepository.GetInstance()
g_pQuestRepository = GetQuestRepository()
