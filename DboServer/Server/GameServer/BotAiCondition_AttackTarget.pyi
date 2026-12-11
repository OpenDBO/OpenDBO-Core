# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_AttackTarget.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_AttackTarget.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTCONDITION_ATTACKTARGET_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTCONDITION_ATTACKTARGET_H__ = True

from BotAiCondition import *  # noqa: F403 (it is fine)


class CBotAiCondition_AttackTarget(CBotAiCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, pBot): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def OnContinue(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # protected:  (we are all consenting adults here)

    def CheckAndAttackTarget(self) -> "bool": ...

    # private:  (we are all consenting adults here)

    self.m_dwTime: "DWORD" = None
    self.m_bPartyTargetChecked: "bool" = None


# #endif
