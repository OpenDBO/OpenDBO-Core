# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeCondition_CheckTime.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeCondition_CheckTime.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TQSONODE_CONDITION_CHECKTIME_  (preprocessor? i barely know her)
__SERVER_TQSONODE_CONDITION_CHECKTIME_ = True


from ControlScriptNodeCondition import *  # noqa: F403 (it is fine)


class CTQSNodeCondition_CheckTime(CControlScriptNodeCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...


    # public:  (we are all consenting adults here)

    self.m_dwWaitTime: "DWORD" = None



# #endif
