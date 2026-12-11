# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_AddNpc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_AddNpc.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_ACTION_ADDNPC_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_ACTION_ADDNPC_H__ = True

from ScriptAlgoAction import *  # noqa: F403 (it is fine)

class CWpsAlgoAction_AddNpc(CScriptAlgoAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_npcTblidx: "TBLIDX" = None

    self.m_vLoc: "CNtlVector" = None

    self.m_vDir: "CNtlVector" = None

    self.m_bUseLocVar: "bool" = None

    self.m_strLocVar: "str" = None

    self.m_strDirVar: "str" = None

    self.m_bySpawnFuncFlag: "BYTE" = None  # eSPAWN_FUNC_FLAG

    self.m_dwPlayScriptNumber: "DWORD" = None

    self.m_dwPlayScriptScene: "DWORD" = None

    self.m_dwAISNumber: "DWORD" = None

    self.m_dwAISScene: "DWORD" = None

    self.m_qwCharConditionFlag: "QWORD" = None

    self.m_bStandAlone: "bool" = None

    self.m_partyId: "PARTYID" = None

    self.m_bPartyLeader: "bool" = None

    self.m_byImmortalMode: "BYTE" = None


# #endif
