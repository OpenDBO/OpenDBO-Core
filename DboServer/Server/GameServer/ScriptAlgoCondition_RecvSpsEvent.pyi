# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoCondition_RecvSpsEvent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoCondition_RecvSpsEvent.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_CONDITION_RECV_SPS_EVENT_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_CONDITION_RECV_SPS_EVENT_H__ = True

from ScriptAlgoCondition import *  # noqa: F403 (it is fine)


class CWpsAlgoCondition_RecvSpsEvent(CWpsAlgoCondition):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    def OnObjectMsg(self, pObjMsg) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_targetTblidx: "TBLIDX" = None

    self.m_eventID: "DWORD" = None

    self.m_dwTime: "DWORD" = None


# #endif
