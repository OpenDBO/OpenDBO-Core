# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeCondition_RecvSpsEvent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeCondition_RecvSpsEvent.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TQSONODE_CONDITION_RECVSPSEVENT__  (preprocessor? i barely know her)
__SERVER_TQSONODE_CONDITION_RECVSPSEVENT__ = True


from ControlScriptNodeCondition import *  # noqa: F403 (it is fine)


class CTQSNodeCondition_RecvSpsEvent(CControlScriptNodeCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    # public:  (we are all consenting adults here)

    self.m_targetTblidx: "TBLIDX" = None

    self.m_eventID: "DWORD" = None

    self.m_dwTime: "DWORD" = None



# #endif
