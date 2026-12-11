# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeAction_Teleport.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeAction_Teleport.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TQSONODE_ACTION_TELEPORT__  (preprocessor? i barely know her)
__SERVER_TQSONODE_ACTION_TELEPORT__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)

class CTQSNodeAction_Teleport(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...


    # public:  (we are all consenting adults here)

    self.m_vLoc: "CNtlVector" = None
    self.m_vDir: "CNtlVector" = None



# #endif
