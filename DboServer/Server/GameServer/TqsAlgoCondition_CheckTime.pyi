# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoCondition_CheckTime.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoCondition_CheckTime.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __TQS_ALGO_DBOG_CONDITION_CHECKTIME_H__  (preprocessor? i barely know her)
__TQS_ALGO_DBOG_CONDITION_CHECKTIME_H__ = True

from TqsAlgoCondition_Base import *  # noqa: F403 (it is fine)

class CTqsAlgoCondition_CheckTime(CTqsAlgoCondition_Base):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_dwWaitTime: "DWORD" = None


# #endif
