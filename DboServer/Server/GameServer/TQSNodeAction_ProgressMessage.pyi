# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeAction_ProgressMessage.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeAction_ProgressMessage.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TQSONODE_ACTION_PROGRESSMESSAGE__  (preprocessor? i barely know her)
__SERVER_TQSONODE_ACTION_PROGRESSMESSAGE__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)

from NtlDirection.h_.._enum_ePROGRESS_MESSAGE_TYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)
from NtlTimeQuest.h_.._enum_eTIMEQUEST_PROGRESS_MESSAGE_TYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)

class CTQSNodeAction_ProgressMessage(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...


    # public:  (we are all consenting adults here)

    self.m_eProgressType: "ePROGRESS_MESSAGE_TYPE" = None

    self.m_eMessageType: "eTIMEQUEST_PROGRESS_MESSAGE_TYPE" = None

    self.m_byMessageValue: "BYTE" = None



# #endif
