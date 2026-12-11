# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeCondition_BSCheckMobGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeCondition_BSCheckMobGroup.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SPSONODE_CONDITION_BSCHECKMOBGROUP__  (preprocessor? i barely know her)
__SERVER_SPSONODE_CONDITION_BSCHECKMOBGROUP__ = True


from ControlScriptNodeCondition import *  # noqa: F403 (it is fine)


class CSPSNodeCondition_BSCheckMobGroup(CControlScriptNodeCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO":
        return None

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...

    def CheckParameter(self) -> "bool":
        return True

    # private:  (we are all consenting adults here)

    self.m_spawnGroupId: "SPAWNGROUPID" = None

    self.m_byMaxCount: "BYTE" = None

    self.m_byMinCount: "BYTE" = None

    self.m_bIsInRange: "bool" = None



# #endif
