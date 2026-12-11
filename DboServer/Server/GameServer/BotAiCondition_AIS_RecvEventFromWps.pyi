# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_AIS_RecvEventFromWps.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_AIS_RecvEventFromWps.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTCONDITION_AIS_RECEIVEEVENTFROMWPS_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTCONDITION_AIS_RECEIVEEVENTFROMWPS_H__ = True

from BotAiCondition import *  # noqa: F403 (it is fine)


class CBotAiCondition_AIS_RecvEventFromWps(CBotAiCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, pBot): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...
    def CopyTo(self, pTo) -> None: ...

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...
    def OnObjectMsg(self, pObjMsg) -> "int": ...


    # private:  (we are all consenting adults here)

    self.m_wpsTblidx: "TBLIDX" = None
    self.m_eventId: "DWORD" = None
    self.m_scriptnodeID: "DWORD" = None


# #endif
