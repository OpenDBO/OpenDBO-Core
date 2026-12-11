# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeAction_Reward.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeAction_Reward.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TQSONODE_ACTION_REWARD__  (preprocessor? i barely know her)
__SERVER_TQSONODE_ACTION_REWARD__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CTQSNodeAction_Reward(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...


    # public:  (we are all consenting adults here)

    self.m_byTriggerType: "BYTE" = None

    self.m_teid: "WORD" = None

    self.m_dwWaitTime: "DWORD" = None



# #endif
