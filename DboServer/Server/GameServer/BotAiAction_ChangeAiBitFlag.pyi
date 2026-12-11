# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_ChangeAiBitFlag.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_ChangeAiBitFlag.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_CHANGEAIBITFLAG_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_CHANGEAIBITFLAG_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)
from SPSNodeAction_ChangeAiBitFlag import *  # noqa: F403 (it is fine)

class CBotAiAction_ChangeAiBitFlag(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...
    def CopyTo(self, pTo) -> None: ...

    # public:  (we are all consenting adults here)

    def SetBitFlag(self, dwFlag) -> None: ...
    def AttackType(self, pAiState) -> "int": ...
    def FleeType(self, pAiState) -> "int": ...
    def TargettingType(self, pAiState) -> "int": ...
    def HelpType(self, pAiState) -> "int": ...
    def MoveType(self, pAiState) -> "int": ...
    def OnlySkill(self, pAiState) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_scriptnodeID: "DWORD" = None
    self.m_dwAi_Bit_Mask: "DWORD" = None
    self.m_dwAi_Bit_Flag: "DWORD" = None
    self.m_eScriptType: "CSPSNodeAction_ChangeAiBitFlag.eSCRIPTTYPE" = None


# #endif
