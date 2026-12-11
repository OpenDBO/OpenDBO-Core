# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_Speech.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_Speech.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTCONDITION_SPEECH_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTCONDITION_SPEECH_H__ = True

from BotAiCondition import *  # noqa: F403 (it is fine)
from NpcSpeechTable import *  # noqa: F403 (it is fine)

class CBotAiCondition_Speech(CBotAiCondition):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot, eSpeechType, dwCheckInterval, bDisposable, bPreCheck): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_dwTime: "DWORD" = None
    self.m_eSpeechType: "eNPC_SPEECH_TYPE" = None
    self.m_dwCheckInterval: "DWORD" = None
    self.m_bDisposable: "bool" = None
    self.m_bPreCheck: "bool" = None


# #endif
