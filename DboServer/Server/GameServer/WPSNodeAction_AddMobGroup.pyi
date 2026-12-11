# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_AddMobGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_AddMobGroup.h` (89 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_ADDMOBGROUP__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_ADDMOBGROUP__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)
import map  # surely this is on PyPI

CNtlVector = object  # forward declaration (python: "what is a forward declaration")
from NtlBattle.h_.._enum_eNPC_NEST_TYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)

class CWPSNodeAction_AddMobGroup(CControlScriptNodeAction):

    class eBIND_STR_STATE(IntEnum):
        BIND_STR_STATE_START = auto()
        BIND_STR_STATE_LEFT = auto()
        BIND_STR_STATE_EQUAL = auto()
        BIND_STR_STATE_RIGHT = auto()
        BIND_STR_STATE_COMMA = auto()
        INVALID_BIND_STR_STATE = 0xFF

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...

    def CheckParameter(self) -> "bool": ...

    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def ReadBindList(self) -> None: ...

    # public:  (we are all consenting adults here)

    self.m_strBindMob: "str" = None

    self.m_spawnGroupId: "SPAWNGROUPID" = None

    self.m_vLoc: "CNtlVector" = None
    self.m_vDir: "CNtlVector" = None

    self.m_dwPlayScriptNumber: "DWORD" = None
    self.m_dwPlayScriptScene: "DWORD" = None
    self.m_dwAIScriptNumber: "DWORD" = None
    self.m_dwAIScriptScene: "DWORD" = None

    self.m_qwCharConditionFlag: "QWORD" = None

    self.m_bySpawnFuncFlag: "BYTE" = None

    self.m_nBindMobList: "int" = None
    dict m_mapBindMob

    self.m_dropItem_ProbabilityTblidx: "TBLIDX" = None

    self.m_bPartyLeader: "bool" = None
    self.m_partyId: "PARTYID" = None

    self.m_bExecuterTargetFix: "bool" = None

    self.m_byImmortalMode: "BYTE" = None

    self.m_eNestType: "eNPC_NEST_TYPE" = None

    self.m_byNestRange: "BYTE" = None

    self.m_faintBuffIndex: "TBLIDX" = None

    self.m_byFaintBuffApplyType: "BYTE" = None

    self.m_fFaintBuffRange: "float" = None



# #endif
