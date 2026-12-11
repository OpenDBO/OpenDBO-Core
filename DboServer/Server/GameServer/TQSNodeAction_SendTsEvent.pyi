# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeAction_SendTsEvent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeAction_SendTsEvent.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TQSONODE_ACTION_SENDTSEVENT__  (preprocessor? i barely know her)
__SERVER_TQSONODE_ACTION_SENDTSEVENT__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)

from NtlQuest.h_.._enum_eTS_EVENT_SEND_TYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)

class CTQSNodeAction_SendTsEvent(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...


    # public:  (we are all consenting adults here)

    self.m_eSendType: "eTS_EVENT_SEND_TYPE" = None

    self.m_byTriggerType: "BYTE" = None

    self.m_teid: "DWORD" = None

    self.m_vOrigin: "CNtlVector" = None

    self.m_fEffectRadius: "float" = None



# #endif
