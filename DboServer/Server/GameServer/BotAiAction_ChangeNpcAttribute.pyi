# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_ChangeNpcAttribute.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_ChangeNpcAttribute.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_CHANGENPCATTRIBUTE_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_CHANGENPCATTRIBUTE_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)

class CBotAiAction_ChangeNpcAttribute(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    # private:  (we are all consenting adults here)

    self.m_bApplyRelationPc: "bool" = None
    self.m_eRelationPc: "eRELATION_TYPE" = None


# #endif
