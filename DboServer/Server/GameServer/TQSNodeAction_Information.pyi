# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeAction_Information.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeAction_Information.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TQSONODE_ACTION_INFORMATION__  (preprocessor? i barely know her)
__SERVER_TQSONODE_ACTION_INFORMATION__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)

from NtlTimeQuest.h_.._enum_eTIMEQUEST_INFORMATION_TYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)

class CTQSNodeAction_Information(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...


    # public:  (we are all consenting adults here)

    self.m_eInfoType: "eTIMEQUEST_INFORMATION_TYPE" = None



# #endif
