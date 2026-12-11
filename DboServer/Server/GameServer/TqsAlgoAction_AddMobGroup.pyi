# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_AddMobGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_AddMobGroup.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __TQS_ALGO_DBOG_ACTION_ADDMOBGROUP_H__  (preprocessor? i barely know her)
__TQS_ALGO_DBOG_ACTION_ADDMOBGROUP_H__ = True

from TqsAlgoAction_Base import *  # noqa: F403 (it is fine)

from NtlBattle.h_.._enum_eNPC_NEST_TYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)

class CTqsAlgoAction_AddMobGroup(CTqsAlgoAction_Base):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_spawnGroupId: "SPAWNGROUPID" = None

    self.m_vLoc: "CNtlVector" = None
    self.m_vDir: "CNtlVector" = None

    self.m_bRespawn: "bool" = None

    self.m_dwPlayScriptNumber: "DWORD" = None

    self.m_dwPlayScriptScene: "DWORD" = None

    self.m_bySpawnFuncFlag: "BYTE" = None

    self.m_byImmortalMode: "BYTE" = None  # by daneos


# #endif
