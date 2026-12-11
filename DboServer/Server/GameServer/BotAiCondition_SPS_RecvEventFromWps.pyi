# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_SPS_RecvEventFromWps.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_SPS_RecvEventFromWps.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTCONDITION_SPS_RECEIVEEVENTFROMWPS_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTCONDITION_SPS_RECEIVEEVENTFROMWPS_H__ = True

from BotAiCondition import *  # noqa: F403 (it is fine)


class CBotAiCondition_SPS_RecvEventFromWps(CBotAiCondition):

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

    self.m_bCreated: "bool" = None
    self.m_wpsTblidx: "TBLIDX" = None
    self.m_eventId: "DWORD" = None


# #endif
