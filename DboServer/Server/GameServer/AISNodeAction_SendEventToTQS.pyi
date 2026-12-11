# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeAction_SendEventToTQS.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/AISNodeAction_SendEventToTQS.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_AISONODE_ACTION_SENDEVENTTOTQS__  (preprocessor? i barely know her)
__SERVER_AISONODE_ACTION_SENDEVENTTOTQS__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CAISNodeAction_SendEventToTQS(CControlScriptNodeAction):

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

    self.m_eventId: "DWORD" = None



# #endif
