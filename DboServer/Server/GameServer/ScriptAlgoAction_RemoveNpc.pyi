# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_RemoveNpc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_RemoveNpc.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_ACTION_REMOVE_NPC_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_ACTION_REMOVE_NPC_H__ = True

from ScriptAlgoAction import *  # noqa: F403 (it is fine)

from NtlCharacter.h_.._enum_eSPAWN_REMOVE_TYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)

class CWpsAlgoAction_RemoveNpc(CScriptAlgoAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_npcTblidx: "TBLIDX" = None

    self.m_eSpawnRemoveType: "eSPAWN_REMOVE_TYPE" = None


# #endif
