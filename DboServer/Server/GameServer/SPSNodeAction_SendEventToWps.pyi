# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeAction_SendEventToWps.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeAction_SendEventToWps.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SPSONODE_ACTION_SENDEVENTTOWPS__  (preprocessor? i barely know her)
__SERVER_SPSONODE_ACTION_SENDEVENTTOWPS__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CSPSNodeAction_SendEventToWps(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO":
        return None

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...


    # public:  (we are all consenting adults here)

    self.m_wpsTblidx: "TBLIDX" = None

    self.m_eventId: "DWORD" = None



# #endif
