# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_ChangeCharAttribute.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_ChangeCharAttribute.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_CHANGECHARATTRIBUTE__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_CHANGECHARATTRIBUTE__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)

from NtlObject.h_.._enum_eOBJTYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)

class CWPSNodeAction_ChangeCharAttribute(CControlScriptNodeAction):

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

    self.m_eTargetType: "eOBJTYPE" = None

    self.m_dwTargetIndex: "DWORD" = None

    self.m_bUseNickname: "bool" = None

    self.m_nicknameTblidx: "TBLIDX" = None

    self.m_bySizeRate: "BYTE" = None

    self.m_byImmortalMode: "BYTE" = None

    self.m_byLpBlockRate: "BYTE" = None



# #endif
