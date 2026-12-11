# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_ScanTarget.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_ScanTarget.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTCONDITION_SCANTARGET_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTCONDITION_SCANTARGET_H__ = True

from BotAiCondition import *  # noqa: F403 (it is fine)


class CBotAiCondition_ScanTarget(CBotAiCondition):

    # public:  (we are all consenting adults here)

    class eBOTAI_SMARTSCAN_TYPE(IntEnum):
        BOTAI_SMARTSCAN_NORMAL = 0x0
        BOTAI_SMARTSCAN_UNDER = 0x1
        MAX_BOTAI_SMARTSCAN_OVER = 0x2

    def __init__(self, pBot, eSmartScantype, bySmartLevel): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    def ScanTarget(self, bSmartOffence) -> "bool": ...

    # private:  (we are all consenting adults here)

    self.m_dwTime: "DWORD" = None
    self.m_bySmartScantype: "BYTE" = None
    self.m_bySmartLevel: "BYTE" = None


# #endif
