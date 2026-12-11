# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeCondition_RecvEventFromTQS.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/AISNodeCondition_RecvEventFromTQS.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_AISONODE_CONDITION_RECVEVENTFROMTQS__  (preprocessor? i barely know her)
__SERVER_AISONODE_CONDITION_RECVEVENTFROMTQS__ = True


from ControlScriptNodeCondition import *  # noqa: F403 (it is fine)


class CAISNodeCondition_RecvEventFromTQS(CControlScriptNodeCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    # public:  (we are all consenting adults here)

    self.m_eventId: "DWORD" = None



# #endif
