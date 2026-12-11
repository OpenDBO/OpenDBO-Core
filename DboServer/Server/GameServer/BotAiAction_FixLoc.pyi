# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_FixLoc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_FixLoc.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_FIXLOC_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_FIXLOC_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)

class CBotAiAction_FixLoc(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnContinue(self) -> None: ...
    def OnPause(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # protected:  (we are all consenting adults here)

    def FixLoc(self, dwTickTime) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_dwTime: "DWORD" = None


# #endif
