# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_MobList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_MobList.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_ACTION_MOB_LIST_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_ACTION_MOB_LIST_H__ = True

from ScriptAlgoAction import *  # noqa: F403 (it is fine)


class CWpsAlgoAction_MobList(CScriptAlgoAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnEnter(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_nIndex: "int" = None

    self.m_pNode: "CControlScriptNode" = None


# #endif
