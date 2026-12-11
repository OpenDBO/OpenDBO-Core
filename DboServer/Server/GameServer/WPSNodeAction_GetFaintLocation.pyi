# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_GetFaintLocation.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_GetFaintLocation.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_GETFAINTLOCATION__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_GETFAINTLOCATION__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)

CNtlVector = object  # forward declaration (python: "what is a forward declaration")


class CWPSNodeAction_GetFaintLocation(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...

    def CheckParameter(self) -> "bool": ...


    # public:  (we are all consenting adults here)

    self.m_eTargetType: "eSSD_TARGET_TYPE" = None

    self.m_dwTargetIndex: "DWORD" = None

    self.m_strLoc: "str" = None
    self.m_strDir: "str" = None
    self.m_strDefault: "str" = None

    self.m_cDefaultLoc: "CNtlVector" = None
    self.m_cDefaultDir: "CNtlVector" = None



# #endif
