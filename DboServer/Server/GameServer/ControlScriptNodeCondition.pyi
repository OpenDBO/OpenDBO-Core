# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlScriptNodeCondition.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ControlScriptNodeCondition.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_CONTROLSCRIPT_NODECONDITION__  (preprocessor? i barely know her)
__SERVER_CONTROLSCRIPT_NODECONDITION__ = True


from ControlScriptNode import *  # noqa: F403 (it is fine)


class CControlScriptNodeCondition(CControlScriptNode):

    # public:  (we are all consenting adults here)
    def __init__(self, ctrlScrNodeID, lpszName): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def GetNodeType(self) -> "CControlScriptNode.eNODE_TYPE":
        return CControlScriptNode.NODE_CONDITION




# #endif
