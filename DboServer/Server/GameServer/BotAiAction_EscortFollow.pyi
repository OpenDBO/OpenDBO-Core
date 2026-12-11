# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_EscortFollow.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_EscortFollow.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_ESCORTFOLLOW_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_ESCORTFOLLOW_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)

class CBotAiAction_EscortFollow(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot, rLoc, fRadius, bRunMode, eventID): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    def MoveTowards(self, pTarget) -> "bool": ...
    def Stop(self) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_bMoving: "bool" = None
    self.m_bIsPathFindingUsed: "bool" = None
    self.m_dwFollowTime: "DWORD" = None
    self.m_dwArriveWaitTime: "DWORD" = None
    self.m_dwStopTime: "DWORD" = None
    self.m_hTarget: "HOBJECT" = None
    self.m_vDestLoc: "CNtlVector" = None
    self.m_fRadius: "float" = None
    self.m_bRunMode: "bool" = None

    self.m_eventID: "DWORD" = None
    self.m_bArrived: "bool" = None


# #endif
