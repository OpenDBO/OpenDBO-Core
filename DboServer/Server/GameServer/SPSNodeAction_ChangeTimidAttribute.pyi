# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeAction_ChangeTimidAttribute.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeAction_ChangeTimidAttribute.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SPSONODE_ACTION_CHANGETIMIDATTRIBUTE__  (preprocessor? i barely know her)
__SERVER_SPSONODE_ACTION_CHANGETIMIDATTRIBUTE__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)
from NtlCharacter.h_.._enum_eTIMID_TYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)

class CSPSNodeAction_ChangeTimidAttribute(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO":
        return None

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...


    # public:  (we are all consenting adults here)

    self.m_eTimidType: "eTIMID_TYPE" = None

    self.m_fRange: "float" = None



# #endif
