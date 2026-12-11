# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_EventStatusRegister.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_EventStatusRegister.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_ACTION_EVENT_STATUS_REGISTER_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_ACTION_EVENT_STATUS_REGISTER_H__ = True

from ScriptAlgoAction import *  # noqa: F403 (it is fine)
from NtlEventDef import *  # noqa: F403 (it is fine)


class CWpsAlgoAction_EventStatusRegister(CScriptAlgoAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_sEventStatusData: "sSVRSCR_EVENTSTATUS_DATA" = None

    self.m_eType: "eSERVERSCRIPT_EVENTSTATUS_TYPE" = None

    self.m_mobSpawnGroupId: "SPAWNGROUPID" = None

    self.m_eventId: "DWORD" = None

    self.m_wMaxCount: "WORD" = None


# #endif
