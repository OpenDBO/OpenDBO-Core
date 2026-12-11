# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_If.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_If.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_ACTION_IF_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_ACTION_IF_H__ = True

from ScriptAlgoAction import *  # noqa: F403 (it is fine)


class CWpsAlgoAction_If(CScriptAlgoAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_bOperationAND: "bool" = None

    self.m_bReverse: "bool" = None


# #endif
