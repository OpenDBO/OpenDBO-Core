# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeAction_PointMove.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeAction_PointMove.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SPSONODE_ACTION_POINTMOVE__  (preprocessor? i barely know her)
__SERVER_SPSONODE_ACTION_POINTMOVE__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)

class CSPSNodeAction_PointMove(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def CheckParameter(self) -> "bool":
        return True


    # public:  (we are all consenting adults here)

    self.m_vDestLoc: "CNtlVector" = None

    self.m_vDestDir: "CNtlVector" = None

    self.m_bRunMode: "bool" = None

    self.m_fMoveSpeed: "float" = None


# #endif
