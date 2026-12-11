# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeCondition_NpcFaint.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeCondition_NpcFaint.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TQSONODE_CONDITION_NPCFAINT_  (preprocessor? i barely know her)
__SERVER_TQSONODE_CONDITION_NPCFAINT_ = True


from ControlScriptNodeCondition import *  # noqa: F403 (it is fine)


class CTQSNodeCondition_NpcFaint(CControlScriptNodeCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...

    def CheckParameter(self) -> "bool":
        return True


    # public:  (we are all consenting adults here)

    self.m_npcTblidx: "TBLIDX" = None

    self.m_bTmqFail: "bool" = None



# #endif
