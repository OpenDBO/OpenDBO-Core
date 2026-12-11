# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_Look.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_Look.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_LOOK_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_LOOK_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)


class CBotAiAction_Look(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot, hTarget, dwWaitTime): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_hTarget: "HOBJECT" = None
    self.m_bIsAggroData: "bool" = None
    self.m_sAggroData: "sBOT_AGGROPOINT" = None
    self.m_dwWaitTime: "DWORD" = None
    self.m_dwTime: "DWORD" = None
    self.m_vBackupLookDir: "CNtlVector" = None

# #endif
