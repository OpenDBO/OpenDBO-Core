# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoCondition_CheckMobGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoCondition_CheckMobGroup.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __TQS_ALGO_DBOG_CONDITION_CHECKMOBGRPUP_H__  (preprocessor? i barely know her)
__TQS_ALGO_DBOG_CONDITION_CHECKMOBGRPUP_H__ = True

from TqsAlgoCondition_Base import *  # noqa: F403 (it is fine)

class CTqsAlgoCondition_CheckMobGroup(CTqsAlgoCondition_Base):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # public:  (we are all consenting adults here)

    self.m_spawnGroupId: "SPAWNGROUPID" = None

    self.m_nCheckCount: "int" = None


# #endif
