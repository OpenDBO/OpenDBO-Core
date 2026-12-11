# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeCondition_RecvEventFromWPS.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/AISNodeCondition_RecvEventFromWPS.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_AISONODE_CONDITION_RECVEVENTFROMWPS__  (preprocessor? i barely know her)
__SERVER_AISONODE_CONDITION_RECVEVENTFROMWPS__ = True


from ControlScriptNodeCondition import *  # noqa: F403 (it is fine)


class CAISNodeCondition_RecvEventFromWPS(CControlScriptNodeCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    # public:  (we are all consenting adults here)

    self.m_wpsTblidx: "TBLIDX" = None

    self.m_eventId: "DWORD" = None


# #endif
