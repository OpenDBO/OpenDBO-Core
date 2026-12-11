# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_DestMove.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_DestMove.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_DESTMOVE_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_DESTMOVE_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)

class CBotAiAction_DestMove(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot, actionPatternIndex, byDestLocCount, pavDestLoc, bRunMode, bHaveSecondDestLoc, rSecondDestLoc): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnContinue(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...


    # private:  (we are all consenting adults here)

    self.m_actionPatternIndex: "BYTE" = None
    self.m_byDestLocCount: "BYTE" = None

    self.m_avDestLoc = [None] * DBO_MAX_NEXT_DEST_LOC_COUNT  # was sVECTOR3[DBO_MAX_NEXT_DEST_LOC_COUNT]
    self.m_vSecondDestLoc: "CNtlVector" = None

    self.m_bRunMode: "bool" = None
    self.m_bHaveSecondDestLoc: "bool" = None


# #endif
