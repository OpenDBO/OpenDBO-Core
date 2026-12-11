# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_Wait.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_Wait.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_WAIT_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_WAIT_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)


class CBotAiAction_Wait(CBotAiAction):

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

    self.m_dwTime: "DWORD" = None
    self.m_dwWaitTime: "DWORD" = None
    self.m_eEventType: "eSPS_EVENT_TYPE" = None
    self.m_eventID: "DWORD" = None
    self.m_bSetCondCount: "bool" = None
    self.m_bOperationAND: "bool" = None
    self.m_nCondCount: "int" = None


# #endif
