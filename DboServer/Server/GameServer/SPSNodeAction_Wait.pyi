# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeAction_Wait.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeAction_Wait.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SPSONODE_ACTION_WAIT__  (preprocessor? i barely know her)
__SERVER_SPSONODE_ACTION_WAIT__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CSPSNodeAction_Wait(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO":
        return None

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...

    # public:  (we are all consenting adults here)

    self.m_dwWaitTime: "DWORD" = None

    self.m_eEventType: "eSPS_EVENT_TYPE" = None

    self.m_eventID: "DWORD" = None

    self.m_bOperationAND: "bool" = None



# #endif
