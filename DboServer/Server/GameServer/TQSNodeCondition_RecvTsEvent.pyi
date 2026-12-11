# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeCondition_RecvTsEvent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeCondition_RecvTsEvent.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TQSONODE_CONDITION_RECVTSEVENT_  (preprocessor? i barely know her)
__SERVER_TQSONODE_CONDITION_RECVTSEVENT_ = True


from ControlScriptNodeCondition import *  # noqa: F403 (it is fine)


class CTQSNodeCondition_RecvTsEvent(CControlScriptNodeCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...


    # public:  (we are all consenting adults here)

    self.m_byTriggerType: "BYTE" = None

    self.m_teid: "DWORD" = None

    self.m_dwWaitTime: "DWORD" = None

    self.m_bTmqFail: "bool" = None

    self.m_bSynchronize: "bool" = None



# #endif
