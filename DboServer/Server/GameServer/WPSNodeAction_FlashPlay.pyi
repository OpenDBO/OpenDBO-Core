# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_FlashPlay.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_FlashPlay.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_FLASHPLAY__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_FLASHPLAY__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)

from NtlDirection.h_.._enum_eDIRECTION_TYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)

class CWPSNodeAction_FlashPlay(CControlScriptNodeAction):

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

    self.m_eDirectionType: "eDIRECTION_TYPE" = None

    self.m_directTblidx: "TBLIDX" = None

    self.m_bSynchronize: "bool" = None

    self.m_dwPlayTime: "DWORD" = None

    self.m_dwWaitTime: "DWORD" = None



# #endif
