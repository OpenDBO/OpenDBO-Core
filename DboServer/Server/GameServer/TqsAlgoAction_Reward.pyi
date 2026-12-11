# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_Reward.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_Reward.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __TQS_ALGO_DBOG_ACTION_REWARD_H__  (preprocessor? i barely know her)
__TQS_ALGO_DBOG_ACTION_REWARD_H__ = True

from TqsAlgoAction_Base import *  # noqa: F403 (it is fine)


class CTqsAlgoAction_Reward(CTqsAlgoAction_Base):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnEnter(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_byTriggerType: "BYTE" = None

    self.m_teid: "WORD" = None

    self.m_dwWaitTime: "DWORD" = None


# #endif
