# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeCondition_AreaEnter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeCondition_AreaEnter.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TQSONODE_CONDITION_AREAENTER__  (preprocessor? i barely know her)
__SERVER_TQSONODE_CONDITION_AREAENTER__ = True


from ControlScriptNodeCondition import *  # noqa: F403 (it is fine)

CNtlVector = object  # forward declaration (python: "what is a forward declaration")

class CTQSNodeCondition_AreaEnter(CControlScriptNodeCondition):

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

    self.m_vStart: "CNtlVector" = None

    self.m_vEnd: "CNtlVector" = None

    self.m_vOrigin: "CNtlVector" = None

    self.m_fRadius: "float" = None

    self.m_bAllMember: "bool" = None

    self.m_dwTimeLimit: "DWORD" = None

    self.m_bTmqFail: "bool" = None



# #endif
