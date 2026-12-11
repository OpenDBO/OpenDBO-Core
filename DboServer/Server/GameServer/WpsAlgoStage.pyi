# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsAlgoStage.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WpsAlgoStage.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_STATE_STAGE_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_STATE_STAGE_H__ = True

from ScriptAlgoState import *  # noqa: F403 (it is fine)


class CWpsAlgoStage(CScriptAlgoStage):

    # public:  (we are all consenting adults here)
    def __init__(self, byStageNumber, pOwner): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    def AddCCBDPattern(self, byIndex, pPattern) -> None: ...
    def GetCCBDPattern(self, byIndex) -> "CControlState": ...
    def RemCCBDPattern(self, byIndex) -> None: ...

    def InitMobList(self) -> None: ...
    def SetMobList(self, pNode, nIndex) -> None: ...

    def GetMobList(self, nIndex) -> "CControlScriptNode":
        return m_vecMobList[nIndex]

    # private:  (we are all consenting adults here)

    dict m_ccbdPattern

    list m_vecMobList


# #endif
