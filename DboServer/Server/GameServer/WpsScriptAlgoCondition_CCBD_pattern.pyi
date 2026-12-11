# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsScriptAlgoCondition_CCBD_pattern.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WpsScriptAlgoCondition_CCBD_pattern.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_CONDITION_CCBD_PATTERN_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_CONDITION_CCBD_PATTERN_H__ = True

from ScriptAlgoCondition import *  # noqa: F403 (it is fine)


class CWpsScriptAlgoCondition_CCBD_pattern(CWpsAlgoCondition):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnEnter(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    def Update(self, dwTickDiff, fMultiple) -> "int": ...

    # public:  (we are all consenting adults here)

    self.m_byIndex: "BYTE" = None
    self.m_titleIdx: "TBLIDX" = None
    self.m_subTitleIdx: "TBLIDX" = None
    self.m_bUseTimeLimit: "bool" = None
    self.m_dwTimeLimit: "DWORD" = None
    self.m_scriptnodeID: "DWORD" = None
    self.m_bPacketSent: "bool" = None

    self.m_bStartTimeLimit: "bool" = None
    self.m_bTimeLimitStarted: "bool" = None
    self.m_dwTimeLimitBeginTime: "DWORD" = None


# #endif
