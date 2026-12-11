# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeAction_AddMob.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/AISNodeAction_AddMob.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_AISONODE_ACTION_ADDMOB__  (preprocessor? i barely know her)
__SERVER_AISONODE_ACTION_ADDMOB__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)

class CAISNodeAction_AddMob(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...

    class eADDMOBTYPE(IntEnum):
        DIRECT = auto()
        RECALL = auto()
        ADDMOBTYPE_COUNT = auto()
        INVALID_ADDMOBTYPE = 0xFFFFFFFF

    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...

    def CheckParameter(self) -> "bool": ...

    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...


    # public:  (we are all consenting adults here)

    self.m_mobTblidx: "TBLIDX" = None

    self.m_vLoc: "CNtlVector" = None
    self.m_vDir: "CNtlVector" = None

    self.m_byPartyNumber: "BYTE" = None

    self.m_eAddMobType: "eADDMOBTYPE" = None



# #endif
