# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeCondition_CheckMobGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeCondition_CheckMobGroup.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TQSONODE_CONDITION_CHECKMOBGROUP__  (preprocessor? i barely know her)
__SERVER_TQSONODE_CONDITION_CHECKMOBGROUP__ = True


from ControlScriptNodeCondition import *  # noqa: F403 (it is fine)


class CTQSNodeCondition_CheckMobGroup(CControlScriptNodeCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...



    # public:  (we are all consenting adults here)

    self.m_spawnGroupId: "SPAWNGROUPID" = None

    self.m_nCheckCount: "int" = None



# #endif
