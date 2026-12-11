# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_Rotate.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_Rotate.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_ROTATE_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_ROTATE_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)


class CBotAiAction_Rotate(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot, rRotateDir): ...
    def __init__(self, pBot): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_vRotateDir: "CNtlVector" = None


# #endif
