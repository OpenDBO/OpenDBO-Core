# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_ChangeTimidAttribute.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_ChangeTimidAttribute.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_CHANGETIMIDATTRIBUTE_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_CHANGETIMIDATTRIBUTE_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)

class CBotAiAction_ChangeTimidAttribute(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    # private:  (we are all consenting adults here)

    self.m_eTimidType: "eTIMID_TYPE" = None
    self.m_fRange: "float" = None


# #endif
