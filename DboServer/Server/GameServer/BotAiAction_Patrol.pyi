# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_Patrol.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_Patrol.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_PATROL_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_PATROL_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)
from WayPointList import *  # noqa: F403 (it is fine)


class CBotAiAction_Patrol(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot, pathTblidx, bRunMode, fPointRadius): ...
    def __init__(self, pBot): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_pathTblidx: "TBLIDX" = None
    self.m_bRunMode: "bool" = None
    self.m_wayPointList: "CWayPointList" = None
    self.m_fPointRadius: "float" = None
    self.m_bIsScript: "bool" = None


# #endif
