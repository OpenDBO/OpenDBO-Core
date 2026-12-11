# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_While.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_While.h` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_ACTION_WHILE_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_ACTION_WHILE_H__ = True

from ScriptAlgoAction import *  # noqa: F403 (it is fine)

class CWpsAlgoAction_While(CScriptAlgoAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...


    # private:  (we are all consenting adults here)

    self.m_scriptnodeID: "DWORD" = None


# #endif
