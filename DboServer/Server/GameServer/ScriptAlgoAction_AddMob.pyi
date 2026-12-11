# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_AddMob.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_AddMob.h` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_ACTION_ADDMOB_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_ACTION_ADDMOB_H__ = True

from ScriptAlgoAction import *  # noqa: F403 (it is fine)

CNtlVector = object  # forward declaration (python: "what is a forward declaration")
from NtlBattle.h_.._enum_eNPC_NEST_TYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)

class CWpsAlgoAction_AddMob(CScriptAlgoAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_spawnGroupId: "SPAWNGROUPID" = None

    self.m_mobTblidx: "TBLIDX" = None

    self.m_bySpawnCount: "BYTE" = None

    self.m_wSpawnTime: "WORD" = None

    self.m_bySpawn_Loc_Range: "BYTE" = None

    self.m_vLoc: "CNtlVector" = None

    self.m_vDir: "CNtlVector" = None

    self.m_bUseLocVar: "bool" = None

    self.m_strLocVar: "str" = None

    self.m_strDirVar: "str" = None

    self.m_dwPlayScriptNumber: "DWORD" = None

    self.m_dwPlayScriptScene: "DWORD" = None

    self.m_battleScriptNumber: "int" = None

    self.m_dwBattleScriptScene: "DWORD" = None

    self.m_dwAIScriptNumber: "DWORD" = None

    self.m_dwAIScriptScene: "DWORD" = None

    self.m_qwCharConditionFlag: "QWORD" = None

    self.m_bySpawnFuncFlag: "BYTE" = None

    self.m_partyId: "PARTYID" = None

    self.m_bPartyLeader: "bool" = None

    self.m_dropItem_ProbabilityTblidx: "TBLIDX" = None

    self.m_bExecuterTargetFix: "bool" = None

    self.m_byImmortalMode: "BYTE" = None

    self.m_eNestType: "eNPC_NEST_TYPE" = None
    self.m_byNestRange: "BYTE" = None

    self.m_faintBuffIndex: "TBLIDX" = None
    self.m_byFaintBuffApplyType: "BYTE" = None
    self.m_fFaintBuffRange: "float" = None



# #endif
