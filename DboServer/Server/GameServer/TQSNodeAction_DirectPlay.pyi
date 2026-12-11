# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeAction_DirectPlay.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeAction_DirectPlay.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TQSONODE_ACTION_DIRECTPLAY__  (preprocessor? i barely know her)
__SERVER_TQSONODE_ACTION_DIRECTPLAY__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)
from NtlDirection import *  # noqa: F403 (it is fine)

class CTQSNodeAction_DirectPlay(CControlScriptNodeAction):

    class eTYPE(IntEnum):
        DEFAULT_DIRECTION_EXCEPTION_TIME = 0x2BF20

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

    self.m_bCanSkip: "bool" = None

    self.m_dwWaitTime: "DWORD" = None

    self.m_bEnding: "bool" = None



# #endif
