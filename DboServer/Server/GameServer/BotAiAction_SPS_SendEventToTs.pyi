# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_SPS_SendEventToTs.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_SPS_SendEventToTs.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_SPSSENDEVENTTOTS_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_SPSSENDEVENTTOTS_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)
from SPSNodeAction_SendEventToTs import *  # noqa: F403 (it is fine)

class CBotAiAction_SPS_SendEventToTs(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_eTriggerType: "CSPSNodeAction_SendEventToTs.eTRIGGER_TYPE" = None
    self.m_eventId: "DWORD" = None


# #endif
