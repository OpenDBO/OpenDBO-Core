# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoState.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_STATE_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_STATE_H__ = True

from ScriptAlgoBase import *  # noqa: F403 (it is fine)

class CScriptAlgoStage(CScriptAlgoBase):

    # public:  (we are all consenting adults here)
    def __init__(self, byStageNumber, pOwner, controlID, lpszControlName):
        m_byStageNumber(byStageNumber),
    def CScriptAlgoBase(self, pOwner, controlID, lpszControlName):
        pass  # TODO(snake): port the rest of this

    def __del__(self):
        pass


    # public:  (we are all consenting adults here)

    def GetStageNumber(self) -> "BYTE":
        return m_byStageNumber

    # private:  (we are all consenting adults here)

    self.m_byStageNumber: "BYTE" = None


# #endif
