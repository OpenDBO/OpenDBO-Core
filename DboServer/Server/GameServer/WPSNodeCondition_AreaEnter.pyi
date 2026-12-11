# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeCondition_AreaEnter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeCondition_AreaEnter.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_CONDITION_AREAENTER__  (preprocessor? i barely know her)
__SERVER_WPSNODE_CONDITION_AREAENTER__ = True


from ControlScriptNodeCondition import *  # noqa: F403 (it is fine)

CNtlVector = object  # forward declaration (python: "what is a forward declaration")

class CWPSNodeCondition_AreaEnter(CControlScriptNodeCondition):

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

    # public:  (we are all consenting adults here)

    self.m_vStart: "CNtlVector" = None

    self.m_vEnd: "CNtlVector" = None

    self.m_vOrigin: "CNtlVector" = None

    self.m_fRadius: "float" = None

    self.m_bAllMember: "bool" = None



# #endif
