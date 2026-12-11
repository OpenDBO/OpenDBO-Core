# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeAction_ChangeCharAttribute.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeAction_ChangeCharAttribute.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SPSONODE_ACTION_CHANGECHARATTRIBUTE__  (preprocessor? i barely know her)
__SERVER_SPSONODE_ACTION_CHANGECHARATTRIBUTE__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CSPSNodeAction_ChangeCharAttribute(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...

    # public:  (we are all consenting adults here)

    self.m_bUseNickname: "bool" = None

    self.m_nicknameTblidx: "TBLIDX" = None

    self.m_bySizeRate: "BYTE" = None

    self.m_byImmortalMode: "BYTE" = None



# #endif
