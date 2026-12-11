# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_NavMove.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_NavMove.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_NAVMOVE_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_NAVMOVE_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)

class CBotAiAction_NavMove(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot, rDestLoc, bRunMode, bHaveSecondDestLoc, rSecondDestLoc, rDestDir, fMoveSpeed): ...
    def __init__(self, pBot): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnEnter(self) -> None: ...
    def OnContinue(self) -> None: ...
    def OnPause(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # protected:  (we are all consenting adults here)

    def DoNavMove(self) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_vDestLoc: "CNtlVector" = None
    self.m_vSecondDestLoc: "CNtlVector" = None
    self.m_vDestDir: "CNtlVector" = None
    self.m_bRunMode: "bool" = None
    self.m_bHaveSecondDestLoc: "bool" = None
    self.m_bRes: "bool" = None
    self.m_fMoveSpeed: "float" = None


# #endif
