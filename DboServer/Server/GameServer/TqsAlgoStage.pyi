# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoStage.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoStage.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __TQS_SCRIPT_ALGO_DBOG_STAGE_H__  (preprocessor? i barely know her)
__TQS_SCRIPT_ALGO_DBOG_STAGE_H__ = True

from TqsAlgoBase import *  # noqa: F403 (it is fine)


class CTqsAlgoStage(CTqsAlgoBase):

    # public:  (we are all consenting adults here)

    def __init__(self, byStageNumber, pOwner, controlID, lpszControlName): ...

    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...


    # public:  (we are all consenting adults here)

    def GetStageNumber(self) -> "BYTE":
        return m_byStageNumber

    # private:  (we are all consenting adults here)

    self.m_byStageNumber: "BYTE" = None


# #endif
