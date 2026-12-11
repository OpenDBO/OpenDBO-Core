# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoCondition.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoCondition.h` (19 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_CONDITION_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_CONDITION_H__ = True

from ScriptAlgoBase import *  # noqa: F403 (it is fine)

class CWpsAlgoCondition(CScriptAlgoBase):

    # public:  (we are all consenting adults here)
    def __init__(self, pOwner, controlID, lpszControlName):
        def CScriptAlgoBase(self, pOwner, controlID, lpszControlName):
            pass  # TODO(snake): port the rest of this

    def __del__(self):
        pass


# #endif
