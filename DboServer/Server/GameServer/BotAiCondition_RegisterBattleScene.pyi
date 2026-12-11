# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_RegisterBattleScene.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_RegisterBattleScene.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTCONDITION_REGISTERBATTLESCENE_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTCONDITION_REGISTERBATTLESCENE_H__ = True

from BotAiCondition import *  # noqa: F403 (it is fine)


class CBotAiCondition_RegisterBattleScene(CBotAiCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, pBot): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_ePlayType: "eSPS_BS_PLAY_TYPE" = None


# #endif
