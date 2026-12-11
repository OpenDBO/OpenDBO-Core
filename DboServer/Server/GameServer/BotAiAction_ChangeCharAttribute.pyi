# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_ChangeCharAttribute.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_ChangeCharAttribute.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_CHANGECHARATTRIBUTE_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_CHANGECHARATTRIBUTE_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)

class CBotAiAction_ChangeCharAttribute(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    # private:  (we are all consenting adults here)

    self.m_bUseNickname: "bool" = None
    self.m_nicknameTblidx: "TBLIDX" = None
    self.m_bySizeRate: "BYTE" = None
    self.m_byImmortalMode: "BYTE" = None


# #endif
