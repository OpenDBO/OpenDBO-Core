# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsNodeAction_CCBD_stage.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WpsNodeAction_CCBD_stage.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_CCBD_STAGE__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_CCBD_STAGE__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CWpsNodeAction_CCBD_stage(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def CheckParameter(self) -> "bool":
        return True

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...


    # public:  (we are all consenting adults here)

    self.m_byStage: "BYTE" = None
    self.m_bDirectPlay: "bool" = None



# #endif
