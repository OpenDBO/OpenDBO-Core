# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeAction_SendEventToTs.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeAction_SendEventToTs.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SPSONODE_ACTION_SENDEVENTTOTS__  (preprocessor? i barely know her)
__SERVER_SPSONODE_ACTION_SENDEVENTTOTS__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CSPSNodeAction_SendEventToTs(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)

    class eTRIGGER_TYPE(IntEnum):
        TRIGGER_TYPE_QUEST = auto()
        TRIGGER_TYPE_PC = auto()
        INVALID_TRIGGERTYPE = 0xFFFFFFFF

    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO":
        return None

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...

    # public:  (we are all consenting adults here)

    self.m_eTriggerType: "eTRIGGER_TYPE" = None

    self.m_eventId: "DWORD" = None



# #endif
