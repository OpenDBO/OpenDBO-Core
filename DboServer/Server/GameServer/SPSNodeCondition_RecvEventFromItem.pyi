# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeCondition_RecvEventFromItem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeCondition_RecvEventFromItem.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SPSONODE_CONDITION_RECVEVENTFROMITEM__  (preprocessor? i barely know her)
__SERVER_SPSONODE_CONDITION_RECVEVENTFROMITEM__ = True


from ControlScriptNodeCondition import *  # noqa: F403 (it is fine)


class CSPSNodeCondition_RecvEventFromItem(CControlScriptNodeCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO":
        return None

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...


    # public:  (we are all consenting adults here)

    self.m_itemTblidx: "TBLIDX" = None



# #endif
