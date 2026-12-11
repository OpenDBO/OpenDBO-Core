# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeAction_AddMobGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeAction_AddMobGroup.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TQSONODE_ACTION_ADDMOBGROUP__  (preprocessor? i barely know her)
__SERVER_TQSONODE_ACTION_ADDMOBGROUP__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)

class CTQSNodeAction_AddMobGroup(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...

    def Init(self) -> None: ...


    # public:  (we are all consenting adults here)

    self.m_spawnGroupId: "SPAWNGROUPID" = None

    self.m_vLoc: "CNtlVector" = None
    self.m_vDir: "CNtlVector" = None

    self.m_bRespawn: "bool" = None

    self.m_dwPlayScriptNumber: "DWORD" = None

    self.m_dwPlayScriptScene: "DWORD" = None

    self.m_bySpawnFuncFlag: "BYTE" = None

    self.m_byImmortalMode: "BYTE" = None  # by daneos



# #endif
