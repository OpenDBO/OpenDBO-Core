# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiState_Return.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiState_Return.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOT_STATE_RETURN_H__  (preprocessor? i barely know her)
__AI_DBOG_BOT_STATE_RETURN_H__ = True

from BotAiState import *  # noqa: F403 (it is fine)

class CBotAiState_Return(CBotAiState):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot, eReturnMode, rReturnLoc, rReturnDir): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...


    # public:  (we are all consenting adults here)

    # OnUpdate_ComebackRun;
    # OnUpdate_NormalWalk;
    # OnUpdate_NormalRun;
    # Soloist_ComebackRun;
    # Party_ComebackRun;
    # Soloist_Normal;
    # Party_Normal;
    # Move;
    # Action_ComebackRun;

    # private:  (we are all consenting adults here)

    self.m_vReturnLoc: "CNtlVector" = None
    self.m_vReturnDir: "CNtlVector" = None
    self.m_eReturnMode: "eBOT_RETURNMODE" = None
    self.m_IsBotInit: "bool" = None
    self.m_qwCharConditionFlag: "QWORD" = None
    self.m_fRunSpeed: "float" = None
    self.m_fWalkSpeed: "float" = None
    self.m_bIsScan: "bool" = None


# #endif
