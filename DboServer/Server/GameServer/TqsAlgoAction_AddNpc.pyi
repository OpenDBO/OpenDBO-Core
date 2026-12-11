# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_AddNpc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_AddNpc.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __TQS_ALGO_DBOG_ACTION_ADDNPC_H__  (preprocessor? i barely know her)
__TQS_ALGO_DBOG_ACTION_ADDNPC_H__ = True

from TqsAlgoAction_Base import *  # noqa: F403 (it is fine)

class CTqsAlgoAction_AddNpc(CTqsAlgoAction_Base):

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

    self.m_bySpawnFuncFlag: "BYTE" = None

    self.m_dwPlayScriptNumber: "DWORD" = None

    self.m_dwPlayScriptScene: "DWORD" = None

    self.m_qwCharConditionFlag: "QWORD" = None


# #endif
