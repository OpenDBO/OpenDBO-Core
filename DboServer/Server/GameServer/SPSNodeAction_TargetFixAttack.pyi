# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeAction_TargetFixAttack.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeAction_TargetFixAttack.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SPSONODE_ACTION_TARGETFIXATTACK__  (preprocessor? i barely know her)
__SERVER_SPSONODE_ACTION_TARGETFIXATTACK__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)
from NtlObject.h_.._enum_eOBJTYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)

class CSPSNodeAction_TargetFixAttack(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...

    class eENDTYPE(IntEnum):
        ePERCENT_TARGET_LP = auto()
        INVALID_ENDTYPE = 0xFF

    def GetParameterMap(self) -> "sPARAMETER_INFO":
        return None

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...

    def CheckParameter(self) -> "bool":
        return True


    # public:  (we are all consenting adults here)

    self.m_eObjType: "eOBJTYPE" = None

    self.m_tblidxBot: "TBLIDX" = None

    self.m_fScanRange: "float" = None

    self.m_fEndValue_Percent_Target_LP: "float" = None

    self.m_eEndType: "eENDTYPE" = None



# #endif
