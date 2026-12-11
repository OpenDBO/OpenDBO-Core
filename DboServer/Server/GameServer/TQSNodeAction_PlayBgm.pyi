# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeAction_PlayBgm.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeAction_PlayBgm.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TQSONODE_ACTION_PLAYBGM__  (preprocessor? i barely know her)
__SERVER_TQSONODE_ACTION_PLAYBGM__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CTQSNodeAction_PlayBgm(CControlScriptNodeAction):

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

    self.m_bPlay: "bool" = None

    self.m_strName: "CNtlString" = None

    self.m_bLoop: "bool" = None

    self.m_bPrevBgmFadeOut: "bool" = None

    self.m_dwDelay: "DWORD" = None



# #endif
