# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_Wander.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_Wander.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_WANDER_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_WANDER_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)


class CBotAiAction_Wander(CBotAiAction):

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

    def Wander(self, dwTickTime) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_dwTime: "DWORD" = None


# #endif
