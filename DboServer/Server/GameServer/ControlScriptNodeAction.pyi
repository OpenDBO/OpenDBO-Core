# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlScriptNodeAction.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ControlScriptNodeAction.h` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_CONTROLSCRIPT_NODEACTION__  (preprocessor? i barely know her)
__SERVER_CONTROLSCRIPT_NODEACTION__ = True


from ControlScriptNode import *  # noqa: F403 (it is fine)


class CControlScriptNodeAction(CControlScriptNode):

    # public:  (we are all consenting adults here)
    def __init__(self, ctrlScrNodeID, lpszName): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def GetNodeType(self) -> "CControlScriptNode.eNODE_TYPE":
        return CControlScriptNode.NODE_ACTION






# #endif
