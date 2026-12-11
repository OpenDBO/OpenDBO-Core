# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_PetFollow.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_PetFollow.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_PETFOLLOW_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_PETFOLLOW_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)


class CBotAiAction_PetFollow(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot, hTarget, vDestLoc): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_hTarget: "HOBJECT" = None
    self.m_vDestLoc: "CNtlVector" = None
    self.m_dwElapsedTimeSincedNextMovementApplied: "DWORD" = None
    self.m_bIsPathFindingUsed: "bool" = None


# #endif
