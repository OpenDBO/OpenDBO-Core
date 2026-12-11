# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeAction_RemoveMobGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeAction_RemoveMobGroup.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TQSONODE_ACTION_REMOVEMOBGROUP__  (preprocessor? i barely know her)
__SERVER_TQSONODE_ACTION_REMOVEMOBGROUP__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)
from NtlCharacter.h_.._enum_eSPAWN_REMOVE_TYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)

class CTQSNodeAction_RemoveMobGroup(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...


    # public:  (we are all consenting adults here)

    self.m_spawnGroupId: "SPAWNGROUPID" = None

    self.m_eSpawnRemoveType: "eSPAWN_REMOVE_TYPE" = None



# #endif
