# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_ProgressMessage.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_ProgressMessage.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __TQS_ALGO_DBOG_ACTION_PROGRESS_MESSAGE_H__  (preprocessor? i barely know her)
__TQS_ALGO_DBOG_ACTION_PROGRESS_MESSAGE_H__ = True

from TqsAlgoAction_Base import *  # noqa: F403 (it is fine)

from NtlDirection.h_.._enum_ePROGRESS_MESSAGE_TYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)

class CTqsAlgoAction_ProgressMessage(CTqsAlgoAction_Base):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_eProgressType: "ePROGRESS_MESSAGE_TYPE" = None

    self.m_eMessageType: "eTIMEQUEST_PROGRESS_MESSAGE_TYPE" = None

    self.m_byMessageValue: "BYTE" = None


# #endif
