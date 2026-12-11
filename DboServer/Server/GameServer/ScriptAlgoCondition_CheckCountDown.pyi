# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoCondition_CheckCountDown.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoCondition_CheckCountDown.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_CONDITION_CHECK_COUNTDOWN_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_CONDITION_CHECK_COUNTDOWN_H__ = True

from ScriptAlgoCondition import *  # noqa: F403 (it is fine)


class CWpsAlgoCondition_CheckCountDown(CWpsAlgoCondition):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_dwWaitTime: "DWORD" = None

    self.m_bStarted: "bool" = None  # countdown sent to the players


# #endif
