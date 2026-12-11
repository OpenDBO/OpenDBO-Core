# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeCondition_BSCondition.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeCondition_BSCondition.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SPSONODE_CONDITION_BSCONDITION__  (preprocessor? i barely know her)
__SERVER_SPSONODE_CONDITION_BSCONDITION__ = True


from ControlScriptNodeCondition import *  # noqa: F403 (it is fine)


class CSPSNodeCondition_BSCondition(CControlScriptNodeCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO":
        return None

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...


    # public:  (we are all consenting adults here)

    self.m_bOperatorAnd: "bool" = None

    self.m_dwPreCoolTime: "DWORD" = None

    self.m_dwCoolTime: "DWORD" = None



# #endif
