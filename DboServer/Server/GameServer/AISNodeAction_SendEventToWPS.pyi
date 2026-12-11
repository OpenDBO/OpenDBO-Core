# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeAction_SendEventToWPS.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/AISNodeAction_SendEventToWPS.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_AISONODE_ACTION_SENDEVENTTOWPS__  (preprocessor? i barely know her)
__SERVER_AISONODE_ACTION_SENDEVENTTOWPS__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CAISNodeAction_SendEventToWPS(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    # private:  (we are all consenting adults here)

    def Init(self) -> None:
        pass


    # public:  (we are all consenting adults here)

    self.m_wpsTblidx: "TBLIDX" = None

    self.m_eventId: "DWORD" = None



# #endif
