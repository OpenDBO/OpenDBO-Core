# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_PlayScene.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_PlayScene.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_PLAYSCENE_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_PLAYSCENE_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)


class CBotAiAction_PlayScene(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot, dwScriptNumber, dwSceneNumber): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnContinue(self) -> None: ...
    def OnPause(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_dwScriptNumber: "DWORD" = None
    self.m_dwSceneNumber: "DWORD" = None


# #endif
