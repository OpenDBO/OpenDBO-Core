# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeAction_DirectTurning.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeAction_DirectTurning.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SPSONODE_ACTION_DIRECTTURNING__  (preprocessor? i barely know her)
__SERVER_SPSONODE_ACTION_DIRECTTURNING__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CSPSNodeAction_DirectTurning(CControlScriptNodeAction):


    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO":
        return None

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    # public:  (we are all consenting adults here)

    self.m_directionTblidx: "TBLIDX" = None



# #endif
