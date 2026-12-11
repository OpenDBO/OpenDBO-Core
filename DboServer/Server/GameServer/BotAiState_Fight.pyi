# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiState_Fight.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiState_Fight.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOT_STATE_FIGHT_H__  (preprocessor? i barely know her)
__AI_DBOG_BOT_STATE_FIGHT_H__ = True

from BotAiState import *  # noqa: F403 (it is fine)
from BotAiBase_FirstProcList import *  # noqa: F403 (it is fine)

class CBotAiState_Fight(CBotAiState):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot, hTarget): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnContinue(self) -> None: ...
    def OnPause(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # public:  (we are all consenting adults here)

    def SetCompulsionTarget(self, hTarget) -> None:
        m_hCompulsionTarget = hTarget
    def GetCompulsionTarget(self) -> "HOBJECT":
        return m_hCompulsionTarget

    # private:  (we are all consenting adults here)

    self.m_cFirstProcList: "CBotAiBase_FirstProcList" = None
    self.m_hTarget: "HOBJECT" = None
    self.m_hCompulsionTarget: "HOBJECT" = None
    self.m_dwTime: "DWORD" = None
    self.m_dwDelayTime: "DWORD" = None
    self.m_bIsOnlySkill: "bool" = None


# #endif
