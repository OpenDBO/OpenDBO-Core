# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_EventStatusRegister.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_EventStatusRegister.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_EVENTSTATUSREGISTER__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_EVENTSTATUSREGISTER__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)
from NtlEventDef import *  # noqa: F403 (it is fine)


class CWPSNodeAction_EventStatusRegister(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...

    def CheckParameter(self) -> "bool":
        return True


    # public:  (we are all consenting adults here)

    self.m_sEventStatusData: "sSVRSCR_EVENTSTATUS_DATA" = None

    self.m_eType: "eSERVERSCRIPT_EVENTSTATUS_TYPE" = None

    self.m_mobSpawnGroupId: "SPAWNGROUPID" = None

    self.m_eventId: "DWORD" = None

    self.m_wMaxCount: "WORD" = None



# #endif
