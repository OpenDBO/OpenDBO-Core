# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeAction_ChangeAiBitFlag.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeAction_ChangeAiBitFlag.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SPSONODE_ACTION_CHANGEAIBITFLAG__  (preprocessor? i barely know her)
__SERVER_SPSONODE_ACTION_CHANGEAIBITFLAG__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CSPSNodeAction_ChangeAiBitFlag(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)

    class eSCRIPTTYPE(IntEnum):
        eAIS = auto()
        eSPS = auto()
        INVALID_SCRIPTYPE = 0xFFFFFFFF

    def __init__(self, lpszName, eScriptType=eAIS): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def CheckParameter(self) -> "bool":
        return True


    # public:  (we are all consenting adults here)

    self.m_eScriptType: "eSCRIPTTYPE" = None
    self.m_dwAi_Bit_Flag: "DWORD" = None
    self.m_dwAi_Bit_Mask: "DWORD" = None



# #endif
