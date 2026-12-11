# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsScriptAlgoAction_CCBD_reward.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WpsScriptAlgoAction_CCBD_reward.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_ACTION_CCBD_REWARD_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_ACTION_CCBD_REWARD_H__ = True

from ScriptAlgoAction import *  # noqa: F403 (it is fine)


class CWpsScriptAlgoAction_CCBD_reward(CScriptAlgoAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # public:  (we are all consenting adults here)

    self.m_itemTblidx: "TBLIDX" = None
    self.m_bLastStage: "bool" = None


# #endif
