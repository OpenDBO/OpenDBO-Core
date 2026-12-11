# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeCondition_BSConditionGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeCondition_BSConditionGroup.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SPSONODE_CONDITION_CONDITIONGROUP__  (preprocessor? i barely know her)
__SERVER_SPSONODE_CONDITION_CONDITIONGROUP__ = True


from ControlScriptNodeCondition import *  # noqa: F403 (it is fine)


class CSPSNodeCondition_BSConditionGroup(CControlScriptNodeCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO":
        return None

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...


    # public:  (we are all consenting adults here)

    self.m_bOperatorAnd: "bool" = None



# #endif
