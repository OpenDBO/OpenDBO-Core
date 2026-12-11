# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_Attack.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_Attack.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_ATTACK_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_ATTACK_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)
from AISNodeAction_AddMob import *  # noqa: F403 (it is fine)

CCharacter = object  # forward declaration (python: "what is a forward declaration")

class CBotAiAction_Attack(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot, hTarget): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnContinue(self) -> None: ...
    def OnPause(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # public:  (we are all consenting adults here)

    def BreakUp(self, dwTickTime, fMultiple) -> "int": ...

    def ObjTypeBreakUp(self, pTarget) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_hTarget: "HOBJECT" = None
    self.m_dwAttackTime: "DWORD" = None
    self.m_dwMoveTime: "DWORD" = None
    self.m_bAttackCanceled: "bool" = None


# #endif
