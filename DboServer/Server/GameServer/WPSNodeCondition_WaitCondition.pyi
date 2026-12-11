# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeCondition_WaitCondition.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeCondition_WaitCondition.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_CONDITION_WAITCONDITION__  (preprocessor? i barely know her)
__SERVER_WPSNODE_CONDITION_WAITCONDITION__ = True


from ControlScriptNodeCondition import *  # noqa: F403 (it is fine)


class CWPSNodeCondition_WaitCondition(CControlScriptNodeCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO":
        return None

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...


    # public:  (we are all consenting adults here)

    self.m_bOperationAND: "bool" = None



# #endif
