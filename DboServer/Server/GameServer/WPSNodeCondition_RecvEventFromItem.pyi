# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeCondition_RecvEventFromItem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeCondition_RecvEventFromItem.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_CONDITION_RECVEVENTFROMITEM__  (preprocessor? i barely know her)
__SERVER_WPSNODE_CONDITION_RECVEVENTFROMITEM__ = True


from ControlScriptNodeCondition import *  # noqa: F403 (it is fine)


class CWPSNodeCondition_RecvEventFromItem(CControlScriptNodeCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO":
        return None

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def CheckParameter(self) -> "bool":
        return True

    # public:  (we are all consenting adults here)

    self.m_itemTblidx: "TBLIDX" = None



# #endif
