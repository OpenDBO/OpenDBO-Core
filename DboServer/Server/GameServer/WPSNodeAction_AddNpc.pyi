# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_AddNpc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_AddNpc.h` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_ADDNPC__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_ADDNPC__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)

CNtlVector = object  # forward declaration (python: "what is a forward declaration")

class CWPSNodeAction_AddNpc(CControlScriptNodeAction):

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

    # public:  (we are all consenting adults here)

    self.m_npcTblidx: "TBLIDX" = None

    self.m_bUseLocVar: "bool" = None

    self.m_strLocVar: "str" = None

    self.m_strDirVar: "str" = None

    self.m_vLoc: "CNtlVector" = None

    self.m_vDir: "CNtlVector" = None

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
