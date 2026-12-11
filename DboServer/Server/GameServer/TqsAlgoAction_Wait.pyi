# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_Wait.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_Wait.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __TQS_ALGO_DBOG_ACTION_WAIT_H__  (preprocessor? i barely know her)
__TQS_ALGO_DBOG_ACTION_WAIT_H__ = True

from TqsAlgoAction_Base import *  # noqa: F403 (it is fine)

class CTqsAlgoAction_Wait(CTqsAlgoAction_Base):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnEnter(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_nCondCount: "int" = None

    self.m_bOperationAND: "bool" = None


# #endif
