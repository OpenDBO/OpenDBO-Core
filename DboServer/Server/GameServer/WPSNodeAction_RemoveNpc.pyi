# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_RemoveNpc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_RemoveNpc.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_REMOVENPC__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_REMOVENPC__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)

from NtlCharacter.h_.._enum_eSPAWN_REMOVE_TYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)

class CWPSNodeAction_RemoveNpc(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...

    # public:  (we are all consenting adults here)

    self.m_npcTblidx: "TBLIDX" = None

    self.m_eSpawnRemoveType: "eSPAWN_REMOVE_TYPE" = None



# #endif
