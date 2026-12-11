# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_Escort.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_Escort.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_ESCORT_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_ESCORT_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)

class CBotAiAction_Escort(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    def OnObjectMsg(self, pObjMsg) -> "int": ...

    # private:  (we are all consenting adults here)

    def StartEscort(self) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_bStartPending: "bool" = None
    self.m_eEscortType: "eESCORT_TYPE" = None
    self.m_vDestLoc: "CNtlVector" = None
    self.m_fRadius: "float" = None
    self.m_bRunMode: "bool" = None
    self.m_eventID: "DWORD" = None

# #endif
