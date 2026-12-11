# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlScriptNodeParam.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ControlScriptNodeParam.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_CONTROLSCRIPT_NODEPARAM__  (preprocessor? i barely know her)
__SERVER_CONTROLSCRIPT_NODEPARAM__ = True


from ControlScriptNode import *  # noqa: F403 (it is fine)


class CControlScriptNodeParam(CControlScriptNode):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def GetNodeType(self) -> "CControlScriptNode.eNODE_TYPE":
        return CControlScriptNode.NODE_PARAM



# #endif
