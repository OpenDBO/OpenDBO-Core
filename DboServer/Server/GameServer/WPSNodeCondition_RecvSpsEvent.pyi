# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeCondition_RecvSpsEvent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeCondition_RecvSpsEvent.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_CONDITION_RECVSPSEVENT__  (preprocessor? i barely know her)
__SERVER_WPSNODE_CONDITION_RECVSPSEVENT__ = True


from ControlScriptNodeCondition import *  # noqa: F403 (it is fine)


class CWPSNodeCondition_RecvSpsEvent(CControlScriptNodeCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO":
        return None

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    # private:  (we are all consenting adults here)

    def Init(self) -> None:
        pass

    # public:  (we are all consenting adults here)

    self.m_targetTblidx: "TBLIDX" = None

    self.m_eventID: "DWORD" = None

    self.m_dwTime: "DWORD" = None



# #endif
