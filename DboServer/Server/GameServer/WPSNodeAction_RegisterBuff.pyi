# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_RegisterBuff.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_RegisterBuff.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_REGISTERBUFF__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_REGISTERBUFF__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)

from NtlObject.h_.._enum_eOBJTYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)

class CWPSNodeAction_RegisterBuff(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...


    # public:  (we are all consenting adults here)

    self.m_eTargetType: "eOBJTYPE" = None

    self.m_dwTargetIndex: "DWORD" = None

    self.m_SkillId: "TBLIDX" = None



# #endif
