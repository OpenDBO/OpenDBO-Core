# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_MobList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_MobList.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_MOBLIST__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_MOBLIST__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)

class CWPSNodeAction_MobList(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...

    def CheckParameter(self) -> "bool": ...

    # public:  (we are all consenting adults here)

    self.m_strMobList = [None] * 10  # was str[10]

    self.m_nIndex: "int" = None

    self.m_aMobList = [None] * 10  # was list[10]

    self.m_byEffectiveLevel: "BYTE" = None

    self.m_byActualLevel: "BYTE" = None

    self.m_wMobClass: "WORD" = None

    self.m_byMobGrade: "BYTE" = None



# #endif
