# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoCondition_RecvSpsEvent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoCondition_RecvSpsEvent.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __TQS_ALGO_DBOG_CONDITION_RECV_SPS_EVENT_H__  (preprocessor? i barely know her)
__TQS_ALGO_DBOG_CONDITION_RECV_SPS_EVENT_H__ = True

from TqsAlgoCondition_Base import *  # noqa: F403 (it is fine)


class CTqsAlgoCondition_RecvSpsEvent(CTqsAlgoCondition_Base):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_targetTblidx: "TBLIDX" = None

    self.m_eventID: "DWORD" = None

    self.m_dwTime: "DWORD" = None


# #endif
