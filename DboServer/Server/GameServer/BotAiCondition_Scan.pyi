# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_Scan.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_Scan.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTCONDITION_SCAN_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTCONDITION_SCAN_H__ = True

from BotAiCondition import *  # noqa: F403 (it is fine)

class CBotAiCondition_Scan(CBotAiCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, pBot): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...
    def CopyTo(self, pTo) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_eObjType: "eOBJTYPE" = None
    self.m_tblidx: "TBLIDX" = None
    self.m_wRange: "WORD" = None
    self.m_dwTime: "DWORD" = None
    self.m_scriptnodeID: "DWORD" = None


# #endif
