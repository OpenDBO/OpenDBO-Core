# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoCondition_AllPlayerFaint.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoCondition_AllPlayerFaint.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_CONDITION_ALL_PLAYER_FAINT_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_CONDITION_ALL_PLAYER_FAINT_H__ = True

from ScriptAlgoCondition import *  # noqa: F403 (it is fine)

class CWpsAlgoCondition_AllPlayerFaint(CWpsAlgoCondition):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_bWpsFail: "bool" = None


# #endif
